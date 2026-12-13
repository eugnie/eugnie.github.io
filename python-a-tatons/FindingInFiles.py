# Chercher dans des fichiers

import os
import textract
from pathlib import Path
from tkinter import filedialog

ext_yes = [".csv", ".doc", ".docx", ".eml", ".epub", ".gif", ".htm", ".html", ".jpeg", ".jpg", ".json", 
            ".log", ".mp3", ".msg", ".odt", ".ogg", ".pdf", ".png", ".pptx", ".ps", ".psv", ".rtf", ".tab", 
            ".tff", ".tif", ".tiff", ".tsv", ".txt", ".wav", ".xls", ".xlsx"]

def boucle(loop):
    again = input(f"\nAutre terme à recherche ? [O/N] ").strip().lower()[0]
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

    extension = input("Type de fichiers recherché : [.extension] ")

    filtered = list(filter(lambda x: x.name.endswith(extension), contents))

    if not filtered:
        print("Aucun fichier ne correspond.")
        loop = boucle(loop)
        return loop

    if extension not in ext_yes:
        print("Cette extension n'est pas supportée.")
        loop = boucle(loop)
        return loop

    print("Fichiers concernés :")
    for f in filtered:
        print(f" - {f.name}")
        
    exp = input("Expression à trouver : ").lower()
    found = []

    for f in filtered:
        rawtext = textract.process(str(f)).lower().decode("utf8")
        ok = rawtext.find(exp)
        if ok != -1:
            found.append(f)

    print(f"L'expression {exp} se retrouve dans les fichiers suivants :")
    for f in found:
        print(f" - {f.name}")

    loop = boucle(loop)

    return loop

# Module principal
if __name__ == "__main__":
    loop = True
    while loop:
        loop = main(loop)  

