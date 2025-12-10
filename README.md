# Tarea 9: Optimización de Audio, Ampliación de Diálogos y Análisis de Escalabilidad

**Proyecto:** Simulador Clínico con IA Generativa (RAG + Voz)  
**Plataforma:** Raspberry Pi 4/5 (Arquitectura ARM64)  
**Estado:** Finalizado / Desplegado

## Descripción del Proyecto

Esta tarea se centra en la optimización y profesionalización del prototipo de simulador clínico para su funcionamiento autónomo en hardware de borde (Edge Computing).

El objetivo principal fue resolver los problemas de latencia y estabilidad detectados en las versiones anteriores al migrar el sistema a una Raspberry Pi, transformando un script monolítico en una arquitectura de microservicios contenerizada.

## Objetivos de la Tarea

1. **Optimizar el Audio:** Mejorar la latencia y naturalidad de la respuesta de voz en tiempo real.
2. **Ampliar los Diálogos:** Incorporar nuevos escenarios clínicos complejos a la base de conocimientos.
3. **Analizar la Escalabilidad:** Reestructurar el software para permitir crecimiento modular y mantenimiento sencillo.

## Arquitectura Técnica

El sistema ha sido refactorizado para utilizar Docker y servicios independientes comunicados vía API REST interna, garantizando que el fallo de un componente no detenga todo el sistema.

### Componentes Principales

| Servicio | Tecnología | Puerto | Función | Optimización Aplicada |
|----------|------------|--------|---------|----------------------|
| Orquestador | n8n (Docker) | 5678 | Gestiona el flujo lógico de la conversación. | Flujo simplificado y asíncrono. |
| Cerebro Vectorial | Qdrant (Docker) | 6333 | Búsqueda semántica de respuestas. | Colección optimizada (vector_size: 384). |
| Embeddings | Ollama (Systemd) | 11434 | Generación de vectores. | Cambio a modelo all-minilm (3x más rápido). |
| Transcripción (STT) | Python/Flask | 8001 | Convierte voz a texto. | Modelo Faster-Whisper base con cuantización INT8. |
| Síntesis (TTS) | Python/Flask | 8002 | Convierte texto a voz. | Modelo Piper Medium con manejo en memoria. |
| Frontend | HTML5/JS | 8000 | Interfaz de usuario para grabación. | Manejo de CORS y Webhook directo. |

## Instalación y Despliegue

Este proyecto está diseñado para ser "Plug & Play" en una Raspberry Pi con sistema operativo basado en Debian (Raspberry Pi OS 64-bit).

### Prerrequisitos

- Docker y Docker Compose instalados.
- Python 3.10+ y venv.
- Ollama instalado localmente.

### Instrucciones de Inicio

El sistema cuenta con scripts de automatización para facilitar la gestión:

1. **Iniciar el sistema:**

```bash
./start.sh
```

Este script levanta los contenedores, inicia los servidores de Python en segundo plano y despliega la interfaz web.

2. **Acceder al simulador:**

Abre tu navegador en: `http://localhost:8000`

3. **Detener el sistema:**

```bash
./stop.sh
```

## Estructura del Repositorio

- **docs/**: Documentación técnica y reportes (Informe PDF).
- **data/**: Datasets JSON con los escenarios clínicos estructurados.
  - `dataset-1.json`: Base de conocimientos completa (5 escenarios).
- **scripts/**: Código fuente de los microservicios.
  - `transcription_server.py`: Microservicio de STT.
  - `tts_server.py`: Microservicio de TTS.
  - `embeddings-mini.py`: Script de ingesta de datos a Qdrant.
- **piper/**: Modelos de voz ONNX optimizados.
- **docker-compose.yml**: Orquestación de contenedores.
- **start.sh / stop.sh**: Scripts de control de ciclo de vida.

## Resultados Obtenidos

- **Latencia:** Reducción del tiempo de respuesta total de >40 segundos a un promedio de 11 segundos.
- **Estabilidad:** Eliminación total de errores de memoria (Core Dumped) gracias a la gestión eficiente de modelos cuantizados.
- **Escenarios:** Implementación exitosa de 5 casos clínicos: Sepsis, Hipoglucemia, PCR, ACV e Insuficiencia Respiratoria.

## Referencias

- **Fuente Bibliográfica:** Plantilla para generar IA 1 (2).pdf (Protocolos clínicos base).
- **Tecnologías:** Ollama, Qdrant, n8n, Piper TTS.