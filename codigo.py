print("=== Bem-Vindo ao game dos numeros === ")
print("O objetivo do jogo e adivinhar o numero secreto, que esta entre 1 e 10")
        numsecreto = 15
tentativas = 5
while tentativas > 0:
    print("Voce tem ", "tentativas", " tentativas")
    num = int(input("Digite um numero: "));
    if num = numsecreto:
        print("Parabens, voce acertou o numero secreto!")
        break
    else num < numsecreto:
        print("O numero secreto é maior que ", num)
    else:
        print("O numero secreto é menor que ", num);
    tentativas -= 1
