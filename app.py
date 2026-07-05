from flask import Flask, send_from_directory
from flask_cors import CORS

app = Flask(__name__, static_folder=".", static_url_path="")
CORS(app)

@app.route("/manifest.json")
def manifest():
    return send_from_directory(".", "manifest.json")

@app.route("/catalog/<path:p>")
def catalog(p):
    return send_from_directory("catalog", p)

@app.route("/stream/<path:p>")
def stream(p):
    return send_from_directory("stream", p)
