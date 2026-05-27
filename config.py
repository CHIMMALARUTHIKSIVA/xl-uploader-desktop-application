# Configuration file for AWS and app settings
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# AWS Configuration
AWS_ACCESS_KEY_ID = os.getenv('AWS_ACCESS_KEY_ID', '')
AWS_SECRET_ACCESS_KEY = os.getenv('AWS_SECRET_ACCESS_KEY', '')
AWS_REGION = os.getenv('AWS_REGION', 'us-east-1')
S3_BUCKET_NAME = os.getenv('S3_BUCKET_NAME', 'my-file-bucket')

# Application Configuration
APP_TITLE = "S3 File Manager"
APP_WIDTH = 900
APP_HEIGHT = 700
THEME = "dark"
COLOR_THEME = "blue"
