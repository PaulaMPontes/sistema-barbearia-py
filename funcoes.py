# { dicionario com cada um dos serviços oferecidos pela barbearia sendo;
#   indicado por um simbolo, no caso o indice, que aparece na hora do print da lista desses serviços
#   o nome do serviço, o preço em numeros inteiros e o tempo em minutos de cada um deles
dict_servicos = {
    "CORTES MASCULINO": {
        1: {"nome": "Corte Social (tesoura ou máquina)", "preco": 45, "tempo": 30},
        2: {"nome": "Corte Degradê", "preco": 55, "tempo": 40},
    },
    "BARBA": {
        3: {"nome": "Barba", "preco": 50, "tempo": 30},
        4: {"nome": "Hidratação de Barba", "preco": 45, "tempo": 20},
    },
    "CUIDADOS COM O CABELO": {
        5: {"nome": "Hidratação (hidrate e renove seu cabelo)", "preco": 60, "tempo": 20},
        6: {"nome": "Selagem (elimine o frizz com a selagem masculina)", "preco": 120, "tempo": 30},
    },
    "CUIDADOS COM A BARBA": {
        7: {"nome": "Camuflagem de Barba", "preco": 75, "tempo": 20},
        8: {"nome": "Barba com Toalha Quente (navalha ou máquina)", "preco": 50, "tempo": 20},
    },
    "DEPILAÇÃO/SOMBRANCELHA": {
        9: {"nome": "Depilação de Nariz e Orelha (com cera quente)", "preco": 30, "tempo": 10},
        10: {"nome": "Sobrancelha na Navalha", "preco": 25, "tempo": 10},
    },
    "PROMOÇÕES": {
        11: {"nome": "Corte + Barba", "preco": 100, "tempo": 60},
    }
}
# }
#----------------------------------------------------------------------------------

def escolha_servicos():
    total = 0
    tempo_total = 0
    escolhidos = []
    while True:
        lista_de_servicos()
        print("\n------------ PEDIR ------------")
        escolher = input("Digite o número do serviço que deseja (ou '0' para finalizar o pedido; ou '12' para voltar p/ o menu): ")
        if escolher=='12':
            return
        elif escolher == '0':
            break
        try:
            escolher = int(escolher)
            servico_encontrado = False
            for grupo in dict_servicos.values():
                if escolher in grupo:
                    servico = grupo[escolher]
                    escolhidos.append(servico)
                    total += servico["preco"]
                    tempo_total += servico["tempo"]
                    print(f"Adicionado em seu pedido: {servico['nome']}")
                    servico_encontrado = True
                    break
            if not servico_encontrado:
                print("Serviço Inexistente. Tente novamente.")
        except ValueError:
            print("Acesso inválido. Digite o número do serviço ou '0' para sair.")
    pedido(tempo_total, total, escolhidos)

# ----------------------------------------------------------------------------------
# função q retorna as informações do pedido
def pedido(tempo_total,total,escolhidos):
    print("\n------------ PEDIDO ------------")
    for a in escolhidos:
        print(f"{a['nome']} - R$ {a['preco']} - {a['tempo']} min")
    print(f"\nTotal para pagar: R${total}")
    print(f"Tempo total do serviço estimado: {tempo_total} minutos")
    while True:
      opcao = input("Deseja efetuar o pagamento Agora(1) ou Depois(2)? (Digite o valor respectivo): ")
      if opcao == '1':
        pagamento()
        return
      elif opcao == '2':
        print("Voltando ao menu.")
        return
      else:
        print("Valor incorreto.")


#----------------------------------------------------------------------------------
# função q direciona para as ações possíveis de realizar referentes a um CRUD simples
def crud():
    print("\n------------ CADASTRO ------------")
    print("0. Voltar\n1. Cadastrar um cliente\n2. Alterar informações do cliente\n3. Consultar lista de clientes\n4. Consultar especificamente")
    indice = int(input("Digite aqui o índice relacionado: "))
    if indice == 1:
         insert()
    elif indice ==2:
         alter()
    elif indice ==3:
         consultation()
    elif indice == 4:
         specific_consultation()
    elif indice == 0:
         return
    else:
         print("Valor do índice inválido.")

#----------------------------------------------------------------------------------
def insert():
        print("---------------------------")
        print("--- Para efetuar um cadastro;")
        nome_c = input("Digite seu nome: ")
        cpf_c = input("Digite seu CPF (formato: 999.999.999-99): ")
        email_c = input("Digite seu e-mail para contato: ")
        telefone_c = input("Digite o número do telefone para contato: ")

        sql = '''
            INSERT INTO clientes (nomecomp_cliente, cpf_cliente, telefone_cliente, email_cliente)
            VALUES (%s, %s, %s, %s)
        '''
        valores = (nome_c, cpf_c, telefone_c, email_c)

        mycursor.execute(sql, valores)
        mydb.commit()
        print("Cadastro realizado com sucesso.")

#----------------------------------------------------------------------------------

def alter():
    print("--------------------------------------------")
    print("-- Alteração de cadastro de cliente")

    cpf_original = input("Digite o CPF do cliente que deseja alterar: ")

    mycursor.execute("SELECT * FROM clientes WHERE cpf_cliente = %s", (cpf_original,))
    cliente = mycursor.fetchone()

    if cliente:
        print(f"\nO cliente encontrado foi: {cliente[1]}")
        print("Preencha os novos dados abaixo:")

        nome_c = input("Digite o novo nome: ")
        cpf_c = input("Digite o novo CPF: ")
        telefone_c = input("Digite o novo telefone: ")
        email_c = input("Digite o novo e-mail: ")

        sql = '''
            UPDATE clientes
            SET nomecomp_cliente = %s,
                cpf_cliente = %s,
                telefone_cliente = %s,
                email_cliente = %s
            WHERE cpf_cliente = %s
        '''
        valores = (nome_c, cpf_c, telefone_c, email_c, cpf_original)
        mycursor.execute(sql, valores)
        mydb.commit()

        print("Alteração realizada com sucesso.")
    else:
        print("Nenhum cliente com esse CPF foi encontrado.")


#----------------------------------------------------------------------------------
#def desabilitar()
# função por enquanto nao iniciada pois aguarda a parte referente ao agendamento, já que
# ela realizara a desabilitação de clientes
#-----------------------------------------------------------------------------------
# função q realiza uma consulta geral de clientes com base no banco de dados
def consultation():
    print("-------------- LISTA --------------")
    print("-- Lista de clientes cadastrados:")
    mycursor.execute('SELECT * FROM clientes')
    clientes = mycursor.fetchall()  # ← fetch aqui dentro

    if clientes:
        for cliente in clientes:
            print(f"ID: {cliente[0]}")
            print(f"Nome: {cliente[1]}")
            print(f"CPF: {cliente[2]}")
            print(f"Telefone: {cliente[3]}")
            print(f"E-mail: {cliente[4]}")
            print("----------------------------------")
    else:
        print("Nenhum cliente encontrado.")
        crud()
#----------------------------------------------------------------------------------
# função q realiza uma consulta especifica baseada por nome no banco de dados
def specific_consultation():
    print("-------------- LISTA --------------")
    print("-- Consulta específica de cliente por nome (parcial):")
    nome_c = input("Digite parte do nome do cliente: ")

    sql = 'SELECT * FROM clientes WHERE nomecomp_cliente LIKE %s'
    mycursor.execute(sql, (f"%{nome_c}%",))
    clientes = mycursor.fetchall()

    if clientes:
        for cliente in clientes:
            print(f"ID: {cliente[0]}")
            print(f"Nome: {cliente[1]}")
            print(f"CPF: {cliente[2]}")
            print(f"Telefone: {cliente[3]}")
            print(f"E-mail: {cliente[4]}")
            print("----------------------------------")
    else:
        print("Nome inválido.")
        crud()

#----------------------------------------------------------------------------------
def lista_de_servicos():
    print("-------------------------------------------------------------------------------")
    print("SERVIÇOS OFERTADOS - (serviço/preço/tempo estimado): ")
    print("-------------------------------------------------------------------------------\n"
          "• CORTES\n1. Corte Social (tesoura, máquina ou degradê) - R$45,00 - 30 minutos\n2. Corte Degradê - R$55,00 - 40 minutos\n-------------------------------------------------------------------------------\n"
          "• BARBA\n3. Barba - R$50,00 - 30 minutos\n4. Hidratação de Barba - R$45,00 - 20 minutos\n-------------------------------------------------------------------------------\n"
          "• HIDRATAÇÃO/CUIDADOS COM O CABELO \n5. Hidratação (hidrate e renove seu cabelo) - R$60,00 - 20 minutos\n6. Selagem (elimine o frizz com a selagem masculina) - R$120,00 - 30 minutos\n-------------------------------------------------------------------------------\n"
          "• CUIDADOS COM A BARBA \n7. Camuflagem de Barba (feita sobre medida para vc) - R$75,00 - 20 minutos \n8. Barba com Toalha Quente (navalha ou máquina de acabando) - R$50,00 - 20 minutos\n-------------------------------------------------------------------------------\n"
          "• DEPILAÇÃO/SOMBRANCELHA \n9. Depilacao Nariz e Orelha (com cera quente) - R$30,00 - 10 minutos\n10. Sobrancelha na Navalha - R$25,00 - 10 minutos\n-------------------------------------------------------------------------------\n"
          "• PROMOÇÕES \n11. Corte de Cabelo + Barba - R$100,00 - 60 minutos\n-------------------------------------------------------------------------------")


#----------------------------------------------------------------------------------

def agendar():
    nome_c_a = input("Nome do cliente: ")
    cpf_c_a = input("CPF do cliente: ")
    telefone_c_a = input("Telefone: ")
    data_c_a = input("Data (AAAA-MM-DD): ")
    hora_c_a = input("Hora (HH:MM): ")

    sql = 'SELECT * FROM agendamentos WHERE data_cli_agn= %s AND hora_cli_agn = %s'
    mycursor.execute(sql, (data_c_a,hora_c_a))

    if mycursor.fetchone():
        print("Esse horário já está reservado.")

    else:
        # Insere o novo agendamento
        sql = '''
                    INSERT INTO agendamentos (nome_cli_agn, cpf_cli_agn, telefone_cli_agn, data_cli_agn, hora_cli_agn)
                    VALUES (%s, %s, %s, %s, %s)
                '''
        valores = (nome_c_a, cpf_c_a, telefone_c_a, data_c_a,hora_c_a)

        mycursor.execute(sql,valores)
        mydb.commit()
        print("Agendamento realizado com sucesso.")


def ver_agendamentos():
    mycursor.execute("SELECT * FROM agendamentos ORDER BY data_cli_agn, hora_cli_agn")
    agendamentos = mycursor.fetchall()

    if not agendamentos:
        print("Nenhum agendamento ainda.")
    else:
        print("\nAgendamentos:")
        for ag in agendamentos:
            print(f"- {ag[4]} às {ag[5]} | {ag[1]} ({ag[2]}) {ag[3]}")


#-------------------------------------------------------------------------------------------
def agendamento():
    while True:
        print("\n------------ AGENDAMENTO ------------")
        print("1. Agendar horário")
        print("2. Ver agendamentos")
        print("3. Sair")
        opcao = input("Escolha uma opção: ")

        if opcao == '1':
            agendar()
        elif opcao == '2':
            ver_agendamentos()
        elif opcao == '3':
            print("Saindo...")
            break
        else:
            print("Opção inválida.")


#----------------------------------------------------------------------------------
def pagamento():
    print("\n--------------- PAGAMENTO ---------------")
    print("-- Não aceitamos fiado --")
    print("Qual forma de pagamento deseja escolher?")
    print("1. Dinheiro\n2. Cartão crédito/débito\n3. PIX\n4. Ir p/ o menu")
    indice_pag = int(input("Digite aqui o índice relacionado a forma de pagamento: "))
    if indice_pag == 1:
       print("Dirija-se ao caixa para pagar em dinheiro o valor informado, referente aos serviços ofertados escolhidos.")
       return
    elif indice_pag == 2:
        print("Dirija-se ao caixa para pagar com o cartão (crédito/débito) o valor informado, referente aos serviços ofertados escolhidos.")
        return
    elif indice_pag == 3:
        print("CHAVE PIX: -- E-mail: pagamento@thelastbarber.com.br")
        return
    elif indice_pag ==4:
         return
    else:
        print("Valor do índice inválido.")


#----------------------------------------------------------------------------------
def infos():
    print("--- THE LAST BARBER ---")
    print("Endereço: Rua dos Cedros, nº 317 – Centro, São Paulo/SP, CEP: 01310-200")
    print("Horário de Funcionamento: \n• Segunda a Sexta - 9h às 20h\n• Sábado - 9h às 18h\n• Domingo/Feriados - Fechado")
    print("Contatos: \n• WhatsApp e Ligações: (11) 98844-6721\n• Telefone Fixo: (11) 3207-9012\n• E-mail: contato@thelastbarber.com.br\n• Instagram: @barbeone20\n• TikTok: @barbeone")
    while True:
      indice = input("Se deseja voltar ao menu, digite '0': ")
      if indice == '0':
         return
      else:
         print("Valor incorreto.")

#----------------------------------------------------------------------------------
# função q regera o funcionamento do sistema em si, após alterações ela sera modificada e irá para a outra pagina tambem
def sistema():
 while True:
    print("\n------------ MENU ------------")
    # print("--- Bem-vindo ao sistema da 'The Last Barber'. O que deseja?")
    print("0. Sair\n1. Cadastro \n2. Serviços Ofertados\n3. Pagamento\n4. Informações sobre a barbearia")
    indice = input("Digite aqui o índice relacionado: ")

    if indice == '1':
        crud()
    elif indice == '2':
        escolha_servicos()
    elif indice == '4':
        infos()
    elif indice == '3':
        pagamento()
    elif indice == '0':
        print("Encerrando o sistema. Até logo!")
        break
    else:
        print("Valor inválido.")
