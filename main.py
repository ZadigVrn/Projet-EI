import pygame
import smbus
import sys


bus = smbus.SMBus(1)
ADRESSE_GROVE = 0x04  
PORT_CAPTEUR = 0      

def lire_capteur_rotatif():
  
    try:
        return bus.read_word_data(ADRESSE_GROVE, 0x10 + PORT_CAPTEUR)
    except:
        return 512


pygame.init()

LARGEUR_ECRAN = 1080
HAUTEUR_ECRAN = 720
ecran = pygame.display.set_mode((LARGEUR_ECRAN, HAUTEUR_ECRAN))


decor = pygame.image.load("Décor.png")
decor = pygame.transform.scale(decor, (LARGEUR_ECRAN, HAUTEUR_ECRAN))

voiture_originale = pygame.image.load("voiture Rouge.png").convert_alpha()
voiture_originale = pygame.transform.scale(voiture_originale,(64,128))


voiture_x = LARGEUR_ECRAN / 2
voiture_y = 450  


angle = 0

horloge = pygame.time.Clock()

# --- 4. BOUCLE PRINCIPALE DU JEU ---
en_cours = True
while en_cours:
    # A. Fermer le jeu si on clique sur la croix
    for evenement in pygame.event.get():
        if evenement.type == pygame.QUIT:
            en_cours = False

    # B. Lire le volant (0 = fond à gauche, 512 = milieu, 1023 = fond à droite)
    valeur_potentiometre = lire_capteur_rotatif()

    # On calcule l'angle du volant entre -1 (tout à gauche) et +1 (tout à droite)
    volant = (valeur_potentiometre - 512) / 512.0

    # Petite "zone morte" au milieu pour que la voiture roule bien droit sans trembler
    if -0.05 < volant < 0.05:
        volant = 0

    # C. Déplacement latéral continu (comme un vrai volant)
    vitesse_deplacement = 6  # Change ce chiffre pour aller plus ou moins vite sur les côtés
    voiture_x = voiture_x + (volant * vitesse_deplacement)

    # On empêche la voiture de sortir de l'écran à gauche ou à droite
    marge = 32
    if voiture_x < marge:
        voiture_x = marge
    elif voiture_x > LARGEUR_ECRAN - marge:
        voiture_x = LARGEUR_ECRAN - marge

    # D. Inclinaison fluide selon la position du volant
    # Si volant > 0 (droite), on penche à droite (angle négatif dans Pygame)
    angle_voulu = -volant * 30  # 30 = inclinaison maximale en degrés
    angle = angle + (angle_voulu - angle) * 0.15  # 0.15 = transition fluide

    # E. Rotation et affichage de la voiture
    voiture_tournee = pygame.transform.rotate(voiture_originale, angle)
    rectangle_voiture = voiture_tournee.get_rect(center=(voiture_x, voiture_y))

    ecran.blit(decor, (0, 0))
    ecran.blit(voiture_tournee, rectangle_voiture)

    pygame.display.flip()
    horloge.tick(60)

# --- 5. QUITTER PROPREMENT ---
pygame.quit()
sys.exit()