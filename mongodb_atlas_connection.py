#!/usr/bin/env python3
"""
Script para conectar a MongoDB Atlas e insertar datos
"""

from pymongo import MongoClient
from datetime import datetime
from dotenv import load_dotenv
import os

def conectar_mongodb_atlas():
    """Conecta a MongoDB Atlas e inserta datos"""
    
    # Cargar variables de entorno desde .env
    load_dotenv()
    
    # Credenciales de MongoDB Atlas desde .env
    mongo_user = os.getenv("MONGO_USER")
    mongo_password = os.getenv("MONGO_PASSWORD")
    mongo_cluster = os.getenv("MONGO_CLUSTER")
    mongo_db = os.getenv("MONGO_DB")
    mongo_collection = os.getenv("MONGO_COLLECTION")
    
    # Construir cadena de conexión
    connection_string = f"mongodb+srv://{mongo_user}:{mongo_password}@{mongo_cluster}/{mongo_db}?retryWrites=true&w=majority"
    
    try:
        print("=" * 50)
        print("       CONEXIÓN A MONGODB ATLAS")
        print("=" * 50)
        
        # Conectar a MongoDB Atlas
        client = MongoClient(connection_string)
        print("✓ Conexión exitosa a MongoDB Atlas")
        
        # Seleccionar base de datos
        db = client[mongo_db]
        print(f"✓ Base de datos seleccionada: {mongo_db}")
        
        # Seleccionar colección
        collection = db[mongo_collection]
        print(f"✓ Colección seleccionada: {mongo_collection}")
        
        # Insertar dato: 19
        dato = {
            "valor": 19,
            "fecha_insercion": datetime.now(),
            "descripcion": "Dato de prueba"
        }
        
        result = collection.insert_one(dato)
        print(f"\n✓ Dato insertado con ID: {result.inserted_id}")
        print(f"✓ Valor insertado: 19")
        
        # Consultar datos insertados
        print("\n--- Datos en colección ---")
        for doc in collection.find():
            print(f"ID: {doc['_id']}, Valor: {doc['valor']}, Fecha: {doc['fecha_insercion']}")
        
        # Contar documentos
        count = collection.count_documents({})
        print(f"\n✓ Total de documentos: {count}")
        
        client.close()
        print("\n✓ Conexión cerrada")
        
        return True
        
    except Exception as e:
        print(f"✗ Error al conectar a MongoDB Atlas: {e}")
        return False

if __name__ == "__main__":
    conectar_mongodb_atlas()
