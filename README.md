# 🔍 AI Deepfake Detection System

An AI-powered web application that detects manipulated (deepfake) images and videos using deep learning and computer vision techniques.

Built using Python, TensorFlow, OpenCV, and Flask.

---

## 📌 Features

- 🖼 Image Deepfake Detection
- 🎥 Video Deepfake Detection (Frame-Level Analysis)
- 📊 Confidence Scoring
- ⚡ Fast Frame Sampling for Video Processing
- 🌐 Clean Responsive Web Interface
- 🔌 Easy Deployment Support

---

## 🧠 How It Works

### Image Detection
The system loads a trained Convolutional Neural Network (CNN) model and predicts whether the uploaded image is REAL or FAKE.

### Video Detection
1. Extract frames from the uploaded video
2. Analyze every nth frame
3. Run predictions using the trained model
4. Aggregate frame-level predictions
5. Output final result

---

## 🛠 Technologies Used

- Python
- TensorFlow / Keras
- OpenCV
- Flask
- HTML / CSS

---

## 📂 Project Structure
deepfake-detector/
│
├── app.py
├── train_model.py
├── model.h5
├── requirements.txt
├── .gitignore
│
├── templates/
│ └── index.html


---

## ⚙ Installation & Setup

### 1️⃣ Clone the Repository
git clone https://github.com/JoyalJoshua/deepfake-detector.git

cd deepfake-detector
### 2️⃣ Create Virtual Environment
python -m venv venv
venv\Scripts\activate (Windows)


### 3️⃣ Install Dependenciespython
pip install -r requirements.txt



### 4️⃣ Run Application
python app.py

Open in browser:http://127.0.0.1:5000


---

## ⚠ Disclaimer

This system provides AI-based probabilistic predictions and is not guaranteed to be 100% accurate. Performance depends on dataset quality and model training.

---

## 📈 Future Improvements

- Improve model accuracy using Transfer Learning
- Add user authentication system
- Add scan history dashboard
- Deploy to cloud environment
- Provide REST API access

---

## 👨‍💻 Author

Developed by [Joyal Joshua J]

AI & Machine Learning Developer  
Python | Computer Vision | Deep Learning


