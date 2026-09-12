from pymongo import MongoClient

def conectar_mongodb():
    """Conecta a MongoDB local"""
    
    try:
        client = MongoClient('mongodb://localhost:27017/')
        return client
        
    except Exception as e:
        print(f"Error al conectar a MongoDB: {e}")
        return None

if __name__ == "__main__":
    client = conectar_mongodb()
    if client:
        print("Conexión exitosa a MongoDB")
        client.close()
