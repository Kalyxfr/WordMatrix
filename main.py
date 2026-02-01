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

if __name__ == "__main__":
    main()