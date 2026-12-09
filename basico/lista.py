lista = ["charmander", "bulbasauro", "squirtle"]
print(lista)
print(lista[0])
print(lista[-1])
print(len(lista))
print(type(lista))
lista2 = ["charmander",1,True, "charmander", "charmander", "bulbasauro", "squirtle"]
print(lista)
print(lista[2:4])
print(len(lista2))
print(type(lista2))

lista3 = list(("charmander",1,True, "charmander", "charmander", "bulbasauro", "squirtle"))
print(lista3)
lista.append("pikachu")
print(lista)
lista.remove("bulbasauro")
print(lista)