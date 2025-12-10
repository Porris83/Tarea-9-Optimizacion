# Asistente Clínico RAG + Voz (Optimizado para Raspberry Pi)

Este proyecto implementa un asistente virtual médico que escucha preguntas por voz, busca información en una base de datos vectorial (RAG) y responde con voz sintética.

Está diseñado específicamente para correr en hardware ARM64 (Raspberry Pi 4/5) utilizando una arquitectura de microservicios para maximizar la estabilidad y el rendimiento.

## Arquitectura del Sistema

El sistema funciona con varios componentes trabajando en paralelo:

- **Frontend (Puerto 8000)**: Interfaz web simple (.html) para grabar audio.
- **Orquestador (n8n - Puerto 5678)**: Gestiona el flujo lógico (recibe audio -> manda transcribir -> busca en vector DB -> manda generar voz -> responde). Corre en Docker.
- **Cerebro Vectorial (Qdrant - Puerto 6333)**: Base de datos que almacena los escenarios clínicos. Corre en Docker.
- **IA de Embeddings (Ollama - Puerto 11434)**: Genera los vectores numéricos. Corre como servicio nativo (systemd).
- **Microservicio de Transcripción (Puerto 8001)**: Script de Python con Faster-Whisper optimizado.
- **Microservicio de Voz/TTS (Puerto 8002)**: Script de Python con Piper optimizado.

## Guía de Uso Diario

### Encender todo el sistema

Solo necesitas ejecutar un script. Este levantará Docker, Ollama y los servidores de Python en segundo plano.

```bash
cd ~/proyecto_clinico
./start.sh
```

Una vez que veas el mensaje "¡SISTEMA COMPLETAMENTE OPERATIVO!":

1. Abre el navegador en tu PC o móvil conectado a la misma red.
2. Ve a: `http://<IP-RASPBERRY>:8000`

### Apagar todo el sistema

Para detener todos los servicios y liberar memoria:

```bash
cd ~/proyecto_clinico
./stop.sh
```

## Optimizaciones Realizadas (Modo "Turbo")

Para que el sistema responda en ~10 segundos (en lugar de 40+), se aplicaron estos cambios:

- **Modelo de Embeddings**: Se reemplazó `e5-large` (lento) por `all-minilm` (rápido).
  - Requiere dimensión de vector: **384**.

- **Transcripción (Whisper)**:
  - Modelo: `base` (en lugar de medium/large).
  - Cuantización: `int8` (para usar menos RAM).
  - Parámetro: `beam_size=1` (prioriza velocidad sobre análisis profundo).

- **Síntesis de Voz (Piper)**:
  - Modelo: `es_ES-sharvard-medium` (o tux-medium). Los modelos "High" consumen demasiada RAM y causan crashes.

## Estructura de Archivos Clave

```
~/proyecto_clinico/
├── start.sh                      # Script maestro de inicio
├── stop.sh                       # Script maestro de apagado
├── docker-compose.yml            # Configuración de n8n y Qdrant
├── requirements_final.txt        # Librerías de Python necesarias
├── scripts/
│   ├── transcription_server.py   # Servidor Flask para Whisper (Puerto 8001)
│   ├── tts_server.py             # Servidor Flask para Piper (Puerto 8002)
│   └── embeddings-mini.py        # Script para cargar los datos a Qdrant
├── piper/                        # Contiene el ejecutable de Piper y los modelos .onnx
├── modelos/                      # Archivos del modelo Whisper Base
└── writable_data/                # Carpeta temporal para audios en tránsito
```

## Mantenimiento y Configuración

### 1. Si quieres cambiar los datos clínicos

Edita tu archivo JSON de datos en `data/dataset-1.json`.

Ejecuta el script de carga (con los servicios encendidos):

```bash
source venv/bin/activate
python3 scripts/embeddings-mini.py
```

### 2. Si necesitas entrar a n8n

Dirección: `http://localhost:5678`

Si n8n no conecta con los servicios de Python, verifica que la IP en los nodos HTTP Request sea `172.17.0.1` (esta es la IP del host vista desde Docker).

### 3. Instalación de dependencias (si migras a otra Pi)

Recuerda que `torch` en ARM64 requiere una instalación especial antes que el resto:

```bash
python3 -m venv venv
source venv/bin/activate
pip install torch --extra-index-url https://download.pytorch.org/whl/cpu
pip install -r requirements_final.txt
```

## Solución de Problemas Comunes

- **Error "Permission denied" en Piper**: Asegúrate de que la estructura de carpetas no sea `piper/piper/piper`. El ejecutable debe estar en `~/proyecto_clinico/piper/piper`.

- **Error "Ort::Exception" o "Core Dumped"**: Te has quedado sin memoria RAM. Cambia el modelo de voz a uno "Medium" o "Low".

- **n8n no guarda el flujo**: Asegúrate de hacer clic en "Save" en la interfaz web después de importar.

- **CORS Error en el navegador**: Verifica que `docker-compose.yml` tenga la línea `WEBHOOK_CORS_ORIGIN_WHITELIST=*`.