# AWS S3 Photo Gallery

A simple photo gallery application built with Python Flask and AWS S3 for storing and displaying images.

## Features

- Upload photos to AWS S3
- View photos in a responsive gallery
- Delete photos from S3
- Secure file handling
- Responsive design using Bootstrap

## Prerequisites

- Python 3.6+
- AWS Account with S3 access
- S3 bucket created for storing photos

## Setup

### Quick Setup (Recommended)

1. Clone this repository:
   ```
   git clone <repository-url>
   cd photo_gallery
   ```

2. Configure your AWS credentials in the `.env` file:
   ```
   AWS_ACCESS_KEY = "your-access-key"
   AWS_SECRET_ACCESS_KEY = "your-secret-key"
   AWS_S3_BUCKET_NAME = "your-bucket-name"
   AWS_REGION = "your-aws-region"
   ```

3. Run the setup script:
   ```
   ./run.sh
   ```
   This script will:
   - Create a virtual environment
   - Install dependencies
   - Run initialization checks
   - Start the application (optional)

4. Open your browser and navigate to:
   ```
   http://localhost:5000
   ```

### Manual Setup

1. Clone this repository:
   ```
   git clone <repository-url>
   cd photo_gallery
   ```

2. Create and activate a virtual environment:
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

4. Configure your AWS credentials in the `.env` file:
   ```
   AWS_ACCESS_KEY = "your-access-key"
   AWS_SECRET_ACCESS_KEY = "your-secret-key"
   AWS_S3_BUCKET_NAME = "your-bucket-name"
   AWS_REGION = "your-aws-region"
   ```

5. Run the initialization script to verify your setup:
   ```
   python init.py
   ```

6. Run the application:
   ```
   python app.py
   ```

7. Open your browser and navigate to:
   ```
   http://localhost:5000
   ```

## Usage

### Uploading Photos
1. Click on the "Choose File" button in the upload area
2. Select an image file (PNG, JPG, JPEG, or GIF)
3. Click the "Upload" button
4. The photo will be uploaded to S3 and displayed in the gallery

### Viewing Photos
- All photos are displayed in a responsive grid layout
- Hover over a photo to see a slight zoom effect
- Each photo card displays the filename, file size, and last modified date

### Deleting Photos
1. Click the "Delete" button under the photo you want to remove
2. Confirm the deletion when prompted
3. The photo will be removed from S3 and the gallery

## Security Considerations

- AWS credentials are stored in a `.env` file which is not committed to version control
- File uploads are validated for allowed extensions
- Filenames are secured using Werkzeug's `secure_filename` function
- S3 presigned URLs are used to securely access the images

## License

This project is licensed under the MIT License - see the LICENSE file for details.
