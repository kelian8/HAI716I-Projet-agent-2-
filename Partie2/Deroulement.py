from Robot import *
from Manager import * 

##########################################################
#creation grille avec les robots selon leur positions respectives
grille = [["." for x in range(20)] for y in range(20)]
positions = [(9, 1), (0, 6), (5, 0), (6, 6)]
for x, y in positions:
    grille[y][x] = "r"
##########################################################




##########################################################
#creation des taches/contrats (depart, arrivée)
taches = [
    ((1, 5), (3, 8)),
    ((0, 12), (7, 4)),
    ((15, 2), (9, 19)),
    ((6, 11), (14, 3)),
    ((18, 7), (2, 10))
]
##########################################################




##########################################################
#creation des robots
limite = 35 #limite de deplacement du robot si cest au dela de 40 cases le robot refuse

r1 = Robot((9,1),limite,grille)
r2 = Robot((0,6),limite,grille)
r3 = Robot((5,0),limite,grille)
r4 = Robot((6,6),limite,grille)
##########################################################




##########################################################
#creation du manager
list_robot= [r1,r2,r3,r4]

man = Manager(taches,list_robot)
##########################################################




##########################################################
#deroulement 
tour = 1
while(man.annonce()!=2):
    print(f"Annonce n°{tour}")

    robot = man.choisir()
    cout = robot.effectuer()
    man.nb_livr+=1
    man.cout_tot+=cout
    man.repartition[robot]+=1


    print("==========Rappel des stats==========")
    print(f"Cout total : {man.cout_tot}")
    print(f"Nombre de livraison : {man.nb_livr}")
    print(f"repartition des livraisons : ")
    for cle in man.repartition : 
        print(f"Robot {cle.id} : {man.repartition[cle]} livraisons")
    print("score des robots : ")
    for cle in man.repartition:
        print(f"Robot {cle.id} : {cle.score}")
    print("====================================")

    print(f"###############Fin tour n°{tour }###############")
    tour+=1

##########################################################