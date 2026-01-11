# AI PDF Summarizer

A production-ready Flask web application that uses CrewAI to orchestrate two specialized AI agents powered by Google Gemini 3 Flash Preview for extracting, analyzing, and summarizing PDF documents.

## Features

- Sequential multi-agent workflow with Deep Researcher and Executive Writer agents
- PDF processing using CrewAI's PDFSearchTool for semantic vector-based retrieval
- Secure file upload with validation
- Professional executive summaries
- Copy to clipboard and download as .txt functionality
- Error handling and user feedback

## Setup Instructions

### Prerequisites
- Python 3.10 or higher
- Google Gemini API key (free tier available)
- Modern web browser with JavaScript enabled

### Installation

1. **Clone or download the project files** to your local machine.

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**:
   - Copy `.env.example` to `.env`
   - Fill in your `GEMINI_API_KEY` (get from [Google AI Studio](https://aistudio.google.com/app/apikey))
   - Set a secure `SECRET_KEY` for Flask sessions (generate a random string)

5. **Run the application**:
   ```bash
   python app.py
   ```

6. **Access the app**:
   - Open your browser to `http://localhost:5000`
   - Upload a PDF file (max 10MB)
   - Wait for the AI processing (may take 1-3 minutes)
   - View the executive summary with copy/download options

## Architecture

### AI Workflow
The application uses a sequential multi-agent workflow powered by CrewAI:

1. **PDF Text Extraction**: Uses pdfplumber to extract text from uploaded PDFs
2. **Deep Research Agent**: Analyzes content for key facts, metrics, and insights
3. **Executive Writer Agent**: Transforms research into professional summaries
4. **Markdown Rendering**: Converts AI output to formatted HTML for display

### Security Features
- CSRF protection on forms
- Secure file upload with type/size validation
- File cleanup after processing
- Environment-based API key storage

### Technologies
- **Backend**: Flask (Python web framework)
- **AI Orchestration**: CrewAI (multi-agent workflows)
- **LLM**: Google Gemini 1.5 Flash (via CrewAI)
- **PDF Processing**: pdfplumber (text extraction)
- **Frontend**: HTML, Tailwind CSS, JavaScript
- **Styling**: Tailwind CSS (CDN), custom responsive design

## Project Structure

```
project/
├── app.py                 # Main Flask application with routes and processing
├── agents.py              # CrewAI agent definitions (Researcher & Writer)
├── tasks.py               # Task configurations for AI workflow
├── tools.py               # Utility functions for PDF processing
├── requirements.txt       # Python dependencies with versions
├── .env.example           # Environment variables template
├── .gitignore             # Git ignore rules (includes dev files)
├── README.md              # This documentation
├── templates/
│   ├── index.html         # Upload form with drag-drop and validation
│   └── result.html        # Results display with copy/download
└── static/
    └── styles.css         # Additional CSS (minimal, Tailwind handles most)
```

## Requirements

- Python 3.10+
- Google Gemini API key
- Internet connection for API calls

## Security Notes

- API keys are stored securely in environment variables
- Files are deleted after processing
- CSRF protection enabled
- File type and size validation

## Troubleshooting

### Common Issues

- **Application won't start**:
  - Ensure all dependencies are installed: `pip install -r requirements.txt`
  - Check that `.env` file exists with valid `GEMINI_API_KEY`
  - Verify Python version is 3.10+

- **OPENAI_API_KEY error**:
  - This is expected; the app sets a dummy value for compatibility
  - Ensure `GEMINI_API_KEY` is correctly set in `.env`

- **Model not found / API errors**:
  - Verify your Gemini API key is valid and has quota
  - Check Google AI Studio for any account issues
  - The app uses "gemini-1.5-flash" which should be available

- **PDF processing fails**:
  - Ensure PDF is not password-protected
  - Check file size (max 10MB)
  - Verify PDF contains extractable text (not image-only)

- **No summary displayed**:
  - Check Flask console for processing errors
  - Ensure internet connection for API calls
  - Try with a smaller, text-based PDF first

- **Slow processing**:
  - PDF analysis can take 1-3 minutes depending on length
  - This is normal for comprehensive AI analysis

### Debug Mode
Run with debug logging:
```bash
FLASK_DEBUG=1 python app.py
```

### Reset Application
If issues persist:
1. Delete `uploads/` folder contents
2. Clear browser cache
3. Restart the application

## License

This project is for educational purposes. Ensure compliance with Google's terms of service.