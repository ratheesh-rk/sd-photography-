#!/usr/bin/env python3
"""
Web3Forms Diagnostic Tool for SD Photography
This script tests the Web3Forms integration and helps identify issues.
"""

import requests
import json
from datetime import datetime

def test_web3forms():
    """Test Web3Forms API with the current access key"""
    
    # Current access key from the form
    access_key = "09035cf4-06f3-4f4c-827c-0dcbcd69b798"
    
    # Test data
    test_data = {
        'access_key': access_key,
        'subject': '🧪 DIAGNOSTIC TEST - SD Photography',
        'from_name': 'SD Photography Diagnostic Tool',
        'name': 'Test User',
        'email': 'test@example.com',
        'phone': '+1234567890',
        'wedding_date': '2024-12-25',
        'service_required': 'wedding-photography',
        'wedding_venue': 'Test Venue',
        'message': f'This is a diagnostic test message sent at {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}',
        'redirect': 'false'
    }
    
    print("🧪 Web3Forms Diagnostic Test")
    print("=" * 50)
    print(f"📅 Test Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"🔑 Access Key: {access_key}")
    print(f"📧 Target Email: sdphotographya@gmail.com")
    print()
    
    try:
        print("📡 Sending test request to Web3Forms...")
        
        response = requests.post(
            'https://api.web3forms.com/submit',
            data=test_data,
            headers={
                'Accept': 'application/json',
                'User-Agent': 'SD-Photography-Diagnostic/1.0'
            },
            timeout=30
        )
        
        print(f"📊 Response Status: {response.status_code}")
        print(f"📊 Response Headers: {dict(response.headers)}")
        
        try:
            response_data = response.json()
            print(f"📊 Response Data: {json.dumps(response_data, indent=2)}")
            
            if response.status_code == 200 and response_data.get('success'):
                print("\n✅ SUCCESS!")
                print("✅ Test email should be sent to sdphotographya@gmail.com")
                print("✅ Check your inbox (and spam folder)")
                print("✅ Web3Forms integration is working correctly")
                return True
            else:
                print("\n❌ FAILED!")
                print(f"❌ Error: {response_data.get('message', 'Unknown error')}")
                return False
                
        except json.JSONDecodeError:
            print(f"❌ Invalid JSON response: {response.text}")
            return False
            
    except requests.exceptions.Timeout:
        print("❌ TIMEOUT: Request took too long")
        return False
    except requests.exceptions.ConnectionError:
        print("❌ CONNECTION ERROR: Could not connect to Web3Forms")
        return False
    except Exception as e:
        print(f"❌ UNEXPECTED ERROR: {str(e)}")
        return False

def check_access_key_validity():
    """Check if the access key is valid by testing with minimal data"""
    
    access_key = "09035cf4-06f3-4f4c-827c-0dcbcd69b798"
    
    minimal_data = {
        'access_key': access_key,
        'name': 'Key Test',
        'email': 'keytest@example.com',
        'message': 'Testing access key validity'
    }
    
    print("\n🔑 Testing Access Key Validity")
    print("-" * 30)
    
    try:
        response = requests.post(
            'https://api.web3forms.com/submit',
            data=minimal_data,
            headers={'Accept': 'application/json'},
            timeout=10
        )
        
        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                print("✅ Access key is VALID")
                return True
            else:
                print(f"❌ Access key error: {data.get('message')}")
                return False
        else:
            print(f"❌ HTTP Error: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"❌ Error testing key: {str(e)}")
        return False

def main():
    """Run all diagnostic tests"""
    
    print("🚀 SD Photography - Web3Forms Diagnostic Tool")
    print("=" * 60)
    
    # Test 1: Check access key validity
    key_valid = check_access_key_validity()
    
    if not key_valid:
        print("\n🛑 CRITICAL: Access key is invalid!")
        print("🛑 You need to get a new access key from https://web3forms.com/")
        print("🛑 Use email: sdphotographya@gmail.com")
        return
    
    # Test 2: Full form test
    print("\n" + "=" * 60)
    success = test_web3forms()
    
    if success:
        print("\n🎉 DIAGNOSIS COMPLETE - EVERYTHING LOOKS GOOD!")
        print("🎉 If you're not receiving emails, check:")
        print("   📧 Spam/Junk folder in sdphotographya@gmail.com")
        print("   📧 Gmail filters and blocked senders")
        print("   📧 Email forwarding settings")
    else:
        print("\n🔧 DIAGNOSIS COMPLETE - ISSUES FOUND!")
        print("🔧 Please check the errors above and:")
        print("   1. Verify your internet connection")
        print("   2. Get a new access key from Web3Forms")
        print("   3. Check Web3Forms status page")

if __name__ == "__main__":
    main()