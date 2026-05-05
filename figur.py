import math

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

def rita_blomma(kronblad, storlek, tecken):
    c = storlek

    for y in range(2 * storlek + 1):
        for x in range(2 * storlek + 1):

            dx, dy = x - c, y - c
            r = math.sqrt(dx*dx + dy*dy)
            v = math.atan2(dy, dx)

            # blomform med vågor (kronblad)
            blom = math.sin(kronblad * v)

            if r < storlek * (0.6 + 0.4 * blom):
                print(tecken, end="")
            else:
                print(" ", end="")

        print()


def rita_diamant(hojd, tecken):
    for i in range(hojd):
        print(" " * (hojd - i - 1) + tecken * (2 * i + 1))
    for i in range(hojd - 2, -1, -1):
        print(" " * (hojd - i - 1) + tecken * (2 * i + 1))

def huvudprogram():
    """
    Huvudprogrammet som styr menyn och programflödet.
    """
    while True:
        print("\n--- ASCII MÖNSTER ---")
        print("1. Rita kvadrat")
        print("2. Rita triangel")
        print("3. Rita cirkel")
        print("4. Rita blomma")
        print("5. Rita diamant")
        print("6. Avsluta.")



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

        elif val == "4":
            kronblad = int(input("Antal kronblad: "))
            storlek = int(input("Storlek: "))
            tecken = input("Tecken (t.ex. *): ")
            rita_blomma(kronblad, storlek, tecken)

        elif val == "5":
            hojd = int(input("Höjd på diamanten: "))
            tecken = input("Tecken (t.ex. *): ")
            rita_diamant(hojd, tecken)

        elif val == "6":
            print("Hejdå!")
            break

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
