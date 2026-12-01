#======BIBLIOTECAS====
import unicodedata


# ====== BANCO DE DADOS =========== 
livros =[]
usuarios =[]
emprestimos =[]





# ==================================
# SISTEMA BIBLIOPY
# MENU PRINCIPAL
# ==================================

#================================
# FUNÇÕES
#================================
#Função de exibição menu principal 
def remover_acentos(texto):
    texto = unicodedata.normalize("NFKD", texto)
    return "".join(letra for letra in texto if not unicodedata.combining(letra))

def exibir_menu():
    print("                     ")
    print("=======Bibliopy======")
    print("1. Cadastrar Livro")
    print("2. Cadastrar Usuários")
    print("3. Listar Livros ")
    print("4. Listar Usuários")
    print("5. Realizar empréstimo")
    print("6. Realizar Devolução")
    print("7. Consultar situação de um livro")
    print("8. Consultar resumo da biblioteca")
    print("0. Encerrar programa")
    print("========================")
    print("                         ")

    opcao = input("Escolha uma opção: ")

    return opcao

def cadastro_livro():
    codigo= input("Digite o Código do livro: ").strip()
    while codigo =="":
        print("Erro! o Codigo precisa ser informado")
        codigo = input("Digite o Código do livro: ").strip()

#========VERIFICAÇÃO SE TEM LIVRO COM MESMO CODIGO========#
    for livro in livros:
        if livro["codigo"]== codigo:
            print("Este livro ja esta cadastrado.")
            return

#============VERIFICAÇÃO PARA NÃO TER INPUT NULL====
    titulo = input("Informe o título do livro: ").strip()
    while titulo=="":
        print("Erro! Existem informações em branco, tente novamente")
        titulo = input("Informe o título do livro: ").strip()

    autor = input("Informe o Autor do livro: ").strip()
    while autor== "":
        print("Erro! Existem informações em branco, tente novamente")
        autor = input("Informe o Autor do livro: ").strip()

    categoria = input("Informe a categoria do livro: ").strip()
    while categoria=="":
        print("Erro! Existem informações em branco, tente novamente")
        categoria = input("Informe a categoria do livro: ").strip()

#========VERIFICAÇÃO PARA QUE A QUANTIDADE SEJA UM NÚMERO MAIOR QUE 0===
    quantidade = input("Quantidade de exemplares: ").strip()

    while not quantidade.isdigit() or int(quantidade)<=0:
        print("Erro! Digite um número inteiro maior que zero")
        quantidade = input("Quantidade de exemplares: ").strip()

    quantidade= int(quantidade)

    livro = {
    "codigo":codigo,
    "titulo":titulo,
    "autor":autor,
    "categoria":categoria,
    "quantidade" :quantidade,
    "disponiveis" : quantidade

}

    livros.append(livro) 

def cadastro_usuarios():
    codigo= input("Digite o Código do usuario: ").strip()
    while codigo =="":
        print("Erro! o Codigo precisa ser informado")
        codigo = input("Digite o Código do usuario: ").strip()

#========VERIFICAÇÃO SE TEM USUARIO COM MESMO CODIGO========#
    for usuario in usuarios:
        if usuario["codigo"]== codigo:
            print("Este usuario ja esta cadastrado.")
            return

    nome=input("Digite o nome do usuario: ").strip()     
    
    while nome == "":
            print("Erro, o Usuario precisa ter um nome valido")
            nome =input("Digite o nome do usuario: ").strip()

#===========PROCESSO DE TIPAGEM DE USUARIO ======
 #===a função remover acento foi chamada para evitar problemas de input do usuario
    tipo=remover_acentos(input("Este usuario é professor, estudante ou funcionário? ").strip().lower())
    
    while tipo not in ("professor", "estudante","funcionario"):
        print("Erro! Tipo de usuário inválido")
        tipo =remover_acentos(input("Este usuario é professor, estudante ou funcionário? ").strip().lower())

    
    curso_setor = input("Informe o Curso/setor do usuario: ").strip()
    
    while curso_setor == "":
        print("Erro, Informe o Curso/setor do usuario")
        curso_setor = input("Informe o Curso/setor do usuario: ").strip()
     
          
    usuario ={
    "codigo": codigo,
     "nome": nome,
     "tipo": tipo,
     "curso_setor": curso_setor   

    }
    usuarios.append(usuario)

def listagem_livros():
    if not livros:
        print("Nenhum livro cadastrado!")
        return

    
    for livro in livros:
       
        print(f"Código do Livro: {livro['codigo']}")
        print("===========================")
        print(f"Título: {livro['titulo']}")
        print(f"Autor: {livro['autor']}")
        print(f"Categoria: {livro['categoria']}")
        print(f"Quantidade total: {livro['quantidade']}")
        print(f"Quantidade disponivel: {livro['disponiveis']}")
        print("===========================")
        print("                             ")

def listagem_usuarios():
    if not usuarios:
            print("Nenhum usuário cadastrado!")
            return
    
        
    for usuario in usuarios:
     print(f"Código do Usuário: {usuario['codigo']}")
     print("===========================")
     print(f"Nome: {usuario['nome']}")
     print(f"Tipo: {usuario['tipo']}")
     print(f"Curso/Setor: {usuario['curso_setor']}")
     print("===========================")
     print("                           ")

def emprestimo_livros():
    codigo_usuario = input("informe o código do usuário: ").strip()
#===========VERIFICANDO CADASTRO DE USUARIO ==============
    usuario_cadastrado= None

    for usuario in usuarios:
        if usuario["codigo"]== codigo_usuario:  
            usuario_cadastrado = usuario
            break
    if usuario_cadastrado is None:
        print("Erro! Usuário não encontrado/ não cadastrado.")
        return        
#============VERIFICANDO CADASTRO DE LIVRO=============
    codigo_livro =input("Informe o código do livro: ").strip()

    livro_cadastrado =None

    for livro in livros:
        if livro["codigo"]== codigo_livro:
            livro_cadastrado = livro
            break

    if livro_cadastrado is None:
        print("Erro! Livro não cadastrado.")
        return

    if livro_cadastrado["disponiveis"]==0:
        print("Livro indisponivel para empréstimo!")
        print("                                    ")
        return
#=========Solicitação de dias de emprestimo========
    dias = input("Por quantos dias deseja emprestar o livro?").strip()
    while not dias.isdigit() or int(dias)<= 0:
        print("Por favor, informe um número inteiro maior que zero.")
        dias = input("Por quantos dias deseja emprestar o livro?").strip()
    
    dias = int(dias) 

#======Registro de emprestimo a lista====
    emprestimo = {
        "codigo_usuario": codigo_usuario,
        "codigo_livro": codigo_livro,
        "dias": dias,
        "emprestado": True
    }

    emprestimos.append(emprestimo)
#======= pega o valor dos disponiveis e subtrai 1
    livro_cadastrado["disponiveis"]-= 1
    print("                       ")
    print("Emprestimo realizado!!")
    print("                       ")    

def devolucao_livros():
    codigo_usuario = input("Informe o código do usuário: ").strip()
    codigo_livro = input("Informe o código do livro: ").strip()

     #========VERIFICANDO O EMPRESTIMO====
    emprestimo_encontrado= None

    for emprestimo in emprestimos:
        if(emprestimo["codigo_usuario"]== codigo_usuario
            and emprestimo["codigo_livro"]== codigo_livro
            and emprestimo["emprestado"]== True):

            emprestimo_encontrado= emprestimo
            break
    if emprestimo_encontrado is None:
        print("Erro! Nenhum empréstimo encontrado")
        return
    
   # ===== LOCALIZANDO O LIVRO =====
    livro_cadastrado = None

    for livro in livros:
        if livro["codigo"] == codigo_livro:
            livro_cadastrado = livro
            break

    if livro_cadastrado is None:
        print("Erro! Livro não encontrado.")
        return
 # ===== REALIZANDO A DEVOLUÇÃO =====
    emprestimo_encontrado["emprestado"] = False

    livro_cadastrado["disponiveis"] += 1

    print("Devolução realizada com sucesso!")

def consultar_situacao():
    codigo_livro = input("Informe o código do livro: ").strip()
#===========BUSCANDO O LIVRO===============
    livro_encontrado = None

    for livro in livros:
        if livro["codigo"] == codigo_livro:
            livro_encontrado = livro
            break

    if livro_encontrado is None:
        print("Erro! Livro não cadastrado.")
        return    
#==========EXIBINDO SITUAÇÃO=================
    print("======= SITUAÇÃO DO LIVRO =======")
    print(f"Título: {livro_encontrado['titulo']}")
    print(f"Autor: {livro_encontrado['autor']}")
    print(f"Quantidade total: {livro_encontrado['quantidade']}")
    print(f"Exemplares disponíveis: {livro_encontrado['disponiveis']}")
#==============CALCULO  DE EMPRESTADOS=============    
    quantidade_emprestada = livro_encontrado["quantidade"] - livro_encontrado["disponiveis"]

    print(f"Exemplares emprestados: {quantidade_emprestada}")
    print("================================")

def resumo_biblioteca():
    total_livros = len(livros)
    total_usuarios =len(usuarios)   
   
    total_exemplares= 0
    total_disponiveis = 0

    for livro in livros:
        total_exemplares += livro['quantidade']
        total_disponiveis += livro['disponiveis'] 

    emprestimos_ativos = 0
    for emprestimo in emprestimos:
        if emprestimo["emprestado"]== True:
            emprestimos_ativos +=1

    print("======= RESUMO DA BIBLIOTECA =======")
    print(f"Títulos cadastrados: {total_livros}")
    print(f"Total de exemplares: {total_exemplares}")
    print(f"Exemplares disponíveis: {total_disponiveis}")
    print(f"Usuários cadastrados: {total_usuarios}")
    print(f"Empréstimos ativos: {emprestimos_ativos}")
    print("===================================")


# ==================================
# EXECUÇÃO MENU
# ==================================


# Seleção do Menu
while True:
    valor = exibir_menu()    

    match valor:
        case "1":
            print("Iniciando o Cadastro")
            cadastro_livro()
        case "2":
            print("Iniciando Cadastro")
            cadastro_usuarios()
        case "3":
            print ("A listar os livros...")
            listagem_livros()
        case "4":
            print("A listar os Usuários...")
            listagem_usuarios()
        case "5":
            emprestimo_livros()
        case "6":
            devolucao_livros()
        case "7":
            consultar_situacao()
        case "8":
            print("A Consultar resumo da biblioteca...")
            resumo_biblioteca()
        case "0":
            print("Encerrar programa.")
            break
        case _:
            print("Opção inválida!")
#=====Autor do Código Guilherme Lucio Chaves ====#
