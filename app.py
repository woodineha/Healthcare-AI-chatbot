import os
import json
import uuid
from flask import Flask, render_template, request, jsonify
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.config["UPLOAD_FOLDER"] = "uploads"
os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)

with open("intents.json", "r", encoding="utf-8-sig") as f:
    intents_data = json.load(f)

with open("mock_data.json", "r", encoding="utf-8-sig") as f:
    mock_data = json.load(f)

booked_appointments = []


def preprocess_and_match(message: str, language: str) -> str:
    cleaned = message.lower().strip()
    for intent in intents_data["intents"]:
        for pattern in intent["patterns"]:
            if pattern in cleaned:
                return intent["responses"].get(language, intent["responses"]["English"])

    no_match = {
        "English": "I didn't recognize that symptom. Try typing 'fever', 'cold', 'headache', 'stomach', or upload a disease report above.",
        "Hindi": "मैं यह लक्षण नहीं समझ पाया। कृपया 'fever', 'cold', 'headache' या 'stomach' लिखें या रिपोर्ट अपलोड करें।",
        "Telugu": "ఈ లక్షణం నాకు అర్థం కాలేదు. దయచేసి రిపోర్ట్ అప్‌లోడ్ చేయండి లేదా డాక్టర్‌ని సంప్రదించండి.",
        "Kannada": "ಈ ಲಕ್ಷಣ ನನಗೆ ತಿಳಿಯಲಿಲ್ಲ. ದಯವಿಟ್ಟು ವರದಿಯನ್ನು ಅಪ್‌ಲೋಡ್ ಮಾಡಿ ಅಥವಾ ವೈದ್ಯರನ್ನು ಸಂಪರ್ಕಿಸಿ.",
        "Tamil": "இந்த அறிகுறி எனக்குப் புரியவில்லை. தயவுசெய்து அறிக்கையைப் பதிவேற்றவும் அல்லது மருத்துவரைத் தொடர்பு கொள்ளவும்."
    }
    return no_match.get(language, no_match["English"])


@app.route("/")
def index():
    return render_template(
        "index.html",
        doctors=mock_data["doctors"],
        appointments=booked_appointments
    )


@app.route("/get", methods=["POST"])
def get_response():
    payload = request.get_json(silent=True) or {}
    user_msg = payload.get("msg", "")
    lang = payload.get("lang", "English")
    reply = preprocess_and_match(user_msg, lang)
    return jsonify({"reply": reply})


@app.route("/upload_disease", methods=["POST"])
def upload_disease():
    patient_name = request.form.get("patient_name", "").strip() or "Anonymous Patient"
    disease_input = request.form.get("disease_name", "").strip().lower()
    uploaded_file = request.files.get("report_file")

    saved_filename = "No file uploaded"
    if uploaded_file and uploaded_file.filename:
        safe_name = secure_filename(uploaded_file.filename)
        uploaded_file.save(os.path.join(app.config["UPLOAD_FOLDER"], safe_name))
        saved_filename = safe_name

    search_blob = f"{disease_input} {saved_filename.lower()}"
    selected_key = "default"
    for key in mock_data["disease_cures"]:
        if key != "default" and key in search_blob:
            selected_key = key
            break

    result = mock_data["disease_cures"][selected_key]
    return jsonify({
        "patient_name": patient_name,
        "file_name": saved_filename,
        "condition": result["condition"],
        "cure": result["cure"],
        "specialist": result["doctor"]
    })


@app.route("/book_appointment", methods=["POST"])
def book_appointment():
    payload = request.get_json(silent=True) or {}
    appointment = {
        "id": f"BK-{uuid.uuid4().hex[:6].upper()}",
        "patient_name": payload.get("patient_name", "").strip() or "Patient",
        "doctor": payload.get("doctor", ""),
        "date": payload.get("date", ""),
        "slot": payload.get("slot", "")
    }
    booked_appointments.append(appointment)
    return jsonify({
        "appointment": appointment,
        "all_appointments": booked_appointments
    })


if __name__ == "__main__":
    app.run(debug=True)
