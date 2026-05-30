from flask import Flask, jsonify, render_template_string

app = Flask(__name__)


@app.route("/")
def home():
    return render_template_string("<h1>Flask Web Development</h1><p>Starter app is running.</p>")


@app.route("/api/health")
def health():
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    app.run(debug=True)

