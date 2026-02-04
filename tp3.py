from typing import List

data = {}
fichier = open('data.txt', 'r')
for ligne in fichier:
    depth, range = ligne.strip().split(":")
    data[int(depth)] = int(range)

fichier.close()


class Couche():
    def __init__(self, depth: int, range: int) -> None:
        self.depth = depth
        self.range = range

    def est_en_haut(self, picoseconde: int) -> bool:

        periode = (self.range - 1) * 2
        if self.range == 1:
            return True
        elif picoseconde % periode == 0:
            return True
        return False

    def calculer_cout(self) -> int:
        if self.est_en_haut(self.depth):
            return self.depth * self.range
        return 0


class Parefeu():

    def __init__(self) -> None:
        self.couches: List[Couche] = []

    def ajouter_couche(self, couche: Couche) -> None:
        self.couches.append(couche)

    def severite_totale(self):
        totale = 0
        for couche in self.couches:
            totale += couche.calculer_cout()
        return totale


parefeu = Parefeu()

for depth, range in data.items():
    couche = Couche(depth, range)
    parefeu.ajouter_couche(couche)

resultat = parefeu.severite_totale()
print(resultat)
