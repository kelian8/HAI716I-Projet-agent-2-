import sys
from pathlib import Path
dossier_parent = Path(__file__).resolve().parent.parent
sys.path.append(str(dossier_parent))
from Logger import logger

class Manager : 
    taches : list;
    cout_tot: int
    nb_livr :int
    repartition : {}

    def __init__(self,taches,liste_robots):
        self.taches=taches;
        self.cout_tot=0;
        self.nb_livr=0;
        self.repartition={}
        for r in liste_robots:
            self.repartition[r]=0


    def annonce(self):
        if len(self.taches)>0:
            contrat = self.taches[len(self.taches)-1]
            logger.info("Annonce du contrat de livraison : ") 
            logger.info(f"depart : {contrat[0]}, arrivée : {contrat[1]}.")
            logger.info(f"Annonce faite aux robot : ")
            for cle in self.repartition:
                cle.prop = contrat
                logger.info(f"robot d'id : {cle.id}")
            return (contrat ,1)
        else :
            logger.info("Plus de contrat à proposer aux robots")
            return (None,2)


    def choisir(self,r):
        rob_min = (None,float('inf'))#float('inf') permet de representer l'infini
        min2 = None#modif vickrey
        contrat = self.taches[len(self.taches)-1]
        for cle in self.repartition:
            if cle!=r:
                cout = cle.donnerCout()
                if cout!=None:
                    if rob_min[1]>cout :
                        min2 = rob_min[1]#modif vickrey
                        rob_min = (cle,cout)
        
        if rob_min!=(None,float('inf')):
            logger.info(f"le cout minimal est {rob_min[1]} et il est proposé par le robot  {rob_min[0].id}")
            logger.info(f"le contrat, depart : {contrat[0]}, arrivée : {contrat[1]} est attribué au robot {rob_min[0].id}")
            rob_min[0].contrat = contrat
            if min2!= None and min2!=float('inf'):
                return (rob_min[0],min2)
            else : 
                return rob_min #si on a qu'un seul agent proposant des services alors on prend le cout qu'il propose pour pas etre bloquer
        
        else:
            logger.info("Aucun robot n'a accepté le contrat \n")
            return None