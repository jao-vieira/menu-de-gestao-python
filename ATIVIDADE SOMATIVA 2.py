import json
#Função para mostrar o menu principal
def mostrar_menu_principal():
    print(''' *-- [Menu De Gestão] --* \n 
    [1] - Estudantes
    [2] - Professores
    [3] - Disciplinas
    [4] - Turmas
    [5] - Matrículas
    [6] - Sair''')

    return input("Digite a opção desejada: ")
#Funções para mostrar menu, incluir, listar, atualizar, excluir dados dos estudantes.
def menu_alunos():
    print('''--- [Gestão de Alunos] --- \n
    [A] - Incluir
    [B] - Listar
    [C] - Atualizar
    [D] - Excluir
    [E] - Voltar a Aba Principal''')

def incluir_aluno():
    id_aluno = int(input("Digite o ID do aluno: "))
    incluir_a = input("Incluir Aluno: ")
    cpf_a = input("CPF: ")

    estudante = {
        "Aluno": incluir_a,
        "CPF": cpf_a,
        "ID": id_aluno,
    }
    alunos = ler_arquivo("Dados-dos-Estudantes.json")
    alunos.append(estudante)
    salvar_arquivo(alunos, "Dados-dos-Estudantes.json")
    print("Aluno {} incluido".format(incluir_a))

def listar_alunos():
    alunos = ler_arquivo("Dados-dos-Estudantes.json")
    if not alunos:  # Informa a mensagem caso não aja nenhum aluno cadastrado.
        print("--- [NENHUM ALUNO CADASTRADO] ---\n")
    else:
        print(alunos)

def atualizar_aluno():
    alunos = ler_arquivo("Dados-dos-Estudantes.json")
    id_alunos_atualizar = int(input("Digite o ID do aluno: "))
    for aluno in alunos:
        if aluno["ID"] == id_alunos_atualizar:
            atualizar_nome = input("Digite o novo nome do aluno: ")
            atualizar_cpf = (input("Digite o novo CPF do aluno: "))

            aluno["Aluno"] = atualizar_nome
            aluno["CPF"] = atualizar_cpf
            salvar_arquivo(alunos, "Dados-dos-Estudantes.json")
            print(f"Aluno {id_alunos_atualizar} foi atualizado com sucesso. ")
            break

def excluir_aluno():
    alunos = ler_arquivo("Dados-dos-Estudantes.json")
    excluir_a = int(input("Digite o ID do aluno que deseja excluir: "))
    for dic_a in alunos:
        if dic_a["ID"] == excluir_a:
            alunos.remove(dic_a)
            salvar_arquivo(alunos, "Dados-dos-Estudantes.json")
            print("ID {} excluido".format(excluir_a))

def salvar_arquivo(lista_de_dados, arquivos):
    with open(arquivos, "w") as f:
        json.dump(lista_de_dados, f)

def ler_arquivo(arquivo):
    try:
        with open(arquivo, "r") as f:
            lista_de_dados = json.load(f)

            return lista_de_dados
    except FileNotFoundError:
        return []
#Funções para mostrar menu, incluir, listar, atualizar, excluir dados dos Professores.
def menu_professores():
    print('''--- [Gestão de Professores] --- \n
    [A] - Incluir
    [B] - Listar
    [C] - Atualizar
    [D] - Excluir
    [E] - Voltar a Aba Principal''')


def incluir_professores():
    id_professor = int(input("Digite o ID do Professor: "))
    incluir_p = input("Incluir Professor: ")
    cpf_p = input("CPF: ")

    professor= {
        "Professor": incluir_p,
        "CPF": cpf_p,
        "ID": id_professor,
    }
    professores = ler_arquivo("Dados-dos-Professores.json")
    professores.append(professor)
    salvar_arquivo(professores, "Dados-dos-Professores.json")
    print("Professor {} incluido".format(incluir_p))

def listar_professores():
    professores = ler_arquivo("Dados-dos-Professores.json")
    if not professores:  # Informa a mensagem caso não aja nenhum professor cadastrado.
        print("--- [NENHUM PROFESSOR CADASTRADO] ---\n")
    else:
        print(professores)

def atualizar_professores():
    professores = ler_arquivo("Dados-dos-Professores.json")
    id_professor_atualizar = int(input("Digite o ID do Professor: "))
    for professor in professores:
        if professor["ID"] == id_professor_atualizar:
            atualizar_nome = input("Digite o novo nome do Professor: ")
            atualizar_cpf = (input("Digite o novo CPF do Professor: "))

            professor["Professor"] = atualizar_nome
            professor["CPF"] = atualizar_cpf
            salvar_arquivo(professores, "Dados-dos-Professores.json")
            print(f"Professor {id_professor_atualizar} foi atualizado com sucesso. ")
            break

def excluir_professores():
    professores = ler_arquivo("Dados-dos-Professores.json")
    excluir_p = int(input("Digite o ID do Professor que deseja excluir: "))
    for dic_p in professores:
        if dic_p["ID"] == excluir_p:
            professores.remove(dic_p)
            salvar_arquivo(professores, "Dados-dos-Professores.json")
            print("ID {} excluido".format(excluir_p))
#Funções para mostrar menu, incluir, listar, atualizar, excluir dados das Disciplinas.
def menu_disciplinas():
    print('''--- [Gestão de Disciplinas] --- \n
    [A] - Incluir
    [B] - Listar
    [C] - Atualizar
    [D] - Excluir
    [E] - Voltar a Aba Principal''')

def incluir_disciplinas():
    id_disciplina = int(input("Digite o ID da Disciplina: "))
    incluir_d = input("Incluir Disciplina: ")

    disciplina = {
        "Disciplina": incluir_d,
        "ID": id_disciplina,
    }
    disciplinas = ler_arquivo("Dados-das-Disciplinas.json")
    disciplinas.append(disciplina)
    salvar_arquivo(disciplinas, "Dados-das-Disciplinas.json")
    print("Disciplina de {} incluida".format(incluir_d))

def listar_disciplinas():
    disciplinas = ler_arquivo("Dados-das-Disciplinas.json")
    if not disciplinas:  # Informa a mensagem caso não aja nenhum aluno cadastrado.
        print("--- [NENHUMA DISCIPLINA CADASTRADA] ---\n")
    else:
        print(disciplinas)

def atualizar_disciplinas():
    disciplinas = ler_arquivo("Dados-das-Disciplinas.json")
    id_disciplina_atualizar = int(input("Digite o ID da Disciplina: "))
    for disciplina in disciplinas:
        if disciplina["ID"] == id_disciplina_atualizar:
            atualizar_nome = input("Digite o novo nome da Disciplina: ")

            disciplina["Disciplina"] = atualizar_nome
            salvar_arquivo(disciplinas, "Dados-das-Disciplinas.json")
            print(f"Disciplina com ID {id_disciplina_atualizar} foi atualizado com sucesso. ")
            break

def excluir_disciplinas():
    disciplinas= ler_arquivo("Dados-das-Disciplinas.json")
    excluir_d = int(input("Digite o ID da Disciplina que deseja excluir: "))
    for dic_d in disciplinas:
        if dic_d["ID"] == excluir_d:
            disciplinas.remove(dic_d)
            salvar_arquivo(disciplinas, "Dados-das-Disciplinas.json")
            print("ID {} excluido".format(excluir_d))
#Funções para mostrar menu, incluir, listar, atualizar, excluir dados das Turmas.
def menu_turmas():
    print('''--- [Gestão de Turmas] --- \n
    [A] - Incluir
    [B] - Listar
    [C] - Atualizar
    [D] - Excluir
    [E] - Voltar a Aba Principal''')

def incluir_turmas():
    print('''O id deve conter o seguinte padrão: numero da turma + iniciais do curso.
    ex: 5ADS''')
    id_turma = input("Digite o ID da Turma: ")
    print('''O nome deve conter o seguinte padrão: nome do curso + id da turma.
    ex: Ciência de Dados 8CD''')
    incluir_t = input("Incluir Turma: ")

    turma= {
        "Nome": incluir_t,
        "ID": id_turma,
    }
    turmas = ler_arquivo("Dados-das-Turmas.json")
    turmas.append(turma)
    salvar_arquivo(turmas, "Dados-das-Turmas.json")
    print("Turma {} incluida".format(incluir_t))

def listar_turmas():
        turmas = ler_arquivo("Dados-das-Turmas.json")
        if not turmas:  # Informa a mensagem caso não aja nenhuma turma cadastrada.
            print("--- [NENHUMA TURMA CADASTRADA] ---\n")
        else:
            print(turmas)

def atualizar_turmas():
    turmas = ler_arquivo("Dados-das-Turmas.json")
    id_turma_atualizar = input("Digite o ID da Turma: ")
    for turma in turmas:
        if turma["ID"] == id_turma_atualizar:
            atualizar_nome = input("Digite o novo nome da Turma: ")

            turma["Turma"] = atualizar_nome
            salvar_arquivo(turmas, "Dados-das-Turmas.json")
            print(f"Turma com ID {id_turma_atualizar} foi atualizado com sucesso. ")
            break

def excluir_turmas():
    turmas= ler_arquivo("Dados-das-Turmas.json")
    excluir_t = input("Digite o ID da Turma que deseja excluir: ")
    for dic_t in turmas:
        if dic_t["ID"] == excluir_t:
            turmas.remove(dic_t)
            salvar_arquivo(turmas, "Dados-das-Turmas.json")
            print("ID {} excluido".format(excluir_t))
#Funções para mostrar menu, incluir, listar, atualizar, excluir dados das Matrìculas.
#Eu não sabia como deveria fazer então me inspirei em alguns exemplos e decidi fazer o meu menu de matrículas.
def menu_matriculas():
    print('''--- [Gestão de Matrículas] --- \n
    [A] - Incluir
    [B] - Listar
    [C] - Atualizar
    [D] - Excluir
    [E] - Voltar a Aba Principal''')

def incluir_matriculas():
    print("código contendo: Iniciais do Curso e numero do ano. ex: (ADS25)")
    codigo = input("Digite o Código da Matricula: ")
    curso = input("Incluir Curso: ")
    instituicao = input("Inclua o nome da instituição na qual deseja realizar a matricula: ")

    matricula = {
        "Curso": curso,
        "Código": codigo,
        "Instituição": instituicao,
    }
    matriculas = ler_arquivo("Dados-das-Matrículas.json")
    matriculas.append(matricula)
    salvar_arquivo(matriculas, "Dados-das-Matrículas.json")
    print("Matrícula {} Realizada com sucesso".format(matricula))

def listar_matriculas():
    matriculas = ler_arquivo("Dados-das-Matrículas.json")
    if not matriculas:  # Informa a mensagem caso não aja nenhuma matrícula cadastrado.
        print("--- [NENHUMA MATRÍCULA CADASTRADA] ---\n")
    else:
        print(matriculas)

def atualizar_matriculas():
    matriculas = ler_arquivo("Dados-das-Matrículas.json")
    codigo_matricula_atualizar = input("Digite o ID do Curso: ")
    for matricula in matriculas:
        if matricula["Código"] == codigo_matricula_atualizar:
            atualizar_curso = input("Digite o novo nome do curso: ")

            matricula["Curso"] = atualizar_curso
            salvar_arquivo(matriculas, "Dados-das-Matrículas.json")
            print(f"Matrícula {codigo_matricula_atualizar} foi atualizada com sucesso. ")
            break

def excluir_matriculas():
    matriculas = ler_arquivo("Dados-das-Matrículas.json")
    excluir_d = input("Digite o ID da Matrícula que deseja excluir: ")
    for dic_m in matriculas:
        if dic_m["Código"] == excluir_d:
            matriculas.remove(dic_m)
            salvar_arquivo(matriculas, "Dados-das-Matrículas.json")
            print("Código {} excluido".format(excluir_d))
#Variáveis armazenando os dados json
dados_alunos = "Dados-dos-Estudantes.json"
dados_professores = "Dados-dos-Professores.json"
dados_disciplinas = "Dados-das-Disciplinas.json"
dados_turmas = "Dados-das-Turmas.json"
dados_matriculas = "Dados-das-Matrículas.json"

while True:
    opcao_menu1 = mostrar_menu_principal()

    if opcao_menu1 == "6":
        print("\n!!VOCÊ SAIU DO PROGRAMA!!")
        break
    elif opcao_menu1 in ['1', '2', '3', '4', '5']:  # Faz a verificação da informação digitada.

        while True:  # SubMenu
            if opcao_menu1 == "1":
                menu_alunos()
                opcao_menu2 = input("Digite a opção Desejada: ").lower().upper()
                if opcao_menu2 == "A":
                    incluir_aluno()
                elif opcao_menu2 == "B":
                    listar_alunos()
                elif opcao_menu2 == "C":
                    atualizar_aluno()
                elif opcao_menu2 == "D":
                    excluir_aluno()
                elif opcao_menu2 == "E":
                    print('--- [VOCÊ RETORNOU AO MENU PRINCIPAL] --- \n')
                    break
                else:
                    print("--- [OPÇÃO INVÁLIDA!!] ---\n")

            elif opcao_menu1 == "2":
                menu_professores()
                opcao_menu2 = input("Digite a opção Desejada: ").lower().upper()
                if opcao_menu2 == "A":
                    incluir_professores()
                elif opcao_menu2 == "B":
                    listar_professores()
                elif opcao_menu2 == "C":
                    atualizar_professores()
                elif opcao_menu2 == "D":
                    excluir_professores()
                elif opcao_menu2 == "E":
                    print('--- [VOCÊ RETORNOU AO MENU PRINCIPAL] --- \n')
                    break
                else:
                    print("--- [OPÇÃO INVÁLIDA!!] ---\n")
            elif opcao_menu1 == "3":
                menu_disciplinas()
                opcao_menu2 = input("Digite a opção Desejada: ").lower().upper()
                if opcao_menu2 == "A":
                    incluir_disciplinas()
                elif opcao_menu2 == "B":
                    listar_disciplinas()
                elif opcao_menu2 == "C":
                    atualizar_disciplinas()
                elif opcao_menu2 == "D":
                    excluir_disciplinas()
                elif opcao_menu2 == "E":
                    print('--- [VOCÊ RETORNOU AO MENU PRINCIPAL] --- \n')
                    break
            elif opcao_menu1 == "4":
                menu_turmas()
                opcao_menu2 = input("Digite a opção Desejada: ").lower().upper()
                if opcao_menu2 == "A":
                    incluir_turmas()
                elif opcao_menu2 == "B":
                    listar_turmas()
                elif opcao_menu2 == "C":
                    atualizar_turmas()
                elif opcao_menu2 == "D":
                    excluir_turmas()
                elif opcao_menu2 == "E":
                    print('--- [VOCÊ RETORNOU AO MENU PRINCIPAL] --- \n')
                    break
            elif opcao_menu1 == "5":
                menu_matriculas()
                opcao_menu2 = input("Digite a opção Desejada: ").lower().upper()
                if opcao_menu2 == "A":
                    incluir_matriculas()
                elif opcao_menu2 == "B":
                    listar_matriculas()
                elif opcao_menu2 == "C":
                    atualizar_matriculas()
                elif opcao_menu2 == "D":
                    excluir_matriculas()
                elif opcao_menu2 == "E":
                    print('--- [VOCÊ RETORNOU AO MENU PRINCIPAL] --- \n')
                    break

    else: #Retorna ao Menu principal caso o usuário coloque algo inválido.
        print("OPÇÃO INVÁLIDA!!!\n")