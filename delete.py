from db import conectar

def delete():
    conn = conectar()

    cursor = conn.cursor()

    id = int(input("Informe seu id para delete: "))
        
    cursor.execute(""" DELETE
                FROM empregado
                WHERE id = %s """,(id,))

    conn.commit()

    if cursor.rowcount > 0:
        print("Empregado deletado")
    else:
        print("Empregado não encontrado")

    cursor.close()
    conn.close()