MAIOR_IDADE = 18

idade = int(input("Informe a sua idade: "))

#Opção 1

if idade >= MAIOR_IDADE:
    print("Voce é maior de idade, pode tirar a CNH.")

if idade < MAIOR_IDADE:
    print("Voce é menor de idade, não pode tirar a CNH.")

#Opção 2

if idade >= MAIOR_IDADE:
    print("Voce é maior de idade, pode tirar a CNH.")
else:
    print("Voce é menor de idade, não pode tirar a CNH.")

#Opção 3 no exemplo que criei acabou tendo aninhamento de if (outros exemplos sobre está no arquivo estrutura_condicional_aninhada.py)

if idade >= MAIOR_IDADE:
    finalizou_aulas_teoricas = input("Voce finalizou as aulas teoricas? (s/n): ")

    if idade >= MAIOR_IDADE and finalizou_aulas_teoricas == "s":
        print("Voce é maior de idade e finalizou as aulas teoricas, pode iniciar as aulas praticas")

    elif idade >= MAIOR_IDADE and finalizou_aulas_teoricas == "n":
        print("Voce é maior de idade, mas não finalizou as aulas teoricas, não pode iniciar as aulas praticas") 

else:
    print("Voce não atende aos requisitos para fazer as aulas teoricas e as praticas.")