from db import conectar

def insert():
    conn = conectar()

    cursor = conn.cursor()

    deptId = int(input("Insira o id do departamento: "))
    nome = input("Insira o seu nome: ")
    salario = int(input("Salário: "))

    cursor.execute(""" INSERT INTO empregado (deptId, nome, salary)
                VALUES (%s, %s, %s)
                """, (deptId, nome, salario))

    conn.commit()
    #id = cursor.lastrowid

    cursor.execute(""" SELECT *
                FROM empregado
                WHERE deptId = %s AND nome = %s AND salary = %s  """, (deptId, nome, salario))

    empregado = cursor.fetchall()

    if not empregado:
        print(f"Empregado não cadastrado")
    else:
        for empregado in empregado:
            id, nome, deptId, salary = empregado
            print(f"O empregado {nome} de id {id} and deptId {deptId} recebe {salary} foi cadastrado")

    cursor.close()
    conn.close()