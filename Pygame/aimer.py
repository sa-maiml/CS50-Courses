import pygame
import random
import sys


class Target(pygame.sprite.Sprite):

    def __init__(self, x, y, spawn_time):
        super().__init__()

        # canvas
        self.image = pygame.Surface((50, 50), pygame.SRCALPHA)

        # draw circle
        pygame.draw.circle(self.image, "red", (25, 25), 25)

        # rect
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)

        # spawn time
        self.spawn_time = spawn_time

        # active
        self.active = True


def main():
    pygame.init()

    screen = pygame.display.set_mode((1280, 720))
    pygame.display.set_caption("Aimer")
    clock = pygame.time.Clock()
    default_font = pygame.font.Font(None, 36)
    default_font_but_bigger = pygame.font.Font(None, 50)

    # target group
    targets = pygame.sprite.Group()

    # custom event for targets
    add_target = pygame.USEREVENT + 1
    reduce_spawn_time = pygame.USEREVENT + 2

    interval = 1000

    # score
    score = 0
    score_surface = default_font.render(f"Score: {score}", True, "white")
    score_rect = score_surface.get_rect(topleft=(20, 20))

    # lives
    lives = 3
    lives_surface = default_font.render(f"Lives: {lives}", True, "white")
    lives_rect = lives_surface.get_rect(topleft=(20, 70))

    # game flags
    running = True
    game_state = "start"
    while running:
        current_time = pygame.time.get_ticks()

        # check if opp alive
        if lives == 0:
            game_state = "dead"

        # event loop
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.MOUSEBUTTONDOWN:
                if game_state == "playing":
                    for target in targets:
                        if target.rect.collidepoint(pygame.mouse.get_pos()):
                            score += 1
                            score_surface = default_font.render(
                                f"Score: {score}", True, "white")
                            target.kill()
                            if score > 0 and score % 10 == 0:
                                pygame.event.post(
                                    pygame.event.Event(reduce_spawn_time))

                elif game_state == "start":
                    game_state = "playing"
                    pygame.time.set_timer(add_target, interval)

            if event.type == add_target:
                targets.add(Target(random.randint(
                    6, 1274), random.randint(6, 714), current_time))

            if event.type == reduce_spawn_time:
                interval -= 100
                pygame.time.set_timer(add_target, interval)

        if game_state == "playing":
            # loop for targets
            for target in targets:
                if target.active and (current_time - target.spawn_time >= 3000):
                    lives -= 1
                    lives_surface = default_font.render(
                        f"Lives: {lives}", True, "white")
                    target.kill()

            # display surface
            screen.fill((30, 30, 30))

            # target rendering
            targets.draw(screen)

            # score rendering
            screen.blit(score_surface, score_rect)

            # live rendering
            screen.blit(lives_surface, lives_rect)

        if game_state == "dead":
            screen.fill((60, 60, 60))

            dead_surface = default_font_but_bigger.render(
                "You're dead.", True, "red")
            dead_rect = dead_surface.get_rect(center=(640, 360))
            screen.blit(dead_surface, dead_rect)
            while True:
                pygame.display.flip()
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        pygame.quit()
                        exit()

        if game_state == "start":
            screen.fill((30, 30, 30))
            start_surface = default_font_but_bigger.render(
                "Click anywhere to start the game!", True, "white")
            start_rect = start_surface.get_rect(center=(640, 360))
            screen.blit(start_surface, start_rect)

        # rendering
        pygame.display.flip()
        clock.tick(60)

    pygame.quit()


if __name__ == "__main__":
    main()
