ingredientes = ["farinha","açucar", "ovos", "leite"]
for ingrediente in ingredientes:
    print(f"colocando {ingrediente}")

for n in range(0,10):
    print(n)

desafios = ["nadar","correr","escalar"]
for i,desafio in enumerate(desafios, start=1):
    print(f"{i},{desafio}")  #isso e legal enumeração "automatica"

contador=10

while contador > 0: #enquanto nao acabar nao sai o ja
    print(f"{contador}")
    contador-=1
print("ja")