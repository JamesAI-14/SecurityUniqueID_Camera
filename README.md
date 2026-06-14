# SecurityUniqueID CAMERA — Person Re-ID Security Camera System

A real-time person detection and re-identification system built with Python.

## Features
- Real-time person detection using YOLOv8
- Persistent person ID assignment across frames using DeepOCSORT + OSNet
- SQLite database logging
- REST API built with FastAPI
- Clean dashboard UI

## Setup

1. Install dependencies:
pip install ultralytics opencv-python boxmot fastapi uvicorn

2. Run the tracker:
python track.py

3. Run the API:
uvicorn api:app --reload

4. Open dashboard.html in your browser

## Requirements
- Webcam or video source