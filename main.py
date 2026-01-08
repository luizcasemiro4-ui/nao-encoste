import pygame
import sys
import time
import random

# AUDIO FORTE
pygame.mixer.pre_init(44100, -16, 2, 512)
pygame.init()
pygame.mixer.init()
pygame.mixer.set_num_channels(16)

# TELA CHEIA
info = pygame.display.Info()
LARGURA, ALTURA = info.current_w, info.current_h
tela = pygame.display.set_mode((LARGURA, ALTURA), pygame.FULLSCREEN)
pygame.display.set_caption("Não Encoste")

# CORES
PRETO = (0, 0, 0)
BRANCO = (255, 255, 255)
VERDE = (0, 255, 0)
CINZA_CLARO = (180, 180, 180)
CONTORNO = (240, 240, 240)

# JOGADOR
jogador = pygame.Rect(50, ALTURA // 2, 40, 40)

# FINAL
final = pygame.Rect(LARGURA - 120, ALTURA // 2 - 40, 80, 80)

# CAMINHO DE PAREDES
paredes = [
    pygame.Rect(0, 0, LARGURA, 25),
    pygame.Rect(0, ALTURA - 25, LARGURA, 25),

    pygame.Rect(200, 0, 40, ALTURA - 200),
    pygame.Rect(420, 200, 40, ALTURA),
    pygame.Rect(640, 0, 40, ALTURA - 300),
    pygame.Rect(860, 300, 40, ALTURA),
    pygame.Rect(1080, 0, 40, ALTURA - 250),
]

# MONSTRO
monstro = pygame.image.load("monstro.png").convert_alpha()
monstro = pygame.transform.scale(monstro, (LARGURA, ALTURA))

# SOM DO SUSTO
som_susto = pygame.mixer.Sound("susto.wav")
som_susto.set_volume(1.0)

def susto():
    tela.fill(BRANCO)
    pygame.display.update()
    pygame.time.delay(50)

    for _ in range(6):
        pygame.mixer.find_channel(True).play(som_susto)

    for _ in range(10):
        x = random.randint(-30, 30)
        y = random.randint(-30, 30)
        tela.fill(PRETO)
        tela.blit(monstro, (x, y))
        pygame.display.update()
        pygame.time.delay(40)

    time.sleep(0.7)
    pygame.quit()
    sys.exit()

clock = pygame.time.Clock()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type in (pygame.FINGERDOWN, pygame.FINGERMOTION):
            x = int(event.x * LARGURA)
            y = int(event.y * ALTURA)

            vel = 14
            dx = x - jogador.centerx
            dy = y - jogador.centery

            if abs(dx) > vel:
                dx = vel if dx > 0 else -vel
            if abs(dy) > vel:
                dy = vel if dy > 0 else -vel

            jogador.move_ip(dx, dy)

    # COLISÕES
    for parede in paredes:
        if jogador.colliderect(parede):
            susto()

    if jogador.colliderect(final):
        susto()

    # DESENHO
    tela.fill(PRETO)
    pygame.draw.rect(tela, BRANCO, jogador)

    for parede in paredes:
        pygame.draw.rect(tela, CINZA_CLARO, parede)
        pygame.draw.rect(tela, CONTORNO, parede, 3)  # contorno

    pygame.draw.rect(tela, VERDE, final)

    pygame.display.update()
    clock.tick(60)