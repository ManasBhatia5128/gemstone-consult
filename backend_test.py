#!/usr/bin/env python3
"""
Backend API Testing for Humara Pandit Booking System
Tests all booking endpoints with comprehensive validation scenarios
"""

import requests
import json
import sys
from datetime import datetime, timedelta

# Base URL from frontend environment
BASE_URL = "https://humara-pandit.preview.emergentagent.com/api"

class BookingAPITester:
    def __init__(self):
        self.base_url = BASE_URL
        self.session = requests.Session()
        self.test_booking_id = None
        self.results = {
            "total_tests": 0,
            "passed": 0,
            "failed": 0,
            "errors": []
        }
    
    def log_result(self, test_name, success, message="", response_data=None):
        """Log test result"""
        self.results["total_tests"] += 1
        if success:
            self.results["passed"] += 1
            print(f"✅ {test_name}: PASSED - {message}")
        else:
            self.results["failed"] += 1
            error_msg = f"❌ {test_name}: FAILED - {message}"
            if response_data:
                error_msg += f"\nResponse: {response_data}"
            print(error_msg)
            self.results["errors"].append(f"{test_name}: {message}")
    
    def test_create_booking_valid(self):
        """Test POST /api/bookings with valid data"""
        print("\n=== Testing POST /api/bookings (Valid Data) ===")
        
        # Valid booking data with realistic spiritual consultation details
        booking_data = {
            "name": "Priya Sharma",
            "phone": "9876543210",
            "birth_date": "1990-05-15",
            "birth_time": "14:30",
            "birth_place": "Mumbai",
            "problem": "Career guidance and marriage compatibility analysis needed"
        }
        
        try:
            response = self.session.post(
                f"{self.base_url}/bookings",
                json=booking_data,
                headers={"Content-Type": "application/json"}
            )
            
            if response.status_code == 201:
                data = response.json()
                if "id" in data and data.get("status") == "pending":
                    self.test_booking_id = data["id"]  # Store for later tests
                    self.log_result(
                        "Create Booking (Valid)", 
                        True, 
                        f"Booking created with ID: {data['id']}, Status: {data['status']}"
                    )
                    return True
                else:
                    self.log_result(
                        "Create Booking (Valid)", 
                        False, 
                        "Missing required fields in response", 
                        data
                    )
            else:
                self.log_result(
                    "Create Booking (Valid)", 
                    False, 
                    f"Expected 201, got {response.status_code}", 
                    response.text
                )
        except Exception as e:
            self.log_result("Create Booking (Valid)", False, f"Exception: {str(e)}")
        
        return False
    
    def test_create_booking_invalid_phone(self):
        """Test POST /api/bookings with invalid phone number"""
        print("\n=== Testing POST /api/bookings (Invalid Phone) ===")
        
        booking_data = {
            "name": "Rajesh Kumar",
            "phone": "98765",  # Invalid - not 10 digits
            "birth_date": "1985-12-20",
            "birth_place": "Delhi",
            "problem": "Business growth consultation"
        }
        
        try:
            response = self.session.post(
                f"{self.base_url}/bookings",
                json=booking_data,
                headers={"Content-Type": "application/json"}
            )
            
            if response.status_code == 422:  # Validation error
                self.log_result(
                    "Create Booking (Invalid Phone)", 
                    True, 
                    "Correctly rejected invalid phone number"
                )
            else:
                self.log_result(
                    "Create Booking (Invalid Phone)", 
                    False, 
                    f"Expected 422, got {response.status_code}", 
                    response.text
                )
        except Exception as e:
            self.log_result("Create Booking (Invalid Phone)", False, f"Exception: {str(e)}")
    
    def test_create_booking_invalid_date(self):
        """Test POST /api/bookings with invalid birth date format"""
        print("\n=== Testing POST /api/bookings (Invalid Date) ===")
        
        booking_data = {
            "name": "Sunita Devi",
            "phone": "9123456789",
            "birth_date": "15-05-1990",  # Invalid format - should be YYYY-MM-DD
            "birth_place": "Kolkata",
            "problem": "Health and family issues"
        }
        
        try:
            response = self.session.post(
                f"{self.base_url}/bookings",
                json=booking_data,
                headers={"Content-Type": "application/json"}
            )
            
            if response.status_code == 422:  # Validation error
                self.log_result(
                    "Create Booking (Invalid Date)", 
                    True, 
                    "Correctly rejected invalid date format"
                )
            else:
                self.log_result(
                    "Create Booking (Invalid Date)", 
                    False, 
                    f"Expected 422, got {response.status_code}", 
                    response.text
                )
        except Exception as e:
            self.log_result("Create Booking (Invalid Date)", False, f"Exception: {str(e)}")
    
    def test_get_all_bookings(self):
        """Test GET /api/bookings"""
        print("\n=== Testing GET /api/bookings ===")
        
        try:
            response = self.session.get(f"{self.base_url}/bookings")
            
            if response.status_code == 200:
                data = response.json()
                if isinstance(data, list):
                    self.log_result(
                        "Get All Bookings", 
                        True, 
                        f"Retrieved {len(data)} bookings"
                    )
                else:
                    self.log_result(
                        "Get All Bookings", 
                        False, 
                        "Response is not a list", 
                        data
                    )
            else:
                self.log_result(
                    "Get All Bookings", 
                    False, 
                    f"Expected 200, got {response.status_code}", 
                    response.text
                )
        except Exception as e:
            self.log_result("Get All Bookings", False, f"Exception: {str(e)}")
    
    def test_get_booking_by_id_valid(self):
        """Test GET /api/bookings/{booking_id} with valid ID"""
        print("\n=== Testing GET /api/bookings/{booking_id} (Valid ID) ===")
        
        if not self.test_booking_id:
            self.log_result(
                "Get Booking by ID (Valid)", 
                False, 
                "No test booking ID available - create booking test may have failed"
            )
            return
        
        try:
            response = self.session.get(f"{self.base_url}/bookings/{self.test_booking_id}")
            
            if response.status_code == 200:
                data = response.json()
                if data.get("id") == self.test_booking_id:
                    self.log_result(
                        "Get Booking by ID (Valid)", 
                        True, 
                        f"Retrieved booking for ID: {self.test_booking_id}"
                    )
                else:
                    self.log_result(
                        "Get Booking by ID (Valid)", 
                        False, 
                        "Booking ID mismatch in response", 
                        data
                    )
            else:
                self.log_result(
                    "Get Booking by ID (Valid)", 
                    False, 
                    f"Expected 200, got {response.status_code}", 
                    response.text
                )
        except Exception as e:
            self.log_result("Get Booking by ID (Valid)", False, f"Exception: {str(e)}")
    
    def test_get_booking_by_id_invalid(self):
        """Test GET /api/bookings/{booking_id} with invalid ID"""
        print("\n=== Testing GET /api/bookings/{booking_id} (Invalid ID) ===")
        
        invalid_id = "non-existent-booking-id-12345"
        
        try:
            response = self.session.get(f"{self.base_url}/bookings/{invalid_id}")
            
            if response.status_code == 404:
                self.log_result(
                    "Get Booking by ID (Invalid)", 
                    True, 
                    "Correctly returned 404 for non-existent booking"
                )
            else:
                self.log_result(
                    "Get Booking by ID (Invalid)", 
                    False, 
                    f"Expected 404, got {response.status_code}", 
                    response.text
                )
        except Exception as e:
            self.log_result("Get Booking by ID (Invalid)", False, f"Exception: {str(e)}")
    
    def test_update_booking_status_valid(self):
        """Test PATCH /api/bookings/{booking_id}/status with valid status"""
        print("\n=== Testing PATCH /api/bookings/{booking_id}/status (Valid) ===")
        
        if not self.test_booking_id:
            self.log_result(
                "Update Booking Status (Valid)", 
                False, 
                "No test booking ID available - create booking test may have failed"
            )
            return
        
        # Test updating to confirmed status
        status_data = {"status": "confirmed"}
        
        try:
            response = self.session.patch(
                f"{self.base_url}/bookings/{self.test_booking_id}/status",
                json=status_data,
                headers={"Content-Type": "application/json"}
            )
            
            if response.status_code == 200:
                data = response.json()
                if data.get("status") == "confirmed":
                    self.log_result(
                        "Update Booking Status (Valid)", 
                        True, 
                        f"Successfully updated status to confirmed"
                    )
                else:
                    self.log_result(
                        "Update Booking Status (Valid)", 
                        False, 
                        "Status not updated correctly", 
                        data
                    )
            else:
                self.log_result(
                    "Update Booking Status (Valid)", 
                    False, 
                    f"Expected 200, got {response.status_code}", 
                    response.text
                )
        except Exception as e:
            self.log_result("Update Booking Status (Valid)", False, f"Exception: {str(e)}")
    
    def test_update_booking_status_invalid(self):
        """Test PATCH /api/bookings/{booking_id}/status with invalid status"""
        print("\n=== Testing PATCH /api/bookings/{booking_id}/status (Invalid Status) ===")
        
        if not self.test_booking_id:
            self.log_result(
                "Update Booking Status (Invalid)", 
                False, 
                "No test booking ID available - create booking test may have failed"
            )
            return
        
        # Test with invalid status
        status_data = {"status": "invalid_status"}
        
        try:
            response = self.session.patch(
                f"{self.base_url}/bookings/{self.test_booking_id}/status",
                json=status_data,
                headers={"Content-Type": "application/json"}
            )
            
            if response.status_code == 422:  # Validation error
                self.log_result(
                    "Update Booking Status (Invalid)", 
                    True, 
                    "Correctly rejected invalid status"
                )
            else:
                self.log_result(
                    "Update Booking Status (Invalid)", 
                    False, 
                    f"Expected 422, got {response.status_code}", 
                    response.text
                )
        except Exception as e:
            self.log_result("Update Booking Status (Invalid)", False, f"Exception: {str(e)}")
    
    def test_update_booking_status_nonexistent(self):
        """Test PATCH /api/bookings/{booking_id}/status with non-existent booking ID"""
        print("\n=== Testing PATCH /api/bookings/{booking_id}/status (Non-existent ID) ===")
        
        invalid_id = "non-existent-booking-id-12345"
        status_data = {"status": "confirmed"}
        
        try:
            response = self.session.patch(
                f"{self.base_url}/bookings/{invalid_id}/status",
                json=status_data,
                headers={"Content-Type": "application/json"}
            )
            
            if response.status_code == 404:
                self.log_result(
                    "Update Status (Non-existent ID)", 
                    True, 
                    "Correctly returned 404 for non-existent booking"
                )
            else:
                self.log_result(
                    "Update Status (Non-existent ID)", 
                    False, 
                    f"Expected 404, got {response.status_code}", 
                    response.text
                )
        except Exception as e:
            self.log_result("Update Status (Non-existent ID)", False, f"Exception: {str(e)}")
    
    # ==================== PAYMENT API TESTS ====================
    
    def test_create_payment_order_valid(self):
        """Test POST /api/payments/create-order with valid booking"""
        print("\n=== Testing POST /api/payments/create-order (Valid) ===")
        
        if not self.test_booking_id:
            self.log_result(
                "Create Payment Order (Valid)", 
                False, 
                "No test booking ID available - create booking test may have failed"
            )
            return
        
        # Create payment order for the test booking
        payment_data = {
            "booking_id": self.test_booking_id,
            "name": "Priya Sharma",
            "phone": "9876543210",
            "email": "priya.sharma@example.com"
        }
        
        try:
            response = self.session.post(
                f"{self.base_url}/payments/create-order",
                json=payment_data,
                headers={"Content-Type": "application/json"}
            )
            
            if response.status_code == 200:
                data = response.json()
                required_fields = ["order_id", "amount", "currency", "key_id", "booking_id", "prefill"]
                
                if all(field in data for field in required_fields):
                    # Verify expected values
                    if (data["amount"] == 25100 and 
                        data["currency"] == "INR" and 
                        data["booking_id"] == self.test_booking_id and
                        data["prefill"]["name"] == "Priya Sharma"):
                        
                        self.log_result(
                            "Create Payment Order (Valid)", 
                            True, 
                            f"Payment order created successfully. Order ID: {data['order_id']}, Amount: ₹{data['amount']/100}"
                        )
                    else:
                        self.log_result(
                            "Create Payment Order (Valid)", 
                            False, 
                            "Payment order data validation failed", 
                            data
                        )
                else:
                    missing_fields = [field for field in required_fields if field not in data]
                    self.log_result(
                        "Create Payment Order (Valid)", 
                        False, 
                        f"Missing required fields: {missing_fields}", 
                        data
                    )
            else:
                self.log_result(
                    "Create Payment Order (Valid)", 
                    False, 
                    f"Expected 200, got {response.status_code}", 
                    response.text
                )
        except Exception as e:
            self.log_result("Create Payment Order (Valid)", False, f"Exception: {str(e)}")
    
    def test_create_payment_order_invalid_booking(self):
        """Test POST /api/payments/create-order with non-existent booking"""
        print("\n=== Testing POST /api/payments/create-order (Invalid Booking) ===")
        
        payment_data = {
            "booking_id": "non-existent-booking-id-12345",
            "name": "Test User",
            "phone": "9876543210"
        }
        
        try:
            response = self.session.post(
                f"{self.base_url}/payments/create-order",
                json=payment_data,
                headers={"Content-Type": "application/json"}
            )
            
            if response.status_code == 404:
                self.log_result(
                    "Create Payment Order (Invalid Booking)", 
                    True, 
                    "Correctly returned 404 for non-existent booking"
                )
            else:
                self.log_result(
                    "Create Payment Order (Invalid Booking)", 
                    False, 
                    f"Expected 404, got {response.status_code}", 
                    response.text
                )
        except Exception as e:
            self.log_result("Create Payment Order (Invalid Booking)", False, f"Exception: {str(e)}")
    
    def test_get_payment_status_with_order(self):
        """Test GET /api/payments/{booking_id} for booking with payment order"""
        print("\n=== Testing GET /api/payments/{booking_id} (With Payment Order) ===")
        
        if not self.test_booking_id:
            self.log_result(
                "Get Payment Status (With Order)", 
                False, 
                "No test booking ID available - create booking test may have failed"
            )
            return
        
        try:
            response = self.session.get(f"{self.base_url}/payments/{self.test_booking_id}")
            
            if response.status_code == 200:
                data = response.json()
                if "status" in data and "booking_id" in data:
                    if data["booking_id"] == self.test_booking_id:
                        self.log_result(
                            "Get Payment Status (With Order)", 
                            True, 
                            f"Payment status retrieved: {data['status']}"
                        )
                    else:
                        self.log_result(
                            "Get Payment Status (With Order)", 
                            False, 
                            "Booking ID mismatch in response", 
                            data
                        )
                else:
                    self.log_result(
                        "Get Payment Status (With Order)", 
                        False, 
                        "Missing required fields in response", 
                        data
                    )
            else:
                self.log_result(
                    "Get Payment Status (With Order)", 
                    False, 
                    f"Expected 200, got {response.status_code}", 
                    response.text
                )
        except Exception as e:
            self.log_result("Get Payment Status (With Order)", False, f"Exception: {str(e)}")
    
    def test_get_payment_status_no_payment(self):
        """Test GET /api/payments/{booking_id} for booking without payment"""
        print("\n=== Testing GET /api/payments/{booking_id} (No Payment) ===")
        
        # Create a new booking specifically for this test
        booking_data = {
            "name": "Amit Patel",
            "phone": "9123456789",
            "birth_date": "1988-03-10",
            "birth_place": "Ahmedabad",
            "problem": "Financial consultation needed"
        }
        
        try:
            # Create booking
            response = self.session.post(
                f"{self.base_url}/bookings",
                json=booking_data,
                headers={"Content-Type": "application/json"}
            )
            
            if response.status_code == 201:
                booking_id = response.json()["id"]
                
                # Check payment status for this new booking (should have no payment)
                payment_response = self.session.get(f"{self.base_url}/payments/{booking_id}")
                
                if payment_response.status_code == 200:
                    payment_data = payment_response.json()
                    if (payment_data.get("status") == "not_initiated" and 
                        payment_data.get("booking_id") == booking_id):
                        self.log_result(
                            "Get Payment Status (No Payment)", 
                            True, 
                            "Correctly returned 'not_initiated' status for booking without payment"
                        )
                    else:
                        self.log_result(
                            "Get Payment Status (No Payment)", 
                            False, 
                            "Unexpected payment status response", 
                            payment_data
                        )
                else:
                    self.log_result(
                        "Get Payment Status (No Payment)", 
                        False, 
                        f"Expected 200, got {payment_response.status_code}", 
                        payment_response.text
                    )
            else:
                self.log_result(
                    "Get Payment Status (No Payment)", 
                    False, 
                    f"Failed to create test booking: {response.status_code}", 
                    response.text
                )
        except Exception as e:
            self.log_result("Get Payment Status (No Payment)", False, f"Exception: {str(e)}")
    
    def test_verify_payment_endpoint_exists(self):
        """Test POST /api/payments/verify endpoint exists and handles invalid signature"""
        print("\n=== Testing POST /api/payments/verify (Endpoint Validation) ===")
        
        # Test with invalid signature data - we expect this to fail with proper error
        verification_data = {
            "razorpay_order_id": "order_test123",
            "razorpay_payment_id": "pay_test123",
            "razorpay_signature": "invalid_signature",
            "booking_id": "test_booking_id"
        }
        
        try:
            response = self.session.post(
                f"{self.base_url}/payments/verify",
                json=verification_data,
                headers={"Content-Type": "application/json"}
            )
            
            # We expect either 400 (invalid signature) or 404 (booking not found)
            if response.status_code in [400, 404]:
                self.log_result(
                    "Verify Payment Endpoint", 
                    True, 
                    f"Endpoint exists and properly handles invalid data (status: {response.status_code})"
                )
            else:
                self.log_result(
                    "Verify Payment Endpoint", 
                    False, 
                    f"Unexpected status code: {response.status_code}", 
                    response.text
                )
        except Exception as e:
            self.log_result("Verify Payment Endpoint", False, f"Exception: {str(e)}")
    
    def run_all_tests(self):
        """Run all booking and payment API tests"""
        print(f"🚀 Starting Humara Pandit API Tests (Booking + Payment)")
        print(f"📍 Base URL: {self.base_url}")
        print("=" * 60)
        
        # Test sequence - order matters for dependent tests
        # Booking API tests
        self.test_create_booking_valid()
        self.test_create_booking_invalid_phone()
        self.test_create_booking_invalid_date()
        self.test_get_all_bookings()
        self.test_get_booking_by_id_valid()
        self.test_get_booking_by_id_invalid()
        self.test_update_booking_status_valid()
        self.test_update_booking_status_invalid()
        self.test_update_booking_status_nonexistent()
        
        # Payment API tests (require valid booking from above)
        self.test_create_payment_order_valid()
        self.test_create_payment_order_invalid_booking()
        self.test_get_payment_status_with_order()
        self.test_get_payment_status_no_payment()
        self.test_verify_payment_endpoint_exists()
        
        # Print summary
        print("\n" + "=" * 60)
        print("📊 TEST SUMMARY")
        print("=" * 60)
        print(f"Total Tests: {self.results['total_tests']}")
        print(f"✅ Passed: {self.results['passed']}")
        print(f"❌ Failed: {self.results['failed']}")
        
        if self.results['errors']:
            print("\n🔍 FAILED TESTS:")
            for error in self.results['errors']:
                print(f"  • {error}")
        
        success_rate = (self.results['passed'] / self.results['total_tests']) * 100 if self.results['total_tests'] > 0 else 0
        print(f"\n📈 Success Rate: {success_rate:.1f}%")
        
        return self.results['failed'] == 0

if __name__ == "__main__":
    tester = BookingAPITester()
    success = tester.run_all_tests()
    
    if success:
        print("\n🎉 All tests passed!")
        sys.exit(0)
    else:
        print("\n💥 Some tests failed!")
        sys.exit(1)