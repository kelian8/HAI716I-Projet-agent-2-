class Manager : 
    taches : list;
    cout_tot: int
    nb_livr :int
    repartition : {}

    def __init__(self,taches):
        self.taches=taches;
        self.cout_tot=0;
        self.nb_livr=0;
        self.repartition={}


    def annonce(self):
        if len(taches)>0:
            contrat = taches[len(taches)-1]
            print(f"Annonce du contrat de livraison. depart : {contrat[0]}, arrivée : {contrat[1]}. Annonce faite aux robot : ")
            for cle in repartition:
                cle.prop = contrat
                print(cle)
            return 1
        else :
            print("Plus de contrat à proposé aux robots")
            return 2


    def choisir(self):
        rob_min = (None,float('inf'))#float('inf') permet de representer l'infini
        contrat = taches.pop
        for cle in repartition:
            cout = cle.donnerCout()
            if rob_min[1]<cout :
                rob_min = (cle,cout)
        print(f"le cout minimal est : {rob_min[1]} et il est proposé par le robot : {rob_min[0]}")
        print(f"le contrat, depart : {contrat[0]}, arrivée : {contrat[1]} est attribué au robot {rob_min[0]}")
        rob_min[0].contrat = contrat
        return rob_min[0]