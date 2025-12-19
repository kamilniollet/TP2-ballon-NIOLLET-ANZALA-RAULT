
import matplotlib.pyplot as plt
import csv
table= []
with open('Donnees.csv','r') as csvfile:
	Donnees=csv.reader(csvfile,delimiter=';')
	for ligne in Donnees:
		table.append(ligne)
del(table[0])
AT = []
LB = []
ATMT = []
PP = []

compteur = 0
comparaisonnb = 0
comparaison = 0
for i in table:
	AT.append(float(i[3]))
	compteur += 1
	if comparaisonnb <= float(i[3]):
		comparaisonnb = float(i[3])
		comparaison = compteur-1
		
for i in range(len(table)):
	LB.append(i)
	if i <= comparaison:
		ATMT.append(float(table[i][3]))
		PP.append(i)

		
plt.plot(LB,AT)
plt.plot(PP,ATMT)
plt.show()
