from flask import Flask, request, jsonify
from PIL import Image
from utils.preprocessing import transform
from utils.predict import predict

app = Flask(__name__)

@app.route("/predict", methods=["POST"])
def predict_api():
    if "file" not in request.files:
        return jsonify({"error": "No file uploaded"})

    file = request.files["file"]
    image = Image.open(file).convert("RGB")

    image_tensor = transform(image).unsqueeze(0)
    prediction, confidence = predict(image_tensor)

    return jsonify({
        "prediction": prediction.replace("___", " - "),
        "confidence": confidence
    })

if __name__ == "__main__":
    app.run(debug=True)