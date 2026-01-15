"""
Manipulation de mots de la langue française depuis un corpus.
"""

#### Imports et définition des variables globales

import random

FILENAME = "corpus.txt"
ALPHABET = list("abcdefghijklmnopqrstuvwxyz")
VOYELLES = list("aeiouy")
CONSONNES = list("bcdfghjklmnpqrstvwxz")


def read_data(filename):
    """Lit un fichier et retourne la liste des mots."""
    with open(filename, encoding="utf8") as f:
        mots = [line.strip() for line in f]
    return mots


def ensemble_mots(filename):
    """Retourne un set contenant tous les mots du fichier."""
    return set(read_data(filename))


def mots_de_n_lettres(mots, n):
    """Retourne un sous-ensemble de mots de n lettres."""
    return {mot for mot in mots if len(mot) == n}


def mots_avec(mots, s):
    """Retourne un sous-ensemble de mots contenant la chaîne s."""
    return {mot for mot in mots if s in mot}


def cherche1(mots, start, stop, n):
    """Sous-ensemble de mots de n lettres commençant par start et finissant par stop."""
    return {mot for mot in mots if len(mot) == n and mot.startswith(start) and mot.endswith(stop)}


def cherche2(mots, lstart, lmid, lstop, nmin, nmax):
    """Recherche complexe sur un ensemble de mots."""
    result = set()
    for mot in mots:
        if not nmin <= len(mot) <= nmax:
            continue
        if not any(mot.startswith(p) for p in lstart):
            continue
        if not any(mot.endswith(s) for s in lstop):
            continue
        if not any(mid in mot[1:-1] for mid in lmid):
            continue
        result.add(mot)
    return result


def main():
    """Exécute les tests et exemples sur le corpus de mots."""
    mots = read_data(FILENAME)
    ens = ensemble_mots(FILENAME)

    # mots célèbres du corpus
    indices = [24499, 28281, 57305, 118091, 199316, 223435, 336455]
    print([mots[i] for i in indices])

    # présence de mots précis
    for mot in ["chronophage", "procrastinateur", "dangerosité", "gratifiant"]:
        if mot in ens:
            print(mot, "est présent")

    # mots de 7 lettres
    m7 = mots_de_n_lettres(ens, 7)
    print("Nombre de mots de 7 lettres :", len(m7))
    print("Exemples :", random.sample(list(m7), 5))

    # mots contenant 'k'
    mk = mots_avec(ens, 'k')
    print("Nombre de mots avec 'k' :", len(mk))
    print("Exemples :", random.sample(list(mk), 5))

    # mots contenant 'oo'
    moo = mots_avec(ens, 'oo')
    print("Nombre de mots avec 'oo' :", len(moo))
    print("Exemples :", random.sample(list(moo), 5))

    # mots de 14 lettres commençant par z
    mz14 = cherche1(ens, 'z', '', 14)
    print("Mots de 14 lettres commençant par 'z' :", mz14)

    # mots de 18 lettres se terminant par z
    m21z = cherche1(ens, '', 'z', 18)
    print("Mots de 18 lettres finissant par 'z' :", m21z)

    # mots de 17 lettres commençant par 'sur', finissant par 'ons' et contenant 'x'
    mab17ez = mots_avec(cherche1(ens, 'sur', 'ons', 17), 'x')
    print("Mots spécifiques :", mab17ez)

    # recherche complexe : mots 8-12 lettres, consonne start, voyelle stop, contenant 'ç'
    lstart = CONSONNES
    lstop = VOYELLES
    lmid = ['ç']
    mots_complexes = cherche2(ens, lstart, lmid, lstop, 8, 12)
    print("Mots complexes :", mots_complexes)


if __name__ == "__main__":
    main()
