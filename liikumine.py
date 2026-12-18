def leia_aeg(sihtkoht, transport):
    # Autoga liikumise ajad minutites.
    ajad = {
        "töö": 40,
        "trenn": 30,
        "pood": 20
    }

    # Kontrollime, kas sihtkoht on olemas.
    if sihtkoht not in ajad:
        return None

    aeg = ajad[sihtkoht]

    # Arvutame aja transpordivahendi järgi.
    if transport == "auto":
        return aeg
    elif transport == "buss":
        return aeg * 1.5
    elif transport == "ratas":
        return aeg * 2.5
    else:
        return None


sihtkoht = input("Sisesta sihtkoht (töö, trenn, pood): ").lower()
transport = input("Sisesta transpordivahend (ratas, buss, auto): ").lower()

aeg = leia_aeg(sihtkoht, transport)

if aeg is None:
    print("Vale sihtkoht või transpordivahend!")
else:
    print(f"Ada jõuab kohale {aeg:g} minutiga.")
