import pygame
import random

pygame.init()

# Tela
LARGURA = 400
ALTURA = 600
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Flappy Clone")

# 🎬 Frames do pássaro
bird_frames = [
    pygame.image.load("bird1.png"),
    pygame.image.load("bird2.png"),
    pygame.image.load("bird3.png")
]
bird_frames = [pygame.transform.scale(img, (50, 50)) for img in bird_frames]

frame_atual = 0
contador_frame = 0

# 🗼 Obstáculo
pipe_img = pygame.image.load("Cano do Flappy.png")
pipe_img = pygame.transform.scale(pipe_img, (100, 400))
pipe_top = pygame.transform.flip(pipe_img, False, True)

cano_largura = pipe_img.get_width()

# 🌤️ Fundo
fundo_img = pygame.image.load("Fundo Jogo 2.png")
fundo_img = pygame.transform.scale(fundo_img, (LARGURA, ALTURA))

# ❤️ Coração (vidas)
coracao_img = pygame.image.load("coracao.png")
coracao_img = pygame.transform.scale(coracao_img, (30, 30))

# Movimento do fundo
bg_x = 0

# Jogador
x = 50
y = 300
velocidade_y = 0
gravidade = 0.5
pulo = -8

# Cano
cano_x = 400
cano_gap = 150
cano_altura = random.randint(100, 400)

# Sistema
vidas = 3
pontos = 0
nivel = 1
velocidade_cano = 3

fonte = pygame.font.SysFont(None, 36)

clock = pygame.time.Clock()
rodando = True
game_over = False

def desenhar_texto(texto, x, y, cor=(255, 255, 255)):
    img = fonte.render(texto, True, cor)
    tela.blit(img, (x, y))

def resetar_jogo():
    global y, velocidade_y, cano_x, cano_altura, vidas, pontos, nivel, velocidade_cano, game_over, bg_x
    y = 300
    velocidade_y = 0
    cano_x = 400
    cano_altura = random.randint(100, 400)
    vidas = 3
    pontos = 0
    nivel = 1
    velocidade_cano = 3
    game_over = False
    bg_x = 0

while rodando:
    # Fundo animado
    bg_x -= 1
    if bg_x <= -LARGURA:
        bg_x = 0

    tela.blit(fundo_img, (bg_x, 0))
    tela.blit(fundo_img, (bg_x + LARGURA, 0))

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False

        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_SPACE and not game_over:
                velocidade_y = pulo

            if evento.key == pygame.K_r and game_over:
                resetar_jogo()

    if not game_over:
        # Física
        velocidade_y += gravidade
        y += velocidade_y

        # Obstáculo
        cano_x -= velocidade_cano

        if cano_x < -cano_largura:
            cano_x = LARGURA
            cano_altura = random.randint(100, 400)
            pontos += 1

            if pontos % 5 == 0:
                nivel += 1
                velocidade_cano += 1

        # Colisão
        jogador_rect = pygame.Rect(x, y, 50, 50)
        cano_cima = pygame.Rect(cano_x, 0, cano_largura, cano_altura)
        cano_baixo = pygame.Rect(cano_x, cano_altura + cano_gap, cano_largura, ALTURA)

        if jogador_rect.colliderect(cano_cima) or jogador_rect.colliderect(cano_baixo):
            vidas -= 1
            cano_x = LARGURA

            if vidas <= 0:
                game_over = True

        if y > ALTURA or y < 0:
            game_over = True

        # 🎬 Animação do pássaro + rotação
        contador_frame += 1
        if contador_frame >= 5:
            contador_frame = 0
            frame_atual = (frame_atual + 1) % len(bird_frames)

        angulo = -velocidade_y * 3
        bird_rotacionado = pygame.transform.rotate(bird_frames[frame_atual], angulo)
        tela.blit(bird_rotacionado, (x, y))

        # 🗼 Obstáculos
        tela.blit(pipe_top, (cano_x, cano_altura - 400))
        tela.blit(pipe_img, (cano_x, cano_altura + cano_gap))

        # ❤️ Desenhar vidas (corações)
        for i in range(vidas):
            tela.blit(coracao_img, (10 + i * 35, 10))

        # 📊 Pontos e nível (embaixo, branco)
        desenhar_texto(f"Pontos: {pontos}", 10, ALTURA - 60)
        desenhar_texto(f"Nível: {nivel}", 10, ALTURA - 30)

    else:
        desenhar_texto("GAME OVER", 120, 250)
        desenhar_texto("Pressione R para reiniciar", 60, 300)

    pygame.display.update()
    clock.tick(60)

pygame.quit()