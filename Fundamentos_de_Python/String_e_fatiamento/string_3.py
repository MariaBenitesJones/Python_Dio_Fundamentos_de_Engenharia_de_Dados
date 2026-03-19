nome = "Maria Eduarda Benites Mercadante Rodrigues Jones"

#O índice 0 é usado para acessar o primeiro caractere da string, que é "M" no exemplo acima.
print(nome[0])

print(nome[-1]) #O índice -1 é usado para acessar o último caractere da string, que é "s" no exemplo acima.

#O índice :5 é usado para acessar os caracteres da string do início até o índice 4, ou seja, os primeiros 5 caracteres. No exemplo acima, o resultado será "Maria" que será impresso na tela.
print(nome[:5])

#O índice 14: é usado para acessar os caracteres da string a partir do índice 14 até o final da string. No exemplo acima, o resultado será "Benites Mercadante Rodrigues Jones" que será impresso na tela.
print(nome[14:])


print(nome[14:21]) #O índice 14:20 é usado para acessar os caracteres da string a partir do índice 14 até o índice 19, ou seja, os caracteres entre os índices 14 e 19. No exemplo acima, o resultado será "Benite" que será impresso na tela.


print(nome[14:21:2]) #O índice 14:20:2 é usado para acessar os caracteres da string a partir do índice 14 até o índice 21, pulando de 2 em 2 caracteres. No exemplo acima, o resultado será "Bnts" que será impresso na tela.


print(nome[:]) #O índice : é usado para acessar todos os caracteres da string. No exemplo acima, o resultado será "Maria Eduarda Benites Mercadante Rodrigues Jones" que será impresso na tela.


print(nome[::-1]) #O índice ::-1 é usado para acessar os caracteres da string em ordem inversa. No exemplo acima, o resultado será "senoJ seugirdoR etnadacreM setineB adraudE airaM" que será impresso na tela.

