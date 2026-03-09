from db import conectar

def create():
    try:
        conn = conectar()
        cursor = conn.cursor()

        cursor.execute("SHOW TABLES LIKE 'empregado'")
        tabela = cursor.fetchone()

        if tabela:
            print("A tabela já existe")
        else:
            cursor.execute("""CREATE TABLE IF NOT EXISTS empregado (
                id INT AUTO_INCREMENT PRIMARY KEY,
                nome VARCHAR(100),
                deptId INT,
                salary INT
                );"""
            )

            print("Tabela Criada")
    except Exception as e:
        print(e)
    finally:
        if conn:
            cursor.close()
            conn.close()