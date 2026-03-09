from db import conectar

def select_completo():
    conn = conectar()

    cursor = conn.cursor()

    cursor.execute(""" SELECT * FROM empregado """)

    empregados = cursor.fetchall()

    if not empregados:
        print("Esta empresa não possui empregados")
    else:
        for empregado in empregados:
            id, nome, deptId, salary = empregado
            print(f"O empregado {nome} de id {id} and deptId {deptId} recebe {salary}")

    cursor.close()
    conn.close()