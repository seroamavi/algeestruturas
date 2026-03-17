l = []
b = 0
with open("matriculas.txt") as f:
    lines_list = f.readlines()


for i in lines_list:
    x = i.split(" \t")
    l.append(x)


for j in l:
    c = j[1].replace("\n", "")
    j[1] = c

for k in l:
    if len(k[1]) > b:
        b = len(k[1])
        nomezao = k[1]


matr = input("Digite o número da matrícula: ")
for h in l:
    if matr == h[0]:
        print(f"O nome do aluno é: {h[1]}")
print(f"Existem {len(l) - 1} matrículas no sistema")
print(f"O maior nome é {nomezao}!! O ganhador!!")
