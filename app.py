from flask import Flask, render_template, request
import tensorflow as tf
import numpy as np
from PIL import Image
import cv2
import os

app = Flask(__name__)

# Load trained model
model = tf.keras.models.load_model("model.h5")


# ---------------- IMAGE PREDICTION ----------------
def predict_image(image):
    img = Image.open(image).resize((224, 224))
    img = np.array(img) / 255.0
    img = np.expand_dims(img, axis=0)

    prediction = model.predict(img)[0][0]
    return float(prediction)


# ---------------- VIDEO PREDICTION ----------------
def predict_video(video_path):
    cap = cv2.VideoCapture(video_path)

    frame_count = 0
    fake_frames = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        # Check every 10th frame (to make it faster)
        if frame_count % 10 == 0:
            frame = cv2.resize(frame, (224, 224))
            frame = frame / 255.0
            frame = np.expand_dims(frame, axis=0)

            prediction = model.predict(frame)[0][0]

            if prediction > 0.5:
                fake_frames += 1

        frame_count += 1

    cap.release()

    # Simple logic: if many frames fake → video fake
    if fake_frames > (frame_count / 20):
        return "FAKE VIDEO"
    else:
        return "REAL VIDEO"


# ---------------- ROUTES ----------------
@app.route('/')
def home():
    return render_template('index.html')


@app.route('/predict', methods=['POST'])
def predict():
    file = request.files['file']
    score = predict_image(file)

    result = "FAKE" if score > 0.5 else "REAL"
    confidence = round(score * 100, 2)

    return f"Image Prediction: {result} (Confidence: {confidence}%)"


@app.route('/predict_video', methods=['POST'])
def predict_video_route():
    file = request.files['file']

    video_path = "temp_video.mp4"
    file.save(video_path)

    result = predict_video(video_path)

    os.remove(video_path)  # delete temp file after use

    return f"Video Prediction: {result}"


# ---------------- RUN APP ----------------
if __name__ == "__main__":
    app.run(debug=True)