class Ordinateur:
    def __init__(self, nom, ram):
        self.nom = nom
        self.ram = ram
        self.en_panne = False

    def declarer_panne(self):
        self.en_panne = True

    def reparer(self):
        self.en_panne = False

PC01 = Ordinateur("PC01", 8)
PC02 = Ordinateur("PC02", 16)
PC03 = Ordinateur("PC03", 4)

print(PC01.nom, PC01.ram, "Go")
print(PC02.nom, PC02.ram, "Go")
print(PC03.nom, PC03.ram, "Go")

PC03.ram = 8
print(PC03.nom, PC03.ram, "Go")
PC02.declarer_panne()

print(PC01.nom, "En panne :", PC01.en_panne)
print(PC02.nom, "En panne :", PC02.en_panne)
print(PC03.nom, "En panne :", PC03.en_panne)

ordinateurs = [PC01, PC02, PC03]

print("\nListe des ordinateurs :")
for ordinateur in ordinateurs:
    print(ordinateur.nom, ordinateur.ram, "Go") 

    def est_puissant(self):
        return self.ram >= 16

print(PC01.nom, PC01.est_puissant())
print(PC02.nom, PC02.est_puissant())
print(PC03.nom, PC03.est_puissant())

def ajouter_ram(self, go):
        if go <= 0:
            return False
        else:
            self.ram += go
            return True
        
print(pc3.ajouter_ram(8))
print("RAM :", pc3.ram, "Go")

print(pc3.ajouter_ram(0))
print("RAM :", pc3.ram, "Go")

print(pc3.ajouter_ram(-4))
print("RAM :", pc3.ram, "Go")

def __str__(self):
        if self.en_panne:
            return f"{self.nom} ({self.stockage} Go) - EN PANNE"
        else:
            return f"{self.nom} ({self.stockage} Go)"

parc = [pc1, pc2, pc3]

for pc in parc:
    print(pc)
    
def nb_en_panne(parc):
    compteur = 0
    for pc in parc:
        if pc == "en panne":
            compteur += 1
    return compteur

print(nb_en_panne(parc))

def plus_puissant(parc):
    ordinateur = parc[0]

    for pc in parc:
        if pc["RAM"] > ordinateur["RAM"]:
            ordinateur = pc

    return ordinateur


print(plus_puissant(parc))