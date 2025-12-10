from flask import Flask, request, send_file
import subprocess
import os
import io

app = Flask(__name__)

# Rutas de despliegue en Raspberry Pi
PIPER_EXECUTABLE = "/home/iadh/proyecto_clinico/piper/piper"
# Modelo optimizado "Medium" para estabilidad en RAM
MODEL_PATH = "/home/iadh/proyecto_clinico/piper/es_ES-sharvard-medium.onnx"
LD_LIBRARY_PATH = "/home/iadh/proyecto_clinico/piper"

@app.route('/generate-speech', methods=['POST'])
def generate_speech():
    data = request.json
    text_to_speak = data.get('text')

    if not text_to_speak:
        return "El texto es requerido", 400

    command = [
        PIPER_EXECUTABLE,
        '--model', MODEL_PATH,
        '--output-file', '-' # Salida a stdout para streaming
    ]
    
    # Inyectar librerías en el entorno de ejecución
    env = os.environ.copy()
    env['LD_LIBRARY_PATH'] = LD_LIBRARY_PATH

    try:
        # Ejecución aislada del proceso
        process = subprocess.run(
            command, 
            input=text_to_speak.encode('utf-8'),
            capture_output=True,
            check=True,
            env=env
        )
        
        # Retorno directo del buffer de audio
        return send_file(
            io.BytesIO(process.stdout),
            mimetype='audio/wav'
        )
    except subprocess.CalledProcessError as e:
        print(f"Error al ejecutar Piper: {e.stderr.decode()}")
        return "Error al generar el audio", 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8002)