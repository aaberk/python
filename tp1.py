from typing import Generator


def est_premier(n: int) -> bool:
    if n < 2:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True


def generateur_nb_premier(debut: int, fin: int, pas: int) -> Generator[int, None, None]:
    nb_premier = []
    i = 2
    while len(nb_premier) < fin:
        if est_premier(i):
            nb_premier.append(i)
        i += 1

    for i in range(debut, fin, pas):
        yield nb_premier[i - 1]


gen = generateur_nb_premier(3, 5, 1)


def generateur(debut: int, fin: int, pas: int) -> Generator[int, None, None]:
    fib = [0, 1]

    for i in range(2, fin):
        fib.append(fib[i - 1] + fib[i - 2])

    for i in range(debut - 1, fin - 1, pas):
        yield fib[i]


gen_fibo = generateur(1, 10, 1)

if __name__ == '__main__':
    for i in gen_fibo:
        print(i)
