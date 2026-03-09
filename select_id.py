from db import conectar

def select_id():
    conn = conectar()

    cursor = conn.cursor()

    def selectId():
        try:
            id = int(input("Digite o id do empregado: "))
            return id
        except Exception as e:
            print("Digite um número válido")
            return selectId()

    id = selectId()

    cursor.execute(""" SELECT *
                FROM empregado
                WHERE ID = %s """, (id,))

    empregado = cursor.fetchall()

    if not empregado:
        print(f"Esta empresa não possui empregado com id={id}")
    else:
        for empregado in empregado:
            id, nome, deptId, salary = empregado
            print(f"O empregado {nome} de id {id} and deptId {deptId} recebe {salary}")

    cursor.close()
    conn.close()