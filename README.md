# DocuMind – Ask Questions About a PDF

A local PDF text search demo. It extracts PDF text and retrieves the most relevant paragraphs using TF-IDF similarity. Answers are excerpts, not generated legal or professional advice.

## Run on Windows

1. Install Python 3.10 or newer.
2. Open PowerShell in this project folder.
3. Create a virtual environment:

   ```powershell
   py -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

4. Install packages:

   ```powershell
   python -m pip install -r requirements.txt
   ```

5. Start the application:

   ```powershell
   python app.py
   ```

6. Open the local address shown in the terminal (usually `http://127.0.0.1:5000`).

## Project structure

- `app.py` – Flask backend and project logic
- `templates/index.html` – HTML user interface
- `static/style.css` – page styling
- `requirements.txt` – Python dependencies

## Important

This is an educational prototype. It uses generated sample data or simple retrieval logic where indicated. Do not use it for real banking, pricing, medical, inventory, legal, or business decisions without appropriate real datasets, validation, security, and expert review.
