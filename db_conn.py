import mysql.connector
from mysql.connector import Error

CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '',
    'database': 'aula_flask',
    'charset': 'utf8mb4'
}

try:
    conn = mysql.connector.connect(**CONFIG)
    cursor = conn.cursor()
    
    print('Conexão realizada com sucesso!')

   cursor.execute('''
CREATE TABLE IF NOT EXISTS usuarios (
    id_usuario BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(255) NOT NULL,
    email VARCHAR(255) NOT NULL,
    senha VARCHAR(255) NOT NULL,
    criado_em DATETIME DEFAULT CURRENT_TIMESTAMP
);
''')

    conn.commit()
    print('Criação da tabela "USUARIOS" realizada com sucesso')
    cursor.execute('SELECT CONUT(id_usuario)FROM usuarios')
    print(cursor.fetchone()[0])


except Error as e:
    print(f"Erro ao conectar ao MySQL: {e}")

finally:
    # finally SEMPRE executa — garante que a conexão seja fechada mesmo com erro
    if 'cursor' in locals() and cursor:
        cursor.close()
    if 'conn' in locals() and conn.is_connected():
        conn.close()
    print('🔌 Conexão encerrada.')