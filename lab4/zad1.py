#definiowanie listy
moja_lista = [1,17,3,5,3,4,86,90,2,21]

#odwołanie do pierwszego/ostatniego elementu listy
print(f"""Pierwszy element: {moja_lista[0]}
Drugi element: {moja_lista[-1]}""")

#zwraca długość listy (liczbę elementów)
print(f"""Długość listy: {len(moja_lista)} elementów""")

#zwraca największa/najmniejszą wartość z list
print(f"""Największa: {max(moja_lista)}
Najmniejsza: {min(moja_lista)}""")

#zwraca sumę elementów listy
print(f"""Suma elementów: {sum(moja_lista)}""")

#Sortuje elementy listy (od najmniejszego lub alfabetycznie

print(f"""Lista posortowana: {sorted(moja_lista)} """)

#dodanie kolejnego elementu na końcu listy
moja_lista.append(6)
print(f"""Dodanie elementu na końcu: {moja_lista} """)

#wstawienie elementu w określonym indeksie i oraz odpowiednie przesunięcie 
# kolejnych elementów
print(f"""Przed: {moja_lista}""")
print(f"""Wstawienie elementu do konkretnego indeksu: {moja_lista.insert(3,5)} """)

#zwrócenie ostatniego elementu z listy z jednoczesnym usunięciem go z niej
moja_lista.pop(1)
print(f"""{moja_lista}""")


#odwrócenie kolejności elementów w liście
moja_lista.reverse()
print(f"""Odwrocenie kolejności: {moja_lista} """)

#łączenie dwóch list w jedną Pięciokrotne powtórzenie wartości listy1 w nowej liście
lista_druga = ["a","b","c","d"]
lista_polaczona = moja_lista + lista_druga
listaM = lista_polaczona * 5
print(f"""Połączona lista: {lista_polaczona} """) 
print(f"""Wypisanie listy 5 razy: {listaM}""")

#Wycinek listy: - od początku do elementu n -
#od elementu o indeksie m do końca - dany
#zakres elementów m-n z krokiem k (jak wrange) - odwrócenie listy
print(f"""
{moja_lista[ :1]}
{moja_lista[1: ]}
{moja_lista[1:2:3]}
{moja_lista[::-1]} """)

