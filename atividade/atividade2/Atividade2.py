from unittest import case

import mysql.connector
# FAZER A CONEXÃO COM O BANCO
conexao = mysql.connector.connect(
    host="localhost",
    user="root",
    password='1234',
    database='db_aula_python'
)
# CURSOR -> Usado para fazer os comandos sql
cursor = conexao.cursor()

while True:
    print("Escolha uma opção")
    opcao = int(input("1 | Adicionar aluno\n"
                      "2 | Matricular aluno\n"
                      "3 | Listar todos os alunos\n"
                      "4 | Listar todas as matriculas\n"
                      "5 | Apagar cadastro\n"
                      "6 | Alterar dados do aluno\n"
                      "7 | Sair\n\nSua resposta:"))
    match opcao:
        case 1:
            paramentros_sql = '''
            INSERT INTO alunos (nome, email) VALUES
            (%s, %s);
            '''
            nome_aluno = input("Nome do aluno: ")
            email_aluno = input("Email do aluno: ")
            valores_aluno = (nome_aluno, email_aluno)

            try:
                cursor.execute(paramentros_sql, valores_aluno)
                conexao.commit()  #responsável por enviar a informação para o banco de dados
                print("Aluno cadastrado com sucesso!")
            except mysql.connector.Error as error:
                conexao.rollback()
                print("Erro ao inserir aluno\nTipo do erro: ", error)
        case 2:
            try:
                sql_matricula = """ 
                     INSERT INTO matricula(aluno_id, curso, data_matricula) VALUES 
                     (%s, %s, %s)
                     """

                id_aluno = input("id do aluno: ")
                curso_aluno = input("Curso do aluno: ")
                data_aluno = input("Data de matrícula: ")
                matricula_aluno = (id_aluno, curso_aluno, data_aluno)

                cursor.execute(sql_matricula, matricula_aluno)
                conexao.commit()
            except ValueError:
                conexao.rollback()
            except mysql.connector.Error as error:
                conexao.rollback()
                print("Erro inesperado: ", error)

        case  3:
            cursor.execute("SELECT * FROM alunos")  # executar um comado no servidor MySQL
            dados = cursor.fetchall()  # puxar esses dados e armazenar na variável

            for alunos in dados:
                print(alunos)
        case 4:
            cursor.execute("SELECT * FROM matricula")  # executar um comado no servidor MySQL
            dados = cursor.fetchall()  # puxar esses dados e armazenar na variável

            for alunos in dados:
                print(alunos)
        case 5:
            try:
                apagar_matricula_sql = "DELETE FROM matricula WHERE aluno_id = %s"
                apagar_aluno_sql = "DELETE FROM alunos WHERE id = %s"

                aluno_id = int(input("Id do aluno: "))
                cursor.execute(apagar_matricula_sql, (aluno_id,))
                cursor.execute(apagar_matricula_sql, (aluno_id,))
                conexao.commit()
            except ValueError:
                conexao.rollback()
                print("Digite o ID correspondente ao aluno")
            except mysql.connector.Error as error:
                conexao.rollback()
                print("Erro inesperado: ", error)
        case 6:
            try:
                aluno_id = int(input("Id do aluno: "))
                novo_nome = input("Nome do aluno: ")
                novo_email = input("Email do aluno: ")

                cursor.execute("UPDATE alunos SET nome = %s, email = %s WHERE id = %s;",
                               (novo_nome, novo_email, aluno_id)
                )
            except ValueError:
                conexao.rollback()
                print("Digite o ID correspondente ao aluno")
            except mysql.connector.Error as error:
                conexao.rollback()
                print("Erro inesperado: ", error)

        case 7:
            cursor.execute("""
            -- CONSULTA DE DADOS DE MAIS DE UMA TABELA
            SELECT a.nome, m.curso, m.data_matricula
            FROM matricula m
            JOIN alunos a ON m.aluno_id = a.id;
            """) # executar um comado no servidor MySQL
            dados = cursor.fetchall() # puxar esses dados e armazenar na variável

            for nome, curso, data in dados:
                print(f"Nome: {nome}, Curso: {curso}, Data: {data}")
            conexao.close()
            break
        case _:
           print("Opção não inclusa\n")
