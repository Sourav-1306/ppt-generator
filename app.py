from flask import Flask, request, render_template, send_file
import os
from werkzeug.utils import secure_filename

from parser import extract_text, parse_mcq
from generator import create_ppt, convert_to_pdf

app = Flask(__name__)

# folders auto create
os.makedirs("uploads", exist_ok=True)
os.makedirs("output", exist_ok=True)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload():
    try:
        file = request.files["file"]

        filename = secure_filename(file.filename)
        filepath = os.path.join("uploads", filename)
        file.save(filepath)

        # 🎯 TEXT SETTINGS
        h1 = request.form.get("h1", "HINDI BY - REKHA MA’AM")
        h2 = request.form.get("h2", "LDC | SI | CET | CLASS")

        # 🎨 COLOR SETTINGS
        header_color = request.form.get("header_color", "#e66e0a")
        h1_color = request.form.get("h1_color", "#ffffff")
        h2_color = request.form.get("h2_color", "#ffff00")

        # 🖼 LOGO
        logo_file = request.files.get("logo")
        logo_path = None

        if logo_file and logo_file.filename != "":
            logo_name = secure_filename(logo_file.filename)
            logo_path = os.path.join("uploads", logo_name)
            logo_file.save(logo_path)

        # 🔍 PROCESS
        text = extract_text(filepath)
        mcqs = parse_mcq(text)

        if not mcqs:
            return "MCQ detect nahi hue ❌"

        # ⚡ PPT CREATE
        create_ppt(mcqs, h1, h2, logo_path, header_color, h1_color, h2_color)

        # 📄 PDF
        convert_to_pdf()

        return """
        ✅ Done! <br><br>
        <a href='/download/ppt'>Download PPT</a><br><br>
        <a href='/download/pdf'>Download PDF</a>
        """

    except Exception as e:
        return f"Error: {str(e)} ❌"


@app.route("/download/ppt")
def download_ppt():
    return send_file("output/output.pptx", as_attachment=True)


@app.route("/download/pdf")
def download_pdf():
    return send_file("output/output.pdf", as_attachment=True)


if __name__ == "__main__":
    if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
