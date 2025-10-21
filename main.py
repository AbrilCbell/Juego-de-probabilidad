# main.py
import pygame
import sys
import random
import math

# Inicializar Pygame y fuentes
pygame.init()
pygame.font.init()

# Configuración de pantalla
WIDTH, HEIGHT = 900, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("🎲 Juego de Probabilidades")

# Colores
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (200, 200, 200)
BLUE = (70, 130, 180)
GREEN = (34, 139, 34)
RED = (220, 20, 60)
YELLOW = (255, 215, 0)

# Fuentes
font_small = pygame.font.SysFont(None, 28)
font_medium = pygame.font.SysFont(None, 36)
font_large = pygame.font.SysFont(None, 48)

# Estado del juego
last_roll = None
rolls = []  # Lista de todos los lanzamientos
subjective_prob = ""  # Entrada del usuario (probabilidad subjetiva para el número 6)
target_number = 6  # Número sobre el que se aplica la probabilidad subjetiva
input_active = False

# Rectángulo del botón "Lanzar dado"
roll_button = pygame.Rect(WIDTH//2 - 100, 100, 200, 60)

# Rectángulo del campo de entrada
input_box = pygame.Rect(WIDTH//2 - 80, 500, 160, 40)

# Función para dibujar texto
def draw_text(text, font, color, x, y):
    img = font.render(text, True, color)
    screen.blit(img, (x, y))

# Función para calcular probabilidad a posteriori
def posterior_prob(target, rolls):
    if not rolls:
        return 0.0
    return round(rolls.count(target) / len(rolls), 3)

# Bucle principal
running = True
clock = pygame.time.Clock()

while running:
    mouse_pos = pygame.mouse.get_pos()
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Manejo del botón "Lanzar dado"
        if event.type == pygame.MOUSEBUTTONDOWN:
            if roll_button.collidepoint(mouse_pos):
                last_roll = random.randint(1, 6)
                rolls.append(last_roll)
            
            # Activar/desactivar entrada de texto
            if input_box.collidepoint(mouse_pos):
                input_active = True
            else:
                input_active = False

        # Manejo de entrada de texto (probabilidad subjetiva)
        if event.type == pygame.KEYDOWN:
            if input_active:
                if event.key == pygame.K_BACKSPACE:
                    subjective_prob = subjective_prob[:-1]
                elif event.key == pygame.K_RETURN:
                    input_active = False
                else:
                    # Solo permitir dígitos y punto
                    if event.unicode in '0123456789.':
                        subjective_prob += event.unicode

    # --- Dibujar interfaz ---
    screen.fill(WHITE)

    # Título
    draw_text("🎲 Juego de Probabilidades", font_large, BLACK, WIDTH//2 - 220, 20)

    # Botón "Lanzar dado"
    button_color = BLUE if roll_button.collidepoint(mouse_pos) else GRAY
    pygame.draw.rect(screen, button_color, roll_button, border_radius=10)
    draw_text("Lanzar Dado", font_medium, WHITE, WIDTH//2 - 70, 115)

    # Mostrar último resultado
    if last_roll is not None:
        draw_text(f"Resultado: {last_roll}", font_medium, BLACK, WIDTH//2 - 80, 200)
        pygame.draw.circle(screen, YELLOW, (WIDTH//2, 280), 50)
        draw_text(str(last_roll), font_large, BLACK, WIDTH//2 - 15, 260)

    # Probabilidad a priori (teórica)
    prior = 1/6
    draw_text(f"Probabilidad a priori de cualquier número: {prior:.3f} (1/6)", font_small, GREEN, 50, 350)

    # Probabilidad a posteriori para el número 6
    post_prob = posterior_prob(target_number, rolls)
    total_rolls = len(rolls)
    draw_text(f"Lanzamientos totales: {total_rolls}", font_small, BLACK, 50, 390)
    draw_text(f"Probabilidad a posteriori de '{target_number}': {post_prob:.3f}", font_small, BLUE, 50, 420)

    # Entrada de probabilidad subjetiva
    draw_text(f"Tu creencia: probabilidad de que salga '{target_number}' (0.0 - 1.0):", font_small, BLACK, 50, 470)
    
    # Campo de entrada
    color_input = YELLOW if input_active else GRAY
    pygame.draw.rect(screen, color_input, input_box, border_radius=5)
    txt_surface = font_small.render(subjective_prob if subjective_prob else "Ej: 0.25", True, BLACK)
    screen.blit(txt_surface, (input_box.x + 10, input_box.y + 8))

    # Validar y mostrar comparación si hay valor válido
    try:
        subj_val = float(subjective_prob) if subjective_prob else None
        if subj_val is not None:
            error = abs(subj_val - post_prob)
            draw_text(f"Tu estimación: {subj_val:.3f} | Error vs frecuencia real: {error:.3f}", font_small, RED, 50, 550)
    except ValueError:
        if subjective_prob:
            draw_text("⚠️ Ingresa un número válido (ej: 0.3)", font_small, RED, 50, 550)

    # Evento compuesto: "número par y > 3" → solo {4,6}
    if rolls:
        comp_event = [r for r in rolls if r in [4, 6]]
        comp_prob = len(comp_event) / len(rolls)
        draw_text(f"Evento compuesto: 'par y >3' → P = {comp_prob:.3f} (resultados: 4,6)", font_small, PURPLE if 'PURPLE' in locals() else (138, 43, 226), 50, 600)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()