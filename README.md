# configurar o alembic

# instalar a biblioteca
# pip install sqlalchemy
# pip install alembic

# no terminal inicie o alembic
# pithon -m alembic init alembic

# configurando a conexão com db
# -----------------------------------------

# abra o arquivo alembic.init 
# e proucure a linha com essa informações:
# sqlalchemy. url = sqlalchemy.url = driver://user:pass@localhost/dbname
# altere para:
# sqlalchemy.url = sqlite:///escola.db

# conectando o alembic ao sqlalchemy
# ----------------------------------------------

# abre o arquivo
# alembic/env.py
# Import a Base no arquivo 
# 





# conectando o alembic ao sqlalchemy
# ----------------------------------------------

# python -m alembic revision --autogenerate -m "add coluna descricao"
# depois de rodar o comando

# para executar as alterações no banco rode o comando:
# python -m alembic upgrade head