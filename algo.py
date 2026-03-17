l = []
with open("matriculas.txt") as f:
    lines_list = f.readlines()


for i in lines_list:
    x = i.split(" \t")
    l.append(x)


for j in l:
    c = j[1].replace("\n", "")
    j[1] = c

print(l)
print(f"Existem {len(l) - 1} matrículas no sistema")
