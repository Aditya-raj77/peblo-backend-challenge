# Peblo AI Backend Challenge

## Overview
This backend ingests PDF educational content, extracts text, stores structured chunks, generates quiz questions, and supports adaptive difficulty.

## Features
- PDF ingestion
- SQLite storage
- Quiz generation
- Adaptive difficulty logic
- REST APIs using FastAPI

## Endpoints
- POST /ingest
- POST /generate-quiz
- GET /quiz
- POST /submit-answer

## Run locally
python -m uvicorn app.main:app

## Database
SQLite (quiz.db)

## Adaptive Logic
Correct answer → medium difficulty  
Wrong answer → easy difficulty