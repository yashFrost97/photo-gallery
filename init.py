#!/usr/bin/env python3
"""
Initialization script for the AWS S3 Photo Gallery application.
This script checks if the AWS credentials are valid and if the S3 bucket exists.
"""

import os
import sys
import boto3
from botocore.exceptions import ClientError, NoCredentialsError
from config import AWS_ACCESS_KEY, AWS_SECRET_ACCESS_KEY, AWS_S3_BUCKET_NAME, AWS_REGION
import s3_utils

def print_status(message, success=True):
    """Print a status message with color coding."""
    if success:
        # Green text for success
        print(f"\033[92m✓ {message}\033[0m")
    else:
        # Red text for failure
        print(f"\033[91m✗ {message}\033[0m")

def check_aws_credentials():
    """Check if AWS credentials are valid."""
    print("Checking AWS credentials...")
    
    if not AWS_ACCESS_KEY or not AWS_SECRET_ACCESS_KEY:
        print_status("AWS credentials not found in .env file", False)
        return False
    
    try:
        # Try to use the credentials to list S3 buckets
        s3 = boto3.client(
            's3',
            aws_access_key_id=AWS_ACCESS_KEY,
            aws_secret_access_key=AWS_SECRET_ACCESS_KEY,
            region_name=AWS_REGION
        )
        s3.list_buckets()
        print_status("AWS credentials are valid")
        return True
    except NoCredentialsError:
        print_status("AWS credentials not found or invalid", False)
        return False
    except ClientError as e:
        print_status(f"AWS credentials error: {e}", False)
        return False
    except Exception as e:
        print_status(f"Unexpected error: {e}", False)
        return False

def check_s3_bucket():
    """Check if the S3 bucket exists and is accessible."""
    print("Checking S3 bucket...")
    
    if not AWS_S3_BUCKET_NAME:
        print_status("S3 bucket name not found in .env file", False)
        return False
    
    try:
        # Check if the bucket exists
        exists = s3_utils.check_bucket_exists()
        
        if exists:
            print_status(f"S3 bucket '{AWS_S3_BUCKET_NAME}' exists and is accessible")
            return True
        else:
            print("S3 bucket does not exist. Attempting to create it...")
            error = s3_utils.create_bucket_if_not_exists()
            
            if error:
                print_status(f"Failed to create S3 bucket: {error}", False)
                return False
            else:
                print_status(f"S3 bucket '{AWS_S3_BUCKET_NAME}' created successfully")
                return True
    except Exception as e:
        print_status(f"Error checking S3 bucket: {e}", False)
        return False

def check_flask_installation():
    """Check if Flask is installed."""
    print("Checking Flask installation...")
    
    try:
        import flask
        print_status(f"Flask is installed (version {flask.__version__})")
        return True
    except ImportError:
        print_status("Flask is not installed", False)
        print("Please run: pip install -r requirements.txt")
        return False

def main():
    """Main function to run all checks."""
    print("\n=== AWS S3 Photo Gallery Initialization ===\n")
    
    # Check Flask installation
    flask_ok = check_flask_installation()
    
    # Check AWS credentials
    aws_ok = check_aws_credentials()
    
    # Check S3 bucket
    bucket_ok = check_s3_bucket() if aws_ok else False
    
    print("\n=== Initialization Summary ===\n")
    print_status("Flask installation", flask_ok)
    print_status("AWS credentials", aws_ok)
    print_status("S3 bucket", bucket_ok)
    
    if flask_ok and aws_ok and bucket_ok:
        print("\n\033[92mAll checks passed! The application is ready to run.\033[0m")
        print("\nTo start the application, run:")
        print("  python app.py")
        return 0
    else:
        print("\n\033[91mSome checks failed. Please fix the issues before running the application.\033[0m")
        return 1

if __name__ == "__main__":
    sys.exit(main())
