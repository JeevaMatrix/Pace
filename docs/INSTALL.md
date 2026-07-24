PACE Installation Guide

Prerequisites

Python 3.10+

Node.js 20+

Git

FFmpeg

------------------------------------------------

Clone

git clone ...

------------------------------------------------

Backend

cd backend

python -m venv venv

Windows

venv\Scripts\activate

Linux

source venv/bin/activate

Install Packages

pip install -r requirements.txt

------------------------------------------------

Environment

Copy

.env.example

to

.env

Fill

GOOGLE_API_KEY

PLANE_API_KEY

PLANE_WORKSPACE

PLANE_PROJECT_ID

------------------------------------------------

Run Backend

uvicorn main:app --reload

------------------------------------------------

Frontend

cd frontend/frontend

npm install

npm run dev

------------------------------------------------

Backend

http://127.0.0.1:8000

Frontend

http://localhost:5173