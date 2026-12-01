"""
gui.py : interface Pygame du projet 3 (tout se fait dans la fenêtre).
Responsable : MEMBRE 3

BASE : reprendre le gui.py du projet 2 (même échiquier, même cavalier) :
    - load_knight_image(tile)  -> à copier tel quel
    - draw_board(screen, path, step, tile, ox, oy, font, knight_img)  -> à copier tel quel
    - les constantes (WIDTH, HEIGHT, couleurs, image board.jpg ...) -> à copier
Le dossier ART/ (knight.png, board.jpg) est déjà dans ce projet.
Ce qui est NOUVEAU : un menu pour choisir l'heuristique, un écran de calcul,
un tableau de résultats (comme au projet 1) et la gestion des écrans.

Une seule fenêtre, plusieurs écrans :
    "menu" -> "computing" -> "animation" -> "results" -> (retour "menu")
Tout se pilote à la souris. Echap ou la croix de la fenêtre = quitter.
"""

import os
import time

import pygame

from config import VARIANTS
from backtracking import solve


# ----------------------------------------------------------------------
# A COPIER du projet 2 (inchangés)
# ----------------------------------------------------------------------
def load_knight_image(tile):
    """Charge ART/knight.png à la taille (tile, tile). Copier du gui.py du projet 2."""
    raise NotImplementedError


def draw_board(screen, path, step, tile, ox, oy, font, knight_img):
    """
    Dessine l'échiquier après 'step' déplacements (cases visitées numérotées,
    cavalier en path[step], numéros de lignes/colonnes). Copier du projet 2.
    """
    raise NotImplementedError


# ----------------------------------------------------------------------
# NOUVEAU
# ----------------------------------------------------------------------
def draw_button(screen, rect, text, font, selected=False, disabled=False):
    """
    Dessine un bouton (pygame.Rect + texte). Couleur différente si selected,
    grisé si disabled. Détection du clic ailleurs : rect.collidepoint(event.pos).
    """
    raise NotImplementedError


def solve_variant(name):
    """
    Lance la résolution pour la variante 'name' (une clé de config.VARIANTS) :
        order, use_fc = VARIANTS[name]
        result = solve(order, use_fc)
    Retourne le dictionnaire de solve() complété avec result["name"] = name.
    (Le calcul bloque la fenêtre : accepté, il est limité par MAX_NODES / TIME_LIMIT.)
    """
    raise NotImplementedError


def draw_menu(screen, fonts, selected):
    """
    Ecran 1 : titre, un bouton par variante de VARIANTS (celle choisie est mise
    en évidence), un bouton "Start" et un bouton "Quit", et une petite phrase
    qui rappelle que le calcul est limité (nœuds / temps).
    Retourne un dictionnaire {nom_du_bouton: pygame.Rect} pour détecter les clics.
    Valeur par défaut au premier lancement : "H4 Warnsdorff + FC".
    """
    raise NotImplementedError


def draw_computing(screen, fonts, name):
    """Ecran 2 : texte "Computing... (variante name)". Penser à pygame.display.flip()
    AVANT d'appeler solve_variant (sinon l'écran ne s'affiche jamais)."""
    raise NotImplementedError


def draw_animation(screen, fonts, result, step, tile_info):
    """
    Ecran 3 : l'échiquier (draw_board) à l'étape 'step' du chemin result["path"],
    + à côté : variante, compteur "Move k / 63", bouton "Skip".
    Délai d'environ 300 ms entre deux étapes ; à la fin, attendre ~1 s puis
    passer aux résultats.
    """
    raise NotImplementedError


def draw_results(screen, fonts, history, result):
    """
    Ecran 4 : à gauche l'échiquier final (si une solution existe), à droite :
        - le TABLEAU de la session : Variante | Résolu | Noeuds | Retours | Temps (s)   (bonus : colonne Coupes FC)
          (une ligne par essai depuis le lancement, la dernière en surbrillance,
           8 dernières lignes au maximum)
        - "Résolu" affiche "oui", "abandon" (limite atteinte) ou "non"
    Boutons : "Replay" (rejouer l'animation sans recalculer), "Menu", "Quit".
    Retourne le dictionnaire des boutons {nom: Rect}.
    Si result["path"] est None : pas d'échiquier, message
    "No solution (limit reached)" à la place.
    """
    raise NotImplementedError


def run_app():
    """
    Boucle principale : pygame.init(), fenêtre, variables d'état (écran courant,
    variante choisie, historique = liste de dictionnaires result), boucle
    d'événements (clics -> changement d'écran), pygame.quit() à la fin.
    """
    raise NotImplementedError
