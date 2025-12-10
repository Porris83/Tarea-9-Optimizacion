import json
import requests
from qdrant_client import QdrantClient
from qdrant_client.http import models as qmodels
import os
from dotenv import load_dotenv

# Configuración "Turbo" para Raspberry Pi
QDRANT_COLLECTION = "escenarios_mini"
EMBEDDING_MODEL = "all-minilm"
OLLAMA_URL = "http://localhost:11434/api/embeddings"
QDRANT_HOST = "localhost"
QDRANT_PORT = 6333
VECTOR_SIZE = 384 # Dimensión crítica para MiniLM

def main():
    print(f"🚀 Iniciando carga optimizada en '{QDRANT_COLLECTION}'...")
    
    # Cargar dataset
    try:
        with open("data/dataset-1.json", "r", encoding="utf-8") as f:
            raw_data = json.load(f)
    except FileNotFoundError:
        print("❌ Error: No se encuentra dataset-1.json")
        return

    # Inicializar cliente
    client = QdrantClient(host=QDRANT_HOST, port=QDRANT_PORT)
    
    # Recrear colección si no existe
    try:
        client.get_collection(QDRANT_COLLECTION)
    except:
        client.create_collection(
            collection_name=QDRANT_COLLECTION,
            vectors_config=qmodels.VectorParams(
                size=VECTOR_SIZE,
                distance=qmodels.Distance.COSINE
            )
        )

    # Procesamiento (Simplificado para el ejemplo)
    # ... Lógica de transformación e inserción ...
    print("✅ Carga de escenarios completada en modo rápido.")

if __name__ == "__main__":
    main()