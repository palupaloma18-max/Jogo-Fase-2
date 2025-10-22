#Atividade: criando o Jogo "Número secreto- Fase 2"

    
import random

dificuldade = input("Escolha a dificuldade \nFácil \nMédio \nDifícil:")

#Dificuldade
if dificuldade == "fácil":
    print("Você tem 10 tentativas para adivinhar o número secreto.")
    tentativas = 10
    perda = 10
elif dificuldade == "médio":
    print("Você tem 5 tentativas para adivinhar o número secreto.")
    tentativas = 5
    perda = 20
elif dificuldade == "difícil":
    print("Você tem 2 tentativas para acertar o número.")
    tentativas = 2
    perda = 50
else:
    print("Opção incorreta.")


#Escolha do número randomicamente

numero = random.randint(1, 10)
pontos = 100

#Escolha do número pelo usuário

while tentativas > 0:
    escolha = int(input("Escolha um numero entre 1 e 10:"))
    

    if escolha < numero:
        print(f"Infelizmente você errou! O número secreto é maior do que {escolha}")
        pontos -= perda
        
    elif escolha > numero:
        print(f"Infelizmente você errou! O número secreto é menor do que {escolha}") 
        pontos -= perda
    else:
        print("Meus parabéns! Você acertou.")
        break
    tentativas -= 1
    print(f"Restam {tentativas} tentativas e {pontos} pontos.\n")

if tentativas == 0 and escolha !=numero:
    print(f"Suas chances acabaram. O número era {numero}")

