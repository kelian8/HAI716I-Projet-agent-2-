from Robot import *

import sys
from pathlib import Path

dossier_parent = Path(__file__).resolve().parent.parent
sys.path.append(str(dossier_parent))
from Logger import logger


class RobotMalinEtMalhonnete(Robot) : 

    def donnerCout(self):
        
            #distance entre la pos du robot et celle du depart du contrat
            dist_colis_rob = self.distance_chemin(self.pos, self.prop[0])
    
            if dist_colis_rob is None:
                logger.info(f"Robot {self.id} : départ inaccessible")
                return None
    
            #distance entre le depart et larrivee du contrat
            dist_colis_dest = self.distance_chemin(self.prop[0], self.prop[1])
    
            if dist_colis_dest is None:
                logger.info(f"Robot {self.id} : arrivée inaccessible")
                return None
    
            cout = dist_colis_rob + dist_colis_dest
    
            if cout < self.limite:
                self.cout_annonce = cout-5
                logger.info(f"Je suis le robot {self.id} et je propose un trajet de {self.cout_annonce}.")
                self.cout_reel = cout
                return self.cout_annonce
    
            else:
                logger.info(f"Je suis le robot {self.id} et je refuse le contrat.")
                return None