#!/usr/bin/env python3
"""
Detailed Web3Forms test to get exact error information
"""

import requests
import json

def test_detailed():
    access_key = "09035cf4-06f3-4f4c-827c-0dcbcd69b798"
    
    # Minimal test data
    test_data = {
        'access_key': access_key,
        'name': 'Test User',
        'email': 'test@example.com',
        'message': 'Test message'
    }
    
    print("🧪 Detailed Web3Forms Test")
    print("=" * 40)
    print(f"🔑 Access Key: {access_key}")
    print(f"📡 Endpoint: https://api.web3forms.com/submit")
    print()
    
    try:
        response = requests.post(
            'https://api.web3forms.com/submit',
            data=test_data,
            headers={
                'Accept': 'application/json',
                'User-Agent': 'SD-Photography-Test/1.0'
            },
            timeout=30
        )
        
        print(f"📊 Status Code: {response.status_code}")
        print(f"📊 Headers: {dict(response.headers)}")
        print(f"📊 Raw Response: {response.text}")
        
        try:
            json_response = response.json()
            print(f"📊 JSON Response: {json.dumps(json_response, indent=2)}")
        except:
            print("❌ Response is not valid JSON")
            
    except Exception as e:
        print(f"❌ Error: {str(e)}")

if __name__ == "__main__":
    test_detailed()