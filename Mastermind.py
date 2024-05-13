import doctest
from itertools import combinations_with_replacement
import random

# 1 Tester si une combinaison est valide
def test_combi_valid(combinaison,alphabet,longueur):    
    """La fonction test_combi_valid teste si combinaison passée en paramètre a la bonne longueur et des élements contenus dans l'alphabet.
    
    Parameter
    --------
    combinaison : list
        combinaison sous forme de liste

    alphabet: liste
        l'alphabet utilisé sous forme de liste
         
    Returns 
    --------
    valide : bool
        Retourne True si la combinaison est valide, returne False si la combinaison n'est pas valide
    
    Examples
    --------
    >>> test_combi_valid(['r', 'j', 'v', 'b'],['r', 'j', 'v', 'o', 'n', 'm'],4)
    False

    >>> test_combi_valid(['r', 'j', 'v', 'm'],['r', 'j', 'v', 'o', 'n', 'm'],4)
    True

    >>> test_combi_valid(['r', 'j', 'v', 'm'],['r', 'j', 'v', 'o', 'n', 'm'],3)
    False
    """
    valide = True
    if len(combinaison) != longueur:
        valide = False
    for i in range(len(combinaison)):
        if combinaison[i] not in alphabet:
            valide = False
    return valide

# 2 Saisir une combinaison valide
def input_combi(alphabet,n):
    """ La fonction input_combi permet a l'utilisateur de saisir une combinaison.
    
    Cette combinaison sera retournée sous forme de liste.
    
    Parameter
    --------
    alphabet: liste
        l'alphabet utilisé sous forme de liste

    n : int
        nombre d'éléments que doit contenir la combinaison 
         
    Returns 
    --------
    combinaison : liste
        Retourne la combinaison saisie par l'utilisateur, si la combinaison entrée n'est pas valide, demande de saisir une combinaison à nouveau
    """
    combinaison=[""]
    for i in range(len(combinaison)):
        while len(combinaison)!=n or combinaison[i] not in alphabet:
            combinaison=list(input("Veuillez entrer une liste de couleurs sans espace:"))
        else:
            return combinaison


#3 Afficher une combinaison
def print_combi(combinaison):
    """
    Parameter
    --------
    combinaison : liste
        combinaison sous forme de liste
         
    Returns 
    --------
    combinaison : str
        Retourne la combinaison avec un affichage entre crochet et séparant chacune des données par un |
    
    Examples
    --------
    >>> print_combi(['r', 'j', 'v', 'm'])
    [ r | j | v | m ]

    >>> print_combi(['b', 'r', 'm', 'j'])
    [ b | r | m | j ]
    """
    for i in range(len(combinaison)):
        combinaison[i]=" "+combinaison[i]
    for i in range(len(combinaison)-1):
        combinaison[i]=combinaison[i]+" |"
    print('[' + "".join(combinaison) + ' ]')

#4 Positions des éléments bien placés (TD)

def compare_id_nb(combinaison,reference):
    """Retourne le nombre d'éléments bien placés
    
    Parameter
    --------
    combinaison : liste
        combinaison sous forme de liste

    reference : liste
        combinaison de référence sous forme de liste

    Returns 
    --------
    lettres_correctes : int
        retourne le nombre de lettres correctement placées
    
    Examples
    --------
    >>> compare_id_nb(["j","b","r","v"],["r","b","j","v"])
    2

    >>> compare_id_nb(["r","b","j","v"],["r","b","j","v"])
    4

    >>> compare_id_nb(["b","r","v","j"],["r","b","j","v"])
    0
    """
    lettre_correctes=0
    for i in range(len(reference)):
        if combinaison[i]==reference[i]:
            lettre_correctes=lettre_correctes+1
    return lettre_correctes

#5 Nombre d’éléments mal placés (TD)
def compare_diff_nb(combinaison,reference):
    """Retourne le nombre d'éléments contenues dans la reference mais mal placés.
    
    Parameter
    --------
    combinaison : liste
        combinaison sous forme de liste

    reference : liste
        combinaison de référence sous forme de liste

    Returns 
    --------
    lettres_mal_places: int
        retourne le nombre de lettres mal placés mais contenues dans la combinaison de référence
    
    Examples
    --------
    >>> compare_id_nb(["b","r","j","v"],["r","b","j","v"])
    2

    >>> compare_diff_nb(["r","b","j","v"],["j","b","v","r"])
    3
    
    >>> compare_diff_nb(["r","b","j","v"],["r","b","j","v"])
    0
    """
    lettres_mal_places=0
    for i in range(len(reference)):
        if combinaison[i]!=reference[i] and combinaison[i] in reference:
            lettres_mal_places=lettres_mal_places+1
    return lettres_mal_places

#6 Génération de la combinaison à trouver (TD)
def generate_combi(alphabet,n):
    """Génère une combinaison aléatoire a partir d'un alphabet et d'une taille

    Parameter
    --------
    alphabet : liste
        l'alphabet utilisé sous forme de liste
    
    n : int
        nombre d'éléments qui constitue la combinaison générée aléatoirement

    Returns 
    --------
    combi_aleatoire: liste
        retourne une combinaison aléatoire sous forme de liste sans répétitions
            
    """
def generate_combi(alphabet,n):
    combi_aleatoire = random.sample(alphabet,n)
    return combi_aleatoire

#7 Jouer au mastermind 

def play_v1():
    i=0
    nombre_dessais = int(input("Veuillez saisir le nombre d'essais avec lequel vous souhaitez jouer : "))
    n = 4
    alphabet = ["r", "j", "v", "o"]
    combinaison=""
    print("L'alphabet avec lequel on joue est {}".format(alphabet))
    reference = generate_combi(alphabet,n)
    while i!=nombre_dessais and combinaison!= reference:
            i=i+1
            combinaison = input_combi(alphabet,n)
            print("Il y a {} couleurs bien placée(s)".format(compare_id_nb(combinaison,reference)))
            print("Il y a {} couleurs mal placée(s)".format(compare_diff_nb(combinaison,reference)))
            print("Il vous reste {} essai(s).".format(nombre_dessais-i))
            if compare_id_nb(combinaison,reference) == n:
                        print("Vous avez gagné")
    if compare_id_nb(combinaison,reference) != n:
        print("Vous avez perdu")
        print("La combinaison à trouver était", end =" ") ; print_combi(reference)

# II. Ajout d'une aide
#1. Récupérer la position des éléments bien placés

def compare_id_pos(combinaison,reference):
    """La fonction compare_id_pos récupère la position des éléments bien placés.

    Parameter
    --------
    combinaison : liste
        combinaison sous forme de liste

    reference : liste
        combinaison de référence sous forme de liste

    Returns 
    --------
    placement : liste
        retourne une liste de booléens indiquant les éléments bien placés.
    
    Examples
    --------
    >>> compare_id_pos(["b","r","j","v"],["r","b","j","v"])
    [False, False, True, True]

    >>> compare_id_pos(["r","b","j","v"],["j","b","v","r"])
    [False, True, False, False]
    
    >>> compare_id_pos(["r","b","j","v"],["r","b","j","v"])
    [True, True, True, True]
    """
    placement=[]
    i=0
    for i in range(len(combinaison)):
        if combinaison[i] == reference[i]:
            placement.append(True)
        else:
            placement.append(False)
    return placement

#2. Afficher une combinaison en masquant certains éléments
def print_combi_mask(combinaison,reference):
    """La print_combi_mask retourne la liste des éléments bien placés en masquant les mal placés.

    Parameter
    --------
    combinaison : liste
        combinaison sous forme de liste

    reference : liste
        combinaison de référence sous forme de liste

    Returns 
    --------
    mauvaises_masques : liste
        retourne une liste masquant les éléments mal placés.
    
    Examples
    --------
    >>> print_combi_mask(["b","r","j","v"],["r","b","j","v"])
    [ * | * | j | v ]

    >>> print_combi_mask(["r","b","j","v"],["j","b","v","r"])
    [ * | b | * | * ]
    
    >>> print_combi_mask(["r","b","j","v"],["r","b","j","v"])
    [ r | b | j | v ]
    """
    mauvaise_masques=[]
    placement=compare_id_pos(combinaison,reference)
    for i in range(len(placement)):
        if placement[i]==True:
            mauvaise_masques.append(combinaison[i])
        else:
            mauvaise_masques.append("*")
    print_combi(mauvaise_masques)


#3. Jouer au Mastermind avec aide

def play_v2():
    i=0
    nombre_dessais = int(input("Veuillez saisir le nombre d'essais avec lequel vous souhaitez jouer : "))
    n = 4
    alphabet = ["r", "j", "v", "o"]
    combinaison=""
    print("L'alphabet avec lequel on joue est {}".format(alphabet))
    reference = generate_combi(alphabet,n)
    while i!=nombre_dessais and combinaison!= reference:
            i=i+1
            combinaison = input_combi(alphabet,n)
            print("Il y a {} couleurs bien placée(s)".format(compare_id_nb(combinaison,reference)))
            print("Il y a {} couleurs mal placée(s)".format(compare_diff_nb(combinaison,reference)))
            combi_mask = print_combi_mask(combinaison,reference) 
            if compare_id_nb(combinaison,reference) == n:
                    print("Vous avez gagné")
            else:
                print("Il vous reste {} essai(s).".format(nombre_dessais-i))
    if compare_id_nb(combinaison,reference) != n:
        print("Vous avez perdu")
        print("La combinaison à trouver était", end =" ") ; print_combi(reference)


# III. Ajout du Mastermind avec répétitions

# 1. Génération d’une combinaison avec répétitions
def generate_combi_repet(alphabet,n):
    """Génère une combinaison aléatoire avec répétitions
    
    Parameter
    --------
    
    alphabet : liste
        combinaison sous forme de liste

    reference : liste
        combinaison de référence sous forme de liste

    Returns 
    --------
    lettres_mal_places: int
        retourne le nombre de lettres mal placés mais contenues dans la combinaison de référence
            
    """
    combi_aleatoire_repet = random.choices(alphabet,k=n)
    return combi_aleatoire_repet

# 2. Nombre d’éléments mal placés avec répétitions
from collections import Counter

def compare_diff_nb_repet(combinaison, reference,n):
    """Retourne le nombre d'éléments contenues dans la reference mais mal placés.
    
    Pour une liste avec répétitions.
    
    Parameter
    --------
    combinaison : liste
       la combinaison sous forme de liste
    
    reference : liste
        la combinaison aléatoire sous forme de liste

    n : int 
        la taille des combinaisons

    Returns 
    --------
    lettre_mal_places: int
        retourne le nombre de lettre mal placés mais contenues dans la combinaison de référence

    Examples
    --------
    >>> compare_diff_nb_repet(["j","b","j","j"],["j","j","o","j"],4)
    1

    >>> compare_diff_nb_repet(["j","j","j","j"],["j","j","o","j"],4)
    0

    >>> compare_diff_nb_repet(["j","b","j","o"],["j","j","o","j"],4)
    2
    """
    lettres_mal_places=n
    lettres_correctes = compare_id_nb(combinaison,reference)
    lettres_mal_places = lettres_mal_places - lettres_correctes
    if Counter(combinaison).most_common() != Counter(reference).most_common():
            lettres_mal_places = lettres_mal_places - 1
    return lettres_mal_places

# 3 Jouer au Mastermind avec/sans répétitions et avec/sans aide

def play_v3():
    i=0
    nombre_dessais = int(input("Veuillez saisir le nombre d'essais avec lequel vous souhaitez jouer : "))
    n = int(input("Veuillez saisir la taille avec laquelle vous souhaitez jouer : "))
    alphabet = ["r", "j", "v", "o"]
    rep_alphabet = int(input(("Voulez-vous jouer avec un autre alphabet ? 1.Oui  2.Non ")))
    rep_aide = int(input("Voulez vouz jouer avec l'aide ? 1.Oui 2.Non "))
    rep_combi = int(input("Voulez vous jouer avec répétition ? 1. Oui 2.Non ")) 
    if rep_alphabet == 1 :
        alphabet = list(input("Veuillez saisir une liste de couleurs "))
    combinaison=""
    print("L'alphabet avec lequel on joue est {}".format(alphabet))
    if rep_combi == 1 :
        reference = generate_combi_repet(alphabet,n)
    else :
        reference = generate_combi(alphabet,n)
    while i!=nombre_dessais and combinaison!= reference:
            i=i+1
            combinaison = input_combi(alphabet,n)
            print("Il y a {} couleurs bien placée(s)".format(compare_id_nb(combinaison,reference)))
            print("Il y a {} couleurs mal placée(s)".format(compare_diff_nb_repet(combinaison,reference,n)))
            if rep_aide == 1 : 
                combi_mask = print_combi_mask(combinaison,reference) 
            if compare_id_nb(combinaison,reference) == n:
                    print("Vous avez gagné")
            else:
                print("Il vous reste {} essai(s).".format(nombre_dessais-i))
    if compare_id_nb(combinaison,reference) != n:
        print("Vous avez perdu")
        print("La combinaison à trouver était", end =" ") ; print_combi(reference)

# 4. Changer l’alphabet et la longueur des combinaisons
def menu():
    ans = "0"
    alphabet = ["r","b","j","v"]
    while ans != "q":
        print ("""
        1. Jouer à la version de base (alphabet prédifini,taille prédifini,sans aide)
        2. Jouer à la version de base avec aide
        3. Jouer à la version avec/sans aide avec/sans répétion avec/sans alphabet modifié
        q. Quitter
        """)
        ans = input("Votre choix : ")
        if ans == "1" :
            play_v1()
        if ans == "2" :
            play_v2()
        if ans == "3" :
            play_v3()
        if ans == "q" :
            print("Au revoir et à bientôt")
        else:    
            print("Veuillez saisir une option valide")
menu()

if __name__ == "__main__":
   doctest.testmod()
