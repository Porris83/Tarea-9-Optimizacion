from flask import Flask, request, jsonify
from faster_whisper import WhisperModel
import os
import io

# --- Configuración ---
# Ruta desplegada en Raspberry Pi
MODEL_PATH = "/home/iadh/proyecto_clinico/modelos/whisper-base"
UPLOAD_FOLDER = "/home/iadh/proyecto_clinico/writable_data/"

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

print(f"Cargando modelo Whisper desde {MODEL_PATH}...")
# Carga optimizada para Raspberry Pi (INT8)
model = WhisperModel(MODEL_PATH, device="cpu", compute_type="int8")
print("✅ Modelo de Whisper cargado y listo.")

@app.route('/transcribe', methods=['POST'])
def transcribe_audio():
    # Recepción de audio crudo (Raw Body)
    audio_data = request.data
    if not audio_data:
        return jsonify({"error": "No se recibió audio en el cuerpo de la petición"}), 400
    
    # Procesamiento en memoria para evitar I/O de disco lento
    audio_buffer = io.BytesIO(audio_data)
    
    try:
        # beam_size=1 prioriza velocidad de inferencia
        segments, info = model.transcribe(audio_buffer, beam_size=1)
        transcription = "".join([seg.text for seg in segments])
        
        print(f"Audio recibido ({info.language}), transcrito: '{transcription}'")
        return jsonify({"transcription": transcription})
    except Exception as e:
        print(f"!!! ERROR AL TRANSCRIBIR: {e}")
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8001)