# Video Description Generator

This project generates audio descriptions for videos by processing them through a 7-stage pipeline:

1. Frame Extraction (OpenCV)
2. Scene Detection (pixel diff)
3. Caption Generation (BLIP model)
4. Text Aggregation (dedup + ordering)
5. Translation (Google Translate)
6. Text-to-Speech (gTTS)
7. Audio Merging (FFmpeg)

## Setup

### Prerequisites
- Python 3.8+
- Node.js 16+
- FFmpeg installed and in PATH

### Backend Setup
```bash
cd backend
python -m venv venv
venv\Scripts\activate  # On Windows
pip install -r requirements.txt
python app.py
```

### Frontend Setup
```bash
cd frontend
npm install
npm run dev
```

Open https://bright-parts-bet-qd7w.loca.lt/ in your browser.

## Usage

1. Upload a video file via the drag-and-drop interface.
2. Select the target language for the audio description.
3. Click "Process Video" to start the pipeline.
4. Monitor progress in real-time.
5. Download the final audio description MP3.

## API Endpoints

- `POST /upload`: Upload video and start processing
- `GET /status/<job_id>`: Check processing status
- `GET /download/<job_id>`: Download result
