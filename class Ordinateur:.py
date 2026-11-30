class Ordinateur:
def __init__(self, nom, ram):
self.nom = nom
self.ram = ram
self.en_panne = False

pc1 = Ordinateur("PC01", 8)
pc2 = Ordinateur("PC02", 16)
pc3 = Ordinateur("PC03", 4)

def postes_en_panne(parc):
    compteur_panne = []
    for poste in parc:
        if poste["etat"] == "En panne":
            compteur_panne.append(poste["nom"])
    return(compteur_panne)