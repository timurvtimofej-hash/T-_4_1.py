#Ülesanne 1. Kordustega nimed
nimed = ["Mari", "Jaan", "Kati", "Mari", "Jaan", "Anna"]
# Loome uue loendi ilma kordusteta
uued_nimed = []
for nimi in nimed:
    if nimi not in uued_nimed:
        uued_nimed.append(nimi)
print("1. Kordustega nimed:")
print(uued_nimed)
print()
# Ülesanne 2. Vanused
# Vanuste loend
vanused = [16, 18, 17, 20, 19, 16]
# Leiame suurima, väikseima ja summa
print("2. Vanused:")
print("Surim vanus:", max(vanused))
print("Väikseim vanus:", min(vanused))
print("Vanuste summa:", sum(vanused))
print("Keskmine vanus:", sum(vanused)/ len(vanused))
print()
# Ülesanne 3. Tärnide lintdiagramm
# Arvude loend
arvud = [18, 19, 32, 41, 52, 12]
print("3. Tärnide lintdiagramm:")
# Iga arvu jaoks väljastame vastava arvu tärne
for arv in arvud:
    print("*" * arv)
print()
# Ülesanne 4. Arvud
# Arvude loend
arvud = [10, 20, 30, 40, 50]
# Leiame suurima arvu
suurim = max(arvud)
# Jagame suurima arvu loendi pikkusega
tulemus = suurim / len(arvud)
# Asendame suurima arvu tulemusega
indeks = arvud.index(suurim)
arvud[indeks] = tulemus
print("4. Arvud:")
print(arvud)
print()
# Ülesanne 9. Postiindeks
# Küsime kasutajalt postiindeksi
indeks = input("Sisesta Eesti postiindeks. ")
# Kontrollime kas indeks koosneb viiest numbrist
if len(indeks) == 5 and indeks.isdigit():
    #Leiame esimese numbbri
    number = indeks[0]
    # Määrame piirkonna
    if number == "1":
        piirkond = "Tallinn"
        vastus = "Mine merele"
    elif number == "2":
        piirkond = "Narva, Narva-Jõusuu"
        vastus = "Mine merele"
    elif number == "3":
        piirkond = "Kohtla-Järve"
        vastus = "Mine merele"
    elif number == "4":
        iirkond = "Ida-Virumaa, Lääne-Virumaa, Jõgeva maakond"
        vastus = "Mine metsa!"
    elif number == "5":
        piirkond = "Tartu linn"
        vastus = "Mine metsa!"
    elif number == "6":
        piirkond = "Tartu maakond, Põlva, Võru, Valga"
        vastus = "Mine metsa!"
    elif number == "7":
        piirkond = "Viljandimaa, Järvamaa, Harjumaa, Raplamaa"
        vastus = "Mine metsa!"
    elif number == "8":
        piirkond = "Pärnumaa"
        vastus = "Mine metsa!"
    elif number == "9":
        piirkond = "Läänemaa, Hiiumaa, Saaremaa"
        vastus = "Mine metsa!"
    print("Piirkond:", piirkond)
    print(vastus)

else:
    print("Viga! Postiindeks peab sisaldama täpselt 5 numbrit.")