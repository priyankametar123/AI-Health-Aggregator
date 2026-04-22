import numpy as np
import cv2
import os
from keras.models import load_model
from flask import Flask, request, render_template, send_from_directory

# Load the model
model = load_model('brain_tumor_model.keras')

# Initialize Flask app
app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'  # Folder to save uploaded images
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)  # Create folder if it doesn't exist

# Map class indices to tumor types
class_mapping = {
    0: 'Type A Tumor',
    1: 'Type B Tumor',
    2: 'Type C Tumor',
    3: 'Type D Tumor',
    # Add more mappings as necessary
}

# Home route
@app.route('/')
def home():
    return render_template('index.html')

# Route to serve uploaded files
@app.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

# Prediction route
@app.route('/predict', methods=['POST'])
def predict():
    if 'file' not in request.files:
        return 'No file uploaded', 400

    file = request.files['file']
    if file.filename == '':
        return 'No file selected', 400

    # Save the uploaded file
    file_path = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
    file.save(file_path)

    # Read and preprocess the image using OpenCV
    img = cv2.imread(file_path)
    img = cv2.resize(img, (150, 150))  # Resize to match model's expected input size
    img_array = np.array(img)  # Convert to numpy array
    img_array = img_array.reshape(1, 150, 150, 3)  # Reshape for model input

    # Make predictions
    predictions = model.predict(img_array)
    indices = predictions.argmax()  # Get the index of the highest probability

    # Get tumor type
    tumor_type = class_mapping.get(indices, 'Unknown Tumor Type')

    return render_template('result.html', tumor_type=tumor_type, image_filename=file.filename)

if __name__ == '__main__':
    app.run(debug=True)
