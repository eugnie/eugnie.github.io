# Renommer fichiers

import os
from pathlib import Path
from tkinter import filedialog


def boucle(loop):
    again = input(f"\nAutres fichiers à renommer ? [O/N] ").strip().lower()[0]
    if again != "o":
        loop = False
    else:
        loop = True
    return loop

def main(loop):
    p = filedialog.askdirectory()

    if not p:
        print("Rien de sélectionné !")
        loop = boucle(loop)
        return loop

    PATH = Path(p)
    contents = list(PATH.iterdir())

    print("Listing des fichiers :")
    for f in contents:
        print(f" - {f.name}")

    ch = input("[R]emplacer ou rajouter au [D]ébut ? ").strip().lower()[0]

    if ch == "r":
        o = input("\nRemplacer : ")
        n = input(" par : ")

        nouvnom = [(f, f.parent / f.name.replace(o, n)) for f in contents if f.is_file() and o in f.name]

    if ch == "d":
         n = input("Rajouter : ")

         nouvnom = [(f, f.parent / (n+f.name)) for f in contents if f.is_file()]

    if not nouvnom:
            print("Aucun fichier ne correspond.")
            exit()


    print("\nAperçu des nouveaux noms :")
    for old, new in nouvnom:
            print(f" {old} → {new}")

    yn = input("\nConfirmer changement ? [O/N] ").strip().lower()[0]

    if yn == "o":
        for old, new in nouvnom:
            os.rename(old, new)
        print("Fichiers renommés.")

    else:
        print("Fichiers non renommés.")

    loop = boucle(loop)

    return loop

# Module principal
if __name__ == "__main__":
    loop = True
    while loop:
        loop = main(loop)
