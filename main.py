from create import create
from delete import delete
from insert import insert
from media_salarial import media_salarial
from select_completo import select_completo
from select_id import select_id
from update import update

print(f"1 - Listar empregados\n",
    f"2 - Buscar empregado\n",
    f"3 - Inserir empregado\n",
    f"4 - Atualizar salário\n",
    f"5 - Deletar empregado\n",
    f"6 - Média salarial por departamento\n",
    f"7 - Criar tabela\n"
    f"8 - Sair\n\n")

num = int(input("Qual função você deseja executar? "))

match num:
    case 1:
        select_completo()
    case 2:
        select_id()
    case 3:
        insert()
    case 4:
        update()
    case 5:
        delete()
    case 6:
        media_salarial()
    case 7:
        create()
    case 8:
        print("Sair")
    case _:
        print("Opção Inválida")