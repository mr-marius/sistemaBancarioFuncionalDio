import textwrap

# Menu principal do sistema
def menu():
    menu = '''
    [d] Depositar
    [s] Sacar
    [e] Extrato
    [q] Sair 
    
    =>'''
    
    return input(textwrap.dedent(menu))
    
def depositar(saldo, valor, extrato, /):
    # Realiza depósito se o valor for positivo
    if valor > 0:
        saldo += valor
        extrato += f'Depósito: \tR$ {valor:.2f}\n'
        print('\n=== Depósito realizado com sucesso!')
        
    else:
        print('\n@@@ Operação falhou! Valor informado inválido @@@')
        
    return saldo, extrato  
      
def sacar(*, saldo, valor, extrato, limite, numero_saques, limite_saques):
    # Realiza saque se obedecer as verificações de segurança
    excedeu_saldo = valor > saldo
    excedeu_limite = valor > limite
    excedeu_saques = numero_saques >= limite_saques
    
    if excedeu_saldo:
        print('@@@ Operação falhou! Saldo insuficiente! @@@')

    elif excedeu_limite:
        print('@@@ Operação falhou! O valor de saque excedeu o limite de saque diário! @@@')

    elif excedeu_saques:
        print('@@@ Operação falhou! Número máximo de sques excedido! @@@')

    elif valor > 0:
        saldo -= valor
        extrato = f'Saque:\t\tR$ {valor:.2f}\n'
        numero_saques += 1
        print('=== Saque Realizado! ===')
            
    return saldo, extrato
            
       
def exibir_extrato(saldo, /, *, extrato):
    # Exibe o histórico de transações e o saldo atual
    print('\n====================== EXTRATO ======================')
    print('Não forma realizadas movimentações!' if not extrato else extrato)
    print(f'\nSaldo:\t\tR$ {saldo:.2f}')
    print('=====================================================')
    
def criar_usuario(usuarios):
    # Cria novo usuário a partir dos dados fornecidos
    cpf = input('Digite seu CPF: ')
    usuario = filtrar_usuario(cpf, usuarios)
    
    if usuario:
        print('\n O CPF já está cadastrado no sistema!')
        return
        
    nome = input('Digite seu nome completo: ')
    data_nascimento = input('Digite sua data de nascimento (dd-mm-aaaa): ')
    endereco = input('Digite seu endereço (largadouro, numero - bairro - cidade/estado: ')
    
    usuarios.append({'nome': nome, 'data_nascimento': data_nascimento, 'cpf': cpf, 'endereco': endereco})
    
    print('=== Usuário criado com sucesso! ===')
    
def filtrar_usuario(cpf, usuarios):
    # Filtra e retorna o usuário pelo CPF informado
    usuarios_filtrados = [usuario for usuario in usuarios if usuario['cpf'] == cpf]
    return usuarios_filtrados[0] if  usuarios_filtrados else None
    
def criar_conta(agencia, numero_conta, usuarios):
    # Cria uma nova conta a partir de um usuário existente
    cpf = input('Informe o CPF do usuário: ')
    usuario = filtrar_usuario(cpf, usuarios)
    
    if usuario:
        print('=== Conta criada com sucesso! ===')
        return {'agencia': agencia, 'numero_conta': numero_conta, 'usuario': usuario}
        
    print('@@@ Usuário não encontrado! @@@')
    
def listar_contas(contas):
    # Lista todas as contas criadas no sistema
    for conta in contas:
        linha = "Agência:\t{}\nC/C:\t\t{}\nTitular:\t{}\n".format(
                    conta['agencia'],
                    conta['numero_conta'],
                    conta['usuario']['nome']
                )
            
        
        print('=' * 100)
        print(textwrap.dedent(linha))
        
def main():
    # Função principal
    # Configurações iniciais
    AGENCIA = '0001'
    LIMITE_SAQUES = 3
    
    saldo = 0
    limite = 500
    extrato = ""
    numero_saques = 0
    usuarios = []
    contas = []
    
    while True:
        opcao = menu()
        # Verifica a opção do usuário
        if opcao == 'd':
            valor = float(input('Informe o valor do depósito: '))  
            
            saldo, extrato = depositar(saldo, valor, extrato)
            
        elif opcao == 's':
            valor = float(input('Digite o valor do saque: '))
            
            saldo, extrato = sacar(
                saldo=saldo,
                valor=valor,
                extrato=extrato,
                limite=limite,
                numero_saques=numero_saques,
                limite_saques=LIMITE_SAQUES  
            )
            
        elif opcao == 'e':
            exibir_extrato(saldo, extrato=extrato)
            
        elif opcao == 'nu':
            criar_usuario(usuarios)
            
        elif opcao == 'nc':
            numero_conta = len(contas) + 1
            conta = criar_conta(AGENCIA, numero_conta, usuarios)
            
            if conta:
                contas.append(conta)
                
        elif opcao == 'lc':
            listar_contas(contas)
            
        elif opcao == 'q':
           break
            
        else:
           print('Operação inválida! Selecione novamente!')
            
main()
