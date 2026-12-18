from random import *

# Küsime kasutajalt, mitu täringut ta viskab.
arv = int(input("Sisesta täringute arv: "))

summa = 0

# Viskame valitud arvu täringuid.
for i in range(arv):
    tulemus = randint(1, 6)
    print(tulemus)
    summa = summa + tulemus

print("Täringute summa on:", summa)
