# 🧠 AI Health Aggregator

<div align="center">

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python)
![Flask](https://img.shields.io/badge/Flask-2.0.1-black?style=for-the-badge&logo=flask)
![TensorFlow](https://img.shields.io/badge/TensorFlow-2.8.0-orange?style=for-the-badge&logo=tensorflow)
![Keras](https://img.shields.io/badge/Keras-2.8.0-red?style=for-the-badge&logo=keras)
![OpenCV](https://img.shields.io/badge/OpenCV-4.5.5-green?style=for-the-badge&logo=opencv)

**An AI-powered medical image analysis platform for detecting Brain Tumors and Alzheimer's Disease using Deep Learning.**

</div>

---

## 📌 Overview

**AI Health Aggregator** is a Flask-based web application that leverages deep learning models to analyze medical MRI images and provide clinical predictions for:

- 🧠 **Brain Tumor Detection** — Classifies tumor type from MRI scans
- 🔬 **Alzheimer's Disease Detection** — Identifies the stage of cognitive decline from brain scans

The system uses trained Convolutional Neural Network (CNN) models built with TensorFlow/Keras, providing real-time predictions through an intuitive, modern web interface.

---

## ✨ Features

| Feature | Details |
|---|---|
| 🔍 Dual Detection | Brain Tumor & Alzheimer's detection in one platform |
| 📸 Image Upload | Supports JPEG, PNG, and BMP formats |
| 📊 Confidence Scoring | 90% confidence threshold for reliable predictions |
| ❌ Invalid Image Handling | Gracefully handles non-medical or unrecognizable images |
| 🎨 Modern UI | Glassmorphism design with responsive layout |
| ⚡ Real-Time Inference | Fast prediction with pre-loaded Keras models |

---

## 🩺 Supported Conditions

### Brain Tumor Detection
| Class | Description |
|---|---|
| Glioma Tumor | Tumor arising from glial cells |
| Meningioma Tumor | Tumor from the meninges |
| No Tumor | Healthy brain scan |
| Pituitary Tumor | Tumor near the pituitary gland |
| Invalid Photo | Image is not a valid MRI scan |

### Alzheimer's Detection
| Class | Description |
|---|---|
| Non Dementia | No signs of Alzheimer's |
| Very Mild Dementia | Very early stage cognitive decline |
| Mild Dementia | Mild stage cognitive decline |
| Moderate Dementia | Moderate stage cognitive decline |
| Invalid Photo | Image is not a valid brain scan |

---

## 🗂️ Project Structure

```
AI-Health-Aggregator/
│
├── app.py                        # Brain tumor-only Flask app
├── app1.py                       # Combined (Brain Tumor + Alzheimer's) Flask app
├── test.py                       # Testing script
│
├── templates/                    # HTML templates
│   ├── index.html                # Brain tumor detection page
│   ├── index1.html               # Combined detection home page
│   ├── result.html               # Brain tumor result page
│   └── result1.html              # Combined result page
│
├── static/                       # Static assets
│   ├── style.css                 # Application stylesheet
│   └── Bg.jpg                    # Background image
│
├── uploads/                      # Temporary storage for uploaded images
│
├── brain_tumor_model.keras       # Trained brain tumor CNN model
├── alzh_detection_model.keras    # Trained Alzheimer's CNN model
│
├── tumor-detection.ipynb         # Jupyter Notebook: Brain tumor model training
├── alzheimer-detection.ipynb     # Jupyter Notebook: Alzheimer's model training
│
├── requirements.txt              # Python dependencies
└── README.md                     # Project documentation
```

---

## ⚙️ Prerequisites

- Python **3.8+**
- pip (Python package manager)
- Git

---

## 🚀 Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/priyankametar123/AI-Health-Aggregator.git
cd AI-Health-Aggregator
```

### 2. Create a Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (macOS/Linux)
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Download Pre-Trained Models

> ⚠️ The `.keras` model files are not included in this repository due to size constraints.  
> You must either train the models using the provided Jupyter Notebooks or download them separately.

**Option A — Train the models yourself:**
- Open `tumor-detection.ipynb` and run all cells to train the brain tumor model.
- Open `alzheimer-detection.ipynb` and run all cells to train the Alzheimer's model.
- Save the models as `brain_tumor_model.keras` and `alzh_detection_model.keras` in the root directory.

**Option B — Place pre-trained models:**
- Place `brain_tumor_model.keras` and `alzh_detection_model.keras` in the project root directory.

---

## ▶️ Running the Application

```bash
python app1.py
```

Then open your browser and navigate to:
```
http://localhost:5000
```

---

## 🖥️ Usage Guide

1. **Launch** the Flask server with `python app1.py`.
2. **Open** `http://localhost:5000` in your browser.
3. **Select** the detection type:
   - `Brain Tumor Detection`
   - `Alzheimer's Detection`
4. **Upload** an MRI image (JPEG, PNG, or BMP).
5. **View** the prediction result with confidence details.

---

## 🤖 Model Details

### Brain Tumor Model (`brain_tumor_model.keras`)
- **Architecture**: Convolutional Neural Network (CNN)
- **Input Size**: 150 × 150 × 3
- **Output Classes**: 4 (Glioma, Meningioma, No Tumor, Pituitary)
- **Confidence Threshold**: 90%
- **Training Data**: Brain Tumor MRI Dataset

### Alzheimer's Detection Model (`alzh_detection_model.keras`)
- **Architecture**: Convolutional Neural Network (CNN)
- **Input Size**: 128 × 128 × 3
- **Output Classes**: 4 (Non Dementia, Very Mild, Mild, Moderate)
- **Confidence Threshold**: 90%
- **Training Data**: Alzheimer's MRI Dataset (ADNI-based)

---

## 🔬 Training Notebooks

| Notebook | Description |
|---|---|
| `tumor-detection.ipynb` | Data preprocessing, model architecture, training, and evaluation for brain tumor detection |
| `alzheimer-detection.ipynb` | Data preprocessing, model architecture, training, and evaluation for Alzheimer's detection |

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python, Flask |
| Deep Learning | TensorFlow, Keras |
| Image Processing | OpenCV, NumPy, Pillow |
| Frontend | HTML5, CSS3 (Glassmorphism UI) |
| Server | Gunicorn (production) |

---

## 📦 Dependencies

```
flask==2.0.1
keras==2.8.0
tensorflow==2.8.0
opencv-python==4.5.5.64
numpy==1.22.3
pillow==9.0.1
werkzeug==2.0.3
gunicorn==20.1.0
python-dotenv==0.19.2
```

---

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. **Fork** this repository.
2. **Create** a feature branch:
   ```bash
   git checkout -b feature/YourFeatureName
   ```
3. **Commit** your changes:
   ```bash
   git commit -m "Add: YourFeatureName"
   ```
4. **Push** to your branch:
   ```bash
   git push origin feature/YourFeatureName
   ```
5. **Open** a Pull Request on GitHub.

---

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- [Flask](https://flask.palletsprojects.com/) — Lightweight Python web framework
- [TensorFlow & Keras](https://www.tensorflow.org/) — Deep learning backend
- [OpenCV](https://opencv.org/) — Image processing library
- Brain Tumor MRI Dataset contributors
- Alzheimer's MRI Dataset contributors (ADNI)

---

<div align="center">
  Made with ❤️ for better healthcare through AI
</div>