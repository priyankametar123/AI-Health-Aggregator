import numpy as np
import cv2
import matplotlib.pyplot as plt
from keras.models import load_model

# Load the model
model = load_model('brain_tumor_model.keras')

# Read and preprocess the image using OpenCV
img = cv2.imread("/Users/Rahul/Downloads/image-n.jpg")  # Replace with your image path
img = cv2.resize(img, (150, 150))  # Resize to match model's expected input size
img_array = np.array(img)  # Convert to numpy array
img_array = img_array.reshape(1, 150, 150, 3)  # Reshape for model input

# Display the image
plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB), interpolation='nearest')  # Convert BGR to RGB for display
plt.axis('off')  # Hide axis
plt.show()

# Make predictions
a = model.predict(img_array)
indices = a.argmax()  # Get the index of the highest probability

# Print the predicted class index
print(f'Predicted class index: {indices}')

# Map class indices to tumor types
class_mapping = {
    0: 'Type A Tumor',
    1: 'Type B Tumor',
    2: 'Type C Tumor',
    # Add more mappings as necessary
}

tumor_type = class_mapping.get(indices, 'Unknown Tumor Type')
print(f'The predicted tumor type is: {tumor_type}')