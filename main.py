import pygame
# pygame aktivieren
pygame.init()

# Spiel-Umgebung definieren
screen_width=400
screen_height=300

# wir brauchen jetzt eine Methode oder Funktion, um einen Bildschirm zu erzeugen
# pygame.display.set_mode()
# Aber diese Methode braucht keine Zahlen sondern eine Liste
screen=pygame.display.set_mode([screen_width,screen_height])

# Jetzt definieren wir eine Farbe für den Bildschirm
screen.fill((100,0,100))
# Dann müssen wir den Bildschirm aktualisieren
pygame.display.flip()
