"""Mastermind en console.

Lancer le jeu :      python Mastermind.py
Lancer les tests :   python -m doctest -v Mastermind.py
"""
import random
from collections import Counter

ALPHABET_DEFAUT = ["r", "j", "v", "o", "b", "m"]
LONGUEUR_DEFAUT = 4


def test_combi_valid(combinaison, alphabet, longueur):
    """Teste si une combinaison a la bonne longueur et n'utilise que l'alphabet.

    >>> test_combi_valid(['r', 'j', 'v', 'b'], ['r', 'j', 'v', 'o', 'n', 'm'], 4)
    False
    >>> test_combi_valid(['r', 'j', 'v', 'm'], ['r', 'j', 'v', 'o', 'n', 'm'], 4)
    True
    >>> test_combi_valid(['r', 'j', 'v', 'm'], ['r', 'j', 'v', 'o', 'n', 'm'], 3)
    False
    """
    return len(combinaison) == longueur and all(c in alphabet for c in combinaison)


def input_combi(alphabet, n):
    """Demande une combinaison jusqu'à ce qu'elle soit valide et la renvoie en liste."""
    while True:
        saisie = input(f"Combinaison de {n} lettres parmi {''.join(alphabet)} : ")
        combinaison = list(saisie.strip().lower().replace(" ", ""))
        if test_combi_valid(combinaison, alphabet, n):
            return combinaison
        print("Combinaison invalide, recommencez.")


def format_combi(combinaison):
    """Renvoie la combinaison sous forme de texte, sans modifier la liste.

    >>> format_combi(['r', 'j', 'v', 'm'])
    '[ r | j | v | m ]'
    """
    return "[ " + " | ".join(combinaison) + " ]"


def print_combi(combinaison):
    """Affiche une combinaison.

    >>> print_combi(['b', 'r', 'm', 'j'])
    [ b | r | m | j ]
    """
    print(format_combi(combinaison))


def compare_id_nb(combinaison, reference):
    """Nombre d'éléments bien placés.

    >>> compare_id_nb(["j", "b", "r", "v"], ["r", "b", "j", "v"])
    2
    >>> compare_id_nb(["r", "b", "j", "v"], ["r", "b", "j", "v"])
    4
    >>> compare_id_nb(["b", "r", "v", "j"], ["r", "b", "j", "v"])
    0
    """
    return sum(c == r for c, r in zip(combinaison, reference))


def compare_diff_nb(combinaison, reference):
    """Nombre d'éléments présents dans la référence mais mal placés.

    Fonctionne avec ou sans répétitions : chaque couleur n'est comptée
    qu'autant de fois qu'elle apparaît dans la référence.

    >>> compare_diff_nb(["r", "b", "j", "v"], ["j", "b", "v", "r"])
    3
    >>> compare_diff_nb(["r", "b", "j", "v"], ["r", "b", "j", "v"])
    0
    >>> compare_diff_nb(["r", "r", "r", "r"], ["j", "r", "v", "o"])
    0
    >>> compare_diff_nb(["j", "b", "j", "o"], ["j", "j", "o", "j"])
    2
    >>> compare_diff_nb(["b", "b", "b", "b"], ["j", "j", "o", "j"])
    0
    """
    communs = sum((Counter(combinaison) & Counter(reference)).values())
    return communs - compare_id_nb(combinaison, reference)


def compare_id_pos(combinaison, reference):
    """Liste de booléens indiquant les éléments bien placés.

    >>> compare_id_pos(["b", "r", "j", "v"], ["r", "b", "j", "v"])
    [False, False, True, True]
    """
    return [c == r for c, r in zip(combinaison, reference)]


def print_combi_mask(combinaison, reference):
    """Affiche la combinaison en masquant les éléments mal placés.

    >>> print_combi_mask(["b", "r", "j", "v"], ["r", "b", "j", "v"])
    [ * | * | j | v ]
    >>> print_combi_mask(["r", "b", "j", "v"], ["j", "b", "v", "r"])
    [ * | b | * | * ]
    """
    masque = [c if ok else "*" for c, ok in zip(combinaison, compare_id_pos(combinaison, reference))]
    print_combi(masque)


def generate_combi(alphabet, n, repetitions=False):
    """Génère la combinaison secrète, avec ou sans répétitions.

    >>> random.seed(0); len(generate_combi(["r", "j", "v", "o"], 4))
    4
    >>> sorted(generate_combi(["r", "j", "v", "o"], 4))
    ['j', 'o', 'r', 'v']
    """
    if repetitions:
        return random.choices(alphabet, k=n)
    if n > len(alphabet):
        raise ValueError("Sans répétitions, la taille ne peut pas dépasser l'alphabet.")
    return random.sample(alphabet, n)


def input_int(message, mini, maxi):
    """Demande un entier entre mini et maxi, sans planter sur une saisie invalide."""
    while True:
        saisie = input(f"{message} ({mini}-{maxi}) : ").strip()
        if saisie.isdigit() and mini <= int(saisie) <= maxi:
            return int(saisie)
        print("Valeur invalide.")


def input_oui_non(message):
    """Pose une question oui/non."""
    while True:
        rep = input(f"{message} (o/n) : ").strip().lower()
        if rep in ("o", "n"):
            return rep == "o"


def play(alphabet=None, n=LONGUEUR_DEFAUT, essais=10, aide=False, repetitions=False):
    """Joue une partie. Renvoie True si le joueur gagne."""
    alphabet = alphabet or ALPHABET_DEFAUT
    reference = generate_combi(alphabet, n, repetitions)
    print(f"\nAlphabet : {' '.join(alphabet)}  |  taille {n}  |  {essais} essais")
    for essai in range(1, essais + 1):
        combinaison = input_combi(alphabet, n)
        bien = compare_id_nb(combinaison, reference)
        mal = compare_diff_nb(combinaison, reference)
        print(f"{bien} bien placée(s), {mal} mal placée(s)")
        if aide:
            print_combi_mask(combinaison, reference)
        if bien == n:
            print(f"Gagné en {essai} essai(s) !")
            return True
        print(f"Il vous reste {essais - essai} essai(s).")
    print("Perdu. La combinaison était", format_combi(reference))
    return False


def play_personnalise():
    """Partie dont le joueur choisit tous les paramètres."""
    alphabet = ALPHABET_DEFAUT
    if input_oui_non("Utiliser un autre alphabet ?"):
        while True:
            lettres = list(dict.fromkeys(input("Lettres de l'alphabet (ex. rjvobm) : ").strip().lower().replace(" ", "")))
            if len(lettres) >= 2:
                alphabet = lettres
                break
            print("Il faut au moins 2 lettres différentes.")
    repetitions = input_oui_non("Jouer avec répétitions ?")
    maxi = 8 if repetitions else len(alphabet)
    n = input_int("Taille de la combinaison", 2, maxi)
    essais = input_int("Nombre d'essais", 1, 20)
    aide = input_oui_non("Jouer avec l'aide ?")
    play(alphabet, n, essais, aide, repetitions)


def menu():
    while True:
        print("""
  1. Version de base (sans aide)
  2. Version de base avec aide
  3. Version personnalisée (alphabet, taille, répétitions, aide)
  q. Quitter""")
        choix = input("Votre choix : ").strip().lower()
        if choix == "1":
            play()
        elif choix == "2":
            play(aide=True)
        elif choix == "3":
            play_personnalise()
        elif choix == "q":
            print("Au revoir et à bientôt !")
            break
        else:
            print("Veuillez saisir une option valide.")


if __name__ == "__main__":
    menu()
