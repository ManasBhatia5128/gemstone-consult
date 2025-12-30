# Humara Pandit - API Contracts

## Overview
Backend API for Humara Pandit gemstone consultation booking landing page.

## Data Models

### Consultation Booking
```python
{
    "id": str (UUID),
    "name": str (required),
    "phone": str (required, 10 digits),
    "birth_date": str (required, YYYY-MM-DD),
    "birth_time": str (optional, HH:MM),
    "birth_place": str (required),
    "problem": str (optional),
    "status": str (pending/confirmed/completed/cancelled),
    "created_at": datetime,
    "updated_at": datetime
}
```

## API Endpoints

### 1. Create Consultation Booking
- **POST** `/api/bookings`
- **Request Body:**
```json
{
    "name": "Rohit Sharma",
    "phone": "9876543210",
    "birth_date": "1990-05-15",
    "birth_time": "10:30",
    "birth_place": "Delhi",
    "problem": "Career growth issues"
}
```
- **Response (201):**
```json
{
    "id": "uuid-string",
    "name": "Rohit Sharma",
    "phone": "9876543210",
    "birth_date": "1990-05-15",
    "birth_time": "10:30",
    "birth_place": "Delhi",
    "problem": "Career growth issues",
    "status": "pending",
    "created_at": "2025-01-01T10:00:00Z",
    "message": "Booking successful! Our team will contact you within 30 minutes."
}
```

### 2. Get All Bookings (Admin)
- **GET** `/api/bookings`
- **Response (200):** Array of booking objects

### 3. Get Booking by ID
- **GET** `/api/bookings/{booking_id}`
- **Response (200):** Single booking object

### 4. Update Booking Status
- **PATCH** `/api/bookings/{booking_id}/status`
- **Request Body:**
```json
{
    "status": "confirmed"
}
```

## Frontend Integration

### Current Mock Data Location
- `/app/frontend/src/data/mock.js` - Static content (testimonials, FAQs, benefits)
- `/app/frontend/src/components/landing/BookingForm.jsx` - Form submission (to be integrated)

### Integration Steps
1. BookingForm.jsx: Replace simulated API call with actual POST to `/api/bookings`
2. Handle success/error states from backend response
3. Keep static content (testimonials, FAQs) as mock data (no backend needed)

## Validation Rules
- `name`: Required, min 2 characters
- `phone`: Required, exactly 10 digits
- `birth_date`: Required, valid date format
- `birth_place`: Required, min 2 characters
- `birth_time`: Optional
- `problem`: Optional, max 500 characters
