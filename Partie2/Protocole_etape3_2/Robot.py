from collections import deque
import sys
import random
from pathlib import Path
dossier_parent = Path(__file__).resolve().parent.parent
sys.path.append(str(dossier_parent))
from Logger import logger



class Robot :
    compteur = 1;

    pos : (int,int);
    id : int;
    contrat : ((int,int),(int,int))
    prop : ((int,int),(int,int))
    score : int
    cout_annonce: int
    cout_reel:int
    limite : int
    grille : list[list]

    def __init__(self, pos,limite,grille):
        self.pos = pos;
        self.id = Robot.compteur;
        self.contrat = None;
        self.prop = ((None,None),(None,None))
        self.score=0
        Robot.compteur+=1;
        cout_reel=None
        self.limite=limite
        self.grille = grille


    #calcule si le un chemin entre 2 positions est possible et si oui donne sa longueur
    def distance_chemin(self, depart, arrivee):
        largeur = len(self.grille[0])
        hauteur = len(self.grille)

        file = deque([(depart, 0)])
        visites = {depart}

        while file:
            (x, y), distance = file.popleft()

            if (x, y) == arrivee:
                return distance

            voisins = [
                (x+1, y),
                (x-1, y),
                (x, y+1),
                (x, y-1)
            ]

            for nx, ny in voisins:
                if 0 <= nx < largeur and 0 <= ny < hauteur:
                    if (nx, ny) not in visites:
                        # Une case occupée par un autre robot est interdite
                        if self.grille[ny][nx] != "r" or (nx, ny) == depart:
                            visites.add((nx, ny))
                            file.append(((nx, ny), distance + 1))

        return None


    #si la distance depasse  la limite  on estime que la distance est trop grande donc le robot refuse
    def donnerCout(self):
    
        #distance entre la pos du robot et celle du depart du contrat
        dist_colis_rob = self.distance_chemin(self.pos, self.prop[0])

        if dist_colis_rob is None:
            logger.info(f"Robot {self.id} : départ inaccessible")
            return None

        #distance entre le depart et larrive du contrat
        dist_colis_dest = self.distance_chemin(self.prop[0], self.prop[1])

        if dist_colis_dest is None:
            logger.info(f"Robot {self.id} : arrivée inaccessible")
            return None

        cout = dist_colis_rob + dist_colis_dest

        if cout < self.limite:
            self.cout_annonce = cout
            logger.info(f"Je suis le robot {self.id} et je propose un trajet de {self.cout_annonce}.")
            self.cout_reel = cout
            return self.cout_annonce

        else:
            logger.info(f"Je suis le robot {self.id} et je refuse le contrat.")
            return None

    #modification pour implmenter Vickrey
    def effectuer(self,gain):
        logger.info(f"je suis le robot {self.id} et j'effectue le contrat : {self.contrat}")
        

        if random.random() < 0.2:
            logger.info(f"je suis le robot {self.id} et j'ai echoué le contrat ")
            self.contrat=None#le robot n'a plus de contrat courant
            return None
        x, y = self.pos
        self.grille[y][x] = "."#met a jour la grille

        self.pos= self.contrat[1]#met a jour la nouvelle positioon du robot

        x, y = self.pos
        self.grille[y][x] = "r"#met a jour la grille

        self.contrat=None#le robot n'a plus de contrat courant
        self.score+=gain+(self.cout_annonce-self.cout_reel)#on lui donne le gain modif vickrey
        logger.info(f"je suis le robot {self.id} et j'ai effectué le contrat, ma nouvelle position est : {self.pos} et mon score est maintenant : {self.score}")
        return gain#modif vickrey
