from flask import Flask, render_template, request

from matcher import build_report

app = Flask(__name__)


@app.get("/")
def index():
    return render_template("index.html")


@app.post("/analyze")
def analyze():
    jd_text = request.form.get("jd_text", "")
    resume_text = request.form.get("resume_text", "")
    report = build_report(jd_text, resume_text)
    return render_template("report.html", report=report)


if __name__ == "__main__":
    app.run(debug=True)
