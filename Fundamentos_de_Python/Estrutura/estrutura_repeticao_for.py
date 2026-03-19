texto = input("informe um texto: ")
VOGAIS = "AEIOU"

#Exemplo utilizando o for para iterar sobre cada letra do texto e verificar se é uma vogal, caso seja, imprimir a letra.
for letra in texto:
    if letra.upper() in VOGAIS:
        print(letra, end=", ")

print()

#Exemplo com else

#for letra in texto:
#    if letra.upper() in VOGAIS:
#        print(letra, end=", ")
#else:   
#    print()
#    print("Executa no final do laço")


#Exemplo utilizando a funcao built-in range()
for numero in range(0, 51, 5):
    print(numero, end=" ")