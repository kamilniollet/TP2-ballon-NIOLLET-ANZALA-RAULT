from pylab import *
import csv
from mpl_toolkits.mplot3d import Axes3D   # <-- ajout 3D

with open("Donnees.csv") as fic:
    reader = csv.reader(fic, delimiter=";")
    next(reader)

    Updt = [i for i in reader]
    UpdtLen = range(len(Updt))

    # Temps 
    nsT = [Updt[i][0] for i in UpdtLen]
    sT = [nsT[i].split(":") for i in range(len(nsT))]

    time_sec = []
    for i in range(len(sT)):
        h = int(sT[i][0])
        m = int(sT[i][1])
        s = float(sT[i][2])
        time_sec.append(h*60 + m + s/60)

    timestamp = [t - time_sec[0] for t in time_sec]

    # Latitude ,kongitude ,altitude, map

    Lat = [float(Updt[i][1]) for i in UpdtLen]  # X
    Lon = [float(Updt[i][2]) for i in UpdtLen]  # Z
    Alt = [float(Updt[i][3]) for i in UpdtLen]  # Y

    Lat0 = Lat[0]
    Lon0 = Lon[0]

    Xmap = [Lat[i] - Lat0 for i in range(len(Lat))]
    Zmap = [Lon[i] - Lon0 for i in range(len(Lon))]

    # hdop

    HDOP = [Updt[i][4] for i in UpdtLen]

    # temp int et ext 

    IntTemp = [Updt[i][5] for i in UpdtLen]
    ExtTemp = [Updt[i][6] for i in UpdtLen]

    # humidité pression 

    Hmdt = [Updt[i][7] for i in UpdtLen]
    Pres = [Updt[i][8] for i in UpdtLen]

    # vitesse

    Speed = [Updt[i][15] for i in UpdtLen]

fig = figure()
fig2 = figure()
ax = fig.add_subplot(111, projection='3d')
hdop = fig2.add_subplot(111)

ax.plot(Xmap, Alt, Zmap)

start_idx = 0
end_idx = -1
max_alt_idx = Alt.index(max(Alt))

ax.scatter(Xmap[start_idx], Alt[start_idx], Zmap[start_idx], color="green", s=50, label="Départ")
ax.scatter(Xmap[max_alt_idx], Alt[max_alt_idx], Zmap[max_alt_idx],color="red", s=50, label=f"Altitude max = {int(max(Alt))} m")
ax.scatter(Xmap[end_idx], Alt[end_idx], Zmap[end_idx],color="blue", s=50, label="Atterrissage")

ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Z")
ax.set_title("Trajectoire 3D du ballon")

hdop.plot(timestamp, [float(h) for h in HDOP])
hdop.set_xlabel("Timestamp (minutes)")
hdop.set_ylabel("HDOP")
hdop.set_ylim(0, 6)
hdop.set_title("TPrécision du gps au cours du temps (plus le HDOP tend vers 0, plus le gps est précis)")

show()
