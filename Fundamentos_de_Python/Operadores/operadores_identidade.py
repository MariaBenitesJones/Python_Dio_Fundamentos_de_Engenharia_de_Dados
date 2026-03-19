# Operadores de identidade, são usados para comparar a identidade de objetos, ou seja, se eles são o mesmo objeto na memória. Os operadores de identidade são "is" e "is not". O operador "is" retorna True se os operandos forem o mesmo objeto(se estão no mesmo local da memoria), e False caso contrário. O operador "is not" retorna True se os operandos não forem o mesmo objeto, e False caso contrário.

saldo = 1000
saque = 1000

print(saldo is saque) 
print(saldo is not saque)