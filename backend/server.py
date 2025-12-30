from fastapi import FastAPI, APIRouter, HTTPException, Request
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
import os
import logging
import re
import razorpay
import hmac
import hashlib
from pathlib import Path
from pydantic import BaseModel, Field, ConfigDict, field_validator
from typing import List, Optional
import uuid
from datetime import datetime, timezone


ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

# Razorpay client
razorpay_client = razorpay.Client(
    auth=(os.environ.get('RAZORPAY_KEY_ID'), os.environ.get('RAZORPAY_KEY_SECRET'))
)

# Create the main app without a prefix
app = FastAPI(title="Humara Pandit API", version="1.0.0")

# Create a router with the /api prefix
api_router = APIRouter(prefix="/api")


# ==================== STATUS MODELS ====================
class StatusCheck(BaseModel):
    model_config = ConfigDict(extra="ignore")
    
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    client_name: str
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class StatusCheckCreate(BaseModel):
    client_name: str


# ==================== BOOKING MODELS ====================
class BookingCreate(BaseModel):
    """Model for creating a new consultation booking"""
    name: str = Field(..., min_length=2, max_length=100, description="Full name of the customer")
    phone: str = Field(..., description="10-digit phone number")
    birth_date: str = Field(..., description="Birth date in YYYY-MM-DD format")
    birth_time: Optional[str] = Field(None, description="Birth time in HH:MM format")
    birth_place: str = Field(..., min_length=2, max_length=200, description="Birth place city/town")
    problem: Optional[str] = Field(None, max_length=500, description="Main problem description")
    
    @field_validator('phone')
    @classmethod
    def validate_phone(cls, v):
        # Remove any spaces or dashes
        cleaned = re.sub(r'[\s\-]', '', v)
        if not re.match(r'^\d{10}$', cleaned):
            raise ValueError('Phone number must be exactly 10 digits')
        return cleaned
    
    @field_validator('birth_date')
    @classmethod
    def validate_birth_date(cls, v):
        try:
            datetime.strptime(v, '%Y-%m-%d')
        except ValueError:
            raise ValueError('Birth date must be in YYYY-MM-DD format')
        return v
    
    @field_validator('birth_time')
    @classmethod
    def validate_birth_time(cls, v):
        if v is None or v == '':
            return None
        try:
            datetime.strptime(v, '%H:%M')
        except ValueError:
            raise ValueError('Birth time must be in HH:MM format')
        return v


class Booking(BaseModel):
    """Model for consultation booking"""
    model_config = ConfigDict(extra="ignore")
    
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    name: str
    phone: str
    birth_date: str
    birth_time: Optional[str] = None
    birth_place: str
    problem: Optional[str] = None
    status: str = Field(default="pending")  # pending, confirmed, completed, cancelled
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


class BookingResponse(Booking):
    """Response model for booking with success message"""
    message: str = "Booking successful! Our team will contact you within 30 minutes."


class BookingStatusUpdate(BaseModel):
    """Model for updating booking status"""
    status: str = Field(..., description="New status: pending, confirmed, completed, cancelled")
    
    @field_validator('status')
    @classmethod
    def validate_status(cls, v):
        valid_statuses = ['pending', 'confirmed', 'completed', 'cancelled', 'paid']
        if v not in valid_statuses:
            raise ValueError(f'Status must be one of: {", ".join(valid_statuses)}')
        return v


# ==================== PAYMENT MODELS ====================
class CreatePaymentOrder(BaseModel):
    """Model for creating a Razorpay payment order"""
    booking_id: str = Field(..., description="Booking ID to create payment for")
    name: str = Field(..., description="Customer name")
    phone: str = Field(..., description="Customer phone")
    email: Optional[str] = Field(None, description="Customer email")


class PaymentVerification(BaseModel):
    """Model for verifying Razorpay payment"""
    razorpay_order_id: str
    razorpay_payment_id: str
    razorpay_signature: str
    booking_id: str

# ==================== STATUS ROUTES ====================
@api_router.get("/")
async def root():
    return {"message": "Humara Pandit API - Welcome!"}

@api_router.post("/status", response_model=StatusCheck)
async def create_status_check(input: StatusCheckCreate):
    status_dict = input.model_dump()
    status_obj = StatusCheck(**status_dict)
    
    # Convert to dict and serialize datetime to ISO string for MongoDB
    doc = status_obj.model_dump()
    doc['timestamp'] = doc['timestamp'].isoformat()
    
    _ = await db.status_checks.insert_one(doc)
    return status_obj

@api_router.get("/status", response_model=List[StatusCheck])
async def get_status_checks():
    # Exclude MongoDB's _id field from the query results
    status_checks = await db.status_checks.find({}, {"_id": 0}).to_list(1000)
    
    # Convert ISO string timestamps back to datetime objects
    for check in status_checks:
        if isinstance(check['timestamp'], str):
            check['timestamp'] = datetime.fromisoformat(check['timestamp'])
    
    return status_checks


# ==================== BOOKING ROUTES ====================
@api_router.post("/bookings", response_model=BookingResponse, status_code=201)
async def create_booking(booking_input: BookingCreate):
    """Create a new consultation booking"""
    try:
        # Create booking object
        booking = Booking(
            name=booking_input.name,
            phone=booking_input.phone,
            birth_date=booking_input.birth_date,
            birth_time=booking_input.birth_time,
            birth_place=booking_input.birth_place,
            problem=booking_input.problem
        )
        
        # Convert to dict for MongoDB
        doc = booking.model_dump()
        doc['created_at'] = doc['created_at'].isoformat()
        doc['updated_at'] = doc['updated_at'].isoformat()
        
        # Insert into MongoDB
        await db.bookings.insert_one(doc)
        
        logger.info(f"New booking created: {booking.id} for {booking.name}")
        
        # Return response with success message
        return BookingResponse(**booking.model_dump())
        
    except Exception as e:
        logger.error(f"Error creating booking: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to create booking. Please try again.")


@api_router.get("/bookings", response_model=List[Booking])
async def get_all_bookings():
    """Get all bookings (for admin purposes)"""
    try:
        bookings = await db.bookings.find({}, {"_id": 0}).to_list(1000)
        
        # Convert ISO string timestamps back to datetime objects
        for booking in bookings:
            if isinstance(booking.get('created_at'), str):
                booking['created_at'] = datetime.fromisoformat(booking['created_at'])
            if isinstance(booking.get('updated_at'), str):
                booking['updated_at'] = datetime.fromisoformat(booking['updated_at'])
        
        return bookings
    except Exception as e:
        logger.error(f"Error fetching bookings: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to fetch bookings")


@api_router.get("/bookings/{booking_id}", response_model=Booking)
async def get_booking(booking_id: str):
    """Get a specific booking by ID"""
    try:
        booking = await db.bookings.find_one({"id": booking_id}, {"_id": 0})
        
        if not booking:
            raise HTTPException(status_code=404, detail="Booking not found")
        
        # Convert ISO string timestamps
        if isinstance(booking.get('created_at'), str):
            booking['created_at'] = datetime.fromisoformat(booking['created_at'])
        if isinstance(booking.get('updated_at'), str):
            booking['updated_at'] = datetime.fromisoformat(booking['updated_at'])
        
        return booking
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error fetching booking {booking_id}: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to fetch booking")


@api_router.patch("/bookings/{booking_id}/status", response_model=Booking)
async def update_booking_status(booking_id: str, status_update: BookingStatusUpdate):
    """Update the status of a booking"""
    try:
        # Check if booking exists
        existing = await db.bookings.find_one({"id": booking_id})
        if not existing:
            raise HTTPException(status_code=404, detail="Booking not found")
        
        # Update status and updated_at timestamp
        updated_at = datetime.now(timezone.utc).isoformat()
        result = await db.bookings.update_one(
            {"id": booking_id},
            {"$set": {"status": status_update.status, "updated_at": updated_at}}
        )
        
        if result.modified_count == 0:
            raise HTTPException(status_code=500, detail="Failed to update booking status")
        
        # Fetch and return updated booking
        updated_booking = await db.bookings.find_one({"id": booking_id}, {"_id": 0})
        
        if isinstance(updated_booking.get('created_at'), str):
            updated_booking['created_at'] = datetime.fromisoformat(updated_booking['created_at'])
        if isinstance(updated_booking.get('updated_at'), str):
            updated_booking['updated_at'] = datetime.fromisoformat(updated_booking['updated_at'])
        
        logger.info(f"Booking {booking_id} status updated to {status_update.status}")
        return updated_booking
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error updating booking {booking_id}: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to update booking status")


# ==================== PAYMENT ROUTES ====================
CONSULTATION_AMOUNT = 25100  # ₹251 in paise

@api_router.post("/payments/create-order")
async def create_payment_order(payment_input: CreatePaymentOrder):
    """Create a Razorpay order for consultation payment"""
    try:
        # Verify booking exists
        booking = await db.bookings.find_one({"id": payment_input.booking_id})
        if not booking:
            raise HTTPException(status_code=404, detail="Booking not found")
        
        # Create Razorpay order
        order_data = {
            "amount": CONSULTATION_AMOUNT,  # Amount in paise
            "currency": "INR",
            "receipt": f"booking_{payment_input.booking_id[:8]}",
            "notes": {
                "booking_id": payment_input.booking_id,
                "customer_name": payment_input.name,
                "customer_phone": payment_input.phone
            }
        }
        
        razorpay_order = razorpay_client.order.create(data=order_data)
        
        # Store order info in database
        order_doc = {
            "id": str(uuid.uuid4()),
            "razorpay_order_id": razorpay_order["id"],
            "booking_id": payment_input.booking_id,
            "amount": CONSULTATION_AMOUNT,
            "currency": "INR",
            "status": "created",
            "customer_name": payment_input.name,
            "customer_phone": payment_input.phone,
            "customer_email": payment_input.email,
            "created_at": datetime.now(timezone.utc).isoformat()
        }
        await db.payment_orders.insert_one(order_doc)
        
        logger.info(f"Payment order created: {razorpay_order['id']} for booking {payment_input.booking_id}")
        
        return {
            "order_id": razorpay_order["id"],
            "amount": CONSULTATION_AMOUNT,
            "currency": "INR",
            "key_id": os.environ.get('RAZORPAY_KEY_ID'),
            "booking_id": payment_input.booking_id,
            "prefill": {
                "name": payment_input.name,
                "contact": payment_input.phone,
                "email": payment_input.email or ""
            }
        }
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error creating payment order: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to create payment order")


@api_router.post("/payments/verify")
async def verify_payment(verification: PaymentVerification):
    """Verify Razorpay payment signature and update booking status"""
    try:
        # Verify signature
        key_secret = os.environ.get('RAZORPAY_KEY_SECRET')
        
        # Generate expected signature
        message = f"{verification.razorpay_order_id}|{verification.razorpay_payment_id}"
        expected_signature = hmac.new(
            key_secret.encode(),
            message.encode(),
            hashlib.sha256
        ).hexdigest()
        
        if expected_signature != verification.razorpay_signature:
            logger.warning(f"Payment verification failed - signature mismatch for order {verification.razorpay_order_id}")
            raise HTTPException(status_code=400, detail="Payment verification failed - invalid signature")
        
        # Update payment order status
        await db.payment_orders.update_one(
            {"razorpay_order_id": verification.razorpay_order_id},
            {"$set": {
                "status": "paid",
                "razorpay_payment_id": verification.razorpay_payment_id,
                "razorpay_signature": verification.razorpay_signature,
                "paid_at": datetime.now(timezone.utc).isoformat()
            }}
        )
        
        # Update booking status to paid
        await db.bookings.update_one(
            {"id": verification.booking_id},
            {"$set": {
                "status": "paid",
                "payment_id": verification.razorpay_payment_id,
                "updated_at": datetime.now(timezone.utc).isoformat()
            }}
        )
        
        logger.info(f"Payment verified successfully: {verification.razorpay_payment_id} for booking {verification.booking_id}")
        
        return {
            "success": True,
            "message": "Payment verified successfully! Our team will contact you within 30 minutes.",
            "payment_id": verification.razorpay_payment_id,
            "booking_id": verification.booking_id
        }
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error verifying payment: {str(e)}")
        raise HTTPException(status_code=500, detail="Payment verification failed")


@api_router.get("/payments/{booking_id}")
async def get_payment_status(booking_id: str):
    """Get payment status for a booking"""
    try:
        payment = await db.payment_orders.find_one(
            {"booking_id": booking_id},
            {"_id": 0}
        )
        
        if not payment:
            return {"status": "not_initiated", "booking_id": booking_id}
        
        return {
            "status": payment.get("status"),
            "booking_id": booking_id,
            "razorpay_order_id": payment.get("razorpay_order_id"),
            "razorpay_payment_id": payment.get("razorpay_payment_id"),
            "amount": payment.get("amount"),
            "paid_at": payment.get("paid_at")
        }
        
    except Exception as e:
        logger.error(f"Error fetching payment status: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to fetch payment status")

# Include the router in the main app
app.include_router(api_router)

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=os.environ.get('CORS_ORIGINS', '*').split(','),
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

@app.on_event("shutdown")
async def shutdown_db_client():
    client.close()