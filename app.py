import itertools
import sys

SUBSTITUTIONS = {
    "a": ["a", "4", "@"],
    "b": ["b", "8"],
    "c": ["c", "(", "<"],
    "d": ["d"],
    "e": ["e", "3", "€"],
    "f": ["f"],
    "g": ["g", "6"],
    "h": ["h", "#"],
    "i": ["i", "1", "!"],
    "j": ["j"],
    "k": ["k"],
    "l": ["l", "1", "|"],
    "m": ["m"],
    "n": ["n"],
    "o": ["o", "0"],
    "p": ["p"],
    "q": ["q"],
    "r": ["r"],
    "s": ["s", "5", "$"],
    "t": ["t", "7"],
    "u": ["u"],
    "v": ["v", "✓"],
    "w": ["w"],
    "x": ["x"],
    "y": ["y"],
    "z": ["z", "2"]
}

def case_variations(word):
    pools = []
    for c in word:
        if c.isalpha():
            pools.append((c.lower(), c.upper()))
        else:
            pools.append((c,))
    return itertools.product(*pools)

def generate_all(word):
    char_pools = []
    for c in word.lower():
        char_pools.append(SUBSTITUTIONS.get(c, [c]))

    for base in itertools.product(*char_pools):
        base_word = "".join(base)
        for variant in case_variations(base_word):
            yield "".join(variant)

def show_logo():
    logo = r"""
__        __            _   __  __       _        _      
\ \      / /__  _ __ __| | |  \/  | __ _| |_ _ __(_)_  __
 \ \ /\ / / _ \| '__/ _` | | |\/| |/ _` | __| '__| \ \/ /
  \ V  V / (_) | | | (_| | | |  | | (_| | |_| |  | |>  < 
   \_/\_/ \___/|_|  \__,_| |_|  |_|\__,_|\__|_|  |_/_/\_\

    ===== WordMatrix - Générateur de combinaisons de mots =====
"""
    print(logo)

show_logo()

word = input("Entre le mot à transformer : ").strip()

filename = f"{word}_combinations.txt"
count = 0

with open(filename, "w", encoding="utf-8") as f:
    for combo in generate_all(word):
        f.write(combo + "\n")

        # affichage en temps réel
        print(combo)

        count += 1

print(f"\n✔ {count} combinaisons générées")
print(f"📄 Fichier créé : {filename}")