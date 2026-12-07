#Converta as seguintes expressões matemáticas para que possam ser calculadas usando o interpretador Python.10 + 20 × 30 42 ÷ 30 (94 + 2) × 6 - 1

conta0 = 10 + 20 * 30 / 42 / 30 * (94 + 2) * 6 - 1
conta1 = 10 + 20 * 30
conta2 = 42 / 30
conta3 = (94 + 2) * 6 - 1

contas = [conta0, conta1, conta2, conta3]

for i in range(len(contas)):
    print(f"conta{i} = {contas[i]}")