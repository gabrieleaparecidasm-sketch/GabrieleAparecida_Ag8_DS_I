excelente = 0 
ruim = 0 

print("Início da Pesquisa de Atendimento")
print("Por favor, deixe sua avaliação para contrubuir em melhorias de atendimento.")

for i in range(1, 4):
    print(f"Entrevistado nº {i}")
    nome = input("Digite seu nome: ")
    idade = int(input("Digite sua idade: "))

    print("Opinião sobre o atendimento:")
    print("1: EXCELENTE | 2: BOM | 3: RUIM")
    opiniao = input("Sua resposta: ")
    print("Obrigada pela participação!")
    if opiniao == "1":
        excelente += 1
    elif opiniao == "3":
        ruim += 1

        print(" Resultado da Pesquisa ")
print(f"Quantidade de respostas 'EXCELENTE': {excelente}")
print(f"Quantidade de respostas 'RUIM': {ruim}")
