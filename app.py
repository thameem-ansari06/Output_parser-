from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from parser import extract_structured_data
from PyPDF2 import PdfReader
import os

app = Flask(__name__)

# Database Configuration
app.config['SQLALCHEMY_DATABASE_URI'] = (
    f"mysql+pymysql://{os.getenv('root')}:"
    f"{os.getenv('1234')}@"
    f"{os.getenv('localhost')}/"
    f"{os.getenv('ai_extractor')}"
)

app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)


@app.route("/upload", methods=["POST"])
def upload_file():

    if "file" not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    file = request.files["file"]

    if file.filename == "":
        return jsonify({"error": "Empty filename"}), 400

    filename = file.filename.lower()

    text_content = ""

    # 🔹 If PDF
    if filename.endswith(".pdf"):
        reader = PdfReader(file)
        for page in reader.pages:
            text_content += page.extract_text()

    # 🔹 If CSV
    elif filename.endswith(".csv"):
        df = pd.read_csv(file)
        text_content = df.to_string()

    # 🔹 If Excel
    elif filename.endswith(".xlsx"):
        df = pd.read_excel(file)
        text_content = df.to_string()

    else:
        return jsonify({"error": "Unsupported file type"}), 400

    # Send extracted text to AI
    result = extract_structured_data(text_content)

    return jsonify(result)
@app.route("/extract", methods=["POST"])
def parse_text():

    data = request.get_json()

    if not data or "texts" not in data:
        return jsonify({"error": "texts field required"}), 400

    texts = data["texts"]

    if not isinstance(texts, list):
        return jsonify({"error": "texts must be a list"}), 400

    results = []

    for text in texts:
        result = extract_structured_data(text)
        results.append(result)

    return jsonify(results)

 # Save to DB
    new_entry = ExtractedData(
            name=result.get("name"),
            age=result.get("age"),
            email=result.get("email"),
            city=result.get("city")
        )

    db.session.add(new_entry)
    results.append(result)

    db.session.commit()

    return jsonify(results)


if __name__ == "__main__":
    app.run(debug=True)