while True:
    numero = int(input("Informe um número: "))

    if numero == 10:
        break #o comando break é usado para sair de um loop, ou seja, ele interrompe a execução do loop e passa para a próxima linha de código após o loop. No exemplo acima, o loop while irá continuar executando até que o usuário informe o número 10, momento em que o comando break será executado e o loop será interrompido.
    print(numero)


#Exemplo while com continue
while True:
    numero = int(input("Informe um número: "))

    if numero % 2 == 0:
        continue

    if numero == 9:
        break 
    
    print(numero)

#Exemplo utilizando o for para iterar sobre um range de números e utilizar o comando break para interromper a execução do loop quando o número 12 for encontrado.
for numero in range(100):

    if numero == 12:
        break

    print(numero)


for numero in range(100):

    if numero == 12:
        continue #o comando continue é usado para pular a execução do restante do código dentro do loop para a iteração atual e passar para a próxima iteração do loop. No exemplo acima, o loop for irá iterar sobre os números de 0 a 99, mas quando o número 12 for encontrado, o comando continue será executado e o número 12 não será impresso, passando para a próxima iteração do loop.

    print(numero, end=" ")    