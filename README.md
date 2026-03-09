# Python MySQL CRUD
Projeto em Python que implementa um sistema CRUD de empregados utilizando MySQL.

## Funcionalidades

- Criar tabela de empregados
- Listar empregados
- Buscar empregado por ID
- Inserir empregado
- Atualizar salário
- Deletar empregado
- Calcular média salarial por departamento

## Tecnologias utilizadas

- Python
- MySQL
- python-dotenv

## Configuração

Crie um arquivo `.env` com as seguintes variáveis:

DB_HOST=localhost  
DB_USER=seu_usuario  
DB_PASSWORD=sua_senha  
DB_NAME=enterprise  

## Como executar

1. Instale as dependências <br>
pip install -r requirements.txt

2. Execute o sistema <br>
python main.py


## Estrutura do projeto

- main.py
- create.py
- insert.py
- select_completo.py
- select_id.py
- update.py
- delete.py
- media_salarial.py
- db.py