

tabuada = int(input("Informe um número e receba sua tabuada: "))
for i in range(1,11):
    resultado = tabuada+i
    print(f"{tabuada} + {i} = {resultado}")
for i in range(1,11):
    resultado = tabuada-i
    print(f"{tabuada} - {i} = {resultado}")
for i in range(1,11):
    resultado = tabuada*i
    print(f"{tabuada} * {i} = {resultado}")
for i in range(1,11):
    resultado = tabuada/i
    print(f"{tabuada} / {i} = {resultado}")