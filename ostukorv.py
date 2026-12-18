ostukorv = []

while True:
    toode = input(
        "Lisa toode ostukorvi (toote nimi) või vaata sisestatuid tooteid ('q'): "
    )

    if toode.lower() == "q":
        break

    if toode.strip():
        ostukorv.append(toode.strip())


# Sorteerime tooted tähestiku järjekorras.
ostukorv.sort(key=str.lower)

print("Ostukorvis on", len(ostukorv), "toodet:")

# Näitame kõiki ostukorvis olevaid tooteid.
i = 0
while i < len(ostukorv):
    print(ostukorv[i].capitalize())
    i += 1
