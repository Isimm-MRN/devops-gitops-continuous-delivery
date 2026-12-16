from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy"
    })


@app.route("/version")
def version():
    return jsonify({
        "application": "Flask GitOps Demo",
        "version": "2.0.0",
        "deployment": "success"
    })

@app.route("/")
def home():
    return jsonify({
        "application": "Flask GitOps Demo",
        "version": "2.0.0",
        "status": "running"
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
