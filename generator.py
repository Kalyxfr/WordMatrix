import itertools
from substitutions import SUBSTITUTIONS
from utils import case_variations

def generate_all(word: str):
    """
    Génère toutes les combinaisons possibles d'un mot
    avec substitutions + variations de casse
    """
    char_pools = []

    for c in word.lower():
        char_pools.append(SUBSTITUTIONS.get(c, [c]))

    for base in itertools.product(*char_pools):
        base_word = "".join(base)
        for variant in case_variations(base_word):
            yield "".join(variant)