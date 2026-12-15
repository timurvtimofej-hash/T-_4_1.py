# #Ülesanne 1. Kordustega nimed
# nimed = ["Mari", "Jaan", "Kati", "Mari", "Jaan", "Anna"]
# # Loome uue loendi ilma kordusteta
# uued_nimed = []
# for nimi in nimed:
#     if nimi not in uued_nimed:
#         uued_nimed.append(nimi)
# print("1. Kordustega nimed:")
# print(uued_nimed)
# print()
# # Ülesanne 2. Vanused
# # Vanuste loend
# vanused = [16, 18, 17, 20, 19, 16]
# # Leiame suurima, väikseima ja summa
# print("2. Vanused:")
# print("Surim vanus:", max(vanused))
# print("Väikseim vanus:", min(vanused))
# print("Vanuste summa:", sum(vanused))
# print("Keskmine vanus:", sum(vanused)/ len(vanused))
# print()
# # Ülesanne 3. Tärnide lintdiagramm
# # Arvude loend
# arvud = [18, 19, 32, 41, 52, 12]
# print("3. Tärnide lintdiagramm:")
# # Iga arvu jaoks väljastame vastava arvu tärne
# for arv in arvud:
#     print("*" * arv)
# print()
# # Ülesanne 4. Arvud
# # Arvude loend
# arvud = [10, 20, 30, 40, 50]
# # Leiame suurima arvu
# suurim = max(arvud)
# # Jagame suurima arvu loendi pikkusega
# tulemus = suurim / len(arvud)
# # Asendame suurima arvu tulemusega
# indeks = arvud.index(suurim)
# arvud[indeks] = tulemus
# print("4. Arvud:")
# print(arvud)
# print()
# # Ülesanne 9. Postiindeks
# # Küsime kasutajalt postiindeksi
# indeks = input("Sisesta Eesti postiindeks. ")
# # Kontrollime kas indeks koosneb viiest numbrist
# if len(indeks) == 5 and indeks.isdigit():
#     #Leiame esimese numbbri
#     number = indeks[0]
#     # Määrame piirkonna
#     if number == "1":
#         piirkond = "Tallinn"
#         vastus = "Mine merele"
#     elif number == "2":
#         piirkond = "Narva, Narva-Jõusuu"
#         vastus = "Mine merele"
#     elif number == "3":
#         piirkond = "Kohtla-Järve"
#         vastus = "Mine merele"
#     elif number == "4":
#         iirkond = "Ida-Virumaa, Lääne-Virumaa, Jõgeva maakond"
#         vastus = "Mine metsa!"
#     elif number == "5":
#         piirkond = "Tartu linn"
#         vastus = "Mine metsa!"
#     elif number == "6":
#         piirkond = "Tartu maakond, Põlva, Võru, Valga"
#         vastus = "Mine metsa!"
#     elif number == "7":
#         piirkond = "Viljandimaa, Järvamaa, Harjumaa, Raplamaa"
#         vastus = "Mine metsa!"
#     elif number == "8":
#         piirkond = "Pärnumaa"
#         vastus = "Mine metsa!"
#     elif number == "9":
#         piirkond = "Läänemaa, Hiiumaa, Saaremaa"
#         vastus = "Mine metsa!"
#     print("Piirkond:", piirkond)
#     print(vastus)
# else:
#     print("Viga! Postiindeks peab sisaldama täpselt 5 numbrit.") 
#. Ülesanne 17. Töötajate andmed
# Töötajate andmed

nimed = ["Ivan", "Anna", "Mark", "Maria", "Oleg"]
palgad = [1200, 1500, 1800, 1000, 2000]
vanused = [25, 30, 35, 22, 40]

# 1. Suurima palgaga töötaja
suurim_palk = max(palgad)
indeks = palgad.index(suurim_palk)

print("Suurima palgaga töötaja:", nimed[indeks])
print("Tema palk:", suurim_palk)

# 2. Keskmine palk
keskmine = sum(palgad) / len(palgad)
print("Keskmine palk:", round(keskmine, 2))

# 3. Töötajate arv, kes teenivad üle keskmise
arv = 0

for palk in palgad:
    if palk > keskmine:
        arv += 1

print("Üle keskmise teenivad:", arv)

# 4. Keskmine vanus kahes grupis
vanused_alla = []
vanused_yle = []

for i in range(len(palgad)):
    if palgad[i] <= keskmine:
        vanused_alla.append(vanused[i])
    else:
        vanused_yle.append(vanused[i])

print("Keskmine vanus (palk <= keskmine):", sum(vanused_alla) / len(vanused_alla))
print("Keskmine vanus (palk > keskmine):", sum(vanused_yle) / len(vanused_yle))
