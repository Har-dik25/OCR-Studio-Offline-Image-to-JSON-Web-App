import os
import json
import cv2
import pytesseract
from flask import Flask, render_template, request, redirect, send_file

# Set Tesseract path (Windows)
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
OUTPUT_FOLDER = "outputs"

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


def ocr_to_json(image_path):
    img = cv2.imread(image_path)
    if img is None:
        return None, None

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    _, thresh = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY)

    text = pytesseract.image_to_string(thresh)

    data = {
        "image_name": os.path.basename(image_path),
        "extracted_text": text.strip()
    }

    json_path = os.path.join(OUTPUT_FOLDER, os.path.basename(image_path) + ".json")

    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

    return json_path, text.strip()


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        file = request.files["image"]

        if file.filename == "":
            return redirect("/")

        image_path = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
        file.save(image_path)

        json_path, text = ocr_to_json(image_path)

        return render_template(
            "index.html",
            json_ready=True,
            json_file=os.path.basename(json_path),
            extracted_text=text,
        )

    return render_template("index.html", json_ready=False)


@app.route("/download/<filename>")
def download(filename):
    path = os.path.join(OUTPUT_FOLDER, filename)
    return send_file(path, as_attachment=True)


if __name__ == "__main__":
    app.run(debug=True)