# TOVIXA PDF Engine

A PDF processing service built with Python and FastAPI.

## Features

- PDF compression
- PDF validation
- File size limit: 20 MB
- Health check endpoint
- API-based processing

## Technology

- Python 3.12
- FastAPI
- PyMuPDF
- Docker

## Run locally

Install dependencies:

pip install -r requirements.txt

Start the server:

uvicorn main:app --host 0.0.0.0 --port 8000

## API

GET /

GET /health

POST /compress
