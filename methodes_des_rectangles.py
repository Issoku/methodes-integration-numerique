import numpy as np
import matplotlib.pyplot as plt


# ==========================================================
# MÉTHODES D'INTÉGRATION NUMÉRIQUE
# ==========================================================

def methode_rectangle_gauche(f, a, b, n):
    h = (b - a) / n
    somme = 0

    for i in range(n):
        x = a + i * h
        somme += f(x)

    return somme * h


def methode_rectangle_droite(f, a, b, n):
    h = (b - a) / n
    somme = 0

    for i in range(1, n + 1):
        x = a + i * h
        somme += f(x)

    return somme * h


def methode_rectangle_milieu(f, a, b, n):
    h = (b - a) / n
    somme = 0

    for i in range(n):
        x_milieu = a + i * h + h / 2
        somme += f(x_milieu)

    return somme * h


def methode_trapezes(f, a, b, n):
    h = (b - a) / n

    somme = (f(a) + f(b)) / 2

    for i in range(1, n):
        x = a + i * h
        somme += f(x)

    return somme * h


def methode_simpson(f, a, b, n):

    if n % 2 != 0:
        raise ValueError("n doit être pair pour la méthode de Simpson")

    h = (b - a) / n

    somme = f(a) + f(b)

    for i in range(1, n):

        x = a + i * h

        if i % 2 == 0:
            somme += 2 * f(x)
        else:
            somme += 4 * f(x)

    return somme * h / 3


# ==========================================================
# FONCTIONS TESTS
# ==========================================================

def f1(x):
    return x**2


def f2(x):
    return np.sin(x)


def f3(x):
    return np.exp(x)


# ==========================================================
# COMPARAISON DES MÉTHODES
# ==========================================================

a = 0
b = 2
n = 100

fonction_test = f1

valeur_reelle = 8 / 3

methodes = {
    "Gauche": methode_rectangle_gauche,
    "Droite": methode_rectangle_droite,
    "Milieu": methode_rectangle_milieu,
    "Trapèzes": methode_trapezes,
    "Simpson": methode_simpson
}

print("=" * 60)
print("COMPARAISON DES MÉTHODES")
print("=" * 60)

print(f"Valeur théorique : {valeur_reelle:.10f}\n")

for nom, methode in methodes.items():

    resultat = methode(fonction_test, a, b, n)

    print(f"{nom:<10} : {resultat:.10f}")


# ==========================================================
# ÉTUDE DES ERREURS
# ==========================================================

liste_n = [10, 50, 100, 500, 1000]

print("\n")
print("=" * 90)
print("ERREURS D'APPROXIMATION")
print("=" * 90)

print(
    f"{'n':<8}"
    f"{'Gauche':<15}"
    f"{'Droite':<15}"
    f"{'Milieu':<15}"
    f"{'Trapèzes':<15}"
    f"{'Simpson':<15}"
)

print("-" * 90)

for n in liste_n:

    err_gauche = abs(
        valeur_reelle -
        methode_rectangle_gauche(fonction_test, a, b, n)
    )

    err_droite = abs(
        valeur_reelle -
        methode_rectangle_droite(fonction_test, a, b, n)
    )

    err_milieu = abs(
        valeur_reelle -
        methode_rectangle_milieu(fonction_test, a, b, n)
    )

    err_trapezes = abs(
        valeur_reelle -
        methode_trapezes(fonction_test, a, b, n)
    )

    err_simpson = abs(
        valeur_reelle -
        methode_simpson(fonction_test, a, b, n)
    )

    print(
        f"{n:<8}"
        f"{err_gauche:<15.8f}"
        f"{err_droite:<15.8f}"
        f"{err_milieu:<15.8f}"
        f"{err_trapezes:<15.8f}"
        f"{err_simpson:<15.8f}"
    )


# ==========================================================
# VISUALISATION : RECTANGLES À GAUCHE
# ==========================================================

def tracer_rectangles_gauche(f, a, b, n):

    x_courbe = np.linspace(a, b, 1000)
    y_courbe = f(x_courbe)

    plt.figure(figsize=(8, 5))

    plt.plot(
        x_courbe,
        y_courbe,
        linewidth=2,
        label="f(x)"
    )

    h = (b - a) / n

    for i in range(n):

        x_gauche = a + i * h
        hauteur = f(x_gauche)

        plt.bar(
            x_gauche,
            hauteur,
            width=h,
            align='edge',
            alpha=0.4
        )

    plt.title(f"Rectangles à gauche (n = {n})")
    plt.xlabel("x")
    plt.ylabel("f(x)")
    plt.grid(True)
    plt.legend()

    plt.show()


# ==========================================================
# TEST VISUEL
# ==========================================================

tracer_rectangles_gauche(f1, 0, 2, 10)