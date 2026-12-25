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

## Public demo on Render

The repository can remain private; Render deploys it from your GitHub account, while the
deployed frontend gets its own public URL. To publish the app:

1. Push the project, including `render.yaml`, to GitHub.
2. In Render, create a **Blueprint** and connect this repository.
3. Review the services and confirm the backend's `1c-2g` compute plan before applying.
   Render currently lists this plan at $25/month; check the dashboard for the current price.
4. Wait for both services to finish deploying, then open the frontend's `onrender.com` URL.
   The first backend start downloads the BLIP model and may take a while.
5. Test the API at `<backend-url>/api/health`.

The 2 GB backend may still run out of memory during model loading or video processing. If
that happens, increase its memory plan in Render. Uploaded files and job state are stored
on the service's temporary filesystem/in memory, so they can be lost when the service
restarts. The API is public and currently has no authentication or usage limits; use it
only as a demo until access controls and upload limits are added.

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
