import mysql.connector
import os

def init_database():
    """Script para inicializar o banco de dados MySQL"""
    
    config = {
        'host': os.environ.get('DB_HOST', 'localhost'),
        'user': os.environ.get('DB_USER', 'root'),
        'password': os.environ.get('DB_PASSWORD', ''),
        'port': int(os.environ.get('DB_PORT', 3306))
    }
    
    try:
        # Conectar ao MySQL
        connection = mysql.connector.connect(**config)
        cursor = connection.cursor()
        
        # Criar banco de dados se não existir
        cursor.execute("CREATE DATABASE IF NOT EXISTS animal_quiz_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci")
        
        # Criar usuário dedicado
        cursor.execute("CREATE USER IF NOT EXISTS 'quiz_user'@'%' IDENTIFIED BY 'quiz_password'")
        cursor.execute("GRANT ALL PRIVILEGES ON animal_quiz_db.* TO 'quiz_user'@'%'")
        cursor.execute("FLUSH PRIVILEGES")
        
        print("Banco de dados inicializado com sucesso!")
        
    except Exception as e:
        print(f"Erro ao inicializar banco de dados: {e}")
    finally:
        if connection:
            connection.close()

if __name__ == '__main__':
    init_database()