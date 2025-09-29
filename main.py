from flask import Flask, request, jsonify
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
import numpy as np
import os

app = Flask(__name__)

# โหลดโมเดล
MODEL_PATH = "model/waste_classifier.h5"
model = load_model(MODEL_PATH)

# ตั้งชื่อ class ตาม dataset ของคุณ
labels = ["ทั่วไป", "อินทรีย์", "รีไซเคิล", "อันตราย"]

@app.route("/predict", methods=["POST"])
def predict():
    if "file" not in request.files:
        return jsonify({"error": "ไม่มีไฟล์อัปโหลด"}), 400
    
    file = request.files["file"]
    img_path = os.path.join("static", file.filename)
    file.save(img_path)

    # เตรียมรูป
    img = image.load_img(img_path, target_size=(128, 128))
    img_array = image.img_to_array(img) / 255.0
    img_array = np.expand_dims(img_array, axis=0)

    # ทำนาย
    prediction = model.predict(img_array)
    predicted_class = labels[np.argmax(prediction)]
    confidence = float(np.max(prediction))

    return jsonify({
        "class": predicted_class,
        "confidence": confidence
    })

if __name__ == "__main__":
    app.run(debug=True)