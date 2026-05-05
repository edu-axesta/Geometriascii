def rita_kvadrat(sida, tecken):
    for i in range(sida):
        print(tecken * sida)


def rita_triangel(hojd, tecken):
    for i in range(1, hojd+1):
        print(tecken*i)


def rita_cirkel(radie, tecken):
    for y in range(-radie, radie + 1):
        for x in range(-radie, radie + 1):
            if x**2 + y**2 <= radie**2:
                print(tecken, end=" ")
            else:
                print(" ", end=" ")
        print()

def huvudprogram():
    """
    Huvudprogrammet som styr menyn och programflödet.
    """
    while True:
        print("\n--- ASCII MÖNSTER ---")
        print("1. Rita kvadrat")
        print("2. Rita triangel")
        print("3. Rita cirkel")



        val = input("Välj: ")

        if val == "1":
            sida = int(input("Sida: "))
            tecken = input("Tecken (t.ex. *): ")
            rita_kvadrat(sida, tecken)

        elif val == "2":
            hojd = int(input("Höjd: "))
            tecken = input("Tecken (t.ex. *): ")
            rita_triangel(hojd, tecken)

        elif val == "3":
            radie = int(input("Radie: "))
            tecken = input("Tecken (t.ex. *): ")
            rita_cirkel(radie, tecken)
        else:
            print("Ogiltigt val, försök igen.")
# === EXTRA FUNKTIONER FÖR UTMANINGAR ===

def rita_ihalig_kvadrat(sida, tecken):
    """
    Ritar en ihålig kvadrat (endast kantlinjen).
    """
    # TODO: Implementera funktionen
    # Tips: Första och sista raden: tecken * sida
    #       Mellanrader: tecken + " "*(sida-2) + tecken
    pass


def rita_omvand_triangel(hojd, tecken):
    """
    Ritar en omvänd triangel (basen upp, spetsen ner).
    """
    # TODO: Implementera funktionen
    # Tips: for i in range(hojd, 0, -1): print(tecken * i)
    pass


def rita_diamant(hojd, tecken):
    """
    Ritar en diamant (två trianglar som möts).
    """
    # TODO: Implementera funktionen
    # Tips: Först en triangel uppåt, sedan en nedåt (utan mittenraden två gånger)
    pass


def spara_till_fil(figur_namn, innehall, filnamn="figur.txt"):
    """
    Sparar en ASCII-figur till en textfil.

    Parametrar:
        figur_namn (str): Namn på figuren
        innehall (str): Figurens textinnehåll
        filnamn (str): Namn på filen att spara till
    """
    # TODO: Implementera funktionen
    # Tips: Använd filhantering från projekt 1
    pass


# Starta programmet om filen körs direkt
if __name__ == "__main__":
    huvudprogram()
