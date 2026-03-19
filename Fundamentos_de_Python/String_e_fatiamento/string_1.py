from ntpath import join


nome = "mARiA"

print(nome.upper()) #O método upper() é usado para converter todos os caracteres de uma string para maiúsculas. No exemplo acima, a string "Maria" será convertida para "MARIA" e impressa na tela.

print(nome.lower()) #O método lower() é usado para converter todos os caracteres de uma string para minúsculas. No exemplo acima, a string "Maria" será convertida para "maria" e impressa na tela.

print(nome.title()) #O método title() é usado para converter a primeira letra de cada palavra em uma string para maiúscula e as demais letras para minúscula. No exemplo acima, a string "Maria" já está no formato correto, então o resultado será "Maria" e será impresso na tela.

texto = "  Olá mundo!      "

print(texto.strip() + ".") #O método strip() é usado para remover os espaços em branco no início e no final de uma string. No exemplo acima, a string "  Olá mundo!      " tem espaços em branco no início e no final, então o método strip() irá removê-los e o resultado será "Olá mundo!" que será impresso na tela.

print(texto.lstrip() + ".") #O método lstrip() é usado para remover os espaços em branco no início de uma string. No exemplo acima, a string "  Olá mundo!      " tem espaços em branco no início, então o método lstrip() irá removê-los e o resultado será "Olá mundo!      " que será impresso na tela.

print(texto.rstrip() + ".") #O método rstrip() é usado para remover os espaços em branco no final de uma string. No exemplo acima, a string "  Olá mundo!      " tem espaços em branco no final, então o método rstrip() irá removê-los e o resultado será "  Olá mundo!" que será impresso na tela.

menu = "Python"

print(menu.center(14))
print(menu.center(14, "#"))
print("-".join(menu)) #O método join() é usado para concatenar os elementos de uma lista ou tupla em uma string, usando um separador especificado. No exemplo acima, a string "Python" é passada como argumento para o método join(), e o separador é o caractere "-", então o resultado será "-P-y-t-h-o-n-" que será impresso na tela.