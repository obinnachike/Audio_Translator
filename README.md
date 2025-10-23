#  AI-Powered Audio Translator with OpenAI Whisper + GPT-4

---

<p align="center">
  <img src="https://upload.wikimedia.org/wikipedia/commons/3/38/Python-logo-notext.svg" height="70">
  <img src="https://flask.palletsprojects.com/en/3.0.x/_images/flask-logo.png" height="70">
  <img src="https://upload.wikimedia.org/wikipedia/commons/4/4d/OpenAI_Logo.svg" height="70">
  <img src="https://upload.wikimedia.org/wikipedia/commons/0/05/Google_Translate_icon.svg" height="70">
</p>

---

##  Overview

This project is a **Flask-based AI audio translation web application** that uses **OpenAI Whisper** for speech-to-text conversion and **GPT-4** for multilingual text translation.

You can upload an audio file, detect the spoken language automatically, and get a translated version of the text in your chosen target language — all through a simple web interface.

---

##  Features

✅ Transcribe audio using **OpenAI Whisper**
✅ Translate text using **GPT-4**
✅ Multilingual support (English, French, Spanish, German, etc.)
✅ User-friendly web interface (Flask + HTML template)
✅ JSON API support for automation
✅ Error handling for missing inputs and API issues

---

##  Project Structure

```
AI-Audio-Translator/
│
├── app.py                   
├── .env                      
├── templates/
│   └── index.html            
├── static/
│   └── (Uploaded files saved here)
└── requirements.txt
```

---

##  Installation

Clone the repository:


Install dependencies:

```bash
pip install flask openai python-dotenv
```

Create a `.env` file in your root directory and add:

```
OPENAI_API_KEY=your_openai_api_key_here
```

---

##  Running the Application

Run the Flask app:

```bash
python app.py
```

Access the application in your browser at:
 `http://localhost:8080`

---

##  How It Works

###  Audio Upload & Handling

Users upload an audio file (e.g., `.mp3`, `.wav`, `.m4a`). The file is saved securely in the `static/` directory.

###  Transcription with Whisper

```python
response = openai.Audio.translate(
    model="whisper-1",
    file=audio_for_openai,
    response_format="text"
)
```

The Whisper model converts speech to text in English.

###  Translation with GPT-4

If the user selects a target language other than English, the transcribed text is translated using GPT-4.

```python
gpt_response = openai.ChatCompletion.create(
    model="gpt-4",
    messages=[
        {"role": "system", "content": f"Translate the following English text to {target_lang}."},
        {"role": "user", "content": translated_text}
    ]
)
```

###  JSON Response

The app returns a JSON object containing:

* `translation`: Final translated text
* `from`: Source language (auto-detected if unknown)
* `to`: Target language
* `saved_file`: Path to uploaded audio

---

##  Example API Request

```bash
curl -X POST http://localhost:8080/translate \
  -F "audio=@sample.mp3" \
  -F "source_lang=en" \
  -F "target_lang=fr"
```

Example response:

```json
{
  "translation": "Bonjour, comment allez-vous ?",
  "from": "en",
  "to": "fr",
  "saved_file": "static/sample.mp3"
}
```

---

##  HTML Frontend Example

```html
<form action="/translate" method="post" enctype="multipart/form-data">
  <input type="file" name="audio" required>
  <select name="target_lang">
    <option value="en">English</option>
    <option value="fr">French</option>
    <option value="de">German</option>
  </select>
  <button type="submit">Translate</button>
</form>
```

---

##  Troubleshooting

* Ensure your **OpenAI API key** is valid and loaded from `.env`.
* Verify your audio file type is supported (`.mp3`, `.wav`, `.m4a`).
* Use `debug=True` for local debugging.

---

Developed by **Chiejina Chike Obinna**.

---
