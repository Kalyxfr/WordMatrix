import itertools

def case_variations(word: str):
    """
    Génère toutes les variations de casse d'un mot
    """
    pools = []
    for c in word:
        if c.isalpha():
            pools.append((c.lower(), c.upper()))
        else:
            pools.append((c,))
    return itertools.product(*pools)