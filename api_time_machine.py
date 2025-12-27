#!/usr/bin/env python3
# API Time Machine - Because APIs age like milk, not wine

import re
import json
import sys
from typing import Dict, Optional

# API version registry - where we keep the ghosts of endpoints past
VERSION_MAP = {
    "v1/users": "v3/people",  # Users became people, more inclusive!
    "v2/products": "v4/items",  # Marketing said 'items' tests better
    "old/endpoint": "new/shiny/endpoint",  # Because reasons
}


def detect_api_calls(code: str) -> list:
    """Find API calls hiding in your code like bugs in legacy systems"""
    # Regex magic - finds URLs that look suspiciously like API endpoints
    pattern = r'["\'](v\d+/[\w/]+)["\']'
    return re.findall(pattern, code)


def upgrade_endpoint(old_endpoint: str, target_version: Optional[str] = None) -> str:
    """Upgrade your endpoint like upgrading from flip phone to smartphone"""
    if target_version:
        # Time travel mode: force specific version (results may vary)
        parts = old_endpoint.split('/')
        parts[0] = target_version
        return '/'.join(parts)
    
    # Default: upgrade to latest (because who wants security patches?)
    return VERSION_MAP.get(old_endpoint, old_endpoint)


def rewrite_api_calls(code: str, target_version: Optional[str] = None) -> str:
    """Rewrite history, one API call at a time"""
    endpoints = detect_api_calls(code)
    
    if not endpoints:
        print("No API calls found. Your code might actually work!")
        return code
    
    result = code
    for endpoint in set(endpoints):  # Set because we're efficient (lazy)
        new_endpoint = upgrade_endpoint(endpoint, target_version)
        if new_endpoint != endpoint:
            print(f"Time traveling: {endpoint} → {new_endpoint}")
            result = result.replace(f'"{endpoint}"', f'"{new_endpoint}"')
            result = result.replace(f"'{endpoint}'", f"'{new_endpoint}'")
    
    return result


def main():
    """Main function - where the magic (and regret) happens"""
    if len(sys.argv) < 2:
        print("Usage: python api_time_machine.py <file.py> [target_version]")
        print("Example: python api_time_machine.py old_code.py v4")
        sys.exit(1)
    
    filename = sys.argv[1]
    target_version = sys.argv[2] if len(sys.argv) > 2 else None
    
    try:
        with open(filename, 'r') as f:
            code = f.read()
        
        upgraded = rewrite_api_calls(code, target_version)
        
        output_file = f"upgraded_{filename}"
        with open(output_file, 'w') as f:
            f.write(upgraded)
        
        print(f"\nTime travel complete! Saved to {output_file}")
        print("Warning: May contain traces of broken dreams")
        
    except FileNotFoundError:
        print(f"File not found: {filename} (shocking, I know)")
    except Exception as e:
        print(f"Something broke: {e}. Probably your fault.")


if __name__ == "__main__":
    main()
