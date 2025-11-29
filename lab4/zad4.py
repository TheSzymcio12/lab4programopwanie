zdanie = input("Podaj zdanie: ")
alfabet = ["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","r","s","t","u","w","x","y","z"]

for i in zdanie:
    print(i)
    for zdanie[i] in alfabet:
        if i in alfabet == True:
            print(f"{i} tak")
        else:
            print(f"{i} nie")
    


