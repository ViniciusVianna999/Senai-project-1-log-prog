class Usuario:

    def __init__(self, username, senha):
        self.username = username
        self._senha = ''
        self._tentativas_falhas = 0

        # Aciona o @senha.setter para validar a senha já na criação do objeto
        self.senha = senha

    
    @property
    def senha(self):
        return "*" * len(self._senha)

    # 2. SETTER: Valida políticas mínimas antes de gravar no atributo protegido
    @senha.setter
    def senha(self, nova_senha):
        nova_senha = str(nova_senha)

        if len(nova_senha) < 6:
            print(f"[Erro: {self.username}] A senha deve ter no mínimo 6 caracteres.")
            raise ValueError()
        if " " in nova_senha:
            print(f"[Erro: {self.username}] A senha não pode conter espaços em branco.")
            raise ValueError()

        self._senha = nova_senha

    # 3. Define dinamicamente se o usuário está bloqueado
    @property
    def bloqueado(self):
        return self._tentativas_falhas >= 2

    #
    def autenticar(self, senha_digitada):
        if self.bloqueado:
            print(f"[Bloqueado] O usuário '{self.username}' excedeu o limite de tentativas.")
            return False

        if senha_digitada == self._senha:
            self._tentativas_falhas = 0
            print(f"[Sucesso] Bem-vindo(a), {self.username}!")
            return True

        self._tentativas_falhas += 1
        restantes = 3 - self._tentativas_falhas
        print(f"[Falha] Senha incorreta para '{self.username}'. Tentativas restantes: {restantes}")
        return False


user = Usuario("passei", "emTodasAsProvas")
print(f"Leitura direta da propriedade senha: {user.senha}")

print("-" * 55)

# 2. Tentativas de definir senhas fracas (bloqueadas pelo @senha.setter)
user.senha = "123"    
user.senha = "senha 123"
print(f"Senha mantida após tentativas inválidas: {user.senha}")

print("-" * 55)

# 3. Simulação de tentativas de login e bloqueio automático
user.autenticar("errada1")   # Falha 1 (restam 2)
user.autenticar("errada2")   # Falha 2 (resta 1)
user.autenticar("errada3")   # Falha 3 (bloqueia a conta)

# 4. Tentativa de login mesmo com a senha certa após o bloqueio
user.autenticar("python123")