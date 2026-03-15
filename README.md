# Peblo AI Backend Challenge

## Overview
This project implements a backend system that ingests PDF content, extracts text, generates quiz questions, and adapts difficulty based on student answers.

## Tech Stack
- Python
- FastAPI
- SQLite
- PyMuPDF

## Features
• PDF ingestion  
• Quiz generation  
• Adaptive difficulty logic  
• REST API endpoints  

## Endpoints
POST /ingest – upload and process PDF  
POST /generate-quiz – generate quiz question  
GET /quiz – retrieve quiz questions  
POST /submit-answer – evaluate answer  

## Run locally

pip install -r requirements.txt

python -m uvicorn app.main:app

Open:
http://127.0.0.1:8000/docs