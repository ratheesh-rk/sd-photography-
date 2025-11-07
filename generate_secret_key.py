#!/usr/bin/env python3
"""
Generate a secure Django secret key for production use.
Run this script to generate a new secret key and set it as an environment variable.
"""

import os
import sys
from django.core.management.utils import get_random_secret_key

def main():
    """Generate and display a secure secret key."""
    print("🔐 Generating secure Django secret key...")
    print()
    
    # Generate the secret key
    secret_key = get_random_secret_key()
    
    print("✅ Generated secret key:")
    print(f"SECRET_KEY={secret_key}")
    print()
    
    print("📋 To use this in production:")
    print("1. Copy the SECRET_KEY value above")
    print("2. Set it as an environment variable in your hosting platform")
    print("3. Never commit this key to version control")
    print()
    
    print("🌐 For Railway/Render deployment:")
    print("Add this to your environment variables:")
    print(f"SECRET_KEY={secret_key}")
    print()
    
    print("⚠️  Security reminder:")
    print("- Keep this key secret and secure")
    print("- Use different keys for development and production")
    print("- Rotate keys periodically")
    print("- Never share or expose this key")
    
    return 0

if __name__ == "__main__":
    sys.exit(main()) 