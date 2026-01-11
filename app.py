from flask import Flask, request, render_template, redirect, url_for, flash
from werkzeug.utils import secure_filename
from flask_wtf.csrf import CSRFProtect
from dotenv import load_dotenv
import os
import uuid

"""
AI PDF Summarizer Flask Application

This application uses CrewAI with Google Gemini to orchestrate AI agents
that extract and summarize PDF documents into executive-ready reports.

Features:
- PDF text extraction and analysis
- Multi-agent workflow (Researcher + Writer)
- Markdown rendering for professional output
- Secure file upload with validation
- Modern web interface with drag-and-drop

Author: AI Assistant
"""

import os
import uuid
import pdfplumber
import markdown
from flask import Flask, request, render_template, redirect, url_for, flash
from werkzeug.utils import secure_filename
from flask_wtf.csrf import CSRFProtect
from dotenv import load_dotenv

from agents import create_researcher, create_writer
from tasks import create_research_task, create_writer_task
from crewai import Crew, Process

# Load environment variables
load_dotenv()

# Set dummy OPENAI_API_KEY if not set (for compatibility with some tools)
os.environ.setdefault("OPENAI_API_KEY", "dummy")

# Flask application configuration
app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "default_secret")
app.config["UPLOAD_FOLDER"] = os.environ.get("UPLOAD_FOLDER", "uploads")
app.config["MAX_CONTENT_LENGTH"] = int(os.environ.get("MAX_FILE_SIZE", 10485760))

# CSRF protection
csrf = CSRFProtect(app)

# Allowed file extensions
ALLOWED_EXTENSIONS = {"pdf"}


def extract_pdf_text(pdf_path):
    """Extract text content from a PDF file.

    Args:
        pdf_path (str): Path to the PDF file to process.

    Returns:
        str: Extracted text content from all pages.

    Raises:
        ValueError: If PDF processing fails.
    """
    try:
        text = ""
        with pdfplumber.open(pdf_path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
        return text
    except Exception as e:
        raise ValueError(f"Failed to extract text from PDF: {str(e)}")


def allowed_file(filename):
    """Check if a file has an allowed extension.

    Args:
        filename (str): Name of the file to check.

    Returns:
        bool: True if the file extension is allowed, False otherwise.
    """
    if not filename:
        return False
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "default_secret")
app.config["UPLOAD_FOLDER"] = os.environ.get("UPLOAD_FOLDER", "uploads")
app.config["MAX_CONTENT_LENGTH"] = int(os.environ.get("MAX_FILE_SIZE", 10485760))
csrf = CSRFProtect(app)


@app.route("/", methods=["GET", "POST"])
def index():
    """Handle the main page for PDF upload and processing.

    GET: Display the upload form with drag-and-drop interface.
    POST: Process uploaded PDF through AI agents and display results.

    Returns:
        Response: Rendered template (upload form or results page).
    """
    if request.method == "POST":
        if "file" not in request.files:
            flash("No file part")
            return redirect(request.url)
        file = request.files["file"]
        if file.filename == "":
            flash("No selected file")
            return redirect(request.url)
        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            unique_filename = str(uuid.uuid4()) + "_" + filename
            filepath = os.path.join(app.config["UPLOAD_FOLDER"], unique_filename)
            file.save(filepath)
            # Process
            try:
                pdf_text = extract_pdf_text(filepath)
                researcher = create_researcher()
                writer = create_writer()
                task1 = create_research_task(researcher, pdf_text)
                task2 = create_writer_task(writer, task1)
                crew = Crew(
                    agents=[researcher, writer],
                    tasks=[task1, task2],
                    process=Process.sequential,
                    verbose=True,
                )
                result = crew.kickoff()
                # Delete file
                os.remove(filepath)
                summary_text = str(result)
                summary_html = (
                    markdown.markdown(summary_text)
                    if summary_text.strip()
                    else summary_text
                )
                return render_template(
                    "result.html", summary_html=summary_html, summary_text=summary_text
                )
            except Exception as e:
                if os.path.exists(filepath):
                    os.remove(filepath)
                flash(f"Error processing PDF: {str(e)}")
                return redirect(request.url)
        else:
            flash("Invalid file type. Only PDF allowed.")
            return redirect(request.url)
    return render_template("index.html")


if __name__ == "__main__":
    os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)
    app.run(debug=True)
