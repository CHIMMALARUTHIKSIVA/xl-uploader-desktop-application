import boto3
import os
from pathlib import Path


class FileUploader:
    def __init__(self):
        """Initialize S3 client"""
        # You'll need to configure AWS credentials
        # Set environment variables: AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY
        # Or use AWS profile credentials
        try:
            self.s3_client = boto3.client('s3')
            self.bucket_name = os.getenv('S3_BUCKET_NAME', 'my-file-bucket')
        except Exception as e:
            print(f"Error initializing S3 client: {e}")
            self.s3_client = None
    
    def upload_files_to_s3(self, file_paths, user_folder, progress_callback=None):
        """
        Upload files to S3 bucket
        
        Args:
            file_paths: List of file paths to upload
            user_folder: Folder name (user email prefix)
            progress_callback: Callback function to report progress
        """
        if not self.s3_client:
            raise Exception("S3 client not initialized. Please configure AWS credentials.")
        
        total_files = len(file_paths)
        
        for idx, file_path in enumerate(file_paths):
            try:
                file_name = Path(file_path).name
                s3_key = f"{user_folder}/{file_name}"
                
                # Get file size
                file_size = os.path.getsize(file_path)
                
                # Upload file
                self.s3_client.upload_file(
                    file_path,
                    self.bucket_name,
                    s3_key
                )
                
                # Update progress
                progress = ((idx + 1) / total_files) * 100
                if progress_callback:
                    progress_callback(progress)
                    
            except Exception as e:
                raise Exception(f"Error uploading {file_path}: {str(e)}")
    
    def list_files(self, user_folder):
        """List files uploaded by user"""
        if not self.s3_client:
            raise Exception("S3 client not initialized.")
        
        try:
            response = self.s3_client.list_objects_v2(
                Bucket=self.bucket_name,
                Prefix=f"{user_folder}/"
            )
            
            files = []
            if 'Contents' in response:
                for obj in response['Contents']:
                    files.append(obj['Key'])
            
            return files
        except Exception as e:
            raise Exception(f"Error listing files: {str(e)}")
