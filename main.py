from models import Session, Curso, Aluno


# criar as funções de crud
# cadastrar curso.

def cadastrar_curso():
    with Session() as session:
        try:
            nome_cursos = input("Digite o nome do curso:").capitalize
            carga_horaria = int(input("Digite a carga horária do curso:"))
            descricao = input("Digite a descrição do curso:").capitalize()
            curso = Curso(nome=nome_cursos, carga_horaria=carga_horaria, descricao=descricao)
            session.add(curso)
            session.commit()
            print(f"Curso criado com sucesso!")  

        except Exception as erro:
            session.rollback()
            print (f"Ocorreu um erro: {erro}")

#cadastrar_curso()

# Cadastrar um aluno no curso.
def cadastrar_aluno():
    with Session() as session:
        try:
            nome_aluno = input("Digite o nome do aluno:").capitalize()
            idade = int(input("Digite a idade do aluno:"))
            curso_id = int(input("Digite o ID do curso:"))

            aluno = Aluno(nome=nome_aluno, idade=idade, curso_id=curso_id)
            session.add(aluno)
            session.commit()
            print(f"Aluno cadastrado com sucesso!")

        except Exception as erro:
            session.rollback()
            print (f"Ocorreu um erro: {erro}")

cadastrar_aluno()
