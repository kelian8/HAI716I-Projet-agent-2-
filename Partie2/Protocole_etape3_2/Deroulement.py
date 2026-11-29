import sys
from pathlib import Path

from Robot import *
from RobotBeteEtMalhonnete import * 
from RobotMalinEtMalhonnete import * 
from Manager import * 

dossier_parent = Path(__file__).resolve().parent.parent
sys.path.append(str(dossier_parent))


from Logger import logger

##########################################################
#creation grille avec les robots selon leur positions respectives

grille = [["." for x in range(20)] for y in range(20)]
positions = [(9, 1), (0, 1), (1, 0), (5, 19),(5,19),(7,7)]
for x, y in positions:
    grille[y][x] = "r"
##########################################################




##########################################################
#creation des taches/contrats (depart, arrivée)
"""taches = [
    ((0, 12), (7, 4)),
    ((15, 2), (9, 19)),
    ((6, 11), (14, 3)),
    ((18, 7), (2, 10)),
    ((0, 0), (0, 0))
]
"""

taches = [
    ((3, 15), (17, 8)),
    ((12, 4), (1, 18)),
    ((19, 13), (5, 2)),
    ((8, 17), (14, 11)),
    ((2, 6), (16, 16)),
    ((11, 0), (4, 14)),
    ((17, 3), (0, 9)),
    ((5, 19), (13, 5)),
    ((10, 8), (18, 1)),
    ((1, 12), (9, 6)),
    ((7, 2), (15, 17)),
    ((0, 5), (12, 14)),
    ((14, 9), (3, 18)),
    ((6, 16), (19, 4)),
    ((18, 0), (2, 13)),
    ((4, 11), (11, 19)),
    ((9, 3), (16, 12)),
    ((15, 15), (0, 2)),
    ((2, 18), (13, 7)),
    ((17, 10), (5, 0)),
    ((8, 6), (19, 16)),
    ((1, 3), (10, 14)),
    ((13, 12), (4, 1)),
    ((6, 0), (18, 18)),
    ((16, 5), (3, 13)),
    ((0, 17), (11, 6)),
    ((12, 19), (7, 4)),
    ((5, 8), (15, 1)),
    ((19, 7), (2, 16)),
    ((9, 14), (0, 4)),
    ((3, 1), (14, 17)),
    ((11, 11), (18, 3)),
    ((7, 19), (1, 8)),
    ((16, 13), (6, 2)),
    ((4, 5), (12, 18)),
    ((18, 16), (9, 0)),
    ((2, 10), (17, 5)),
    ((13, 6), (0, 19)),
    ((8, 12), (15, 3)),
    ((1, 16), (10, 7)),
    ((14, 0), (5, 18)),
    ((6, 9), (19, 12)),
    ((17, 18), (3, 6)),
    ((0, 11), (12, 2)),
    ((10, 16), (18, 9)),
    ((5, 3), (14, 13)),
    ((19, 19), (7, 10)),
    ((3, 12), (16, 4)),
    ((12, 7), (1, 15)),
    ((8, 0), (17, 14)),
    ((15, 6), (4, 19)),
    ((2, 4), (11, 17)),
    ((18, 11), (6, 1)),
    ((7, 13), (19, 5)),
    ((0, 2), (13, 16)),
    ((11, 18), (3, 9)),
    ((16, 8), (5, 14)),
    ((4, 17), (14, 6)),
    ((9, 1), (18, 15)),
    ((1, 9), (12, 3)),
    ((13, 19), (2, 7)),
    ((6, 4), (17, 11)),
    ((19, 2), (8, 18)),
    ((3, 17), (15, 9)),
    ((10, 5), (0, 13)),
    ((17, 6), (4, 16)),
    ((5, 12), (19, 0)),
    ((14, 14), (7, 1)),
    ((2, 0), (11, 13)),
    ((18, 4), (6, 17)),
    ((8, 19), (16, 7)),
    ((0, 14), (13, 5)),
    ((12, 2), (3, 16)),
    ((7, 8), (18, 19)),
    ((15, 18), (1, 4)),
    ((4, 2), (10, 17)),
    ((19, 10), (5, 6)),
    ((9, 17), (16, 0)),
    ((1, 5), (14, 12)),
    ((13, 8), (2, 19)),
    ((6, 14), (17, 3)),
    ((16, 1), (8, 11)),
    ((3, 9), (12, 16)),
    ((11, 4), (19, 18)),
    ((5, 16), (0, 7)),
    ((18, 13), (7, 2)),
    ((2, 15), (15, 5)),
    ((14, 3), (4, 18)),
    ((8, 10), (17, 0)),
    ((0, 19), (11, 8)),
    ((12, 13), (3, 1)),
    ((7, 5), (19, 14)),
    ((16, 17), (5, 9)),
    ((4, 8), (13, 19)),
    ((10, 2), (1, 16)),
    ((19, 5), (6, 12)),
    ((3, 14), (15, 0)),
    ((14, 18), (2, 5)),
    ((6, 7), (18, 12)),
    ((17, 1), (9, 19))
]

##########################################################




##########################################################
#creation des robots
limite = 50 #limite de deplacement du robot si cest au dela de 40 cases le robot refuse

r1 = Robot(positions[0],limite,grille)
r2 = Robot(positions[1],limite,grille)
r3 = Robot(positions[2],limite,grille)
r4 = Robot(positions[3],limite,grille)
r5 = RobotBeteEtMalhonnete(positions[4],limite,grille)
r6 = RobotMalinEtMalhonnete(positions[5],limite,grille)
##########################################################




##########################################################
#creation du manager
list_robot= [r1,r2,r3,r4,r5,r6]

man = Manager(taches,list_robot)
##########################################################




##########################################################
#deroulement 
tour = 1
while man.taches:
    logger.info(f"Annonce n°{tour}")

    man.annonce()
    r = None
    robot_cout = man.choisir(r)

    livraison_reussie = False

    while robot_cout is not None:
        robot = robot_cout[0]
        gain = robot_cout[1]

        cout = robot.effectuer(gain)

        if cout is not None:
            livraison_reussie = True
            break

        r = robot
        robot_cout = man.choisir(r)

    if not livraison_reussie:
        logger.info("Aucun robot n'a réussi le contrat.")
        break

    man.taches.pop()
    man.nb_livr += 1
    man.cout_tot += cout
    man.repartition[robot] += 1

    logger.info("==========Rappel des stats==========")
    logger.info(f"Cout total : {man.cout_tot}")
    logger.info(f"Nombre de livraison : {man.nb_livr}")
    logger.info("Répartition des livraisons :")

    for cle in man.repartition:
        logger.info(f"Robot {cle.id} : {man.repartition[cle]} livraisons")

    logger.info("Score des robots :")
    for cle in man.repartition:
        logger.info(f"Robot {cle.id} : {cle.score}")

    logger.info("====================================")
    logger.info(f"###############Fin tour n°{tour}###############")

    tour += 1

##########################################################