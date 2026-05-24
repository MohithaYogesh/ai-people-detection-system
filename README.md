# AI People Detection and Counting System

## Project Structure
```
AI_Project/
├── src/                    # Source code directory
│   ├── api/               # FastAPI endpoints
│   ├── config/            # Configuration files
│   ├── models/            # AI models (YOLOv8)
│   └── utils/             # Utility functions
├── static/                # Static files (CSS, JS, images)
├── logs/                  # Log files
├── venv/                  # Virtual environment
└── README.md             # This file
```

## Tech Stack
- Python 3.x
- OpenCV (cv2) - Computer vision
- YOLOv8 (Ultralytics) - Object detection
- FastAPI - Web API framework
- Webcam/Video processing

## Features
- Real-time people detection
- Bounding box visualization
- People counting
- Live display with confidence scores
- Modular architecture
- REST API endpoints
- Ready for mobile app integration

## Setup Instructions
1. Activate virtual environment: `venv\Scripts\activate`
2. Install dependencies: `pip install ultralytics opencv-python fastapi uvicorn`
3. Run the application: `python src/main.py`

## Controls
- ESC key to exit the application
- Webcam feed starts automatically
## Testing Pull Request
This is a sample PR for testing.