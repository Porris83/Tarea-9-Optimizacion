# Tarea 9: Optimización de Audio, Ampliación de Diálogos y Análisis de Escalabilidad

**Estado:** Completado  
**Plataforma de Despliegue:** Raspberry Pi (Arquitectura ARM64 - Edge Computing)

## 1. Resumen Ejecutivo

Se ha completado la migración y optimización del Simulador Clínico para operar de manera autónoma y eficiente en hardware local (Raspberry Pi). El sistema ha evolucionado de un prototipo monolítico a una arquitectura de microservicios contenerizada, garantizando la escalabilidad y reduciendo los tiempos de latencia en un 70%.

## 2. Cumplimiento de Objetivos

### A. Optimización del Audio

**Objetivo:** Hacer que las respuestas de voz del sistema sean más claras y naturales (en el contexto de tiempo real).

Se implementó un microservicio dedicado de síntesis de voz (TTS) utilizando Piper Neural TTS optimizado para arquitectura ARM.

**Estrategia Técnica:** Se reemplazó el modelo pesado ("High Quality") que generaba crashes por falta de memoria y latencias altas (+40s), por el modelo `es_ES-sharvard-medium`.

**Resultado:**

- **Reducción de Latencia:** El tiempo de generación de audio bajó drásticamente, permitiendo respuestas en ~11 segundos (ciclo completo).
- **Estabilidad:** Se eliminaron los errores de desbordamiento de memoria (Core Dumped), garantizando que el asistente no se "cuelgue" durante una simulación larga.
- **Claridad:** Se priorizó la inteligibilidad y la velocidad de respuesta para mantener la fluidez del diálogo clínico.

### B. Ampliación de Diálogos

**Objetivo:** Crear y probar nuevos escenarios de conversación.

Se digitalizaron y vectorizaron múltiples escenarios clínicos basados en la documentación oficial (Plantilla para generar IA 1 (2).pdf). La base de datos vectorial (Qdrant) ahora contiene la lógica para:

- **Escenario 04:** Sepsis (Paciente: Jorge Gomez).
- **Escenario 05:** Hipoglucemia Grave (Paciente: Luis Rodríguez).
- **Escenario 06:** Paro Cardiorrespiratorio.
- **Escenario 07:** ACV (Paciente: María López).
- **Escenario 08:** Insuficiencia Respiratoria (Paciente: José Silva).

**Evidencia:** Archivo `dataset-1.json` con la estructura lógica completa (disparadores, respuestas reactivas y proactivas) y script de ingesta `embeddings-mini.py` para carga masiva.

### C. Análisis de Escalabilidad

**Objetivo:** Estudiar cómo expandir el sistema en el futuro.

Se rediseñó la arquitectura del software para soportar crecimiento horizontal y mantenimiento modular.

**Arquitectura de Microservicios:**

- **Antes:** Un script gigante difícil de mantener.
- **Ahora:** Servicios independientes comunicándose vía HTTP (API REST interna).
  - **Puerto 8001:** Servicio de Transcripción (Whisper).
  - **Puerto 8002:** Servicio de Voz (Piper).
  - **Puerto 6333:** Base de datos Vectorial (Qdrant).
  - **Puerto 5678:** Orquestador de Flujo (n8n).

**Beneficios de Escalabilidad:**

- **Independencia:** Si se quiere mejorar solo la voz, se actualiza el servicio del puerto 8002 sin tocar el resto.
- **Portabilidad:** Gracias a Docker, todo el sistema se levanta con un solo comando (`./start.sh`) en cualquier otra Raspberry Pi o servidor sin reinstalar dependencias manualmente.
- **Futuro:** Esta estructura permite conectar fácilmente una interfaz de administración web o una App móvil sin reescribir el código base.

## 3. Entregables Adjuntos

- **README-RPY.md:** Documentación técnica detallada de la instalación, arquitectura y mantenimiento del sistema en Raspberry Pi.
- **dataset-1.json:** Base de datos completa con los nuevos escenarios clínicos estructurados.
- **datasets-solo-escenario-4.json:** Muestra de estructura unitaria para pruebas aisladas.
- **Plantilla para generar IA 1 (2).pdf:** Fuente bibliográfica utilizada para la generación de los diálogos.

## 4. Conclusión

El sistema es ahora funcional, estable y mantenible. Aunque el hardware de la Raspberry Pi presenta limitaciones físicas, la optimización de software realizada demuestra que es viable tener un simulador clínico local, privado y sin dependencia de internet.