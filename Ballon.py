import csv
import matplotlib.pyplot as plt

table = []

# Lecture du fichier CSV avec séparateur ;
with open("Donnees.csv", "r", encoding="utf-8") as fichier:
    lecteur = csv.reader(fichier, delimiter=';')
    entete = next(lecteur)

    for ligne in lecteur:
        table.append(ligne)

# Récupération des colonnes
temps = []
temp_int = []
temp_ext = []

for ligne in table:
    temp_int.append(float(ligne[4]))
    temp_ext.append(float(ligne[5]))

# Températures intérieure et extérieure
plt.figure()
plt.plot(temps, temp_int, label="Température intérieure")
plt.plot(temps, temp_ext, label="Température extérieure")
plt.xlabel("Temps (s)")
plt.ylabel("Température (°C)")
plt.title("Températures intérieure et extérieure")
plt.legend()
plt.grid()
plt.show()

