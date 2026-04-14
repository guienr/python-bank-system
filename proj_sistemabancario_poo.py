contas_registradas = []


class Conta:
    def __init__(self, nome, cpf, endereço, saldo):
        self.nome = nome
        self.cpf = cpf
        self.endereço = endereço
        self._saldo = saldo
        self.historico = []

    def __str__(self):
        return f"\n--- Dados da Conta ---\nNome: {self.nome}\nCPF: {self.cpf}\nEndereço: {self.endereço}\nSaldo bancário: {self._saldo}"
        

    def depositar(self, deposito):
        self._saldo += deposito
        print("Depósito realizado com sucesso!")
        self.historico.append(f"Depósito: R$ {deposito}")
                
            
    def sacar(self, saque):
        self._saldo -= saque
        print("Saque realizado com sucesso!")
        self.historico.append(f"Saque: R$ {saque}")


def cadastrar_usuario():
    nome = input("Digite seu nome: ")
    cpf = input("Digite seu CPF: ")
    endereço = input("Digite seu endereço: ")
    nova_conta = Conta(nome, cpf, endereço, 0)

    contas_registradas.append(nova_conta)
    print("Usuário registrado com sucesso!")


def procurar():
    procurar_rep = True
    while procurar_rep == True:
        cpf_encontrar = input("Digite o cpf da conta que deseja encontrar ou Q para sair: ")
        if cpf_encontrar.upper() == "Q":
            return None
        else:
            for usuario in contas_registradas:
                if usuario.cpf == cpf_encontrar:
                    print("Usuário encontrado")
                    return usuario
            print("Informações incorretas, CPF não encontrado")
                    


def transferencia(emissor):
    transf_rep1 = True
    while transf_rep1 == True:
        receptor = procurar()

        if receptor == None:
            print("Cancelando operação...")
            return
        elif emissor == receptor:
            print("O CPF do emissor é o mesmo do receptor, cancelando operação...")
            return
        else: 
            valor = input(f"Digite o valor que deseja transferir para {receptor.nome} ou Q para sair: ")
            if valor.upper() == "Q":
                print("Cancelando operação...")
                return
            try: 
                valor = float(valor)
                teste = emissor._saldo - valor
                if teste < 0:
                    print(f"Saldo insuficiente para realizar o saque, você possui R$ {emissor._saldo} na conta")
                elif teste == 0:
                    transf_rep2 = True
                    while transf_rep2 == True:
                        print("Ao sacar seu saldo será zero, deseja mesmo sacar esse valor?")
                        print("(1) Sim")
                        print("(2) Não")
                        confirmacao = input("")
                        if confirmacao == "1":
                            emissor._saldo -= valor
                            receptor._saldo += valor
                            emissor.historico.append(f"Transferência enviada: R$ {valor} para {receptor.nome}")
                            receptor.historico.append(f"Transferência recebida: R$ {valor} de {emissor.nome}")
                            print("Transferência realizada com sucesso!")
                            return
                        elif confirmacao == "2":
                            print("Transferência cancelado")
                            return
                        else: 
                            print("Caracter digitado inválido! Por favor, digite novamente o valor")
                elif teste > 0: 
                    emissor._saldo -= valor
                    receptor._saldo += valor
                    print("Transferência realizada com sucesso!")
                    emissor.historico.append(f"Transferência enviada: R$ {valor} para {receptor.nome}")
                    receptor.historico.append(f"Transferência recebida: R$ {valor} de {emissor.nome}")
            except ValueError:
                print("Caracter digitado inválido! Por favor, digite um número ou 'Q' para sair")


def mostrar_historico(usuario_logado):
    print(f"\n--- Histórico de Movimentações: {usuario_logado.nome} ---")
    
    if not usuario_logado.historico:
        print("Nenhuma movimentação realizada até o momento.")
    else:
        for operacao in usuario_logado.historico:
            print(f"- {operacao}")



usuario_logado = None
escolha1 = None


print("Bem vindo ao banco X")
while escolha1 != 3:
    print("(1) - Cadastrar uma conta")
    print("(2) - Logar")
    print("(3) - Sair")
    escolha1 = input("Escolha a opção que deseja fazer: ")
    if escolha1 == "1":
        cadastrar_usuario()
    elif escolha1 == "2":
        escolha2 = None
        usuario_logado = procurar()
        if usuario_logado != None:
            while escolha2 != 5:
                print("(1) - Depositar")
                print("(2) - Sacar")
                print("(3) - Transferir")
                print("(4) - Ver dados da conta")
                print("(5) - Histórico de movimentações")
                print("(6) - Sair")
                escolha2 = input("Escolha a opção que deseja fazer: ")
                if(escolha2 == "1"):
                    depositar_rep1 = True
                    while depositar_rep1 == True: 
                        deposito = input("Digite a quantidade que deseja depositar ou digite Q para sair: ")
                        if deposito.upper() == "Q":
                            print("Saindo da área de depósito")
                            break
                        try:
                            deposito = float(deposito)
                            if deposito <= 0:
                                print("Número inválido, por favor digite novamente")
                            elif deposito > 0:
                                usuario_logado.depositar(deposito)
                                break
                        except ValueError: 
                            print("Caracter digitado inválido! Por favor, digite um número ou 'Q' para sair")
                            
                elif(escolha2 == "2"):
                    sacar_rep1 = True
                    while sacar_rep1 == True: 
                        saque = input("Digite o valor que deseja sacar ou digite Q para sair: ")
                        if saque.upper() == "Q":
                            print("Saindo da área de saque")
                            break
                        try: 
                            saque = float(saque)
                            if saque <= 0:
                                print("Número inválido, por favor digite novamente")
                                continue
                            teste = usuario_logado._saldo - saque
                            if teste < 0:
                                print(f"Saldo insuficiente para realizar o saque, você possui R$ {usuario_logado._saldo} na conta")
                            elif teste == 0:
                                sacar_rep2 = True
                                while sacar_rep2 == True:
                                    print("Ao sacar seu saldo será zero, deseja mesmo sacar esse valor?")
                                    print("(1) Sim")
                                    print("(2) Não")
                                    confirmacao = input("")
                                    if confirmacao == "1":
                                        usuario_logado.sacar(saque)
                                        break
                                    elif confirmacao == "2":
                                        print("Saque cancelado")
                                        break
                                    else: 
                                        print("Caracter digitado inválido! Por favor, digite novamente o valor")
                            elif teste > 0: 
                                usuario_logado.sacar(saque)
                                break
                        except ValueError:
                            print("Caracter digitado inválido! Por favor, digite um número ou 'Q' para sair")
                        
                elif(escolha2 == "3"):
                    transferencia(usuario_logado)
                elif(escolha2 == "4"):
                    print(usuario_logado.__str__())
                elif escolha2 == "5":
                    mostrar_historico(usuario_logado)
                elif(escolha2 == "6"):
                    print("Deslogando e indo para a tela inicial")
                    usuario_logado = None
                    break
                else:
                    print("Número digitado inválido, por favor digite novamente")
    elif escolha1 == "3":
        break
    else:
        "Número digitado inválido, por favor digite novamente"
    
print("Agradecemos por utilizar nosso banco")