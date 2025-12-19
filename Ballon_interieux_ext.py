import csv
import matplotlib.pyplot as plt

table = []

# Lecture du fichier CSV (séparateur ;)
with open("Donnees.csv", "r", encoding="utf-8") as fichier:
    lecteur = csv.reader(fichier, delimiter=';')
    entete = next(lecteur)   # ignore l'en-tête

    for ligne in lecteur:
        table.append(ligne)

# Listes pour les températures
temp_int = []
temp_ext = []

# Récupération des colonnes
for ligne in table:
    temp_int.append(float(ligne[5]))   # Température intérieure
    temp_ext.append(float(ligne[6]))   # Température extérieure

print(float(ligne[5]))
print(float(ligne[6]))

# Graphique
plt.figure()
plt.plot(temp_int, label="Température intérieure")
plt.plot(temp_ext, label="Température extérieure")
plt.xlabel("Mesures")
plt.ylabel("Température (°C)")
plt.title("Températures intérieure et extérieure")
plt.legend()
plt.grid()
plt.show()
