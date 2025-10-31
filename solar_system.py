import pygame
import math
import sys

# Inicializa o Pygame
pygame.init()

# Configurações da janela (fixa e centralizada)
LARGURA, ALTURA = 1300, 900
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Sistema Solar 2D - Pygame (com Pulso nos Planetas e Plutão visível)")
relogio = pygame.time.Clock()

# Cores (R, G, B)
PRETO = (0, 0, 0)
AMARELO = (255, 255, 0)
CINZA = (180, 180, 180)
CINZA_ESCURO = (100, 100, 100)
LARANJA = (255, 165, 0)
VERDE = (0, 255, 100)
VERMELHO = (255, 80, 80)
MARROM = (139, 69, 19)
BEGE = (245, 222, 179)
AZUL_CLARO = (135, 206, 235)
AZUL_ESCURO = (25, 25, 112)

# Centro (posição do Sol)
centro_x, centro_y = LARGURA // 2, ALTURA // 2

# Planetas: [nome, raio_orbita, tamanho_base, cor, velocidade_angular, velocidade_rotacao]
# → ajustados para caber todos na tela
planetas = [
    ["Mercúrio", 80, 4, CINZA, 0.04, 0.1],
    ["Vênus", 130, 6, LARANJA, 0.03, 0.08],
    ["Terra", 180, 7, VERDE, 0.02, 0.12],
    ["Marte", 230, 6, VERMELHO, 0.017, 0.09],
    ["Júpiter", 320, 12, MARROM, 0.012, 0.05],
    ["Saturno", 410, 10, BEGE, 0.010, 0.04],
    ["Urano", 500, 8, AZUL_CLARO, 0.008, 0.03],
    ["Netuno", 590, 8, AZUL_ESCURO, 0.006, 0.02],
    ["Plutão", 670, 4, CINZA_ESCURO, 0.004, 0.015],
]

# Ângulos iniciais
angulos_orbita = [0 for _ in planetas]
angulos_rotacao = [0 for _ in planetas]

# Parâmetros do pulso
tempo = 0
frequencia_pulso = 0.05  # velocidade do pulso
intensidade_pulso = 0.15  # variação (0.15 = ±15%)

# Loop principal
while True:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT or (
            evento.type == pygame.KEYDOWN and evento.key == pygame.K_ESCAPE
        ):
            pygame.quit()
            sys.exit()

    # Atualiza o tempo e calcula fator de pulso
    tempo += frequencia_pulso
    fator_pulso = 1 + math.sin(tempo) * intensidade_pulso  # variação suave

    # Limpa a tela
    tela.fill(PRETO)

    # Sol
    pygame.draw.circle(tela, AMARELO, (centro_x, centro_y), 30)

    # Planetas
    for i, (nome, raio, tamanho, cor, vel_orbita, vel_rotacao) in enumerate(planetas):
        angulos_orbita[i] += vel_orbita
        angulos_rotacao[i] += vel_rotacao

        # Posição orbital
        x = centro_x + raio * math.cos(angulos_orbita[i])
        y = centro_y + raio * math.sin(angulos_orbita[i])

        # Órbita
        pygame.draw.circle(tela, (40, 40, 40), (centro_x, centro_y), raio, 1)

        # Pulso de tamanho
        tamanho_pulsante = max(2, int(tamanho * fator_pulso))

        # Planeta
        pygame.draw.circle(tela, cor, (int(x), int(y)), tamanho_pulsante)

        # Rotação própria (marcação)
        ponto_giro_x = x + tamanho_pulsante * math.cos(angulos_rotacao[i])
        ponto_giro_y = y + tamanho_pulsante * math.sin(angulos_rotacao[i])
        pygame.draw.circle(tela, PRETO, (int(ponto_giro_x), int(ponto_giro_y)), max(1, tamanho_pulsante // 3))

    pygame.display.flip()
    relogio.tick(60)
