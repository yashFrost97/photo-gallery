"""
S3 Utility functions for the AWS S3 Photo Gallery application.
"""

import os
import logging
from typing import List, Dict, Any, Optional, Tuple
import boto3
from botocore.exceptions import ClientError
from config import AWS_ACCESS_KEY, AWS_SECRET_ACCESS_KEY, AWS_S3_BUCKET_NAME, AWS_REGION

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def get_s3_client():
    """
    Create and return an S3 client using the configured credentials.
    
    Returns:
        boto3.client: Configured S3 client
    """
    return boto3.client(
        's3',
        aws_access_key_id=AWS_ACCESS_KEY,
        aws_secret_access_key=AWS_SECRET_ACCESS_KEY,
        region_name=AWS_REGION
    )

def get_s3_resource():
    """
    Create and return an S3 resource using the configured credentials.
    
    Returns:
        boto3.resource: Configured S3 resource
    """
    return boto3.resource(
        's3',
        aws_access_key_id=AWS_ACCESS_KEY,
        aws_secret_access_key=AWS_SECRET_ACCESS_KEY,
        region_name=AWS_REGION
    )

def list_photos(bucket_name: str = AWS_S3_BUCKET_NAME) -> Tuple[List[Dict[str, Any]], Optional[str]]:
    """
    List all photos in the specified S3 bucket.
    
    Args:
        bucket_name (str): Name of the S3 bucket
        
    Returns:
        Tuple[List[Dict], Optional[str]]: A tuple containing a list of photo objects and an error message if any
    """
    s3_client = get_s3_client()
    photos = []
    error = None
    
    try:
        response = s3_client.list_objects_v2(Bucket=bucket_name)
        
        if 'Contents' in response:
            for item in response['Contents']:
                # Skip files that don't have image extensions
                if not any(item['Key'].lower().endswith(ext) for ext in ['.png', '.jpg', '.jpeg', '.gif']):
                    continue
                
                # Generate a presigned URL for each object
                url = s3_client.generate_presigned_url(
                    'get_object',
                    Params={'Bucket': bucket_name, 'Key': item['Key']},
                    ExpiresIn=3600  # URL expires in 1 hour
                )
                photos.append({
                    'key': item['Key'],
                    'url': url,
                    'size': item['Size'],
                    'last_modified': item['LastModified']
                })
    except ClientError as e:
        logger.error(f"Error listing photos: {e}")
        error = str(e)
    except Exception as e:
        logger.error(f"Unexpected error listing photos: {e}")
        error = str(e)
        
    return photos, error

def upload_photo(file, filename: str, bucket_name: str = AWS_S3_BUCKET_NAME) -> Optional[str]:
    """
    Upload a photo to the specified S3 bucket.
    
    Args:
        file: File object to upload
        filename (str): Name to use for the uploaded file
        bucket_name (str): Name of the S3 bucket
        
    Returns:
        Optional[str]: Error message if upload fails, None if successful
    """
    s3_client = get_s3_client()
    
    try:
        s3_client.upload_fileobj(
            file,
            bucket_name,
            filename,
            ExtraArgs={
                'ContentType': file.content_type,
                'ACL': 'private'  # Ensure the file is private
            }
        )
        return None
    except ClientError as e:
        logger.error(f"Error uploading file: {e}")
        return str(e)
    except Exception as e:
        logger.error(f"Unexpected error uploading file: {e}")
        return str(e)

def delete_photo(key: str, bucket_name: str = AWS_S3_BUCKET_NAME) -> Optional[str]:
    """
    Delete a photo from the specified S3 bucket.
    
    Args:
        key (str): Key of the object to delete
        bucket_name (str): Name of the S3 bucket
        
    Returns:
        Optional[str]: Error message if deletion fails, None if successful
    """
    s3_client = get_s3_client()
    
    try:
        # Verify the file exists before attempting to delete
        s3_client.head_object(Bucket=bucket_name, Key=key)
        
        # Delete the object
        s3_client.delete_object(Bucket=bucket_name, Key=key)
        return None
    except ClientError as e:
        if e.response['Error']['Code'] == '404':
            return "The file you're trying to delete doesn't exist"
        logger.error(f"Error deleting file: {e}")
        return str(e)
    except Exception as e:
        logger.error(f"Unexpected error deleting file: {e}")
        return str(e)

def check_bucket_exists(bucket_name: str = AWS_S3_BUCKET_NAME) -> bool:
    """
    Check if the specified S3 bucket exists and is accessible.
    
    Args:
        bucket_name (str): Name of the S3 bucket
        
    Returns:
        bool: True if the bucket exists and is accessible, False otherwise
    """
    s3_client = get_s3_client()
    
    try:
        s3_client.head_bucket(Bucket=bucket_name)
        return True
    except ClientError:
        return False
    except Exception:
        return False

def create_bucket_if_not_exists(bucket_name: str = AWS_S3_BUCKET_NAME) -> Optional[str]:
    """
    Create the specified S3 bucket if it doesn't exist.
    
    Args:
        bucket_name (str): Name of the S3 bucket
        
    Returns:
        Optional[str]: Error message if creation fails, None if successful or bucket already exists
    """
    if check_bucket_exists(bucket_name):
        return None
        
    s3_client = get_s3_client()
    
    try:
        location = {'LocationConstraint': AWS_REGION}
        s3_client.create_bucket(
            Bucket=bucket_name,
            CreateBucketConfiguration=location
        )
        return None
    except ClientError as e:
        logger.error(f"Error creating bucket: {e}")
        return str(e)
    except Exception as e:
        logger.error(f"Unexpected error creating bucket: {e}")
        return str(e)
