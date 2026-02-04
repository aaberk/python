from typing import Generator


# def generateur(nb_depart: int, facteur: int) -> Generator[int, None, None]:
#     depart = nb_depart
#
#     while True:
#         depart = (depart * facteur) % 2147483647
#         yield depart
#
#
# gen1 = generateur(883, 16807)
# gen2 = generateur(879, 48271)
#
# compteur = 0
#
# for i in range(40000000):
#     if next(gen1) % 2 ** 16 == next(gen2) % 2 ** 16:
#         compteur += 1
#
# print(compteur)

# partie 2


def generateur_mlt4(nb_depart: int, facteur: int) -> Generator[int, None, None]:
    depart = nb_depart

    while True:
        depart = (depart * facteur) % 2147483647
        if depart % 4 == 0:
            yield depart


def generateur_mlt8(nb_depart: int, facteur: int) -> Generator[int, None, None]:
    depart = nb_depart

    while True:
        depart = (depart * facteur) % 2147483647
        if depart % 8 == 0:
            yield depart


gen1 = generateur_mlt4(883, 16807)
gen2 = generateur_mlt8(879, 48271)

compteur = 0

for i in range(5000000):
    if next(gen1) % 2 ** 16 == next(gen2) % 2 ** 16:
        compteur += 1

print(compteur)
