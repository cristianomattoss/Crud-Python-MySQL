from db import conectar

def media_salarial():
    conn = conectar()

    cursor = conn.cursor()

    cursor.execute(""" SELECT deptId, AVG(salary) AS media_salario
                FROM empregado
                GROUP BY deptId""")

    departamentos = cursor.fetchall()

    if not departamentos:
        print("Esta empresa não possui empregados")
    else:
        for departamento in departamentos:
            deptId, media_salario = departamento
            print(f"Departamento {deptId} média salarial: {media_salario:.2f}")

    cursor.close()
    conn.close()