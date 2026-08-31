print("Anna pelaajan nimi:")
nimi = input()
print("Anna pelaajan ikä:")
ikä = input()
print(f"Pelaajan nimi: {nimi}")
print(f"Pelaajan ikä: {ikä}")

if int(ikä) < 12:
    print("Olet liian nuori pelaamaan peliä, peli sulkeutuu.")
else:
    print("Tervetuloa pelaamaan peliä!")
print("\nPäävalikko:")
print("1. aloita")
print("2. lopeta")
print("3. ohjeet")
print("4. pelaajan tiedot")
print("5. sammuta")
syöte = input("Valitse vaihtoehto (1-5): ")
while syöte != "5":
    if syöte == "1":
        print(f"Peliä ei ole vielä tehty valmiiksi, mutta voit aloittaa pelin myöhemmin.")
    elif syöte == "2":
        print(f"Peli lopetetaan.")
    elif syöte == "3":
        print(f"Näytetään ohjeet...")
    elif syöte == "4":
        print(f"Pelaajan nimi: {nimi}")
        print(f"Pelaajan ikä: {ikä}")
    print("\nPäävalikko:")
    print("1. aloita")
    print("2. lopeta")
    print("3. ohjeet")
    print("4. pelaajan tiedot")
    print("5. sammuta")
    syöte = input("Valitse vaihtoehto (1-5): ")
