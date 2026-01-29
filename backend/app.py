from werkzeug.utils import secure_filename
import os
import numpy as np
from PIL import Image

from google.genai import Client
from flask import Flask, request, jsonify,redirect
from flask_cors import CORS
from auth import auth_bp

import tensorflow as tf
from tensorflow.keras.models import load_model


MODEL_PATH = os.path.join(os.path.dirname(__file__), "prawn_disease_model.h5")
model = load_model(MODEL_PATH)

CLASS_NAMES = ["Healthy","BG","WSSV_BG","WSSV"]


api = os.getenv("GEMINI_API_KEY")
client = Client(api_key=api)


app = Flask(__name__)
app.secret_key = "super_secret_123"

CORS(app, supports_credentials=True,
     resources={r"/*": {"origins": "http://127.0.0.1:5500"}})

app.register_blueprint(auth_bp)


@app.route("/")
def home():
    return redirect("http://127.0.0.1:5500/login.html")

@app.route("/predict-image", methods=["POST"])
def predict_image():
    if "image" not in request.files:
        return jsonify({"error": "No image uploaded"}), 400

    img = request.files["image"]
    filename = secure_filename(img.filename)

    os.makedirs("uploads", exist_ok=True)
    upload_path = os.path.join("uploads", filename)
    img.save(upload_path)

    try:
        image = Image.open(upload_path).convert("RGB")
        image = image.resize((224, 224))  
        image = np.array(image) / 255.0
        image = np.expand_dims(image, axis=0)

        predictions = model.predict(image)
        class_index = np.argmax(predictions)
        confidence = float(np.max(predictions))

        disease = CLASS_NAMES[class_index]

        return jsonify({
            "prediction": disease,
            "confidence": round(confidence * 100, 2),
            "status": "ok"
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/ask-ai", methods=["POST"])
def ask_ai():
    data = request.json
    user_question = data.get("question", "").strip()

    if not user_question:
        return jsonify({"success": False, "answer": "Question is empty!"}), 400

    prompt = f"""
You are an aquaculture specialist with 25+ years of experience.
Detect the user's language and reply in that language.
Respond ONLY in short bullet points.
Focus on:
- pond water quality
- prawn disease management
- emergency treatment
- practical steps
User question: {user_question}
"""

    try:
        r = client.models.generate_content(
            model="models/gemini-2.5-pro",
            contents=prompt
        )

        ai_text = r.text if hasattr(r, "text") else r.candidates[0].content.parts[0].text

        return jsonify({"success": True, "answer": ai_text})

    except Exception as e:
        return jsonify({"success": False, "answer": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True)
