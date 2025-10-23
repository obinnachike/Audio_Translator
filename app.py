import os
import openai
from flask import Flask, request, render_template, jsonify
from werkzeug.utils import secure_filename
from dotenv import load_dotenv

# Load your .env file if needed
load_dotenv()

app = Flask(__name__)
app.config["UPLOAD_FOLDER"] = "static"

@app.route("/", methods=["GET"])
def home():
    return render_template("index.html")

@app.route("/translate", methods=["GET", "POST"])
def translate():
    if request.method == "GET":
        query = request.args.get("query", "")
        return f"GET request received. Query: {query}"

    if request.method == "POST":
        audio_file = request.files.get("audio")
        source_lang = request.form.get("source_lang")
        target_lang = request.form.get("target_lang")

        if not audio_file or not target_lang:
            return "Missing audio file or target language", 400

        try:
            filename = secure_filename(audio_file.filename)
            save_path = os.path.join(app.config["UPLOAD_FOLDER"], filename)
            audio_file.save(save_path)

            with open(save_path, "rb") as audio_for_openai:
                response = openai.Audio.translate(
                    model="whisper-1",
                    file=audio_for_openai,
                    response_format="text"
                )

            translated_text = response

            if target_lang != "en":
                gpt_response = openai.ChatCompletion.create(
                    model="gpt-4",
                    messages=[
                        {"role": "system", "content": f"Translate the following English text to {target_lang}."},
                        {"role": "user", "content": translated_text}
                    ],
                    temperature = 0,
                    max_token = 256
                )
                final_translation = gpt_response["choices"][0]["message"]["content"]
            else:
                final_translation = translated_text

            return jsonify({
                "translation": final_translation,
                "from": source_lang or "auto-detect",
                "to": target_lang,
                "saved_file": save_path
            })

        except Exception as e:
            return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)
    app.run(host = "0.0.0.0", port = 8080, debug=True)