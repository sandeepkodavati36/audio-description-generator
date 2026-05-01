from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
import os
import uuid
import threading
from werkzeug.utils import secure_filename

from pipeline.frame_extractor import extract_frames
from pipeline.scene_detector import detect_scenes
from pipeline.caption_generator import CaptionGenerator
from pipeline.text_aggregator import aggregate_text
from pipeline.translator import TranslatorEngine
from pipeline.tts_engine import generate_speech
from pipeline.audio_merger import merge_audio_video

app = Flask(__name__)
CORS(app)

UPLOAD_FOLDER = 'uploads'
OUTPUT_FOLDER = 'outputs'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['OUTPUT_FOLDER'] = OUTPUT_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

jobs = {}  # job_id: {'status': 'pending|processing|completed|error', 'progress': 0-7, 'result': {}}

caption_gen = CaptionGenerator()
translator = TranslatorEngine()

LANGUAGES = {
    'en': 'English',
    'hi': 'Hindi',
    'te': 'Telugu',
    'ta': 'Tamil',
    'kn': 'Kannada',
    'ml': 'Malayalam',
    'bn': 'Bengali',
    'mr': 'Marathi',
    'es': 'Spanish',
    'fr': 'French'
}

def process_video(job_id, video_path, language):
    try:
        jobs[job_id]['status'] = 'processing'
        
        # Stage 1: Frame Extraction
        jobs[job_id]['progress'] = 1
        frame_dir = os.path.join(OUTPUT_FOLDER, f"{job_id}_frames")
        extracted_count, fps = extract_frames(video_path, frame_dir)
        
        # Stage 2: Scene Detection
        jobs[job_id]['progress'] = 2
        scene_changes = detect_scenes(frame_dir)
        
        # Stage 3: Caption Generation
        jobs[job_id]['progress'] = 3
        captions = caption_gen.generate_captions_batch(frame_dir)
        
        # Stage 4: Text Aggregation
        jobs[job_id]['progress'] = 4
        descriptions = aggregate_text(captions, scene_changes)
        english_text = ' '.join(descriptions)
        
        # Stage 5: Translation
        jobs[job_id]['progress'] = 5
        translated_text = translator.translate_text(english_text, language)
        
        # Stage 6: TTS
        jobs[job_id]['progress'] = 6
        audio_path = os.path.join(OUTPUT_FOLDER, f"{job_id}_narration.mp3")
        generate_speech(translated_text, language, audio_path)

        if not os.path.exists(audio_path) or os.path.getsize(audio_path) == 0:
            fallback_audio_path = os.path.join(OUTPUT_FOLDER, f"{job_id}_narration_en.mp3")
            generate_speech(translated_text, 'en', fallback_audio_path)
            if not os.path.exists(fallback_audio_path) or os.path.getsize(fallback_audio_path) == 0:
                raise ValueError('TTS audio generation failed')
            audio_path = fallback_audio_path
        
        # Stage 7: Audio Merging
        jobs[job_id]['progress'] = 7
        final_video_path = os.path.join(OUTPUT_FOLDER, f"{job_id}_final.mp4")
        merge_audio_video(video_path, audio_path, final_video_path)

        language_name = LANGUAGES.get(language, language)
        output_filename = os.path.basename(final_video_path)

        jobs[job_id]['description_en'] = english_text
        jobs[job_id]['description_translated'] = translated_text
        jobs[job_id]['output_file'] = output_filename
        jobs[job_id]['language'] = language_name
        jobs[job_id]['status'] = 'done'
        jobs[job_id]['progress'] = 100
        jobs[job_id]['video_filename'] = output_filename
        jobs[job_id]['result'] = {
            'description_en': english_text,
            'description_translated': translated_text,
            'language': language_name,
            'output_file': output_filename,
            'video_filename': output_filename,
            'english_description': english_text,
            'translated_description': translated_text
        }

    except Exception as e:
        jobs[job_id]['status'] = 'error'
        jobs[job_id]['error'] = str(e)

@app.route('/api/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok'})

@app.route('/api/languages', methods=['GET'])
def get_languages():
    return jsonify(LANGUAGES)

@app.route('/api/upload', methods=['POST'])
def upload_video():
    if 'video' not in request.files:
        return jsonify({'error': 'No video file'}), 400
    
    file = request.files['video']
    language = request.form.get('language', 'en')
    
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400
    
    job_id = str(uuid.uuid4())
    filename = secure_filename(file.filename)
    video_path = os.path.join(app.config['UPLOAD_FOLDER'], f"{job_id}_{filename}")
    file.save(video_path)
    
    jobs[job_id] = {'status': 'pending', 'progress': 0, 'result': {}}
    
    # Start background processing
    thread = threading.Thread(target=process_video, args=(job_id, video_path, language))
    thread.start()
    
    return jsonify({'job_id': job_id})

@app.route('/api/status/<job_id>', methods=['GET'])
def get_status(job_id):
    if job_id not in jobs:
        return jsonify({'error': 'Job not found'}), 404
    
    return jsonify(jobs[job_id])

@app.route('/api/debug/<job_id>')
def debug_job(job_id):
    return jsonify(jobs.get(job_id, {'error': 'not found'}))

@app.route('/api/download/<filename>', methods=['GET'])
def download(filename):
    file_path = os.path.join(OUTPUT_FOLDER, filename)
    if not os.path.exists(file_path):
        return jsonify({'error': 'File not found'}), 404
    
    return send_file(file_path, as_attachment=True)

if __name__ == '__main__':
    app.run(debug=True, port=5000)