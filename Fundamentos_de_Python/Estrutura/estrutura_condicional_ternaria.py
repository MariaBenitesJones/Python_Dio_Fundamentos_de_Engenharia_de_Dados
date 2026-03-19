saldo = 1000
saque = 1250

status = "Sucesso" if saldo >= saque else "Falha"

print(f"{status} ao realizar o saque")