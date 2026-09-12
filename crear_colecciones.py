#!/usr/bin/env python3
"""
Script para crear colecciones en MongoDB para el sistema médico
"""

from pymongo import MongoClient

def crear_colecciones():
    """Crea todas las colecciones necesarias para el sistema"""
    
    try:
        client = MongoClient('mongodb://localhost:27017/')
        db = client['sistema_medico']
        
        print("=" * 50)
        print("       CREANDO COLECCIONES EN MONGODB")
        print("=" * 50)
        
        # Lista de colecciones a crear
        colecciones = [
            'pacientes',
            'diagnosticos',
            'dispositivos',
            'alumnos',
            'examenes'
        ]
        
        for nombre_coleccion in colecciones:
            try:
                # Crear colección explícitamente
                db.create_collection(nombre_coleccion)
                print(f"✓ Colección creada: {nombre_coleccion}")
            except Exception as e:
                # Si ya existe, mostrar mensaje
                if "already exists" in str(e):
                    print(f"○ Colección ya existe: {nombre_coleccion}")
                else:
                    print(f"✗ Error creando {nombre_coleccion}: {e}")
        
        # Mostrar colecciones finales
        print("\n--- Colecciones en base de datos ---")
        for coleccion in db.list_collection_names():
            print(f"- {coleccion}")
        
        client.close()
        print("\n✓ Proceso completado")
        
    except Exception as e:
        print(f"✗ Error: {e}")

if __name__ == "__main__":
    crear_colecciones()
