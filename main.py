#Entrez la moyenne voulue, 
#Entrez les matieres et leur coefs
# afficher la moyenne generale
# La comparer avec la moyenne voulue
# afficher les notes manquantes pour atteindre l'objectif. 

import statistics
from time import sleep
import sys

def main():
    try:
        moyenne = float(input("Entrez la moyenne que vous visée: "))
    except ValueError:
        sys.exit("La moyenne ne peut s'écrire qu'avec des chiffres")
    user_moyenne = user_data()
    critiques(user_moyenne,moyenne)

def user_data():
    try:
        matieres_all = {}
        nombre_matieres = int(input("Entrez le nombre de matière: "))
        nombres_notes = int(input("Combien de note a chaque matière : "))
        coef_list = []
        for i in range(1,nombre_matieres+1):   
            matieres = input(f"Entrez la {i} matiere(s): ")
            coef = int(input("Entrez le coefficient de la matière: "))
            coef_list.append(coef)
            note_liste = []
    except ValueError:
            sys.exit("Entrez invalide")
    for notes in range(1,nombres_notes+1):
            try:
                note = float(input(f"Entrez la note N°{notes}: "))
                note_liste.append(note)
                matieres_all[matieres] = note_liste
            except ValueError:
                sys.exit("Le format de vos note sont invalid")

    #calcule de la moyenne de  chaque matière.
    all_moyenne = []
    for key, value in matieres_all.items():
        moyenne1 = (sum(value))/len(matieres_all[matieres])
        all_moyenne.append(moyenne1)

    #calculer la note ponderé par matière
    ponderers = []
    for moyenne, coef in zip(all_moyenne, coef_list):
        ponderer = coef * float(moyenne)
        ponderers.append(ponderer)

    somme = sum(ponderers)
    total_coef = sum(coef_list)
    user_moyenne = somme/total_coef
    return user_moyenne

def counter():
   for i in range(5,0,-1):
        sleep(0.5)


#analyser puis afficher les donnés.
def critiques(user_moyenne, moyenne):
    print(f"Moyenne général:{user_moyenne:.2f}")
    if user_moyenne == moyenne:
        print("Wow! Félicitation vous avez atteint votre objectif!")
        counter()
        print("Vous êtes sur la bonne voie donc ne lâcher rien.") 
    elif user_moyenne > moyenne:
        print("Wow! Vous venez d'exploser votre objectif!")
        counter()
        print("Rien à ajouter, vous êtes le meilleur")
    elif user_moyenne < moyenne:
        print("Ne vous decourager pas l'essentiel c'est de tirer des lessons.")
        counter()
        print("Veille à ne plus réproduire les mêmes erreurs et croie en toi.")


if __name__ == '__main__':
    main()  