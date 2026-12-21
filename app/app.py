from flask import Flask, jsonify


app = Flask(__name__)

VERSION = "1.1.0-Ree"


@app.get("/")
def index():
    return f"devops-ci-app {VERSION}"


@app.get("/health")
def health():
    return jsonify(status="ok", version=VERSION)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
