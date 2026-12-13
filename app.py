from flask import Flask, render_template, request, session
from werkzeug.utils import secure_filename
from PyPDF2 import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import os, uuid

app = Flask(__name__)
app.secret_key = "change-this-development-secret"
UPLOAD = "uploads"
os.makedirs(UPLOAD, exist_ok=True)
documents = {}

@app.route("/", methods=["GET", "POST"])
def home():
    message, answer = None, None
    doc_id = session.get("doc_id")
    if request.method == "POST" and "pdf" in request.files:
        file = request.files["pdf"]
        if not file.filename.lower().endswith(".pdf"):
            message = "Please upload a PDF file."
        else:
            try:
                reader = PdfReader(file)
                pages = [p.extract_text() or "" for p in reader.pages]
                chunks = [f"Page {i+1}: {text.strip()}" for i, text in enumerate(pages) if text.strip()]
                if not chunks:
                    raise ValueError("No selectable text was found. Scanned PDFs need OCR.")
                doc_id = str(uuid.uuid4())
                documents[doc_id] = chunks
                session["doc_id"] = doc_id
                message = f"Loaded {len(chunks)} text page(s). You can ask a question now."
            except Exception as e:
                message = f"Could not read this PDF: {e}"
    elif request.method == "POST":
        question = request.form.get("question", "").strip()
        chunks = documents.get(doc_id, [])
        if not chunks:
            message = "Upload a PDF first."
        elif not question:
            message = "Enter a question."
        else:
            vectorizer = TfidfVectorizer(stop_words="english")
            matrix = vectorizer.fit_transform(chunks + [question])
            scores = cosine_similarity(matrix[-1], matrix[:-1]).flatten()
            best = scores.argsort()[-3:][::-1]
            answer = [{"text": chunks[i], "score": round(float(scores[i]), 3)} for i in best if scores[i] > 0]
            if not answer:
                message = "No close text match was found in this PDF."
    return render_template("index.html", title="DocuMind", message=message, answer=answer)

if __name__ == "__main__":
    app.run(debug=True)
