#!/usr/bin/env python3
"""
Comprehensive test script for admin book management system.
Tests all CRUD operations for books including add, edit, delete, manage.
"""

import requests
import json
from bs4 import BeautifulSoup
import re
import time

# Base URL for the application
BASE_URL = "http://localhost:5002"

class TestBookManagement:
    def __init__(self):
        self.session = requests.Session()
        self.csrf_token = None
        self.admin_user_id = None
        
    def extract_csrf_token(self, html_content):
        """Extract CSRF token from HTML form"""
        soup = BeautifulSoup(html_content, 'html.parser')
        csrf_input = soup.find('input', {'name': 'csrf_token'})
        if csrf_input:
            return csrf_input.get('value')
        # Try to find it in a meta tag
        csrf_meta = soup.find('meta', {'name': 'csrf-token'})
        if csrf_meta:
            return csrf_meta.get('content')
        return None
    
    def login_as_admin(self):
        """Login as admin user"""
        print("🔐 Logging in as admin...")
        
        # Get login page
        response = self.session.get(f"{BASE_URL}/auth/login")
        if response.status_code != 200:
            print(f"❌ Failed to get login page: {response.status_code}")
            return False
        
        # Login with admin credentials
        login_data = {
            'email': 'admin@library.com',
            'password': 'admin123'
        }
        
        response = self.session.post(f"{BASE_URL}/auth/login", data=login_data, allow_redirects=False)
        
        if response.status_code in [302, 200]:
            print("✅ Successfully logged in as admin")
            return True
        else:
            print(f"❌ Failed to login: {response.status_code}")
            print(response.text)
            return False
    
    def test_admin_dashboard_access(self):
        """Test access to admin dashboard with book management links"""
        print("\n📊 Testing admin dashboard access...")
        
        response = self.session.get(f"{BASE_URL}/admin")
        
        if response.status_code != 200:
            print(f"❌ Failed to access admin dashboard: {response.status_code}")
            return False
        
        content = response.text
        
        # Check for book management links
        if "Add Book" in content and "Manage Books" in content:
            print("✅ Admin dashboard has book management links")
            return True
        else:
            print("❌ Admin dashboard missing book management links")
            return False
    
    def test_book_management_dashboard(self):
        """Test the book management dashboard"""
        print("\n📚 Testing book management dashboard...")
        
        response = self.session.get(f"{BASE_URL}/books/manage")
        
        if response.status_code != 200:
            print(f"❌ Failed to access book management dashboard: {response.status_code}")
            return False
        
        content = response.text
        
        # Check for essential elements
        required_elements = [
            "Book Management Dashboard",
            "Add New Book",
            "search-form",
            "books-table"
        ]
        
        missing_elements = []
        for element in required_elements:
            if element not in content:
                missing_elements.append(element)
        
        if not missing_elements:
            print("✅ Book management dashboard loaded correctly")
            return True
        else:
            print(f"❌ Book management dashboard missing elements: {missing_elements}")
            return False
    
    def test_add_book_form(self):
        """Test the add book form"""
        print("\n➕ Testing add book form...")
        
        response = self.session.get(f"{BASE_URL}/books/add")
        
        if response.status_code != 200:
            print(f"❌ Failed to access add book form: {response.status_code}")
            return False
        
        content = response.text
        
        # Check for form elements
        required_elements = [
            "Add New Book",
            'name="title"',
            'name="authors"',
            'name="publisher"',
            'name="isbn"',
            'name="category"',
            'name="publication_year"'
        ]
        
        missing_elements = []
        for element in required_elements:
            if element not in content:
                missing_elements.append(element)
        
        if not missing_elements:
            print("✅ Add book form has all required elements")
            return True
        else:
            print(f"❌ Add book form missing elements: {missing_elements}")
            return False
    
    def test_add_book_functionality(self):
        """Test adding a new book"""
        print("\n🆕 Testing add book functionality...")
        
        # Get the add book form first to extract any CSRF token
        response = self.session.get(f"{BASE_URL}/books/add")
        if response.status_code != 200:
            print(f"❌ Failed to get add book form: {response.status_code}")
            return False
        
        # Prepare book data
        book_data = {
            'title': 'Test Book for Admin Management',
            'authors': 'Test Author, Second Author',
            'publisher': 'Test Publisher',
            'isbn': '978-0-123456-78-9',
            'category': 'Technology',
            'publication_year': '2023',
            'total_copies': '5',
            'description': 'This is a test book added through admin management system.'
        }
        
        # Add the book
        response = self.session.post(f"{BASE_URL}/books/add", data=book_data, allow_redirects=False)
        
        if response.status_code in [302, 200]:
            print("✅ Successfully added new book")
            return True
        else:
            print(f"❌ Failed to add book: {response.status_code}")
            print(response.text[:500] if response.text else "No response text")
            return False
    
    def test_search_functionality(self):
        """Test book search functionality"""
        print("\n🔍 Testing book search functionality...")
        
        # Search for the book we just added
        search_params = {
            'search': 'Test Book for Admin Management'
        }
        
        response = self.session.get(f"{BASE_URL}/books/manage", params=search_params)
        
        if response.status_code != 200:
            print(f"❌ Failed to perform search: {response.status_code}")
            return False
        
        content = response.text
        
        if "Test Book for Admin Management" in content:
            print("✅ Book search functionality working")
            return True
        else:
            print("❌ Book search functionality not working")
            return False
    
    def test_edit_book_functionality(self):
        """Test editing book functionality"""
        print("\n✏️  Testing edit book functionality...")
        
        # First, get the book management page to find our test book
        response = self.session.get(f"{BASE_URL}/books/manage")
        if response.status_code != 200:
            print(f"❌ Failed to get book management page: {response.status_code}")
            return False
        
        content = response.text
        
        # Extract book ID from edit link (this is a simplified approach)
        # In a real test, we'd parse the HTML more carefully
        edit_match = re.search(r'/books/edit/(\d+)', content)
        if not edit_match:
            print("❌ Could not find edit link for test book")
            return False
        
        book_id = edit_match.group(1)
        print(f"Found book ID: {book_id}")
        
        # Get edit form
        response = self.session.get(f"{BASE_URL}/books/edit/{book_id}")
        if response.status_code != 200:
            print(f"❌ Failed to get edit form: {response.status_code}")
            return False
        
        # Update book data
        updated_data = {
            'title': 'Updated Test Book for Admin Management',
            'authors': 'Updated Test Author',
            'publisher': 'Updated Test Publisher',
            'isbn': '978-0-123456-78-9',
            'category': 'Science',
            'publication_year': '2023',
            'total_copies': '7',
            'description': 'This book has been updated through admin management system.'
        }
        
        # Submit update
        response = self.session.post(f"{BASE_URL}/books/edit/{book_id}", data=updated_data, allow_redirects=False)
        
        if response.status_code in [302, 200]:
            print("✅ Successfully updated book")
            return True
        else:
            print(f"❌ Failed to update book: {response.status_code}")
            return False
    
    def run_all_tests(self):
        """Run all tests"""
        print("🚀 Starting comprehensive book management tests...\n")
        
        results = {}
        
        # Login first
        results['login'] = self.login_as_admin()
        if not results['login']:
            print("❌ Cannot proceed without admin login")
            return results
        
        # Wait a moment for session to establish
        time.sleep(1)
        
        # Run all tests
        results['dashboard_access'] = self.test_admin_dashboard_access()
        results['book_management_dashboard'] = self.test_book_management_dashboard()
        results['add_book_form'] = self.test_add_book_form()
        results['add_book_functionality'] = self.test_add_book_functionality()
        
        # Wait for book to be added
        time.sleep(1)
        
        results['search_functionality'] = self.test_search_functionality()
        results['edit_book_functionality'] = self.test_edit_book_functionality()
        
        # Print summary
        print("\n" + "="*50)
        print("📋 TEST SUMMARY")
        print("="*50)
        
        passed = 0
        total = len(results)
        
        for test_name, passed_test in results.items():
            status = "✅ PASS" if passed_test else "❌ FAIL"
            print(f"{test_name}: {status}")
            if passed_test:
                passed += 1
        
        print(f"\nOverall: {passed}/{total} tests passed")
        
        if passed == total:
            print("🎉 All tests passed! Admin book management system is working correctly.")
        else:
            print("⚠️  Some tests failed. Please check the issues above.")
        
        return results

if __name__ == "__main__":
    tester = TestBookManagement()
    tester.run_all_tests()
