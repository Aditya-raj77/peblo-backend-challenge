from fastapi import FastAPI, UploadFile, File, Depends
from sqlalchemy.orm import Session
import shutil

from .database import SessionLocal, engine, Base
from .models import Chunk, Question
from .pdf_utils import extract_text_from_pdf
from .quiz_generator import generate_question

app = FastAPI()

Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def home():
    return {"message": "Peblo backend running"}

@app.post("/ingest")
def ingest_pdf(file: UploadFile = File(...), db: Session = Depends(get_db)):
    file_path = f"temp_{file.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    text = extract_text_from_pdf(file_path)

    chunk = Chunk(topic="General", text=text[:500])
    db.add(chunk)
    db.commit()

    return {"message": "PDF ingested", "text": text[:500]}

@app.post("/generate-quiz")
def generate_quiz(db: Session = Depends(get_db)):
    chunk = db.query(Chunk).first()

    q = generate_question(chunk.text)

    question = Question(
        question=q["question"],
        answer=q["answer"],
        difficulty=q["difficulty"]
    )

    db.add(question)
    db.commit()

    return q

@app.get("/quiz")
def get_quiz(db: Session = Depends(get_db)):
    return db.query(Question).all()

@app.post("/submit-answer")
def submit_answer(answer: str, db: Session = Depends(get_db)):
    question = db.query(Question).first()

    if answer == question.answer:
        return {"result": "correct", "next_difficulty": "medium"}

    return {"result": "wrong", "next_difficulty": "easy"}