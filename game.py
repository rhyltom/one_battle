import pygame
import sys
from character import Character
import random

pygame.init()

WIDTH, HEIGHT = 900, 650
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Mini RPG - Batalha")

font_big = pygame.font.SysFont(None, 60)
font = pygame.font.SysFont(None, 40)

clock = pygame.time.Clock()

game_state = "menu"
selected_character = None

player = None
enemy = None
battle_message = ""

characters = {
    "Warrior": {"hp": 120, "attack": 8},
    "Mage": {"hp": 70, "attack": 14},
    "Archer": {"hp": 90, "attack": 11},
    "Rogue": {"hp": 85, "attack": 12},
}

enemy_data = {
    "name": "Goblin",
    "hp": 80,
    "attack": 10,
}


def draw_text_center(text, y, size_font):
    text_surface = size_font.render(text, True, (255, 255, 255))
    rect = text_surface.get_rect(center=(WIDTH // 2, y))
    screen.blit(text_surface, rect)


def draw_button(text, x, y, w, h, selected=False):
    mouse = pygame.mouse.get_pos()
    rect = pygame.Rect(x, y, w, h)

    color = (60, 60, 120)
    if rect.collidepoint(mouse):
        color = (100, 100, 200)

    pygame.draw.rect(screen, color, rect)

    if selected:
        pygame.draw.rect(screen, (255, 255, 0), rect, 4)

    text_surface = font.render(text, True, (255, 255, 255))
    text_rect = text_surface.get_rect(center=rect.center)
    screen.blit(text_surface, text_rect)

    return rect


def draw_bar(x, y, width, height, current, maximum, color):
    pygame.draw.rect(screen, (50, 50, 50), (x, y, width, height))

    ratio = current / maximum
    pygame.draw.rect(screen, color, (x, y, width * ratio, height))

    pygame.draw.rect(screen, (255, 255, 255), (x, y, width, height), 2)


running = True
while running:
    clock.tick(60)
    screen.fill((20, 20, 30))

    start_button_rect = None
    character_buttons = {}
    confirm_button_rect = None
    attack_button = None
    heal_button = None
    magic_button = None

    # ---------------- DRAW PHASE ----------------
    if game_state == "menu":

        draw_text_center("Mini RPG Battle!", 150, font_big)

        start_button_rect = draw_button(
            "START",
            WIDTH // 2 - 100,
            300,
            200,
            60,
        )

    elif game_state == "select":

        draw_text_center("Escolhe a tua classe", 100, font_big)

        y_start = 200
        for index, (name, stats) in enumerate(characters.items()):
            rect = draw_button(
                name,
                WIDTH // 2 - 150,
                y_start + index * 90,
                300,
                60,
                selected=(selected_character == name),
            )
            character_buttons[name] = rect

        if selected_character:
            confirm_button_rect = draw_button(
                "START BATTLE",
                WIDTH // 2 - 150,
                600,
                300,
                50,
            )

    elif game_state == "battle":

        player_hp = player.hp
        player_max_hp = player.max_hp
        enemy_hp = enemy.hp
        enemy_max_hp = enemy.max_hp

        draw_text_center("BATALHA!", 60, font_big)

        center_x = WIDTH // 2
        player_x = center_x - 300
        enemy_x = center_x + 50

        screen.blit(font.render(player.name, True, (255, 255, 255)), (player_x, 150))
        screen.blit(font.render(enemy.name, True, (255, 255, 255)), (enemy_x, 150))

        draw_bar(player_x, 200, 250, 25, player_hp, player_max_hp, (200, 50, 50))
        draw_bar(enemy_x, 200, 250, 25, enemy_hp, enemy_max_hp, (200, 50, 50))

        button_width = 180
        button_height = 60
        spacing = 40

        total_width = (button_width * 3) + (spacing * 2)
        start_x = (WIDTH - total_width) // 2

        if battle_message:
            draw_text_center(battle_message, 450, font)

        attack_button = draw_button("ATACAR", start_x, 520, button_width, button_height)
        heal_button = draw_button("CURAR", start_x + button_width + spacing, 520, button_width, button_height)
        magic_button = draw_button("MAGIA", start_x + (button_width + spacing) * 2, 520, button_width, button_height)

    # ---------------- EVENT PHASE ----------------
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = pygame.mouse.get_pos()

            # MENU
            if game_state == "menu" and start_button_rect:
                if start_button_rect.collidepoint(mouse_pos):
                    game_state = "select"

            # SELECT
            elif game_state == "select":

                for name, rect in character_buttons.items():
                    if rect.collidepoint(mouse_pos):
                        selected_character = name

                if selected_character and confirm_button_rect:
                    if confirm_button_rect.collidepoint(mouse_pos):
                        stats = characters[selected_character]
                        player = Character(selected_character, stats["hp"], stats["attack"], 5)
                        enemy = Character(enemy_data["name"], enemy_data["hp"], enemy_data["attack"], 3)
                        game_state = "battle"

            # BATTLE
            elif game_state == "battle":

                if attack_button and attack_button.collidepoint(mouse_pos):

                    damage = player.deal_damage()
                    real_damage = enemy.take_damage(damage)
                    battle_message = f"Causaste {real_damage} de dano!"

                    if enemy.hp > 0:
                        damage = enemy.deal_damage()
                        real_damage = player.take_damage(damage)
                        battle_message += f"  |  Goblin causou {real_damage}!"

                elif heal_button and heal_button.collidepoint(mouse_pos):

                    heal_amount = 8
                    player.hp += heal_amount

                    if player.hp > player.max_hp:
                        player.hp = player.max_hp

                    battle_message = f"Curaste {heal_amount} HP!"

                    if enemy.hp > 0:
                        damage = enemy.deal_damage()
                        real_damage = player.take_damage(damage)
                        battle_message += f"  |  Goblin causou {real_damage}!"

                if enemy.hp <= 0:
                        battle_message = "🏆 Venceste a batalha!"

                elif player.hp <= 0:
                        battle_message = "☠️ Foste derrotado!"         

    pygame.display.flip()

pygame.quit()
sys.exit()