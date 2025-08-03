import os
import traceback
from flask import Flask, render_template, request, redirect, url_for, flash, abort
from botocore.exceptions import ClientError
from werkzeug.utils import secure_filename
from config import AWS_S3_BUCKET_NAME
import s3_utils

app = Flask(__name__)
app.secret_key = os.urandom(24)

# Allowed file extensions
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def index():
    # Check if bucket exists and create it if it doesn't
    error = s3_utils.create_bucket_if_not_exists()
    if error:
        return redirect(url_for('aws_error', 
                               message=f"Error creating bucket: {error}",
                               details=traceback.format_exc()))
    
    # List all photos in the bucket
    photos, error = s3_utils.list_photos()
    
    if error:
        if isinstance(error, ClientError):
            error_message = error.response['Error']['Message']
            error_code = error.response['Error']['Code']
            return redirect(url_for('aws_error', 
                                   message=f"S3 Error ({error_code}): {error_message}",
                                   details=traceback.format_exc()))
        else:
            flash(f"Error listing photos: {error}")
            return render_template('index.html', photos=[])
    
    return render_template('index.html', photos=photos)

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        flash('No file part')
        return redirect(url_for('index'))
    
    file = request.files['file']
    
    if file.filename == '':
        flash('No selected file')
        return redirect(url_for('index'))
    
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        
        error = s3_utils.upload_photo(file, filename)
        
        if error:
            if isinstance(error, ClientError):
                error_message = error.response['Error']['Message']
                error_code = error.response['Error']['Code']
                return redirect(url_for('aws_error', 
                                       message=f"Upload Error ({error_code}): {error_message}",
                                       details=traceback.format_exc()))
            else:
                flash(f"Error uploading file: {error}")
        else:
            flash('File successfully uploaded')
    else:
        flash('File type not allowed')
    
    return redirect(url_for('index'))

@app.route('/delete/<path:key>', methods=['POST'])
def delete_file(key):
    error = s3_utils.delete_photo(key)
    
    if error:
        if isinstance(error, ClientError):
            if error.response['Error']['Code'] == '404':
                flash("The file you're trying to delete doesn't exist")
            else:
                error_message = error.response['Error']['Message']
                error_code = error.response['Error']['Code']
                return redirect(url_for('aws_error', 
                                       message=f"Delete Error ({error_code}): {error_message}",
                                       details=traceback.format_exc()))
        else:
            flash(f"Error deleting file: {error}")
    else:
        flash('File successfully deleted')
    
    return redirect(url_for('index'))

# Error handlers
@app.errorhandler(404)
def page_not_found(e):
    return render_template('error.html', 
                          error_code=404,
                          error_message="Page Not Found",
                          error_description="The page you are looking for does not exist."), 404

@app.errorhandler(500)
def server_error(e):
    return render_template('error.html',
                          error_code=500,
                          error_message="Internal Server Error",
                          error_description="Something went wrong on our end. Please try again later.",
                          error_details=traceback.format_exc()), 500

@app.errorhandler(403)
def forbidden(e):
    return render_template('error.html',
                          error_code=403,
                          error_message="Forbidden",
                          error_description="You don't have permission to access this resource."), 403

# Custom error route for AWS-related errors
@app.route('/error/aws')
def aws_error():
    error_message = request.args.get('message', 'Unknown AWS Error')
    error_details = request.args.get('details', '')
    return render_template('error.html',
                          error_code="AWS",
                          error_message="AWS Service Error",
                          error_description=error_message,
                          error_details=error_details), 500

if __name__ == '__main__':
    app.run(debug=True)
