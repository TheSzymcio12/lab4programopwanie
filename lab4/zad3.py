#a

imie = input("Podaj imie: ")

print(f"""Witaj {imie}""")

#b

wiek = input("Podaj wiek: ")

print(f"""Twój wiek to {wiek}""")

#c

nazwisko = input("Podaj nazwisko: ")

print(f"""{imie[0] + nazwisko[0]} """)

#d

print(nazwisko  * 5)

#e)

polaczone = imie + nazwisko

print(polaczone)

#f)

x = imie[0:(len(imie)//2)] + nazwisko[(len(nazwisko)//2):]

print(x)
