# S3 File Manager - Desktop Application

A modern desktop application built with Custom Tkinter for uploading files to Amazon S3 bucket.

## Features

- **Login Page**: Email and password authentication
- **Home Page**: Main dashboard with user profile
- **File Upload**: Select and upload files locally first
- **Progress Tracking**: Real-time progress bar during upload
- **S3 Integration**: Upload files to Amazon S3 bucket
- **User Profile**: Display user email with profile initials

## Requirements

- Python 3.8+
- customtkinter
- boto3
- Pillow
- python-dotenv

## Installation

1. **Clone or extract the project**
   ```
   cd s3\ buket
   ```

2. **Install dependencies**
   ```
   pip install -r requirements.txt
   ```

3. **Configure AWS Credentials**
   
   Create a `.env` file in the project root (or copy from `.env.example`):
   ```
   AWS_ACCESS_KEY_ID=your_access_key_here
   AWS_SECRET_ACCESS_KEY=your_secret_key_here
   AWS_REGION=us-east-1
   S3_BUCKET_NAME=your-bucket-name
   ```

   To get AWS credentials:
   - Go to [AWS IAM Console](https://console.aws.amazon.com/iam/)
   - Create a new user or use existing credentials
   - Ensure the user has S3 permissions
   - Generate access key and secret key

## Running the Application

```bash
python main.py
```

## Usage

1. **Login**
   - Enter email (format: user@example.com)
   - Enter password (minimum 6 characters)
   - Click "Login"

2. **Home Page**
   - Click profile icon (top right) to see user details
   - Click "Upload Files" button to start uploading

3. **Upload Files**
   - Click "Select Files" to choose files from your system
   - Selected files will be listed
   - Click "Upload to Application" to load files
   - Progress bar shows upload status (0-100%)
   - After successful load, click "Upload to Amazon S3"
   - Success message appears when done

4. **Profile**
   - Click profile icon to view user details
   - Click "Logout" to return to login page

## Project Structure

```
s3 buket/
├── main.py                 # Main application entry point
├── config.py              # Configuration file
├── requirements.txt       # Python dependencies
├── .env.example          # Environment variables template
├── README.md             # This file
├── pages/
│   ├── __init__.py
│   ├── login_page.py    # Login page UI
│   ├── home_page.py     # Home page UI
│   └── upload_page.py   # Upload page UI
└── utils/
    ├── __init__.py
    └── file_uploader.py # S3 upload functionality
```

## Demo Credentials

For testing purposes, you can use any email and password:
- Email: `test@example.com`
- Password: `password123`

## AWS S3 Setup

1. Create an S3 bucket in AWS Console
2. Update `S3_BUCKET_NAME` in `.env` file
3. Ensure IAM user has permissions:
   - s3:PutObject
   - s3:GetObject
   - s3:ListBucket

## Features Explained

### Login Page
- Email validation (must be valid format)
- Password validation (minimum 6 characters)
- Error messages for invalid inputs

### Home Page
- Profile icon with first letter of email
- Click profile to see full details and logout
- Upload button to start file upload process

### Upload Page
- File browser to select multiple files
- Display selected files with sizes
- Progress bar for upload tracking
- S3 upload button appears after local upload
- Success message after S3 upload

### Progress Bar
- Shows real-time upload progress
- Displays percentage (0-100%)
- Automatically disappears after completion

## Troubleshooting

**AWS Connection Error**: Ensure `AWS_ACCESS_KEY_ID` and `AWS_SECRET_ACCESS_KEY` are correctly set in `.env`

**Bucket Not Found**: Verify `S3_BUCKET_NAME` exists and is accessible

**Permission Denied**: Check IAM user has S3 permissions

## License

This project is open source and available for personal use.

## Support

For issues or questions, please check AWS documentation or create an issue in the project repository.
