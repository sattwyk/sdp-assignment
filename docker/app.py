from flask import Flask, send_from_directory
import os

app = Flask(__name__)

WEB_DIR = os.environ.get("WEB_DIR", "/app/web")

@app.get("/")
def root():
    return send_from_directory(WEB_DIR, "index.html")

@app.get("/<path:path>")
def static_proxy(path):
    return send_from_directory(WEB_DIR, path)

@app.get("/api/hello")
def hello():
    return {"message": "Hello from containerized Flask on port 8080!"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
