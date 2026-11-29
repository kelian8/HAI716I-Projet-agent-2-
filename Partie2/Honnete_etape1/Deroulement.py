import sys
from pathlib import Path

dossier_parent = Path(__file__).resolve().parent.parent
sys.path.append(str(dossier_parent))


from Robot import *
from Manager import * 
from Logger import logger


##########################################################
#creation grille avec les robots selon leur positions respectives

grille = [["." for x in range(20)] for y in range(20)]
positions = [(9, 1), (0, 1), (1, 0), (19, 19)]
for x, y in positions:
    grille[y][x] = "r"
##########################################################




##########################################################
#creation des taches/contrats (depart, arrivée)
taches = [
    ((0, 12), (7, 4)),
    ((15, 2), (9, 19)),
    ((6, 11), (14, 3)),
    ((18, 7), (2, 10)),
    ((0, 0), (0, 0))
]
##########################################################




##########################################################
#creation des robots
limite = 35 #limite de deplacement du robot si cest au dela de 40 cases le robot refuse

r1 = Robot(positions[0],limite,grille)
r2 = Robot(positions[1],limite,grille)
r3 = Robot(positions[2],limite,grille)
r4 = Robot(positions[3],limite,grille)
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
    logger.info(f"Annonce n°{tour}")

    robot = man.choisir()
    if robot ==None:
        print("Aucun robot n'a voulu accepté ce contrat le déroulement s'arrete ici.")
        break
    cout = robot.effectuer()
    man.nb_livr+=1
    man.cout_tot+=cout
    man.repartition[robot]+=1


    logger.info("==========Rappel des stats==========")
    logger.info(f"Cout total : {man.cout_tot}")
    logger.info(f"Nombre de livraison : {man.nb_livr}")
    logger.info(f"repartition des livraisons : ")
    for cle in man.repartition : 
        logger.info(f"Robot {cle.id} : {man.repartition[cle]} livraisons")
    logger.info("score des robots : ")
    for cle in man.repartition:
        logger.info(f"Robot {cle.id} : {cle.score}")
    logger.info("====================================")

    logger.info(f"###############Fin tour n°{tour }###############")
    tour+=1

##########################################################