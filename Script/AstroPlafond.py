# importation des modules et importation du fichier input.txt
import numpy as np
with open("input.txt", "r") as f:
    EtlInput = list(f)

# initialisation des coordonées absolues des étoiles
EtlAbs = [0]
for i in range(len(EtlInput)):
    if i==0:
        EtlAbs[i] = float(EtlInput[i].rstrip())
    else:
        EtlAbs.append(float(EtlInput[i].rstrip()))

# initialisation des coordonnéees relatives des étoiles
EtlRel = [0, 0]
for i in range(int(len(EtlAbs)/2)):
    if i==0:
        EtlRel[i*3] = EtlAbs[i*2]
        EtlRel[i*3+1] = EtlAbs[i*2+1]
        EtlRel.insert(i*3+2, True)
    else:
        EtlRel.append(EtlAbs[i*2])
        EtlRel.append(EtlAbs[i*2+1])
        EtlRel.insert(i*3+2, True)

# initialisation de variables (oui c'est inutile en python mais c'est joli)
CheckIN = True
DistMax = 0
DistMod = 0
OverDist = 0
OverDistIndex = 0

# demande des paramètres de la pièce
long = int(input('Renseigner la longueur de la pièce en mètre : '))
larg = int(input('Renseigner la largeur de la pièce en mètre : '))
AglPce = int(input("Renseigner l'orientation de la pièce en degrès : "))

# calcul de l'angle de la diagonale de la pièce
AglDiag = np.rad2deg(np.arctan(larg/long))

# update de la valeur des angles relatifs
for i in range(int(len(EtlAbs)/2)):
    EtlRel[i*3] = (EtlAbs[i*2] - AglPce + 360)%360

# calcul de la distance max de l'étoile la plus lointaine
if EtlRel[0] <= AglDiag:
    DistMax = (long/2)/(np.cos(np.deg2rad(EtlRel[0])))
elif AglDiag < EtlRel[0] <= 180-AglDiag:
    DistMax = (larg/2)/(np.cos(np.deg2rad(abs(90-EtlRel[0]))))
elif 180-AglDiag < EtlRel[0] <= 180+AglDiag:
    DistMax = (long/2)/(np.cos(np.deg2rad(abs(180-EtlRel[0]))))
elif 180+AglDiag < EtlRel[0] <= 360-AglDiag:
    DistMax = (larg/2)/(np.cos(np.deg2rad(abs(270-EtlRel[0]))))
elif 360-AglDiag < EtlRel[0]:
    DistMax = (long/2)/(np.cos(np.deg2rad(abs(360-EtlRel[0]))))

# update des distances relatives des étoiles + check si elle rentre dans la pièce
# update du dépassement de distance et du rang de l'étoile
for i in range(int(len(EtlAbs)/2)):
    EtlRel[i*3+1] = EtlAbs[i*2+1]*DistMax
    if EtlRel[i*3] <= AglDiag:
        if EtlRel[i*3+1] > (long/2)/(np.cos(np.deg2rad(EtlRel[i*3]))):
            CheckIN = False
            EtlRel[i*3+2] = False
            if EtlRel[i*3+1] - ((long/2)/(np.cos(np.deg2rad(EtlRel[i*3])))) > OverDist:
                OverDist = EtlRel[i*3+1] - ((long/2)/(np.cos(np.deg2rad(EtlRel[i*3]))))
                OverDistIndex = i
    elif AglDiag < EtlRel[i*3] <= 180-AglDiag:
        if EtlRel[i*3+1] > (larg/2)/(np.cos(np.deg2rad(abs(90-EtlRel[i*3])))):
            CheckIN = False
            EtlRel[i*3+2] = False
            if EtlRel[i*3+1] - ((larg/2)/(np.cos(np.deg2rad(abs(90-EtlRel[i*3]))))) > OverDist:
                OverDist = EtlRel[i*3+1] - ((larg/2)/(np.cos(np.deg2rad(abs(90-EtlRel[i*3])))))
                OverDistIndex = i
    elif 180-AglDiag < EtlRel[i*3] <= 180+AglDiag:
        if EtlRel[i*3+1] > (long/2)/(np.cos(np.deg2rad(abs(180-EtlRel[i*3])))):
            CheckIN = False
            EtlRel[i*3+2] = False
            if EtlRel[i*3+1] - ((long/2)/(np.cos(np.deg2rad(abs(180-EtlRel[i*3]))))) > OverDist:
                OverDist = EtlRel[i*3+1] - ((long/2)/(np.cos(np.deg2rad(abs(180-EtlRel[i*3])))))
                OverDistIndex = i
    elif 180+AglDiag < EtlRel[i*3] <= 360-AglDiag:
        if EtlRel[i*3+1] > (larg/2)/(np.cos(np.deg2rad(abs(270-EtlRel[i*3])))):
            CheckIN = False
            EtlRel[i*3+2] = False
            if EtlRel[i*3+1] - ((larg/2)/(np.cos(np.deg2rad(abs(270-EtlRel[i*3]))))) > OverDist:
                OverDist = EtlRel[i*3+1] - ((larg/2)/(np.cos(np.deg2rad(abs(270-EtlRel[i*3])))))
                OverDistIndex = i
    elif 360-AglDiag < EtlRel[i*3]:
        if EtlRel[i*3+1] > (long/2)/(np.cos(np.deg2rad(abs(360-EtlRel[i*3])))):
            CheckIN = False
            EtlRel[i*3+2] = False
            if EtlRel[i*3+1] - ((long/2)/(np.cos(np.deg2rad(abs(360-EtlRel[i*3]))))) > OverDist:
                OverDist = EtlRel[i*3+1] - ((long/2)/(np.cos(np.deg2rad(abs(360-EtlRel[i*3])))))
                OverDistIndex = i

# update de DistMod si une étoile sort de la chambre et update des coordonnées relatives
if CheckIN == False:
    DistMod = ((EtlRel[OverDistIndex*3+1]-OverDist)/EtlRel[OverDistIndex*3+1])
    for i in range(int(len(EtlAbs)/2)):
        EtlRel[i*3+1] = EtlRel[i*3+1]*DistMod
        EtlRel[i*3+2] = True

# écriture des coordonées finales dans output.txt
with open("output.txt", "w") as f:
    for i in EtlRel:
        if i == True or False:
            f.write("\n")
            continue
        f.write(str(i))
        f.write("\n")
