# Gestion d'une bibliotheque
# Liste pour stocker les livres
# chaque livre=[titre,auteur,disponibilite]
bibliotheque=[]
def ajouter_livre():
  titre=input("Titre du livre:")
  auteur=input("Auteur du livre:")
  livre=[titre,auteur,True]
  bibliotheque.append(livre)
  print("Livre ajoute avec succes!")
def afficher_livres():
  if len(bibliotheque)==0:
    print("Aucun livre dans la bibliotheque.")
else:
print("\n---LISTE DES LIVRES---")
for livre in bibliotheque:
    statut="disponible" if livre[2]else"Emprunte"
    print(f"Titre:{livre[0]}|Auteur:{livre[1]}|{statut}")
def rechercher_livre():
    recherche=input("Titre a rechercher:")
    trouve=False
    for livre in bibliotheque:
      if recherche. lower()in livre[0].lower():
          printf("trouve:{livre[0]} de {livre[1]}")
          trouve=True
      if not trouve:
         print("livre nontrouve.")
" Menu principal
while true:
  print("\n---MENU BIBLIOTHEQUE---")
  print("1. Ajouter un livre")
  print("2. Afficher les livres")
  print("3.Rechercher les livres")
  print("4.Quitter")

choix= input("Ton choix:")
if choix=="1":
  ajouter_livre()
elif choix=="2":
  afficher_livres()
elif choix=="3":
  rechercher_livre()
elif choix=="4":
  print("Au revoir!")
  break
else:
  print("choix invalide, reesaie.")
  
  
