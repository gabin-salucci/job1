def cesar(message, decalage):
    resultat = ""
    for c in message:
        if 'a' <= c <= 'z':
            resultat += chr((ord(c) - ord('a') + decalage) % 26 + ord('a'))
        elif 'A' <= c <= 'Z':
            resultat += chr((ord(c) - ord('A') + decalage) % 26 + ord('A'))
        else:
            resultat += c
    return resultat


texte = input("Message : ")
decal = int(input("Décalage : "))
print("Résultat :", cesar(texte, decal))