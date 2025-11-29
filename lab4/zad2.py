imiona = ["Szymon", "Patryk", "Karol", "Max", "Wiktoria"]

#a)
print(f"""Alfabetycznie: {sorted(imiona)}""")

#b)

imiona.append("Sara")
imiona.append("Maja")

print(f"""b) {imiona.pop()}""")

#c
imiona.insert(2,"Karolina")

print(imiona)

print(f"""{imiona}""")
odwrocone = imiona.reverse()
print(f"""{odwrocone}""")