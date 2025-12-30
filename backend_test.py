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
    
    def run_all_tests(self):
        """Run all booking API tests"""
        print(f"🚀 Starting Humara Pandit Booking API Tests")
        print(f"📍 Base URL: {self.base_url}")
        print("=" * 60)
        
        # Test sequence - order matters for dependent tests
        self.test_create_booking_valid()
        self.test_create_booking_invalid_phone()
        self.test_create_booking_invalid_date()
        self.test_get_all_bookings()
        self.test_get_booking_by_id_valid()
        self.test_get_booking_by_id_invalid()
        self.test_update_booking_status_valid()
        self.test_update_booking_status_invalid()
        self.test_update_booking_status_nonexistent()
        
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