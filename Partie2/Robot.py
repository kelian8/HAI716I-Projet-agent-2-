class Robot :
    compteur = 0;

    pos : (int,int);
    id : int;
    contrat : ((int,int),(int,int))
    prop : ((int,int),(int,int))
    score : int

    def __init__(self, pos,id):
        self.pos = pos;
        self.id = Robot.compteur;
        self.contrat = None;
        self.prop = ((None,None),(None,None))
        self.score=0
        Robot.compteur+=1;
        

    #si la distance depasse  17 cases on estime que la distance est rop grande donc le robot refuse
    def donnerCout(self):
        dist_colis_dest= abs(self.prop[1][0]-self.prop[0][0]) + abs(self.prop[1][1]-self.prop[0][1])
        dist_colis_rob = abs(self.prop[0][0]-self.pos[0])+abs(self.prop[0][1]-self.pos[1])
        if dist_colis_dest+dist_colis_rob <18:
            printf(f"je suis le robot {self.id} et je propose un trajet de {dist_colis_dest+dist_colis_rob}.")
            return dist_colis_dest+dist_colis_rob
        
        else : 
            print(f"Je suis le robot {self.id} et je refuse le contrat.")
            return None


