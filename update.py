from db import conectar

def update():
    conn = conectar()

    cursor = conn.cursor()

    id = int(input("Informe seu id para atualização de salário: "))

    cursor.execute(""" SELECT *
                FROM empregado
                WHERE id = %s """,(id,))

    empregados = cursor.fetchall()

    if empregados:
        print("Empregado encontrado!")
        salario = int(input("Novo salário: "))

        cursor.execute(""" UPDATE empregado
                    SET salary = %s
                    WHERE id = %s""", (salario, id))
        
        conn.commit()

        cursor.execute(""" SELECT *
                FROM empregado
                WHERE id = %s """,(id,))
        
        empregado = cursor.fetchone()
        
        id, nome, deptId, salary = empregado
        print(f"O empregado {nome} de id {id} and deptId {deptId} recebe a partir do mês que vem R$ {salary}")

    else:
        print("Não foi possível atualizar")

    cursor.close()
    conn.close()