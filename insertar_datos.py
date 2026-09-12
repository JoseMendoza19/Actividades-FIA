#!/usr/bin/env python3
"""
Script para insertar datos en MongoDB local
"""

from pymongo import MongoClient
from datetime import datetime

def insertar_datos():
    """Inserta datos en colecciones de MongoDB local"""
    
    try:
        # Conectar a MongoDB local
        client = MongoClient('mongodb://172.28.134.17:27017/')
        print("✓ Conexión exitosa a MongoDB local")
        
        # Insertar en nueva_base_datos
        db = client['nueva_base_datos']
        collection = db['mi_coleccion']
        
        # Insertar un documento
        documento = {
            "nombre": "María García",
            "edad": 28,
            "ciudad": "México",
            "fecha_registro": datetime.now()
        }
        
        result = collection.insert_one(documento)
        print(f"✓ Documento insertado en mi_coleccion con ID: {result.inserted_id}")
        
        # Insertar múltiples documentos
        documentos = [
            {"nombre": "Juan", "edad": 30, "ciudad": "Guadalajara"},
            {"nombre": "Ana", "edad": 25, "ciudad": "Monterrey"},
            {"nombre": "Pedro", "edad": 35, "ciudad": "Puebla"}
        ]
        
        results = collection.insert_many(documentos)
        print(f"✓ {len(results.inserted_ids)} documentos insertados en mi_coleccion")
        
        # Insertar en sistema_medico
        db_medico = client['sistema_medico']
        pacientes = db_medico['pacientes']
        
        paciente = {
            "nombre": "Carlos López",
            "edad": 42,
            "sintomas": {
                "fiebre": True,
                "tos": True,
                "dolor_garganta": False
            },
            "fecha_registro": datetime.now()
        }
        
        result_paciente = pacientes.insert_one(paciente)
        print(f"✓ Paciente insertado con ID: {result_paciente.inserted_id}")
        
        # Ver datos insertados
        print("\n--- Datos en mi_coleccion ---")
        for doc in collection.find():
            print(f"Nombre: {doc.get('nombre')}, Edad: {doc.get('edad')}")
        
        print("\n--- Datos en pacientes ---")
        for doc in pacientes.find():
            print(f"Nombre: {doc.get('nombre')}, Edad: {doc.get('edad')}")
        
        client.close()
        print("\n✓ Conexión cerrada")
        
    except Exception as e:
        print(f"✗ Error: {e}")

if __name__ == "__main__":
    insertar_datos()
