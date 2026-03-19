nome = "Maria"
idade = 21
profissao = "Desenvolvedora"
linguagem = "Python"
saldo = 45.435

dados = {"nome": "Maria", "idade": 21, "profissao": "Desenvolvedora", "linguagem": "Python"}


print("Nome: %s Idade: %d "%(nome, idade))

print("Nome: {} Idade: {} ".format(nome, idade))
print("Nome: {1} Idade: {0} ".format(idade, nome))

print("Nome: {nome} Idade: {idade} ".format(idade=idade, nome=nome))
print("Nome: {nome} Idade: {idade} ".format(**dados))

print(f"Nome: {nome} Idade: {idade}")
print(f"Nome: {nome} Idade: {idade} Saldo: {saldo}")
print(f"Nome: {nome} Idade: {idade} Saldo: {saldo:10.2f}") #O formato :10.2f é usado para formatar um número de ponto flutuante com 10 caracteres de largura e 2 casas decimais. No exemplo acima, o valor da variável saldo será formatado com 10 caracteres de largura, preenchendo com espaços em branco à esquerda se necessário, e exibindo apenas 2 casas decimais. O resultado será "Saldo:     45.44" que será impresso na tela.