import sqlite3

# Banco de dados temporário em memória
conexao = sqlite3.connect(":memory:")
cursor = conexao.cursor()

# Criando uma tabela de usuários fictícios
cursor.execute("""
    CREATE TABLE usuarios (
        usuario TEXT,
        senha TEXT
    )
""")

cursor.execute(
    "INSERT INTO usuarios VALUES (?, ?)",
    ("usuario_teste", "senha_ficticia")
)

# Simulação de login
usuario = input("Usuario: ")
senha = input("Senha: ")

# Consulta parametrizada: os valores são tratados como dados, não como SQL
consulta = "SELECT * FROM usuarios WHERE usuario = ? AND senha = ?"

cursor.execute(consulta, (usuario, senha))

if cursor.fetchone():
    print("Login realizado com sucesso!")
else:
    print("Credenciais invalidas!")

conexao.close()