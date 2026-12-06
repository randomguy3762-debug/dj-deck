import os
from flask import Flask, jsonify, request, render_template, send_from_directory
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 300 * 1024 * 1024
UP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "uploads")
os.makedirs(UP, exist_ok=True)
OK = {".mp3", ".wav", ".m4a", ".ogg", ".flac"}

@app.route("/")
def index():
    return render_template("index.html")

@app.get("/api/songs")
def songs():
    return jsonify(sorted(f for f in os.listdir(UP) if os.path.splitext(f)[1].lower() in OK))

@app.post("/api/upload")
def upload():
    n = 0
    for f in request.files.getlist("files"):
        name = secure_filename(f.filename or "")
        if os.path.splitext(name)[1].lower() in OK:
            f.save(os.path.join(UP, name)); n += 1
    return jsonify(saved=n)

@app.delete("/api/songs/<name>")
def delete(name):
    p = os.path.join(UP, secure_filename(name))
    if os.path.exists(p): os.remove(p)
    return jsonify(ok=True)

@app.get("/songs/<path:name>")
def song(name):
    return send_from_directory(UP, name)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
