############################################
#                 IMPORTS                  #
############################################
# Import les librairies / modules
import pygame, sys, os
from random import randint

# Import QUIT pour fermer la fenêtre proprement
from pygame.locals import QUIT

############################################
#          INITIALISATION PYGAME           #
############################################

# On initialise Pygame
pygame.init()

# On itilisalise le module audio pour les sons
# pygame.mixer.init()

############################################
#          CREATION DE LA FENETRE          #
############################################

# Variable pour la taille de la fenêtre
largeur,longueur = 800, 600

# On crée notre fenêtre avec pygame.display.set_mode
# la fonctione prend un tuble (largeur,largeur) et retourne un objet surface
fenetre  = pygame.display.set_mode((largeur, longueur))

# Titre de la fenêtre
pygame.display.set_caption("NOKIA 3310")


############################################
#        DEFINITION DES COULEURS           #
############################################


couleur_serpent = "#446b10"
couleur_fond = "#846c2a"
couleur_fruit = "#b25971"

############################################
#              GRILLE DE JEU               #
############################################

# Chaque case va faire 20x20 pixels
cellule = 20

# Nombre des cellules sur la largeur
nb_cellule_x = largeur // cellule
# Nombre de cellules sur la hauteur
nb_cellule_y = longueur // cellule

# on utilise "//" pour les cas où largeur et/ou longueur ne sont pas divisiibles par cellule

############################################
#             TEMPS - VITESSE              #
############################################

# pygame.time.Clock() -> crée une horloge pour réguler la vitesse
# Sans l'horlogue le jeu irait à la vitesse du processeur
horloge = pygame.time.Clock()

############################################
#           DIRECTION POSSIBLE             #
############################################

# Chaque direction = tuple = (déplacement_horizontal, déplacement_vertical)
# Origine ------- x                = (x,y)
#   |
#   |
#   |
#   y
haut = (0, -1)
bas = (0, 1)
gauche = (-1, 0)
droite = (1, 0)

############################################
#           GESTION DU SON                #
############################################




############################################
#         Fonction Debut Snake             #
############################################


# - exécutée au lancement du programme, elle initialise les variables et lance la boucle infinie
# - elle réitinitialise les variables de jeu en cas de game over
def debut_snake():


    #         INITIALISE LE SERPENT            #
    ############################################

    snake = [(10,9), (10,8), (10,7)]

    # Direciton de départ
    direction = droite

    #         INITIALISE LE FRUIT              #
    ############################################

    # On définit aléatoirement le placement du fruit
    # randint(debut, fin) -> renvoie un nb aléatoire entre debut et fin incluses

    fruit = (randint(0, nb_cellule_x - 1), randint(0, nb_cellule_y - 1))



############################################
#              BOUCLE INFINIE              #
############################################

    # Boucle infinie principale qui tourne en permanence
    while True: 
        # pygame.event.get() -> retourne la liste de tous les evenements 
        for event in pygame.event.get():
            # Si l'événement est QUIT (= clic sur la croix)
            if event.type == QUIT:
                # On arrete pygame
                pygame.quit()
                # On quitte le programme
                sys.exit()

        fenetre.fill(couleur_fond)

        # rafraîchit l'affichage de la fenêtre 
        pygame.display.update()


#################
#     BONUS     #
#################
# - Gestion de la vitesse (Menu)
# - Gestion Taille