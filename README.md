AI Healthcare Chatbot
An intent-driven, multilingual web application built with Python and Flask to assist users with preliminary health queries and simulated care workflows.   
Key Features
Multilingual Symptom Chat (/get): Matches user symptom patterns against intents.json and responds in English, Hindi, Telugu, Kannada, or Tamil.   
Disease & Report Upload (/upload_disease): Accepts patient details, symptom/disease keywords, and sample report files, returning mock condition assessments, general care tips, and recommended specialists.
Doctor Directory & Call Action: Displays doctor profiles with specialties, experience, and phone numbers for quick dialing.
Appointment Booking (/book_appointment): Lets patients pick a doctor, date, and time slot and generates a booking confirmation ID.
Project Structure
app.py — Flask server, intent matching logic, upload handler, and appointment booking endpoints.   intents.json — Predefined symptom patterns and multilingual responses.  
mock_data.json — Mock doctor profiles, time slots, and sample disease/remedy entries.templates/index.html — Frontend interface for chat, report uploads, doctor calls, and booking.  requirements.txt — Python dependencies (flask, gunicorn).

Disclaimer: This project uses mock data and rule-based logic for educational and demonstration purposes only; it is not a substitute for professional medical advice or diagnosis.  
