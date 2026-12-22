import pygame
import random


def bounce_off_paddle(ball_y, ball_size, paddle_y, paddle_h, vy_speed=250.0):
    ball_mid = ball_y + ball_size / 2.0
    paddle_mid = paddle_y + paddle_h / 2.0

    # Set vertical bounce from paddle hit
    if ball_mid > paddle_mid:
        return vy_speed      # Bottom half -> go down
    elif ball_mid < paddle_mid:
        return -vy_speed     # Top half -> go up
    else:
        return 0.0           # Exact center -> go straight


def main():
    # Start Pygame and display window
    pygame.init()
    screen = pygame.display.set_mode((1920, 1080))
    width, height = screen.get_size()

    # Set sizes, positions, and speeds
    running = True
    paddle_w, paddle_h = 25, 150
    ball_size = 40
    y1 = (height - paddle_h) / 2.0
    y2 = (height - paddle_h) / 2.0
    ball_x = (width - ball_size) / 2.0
    ball_y = (height - ball_size) / 2.0
    ball_vx = random.uniform(250.0, 300.0) * random.choice([-1, 1])
    ball_vy = random.uniform(200.0, 300.0) * random.choice([-1, 1])
    paddle_v = 500.0
    speed_up = 1.10
    max_speed = 1100.0

    # Track scores, clock, and game state
    score1 = 0
    score2 = 0
    clock = pygame.time.Clock()
    dlt = 0.1

    # Load font and sound effects
    pong_font_path = pygame.font.match_font(["pressstart2p", "couriernew", "consolas", "dejavusansmono", "monospace"])
    font = pygame.font.Font(pong_font_path, 45)
    bump_sfx = pygame.mixer.Sound('bump.mp3')
    point_sfx = pygame.mixer.Sound('point.mp3')
    state = "menu"
    win_score = 7
    winner = None

    # Run main game loop
    while running:
        screen.fill((0, 0, 0))

        # Draw start menu screen
        if state == "menu":
            title = font.render("PONG", True, (255, 255, 255))
            prompt = font.render("PRESS SPACE TO START", True, (255, 255, 255))
            screen.blit(title, (width // 2 - title.get_width() // 2, height // 2 - 90))
            screen.blit(prompt, (width // 2 - prompt.get_width() // 2, height // 2 + 10))

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

            # Start game on spacebar press
            keys = pygame.key.get_pressed()
            if keys[pygame.K_SPACE]:
                score1 = 0
                score2 = 0
                winner = None
                y1 = (height - paddle_h) / 2.0
                y2 = (height - paddle_h) / 2.0
                ball_x = (width - ball_size) / 2.0
                ball_y = (height - ball_size) / 2.0
                ball_vx = random.uniform(250.0, 300.0) * random.choice([-1, 1])
                ball_vy = random.uniform(200.0, 300.0) * random.choice([-1, 1])
                state = "playing"

            pygame.display.flip()
            dlt = clock.tick(60) / 1000.0  # Use the time between frames to make movement frame-rate independent
            dlt = max(0.001, min(0.1, dlt))  # Prevents lag spikes from making you teleport

        # Draw game over screen
        elif state == "over":
            win_text = font.render(winner, True, (255, 255, 255))
            restart_text = font.render("PRESS R TO PLAY AGAIN", True, (255, 255, 255))
            screen.blit(win_text, (width // 2 - win_text.get_width() // 2, height // 2 - 90))
            screen.blit(restart_text, (width // 2 - restart_text.get_width() // 2, height // 2 + 10))

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

            # Restart match on R press
            keys = pygame.key.get_pressed()
            if keys[pygame.K_r]:
                score1 = 0
                score2 = 0
                winner = None
                y1 = (height - paddle_h) / 2.0
                y2 = (height - paddle_h) / 2.0
                ball_x = (width - ball_size) / 2.0
                ball_y = (height - ball_size) / 2.0
                ball_vx = random.uniform(250.0, 300.0) * random.choice([-1, 1])
                ball_vy = random.uniform(200.0, 300.0) * random.choice([-1, 1])
                state = "playing"

            pygame.display.flip()
            dlt = clock.tick(60) / 1000.0  # Use the time between frames to make movement frame-rate independent
            dlt = max(0.001, min(0.1, dlt))  # Prevents lag spikes from making you teleport

        elif state == "playing":
            # Create goals, paddles, and ball
            goal1 = pygame.Rect(10, 0, 10, height)
            goal2 = pygame.Rect(width - 20, 0, 10, height)

            ball_hitbox = pygame.Rect(int(ball_x), int(ball_y), ball_size, ball_size)
            pygame.draw.rect(screen, (255, 255, 255), ball_hitbox)

            p1_hitbox = pygame.Rect(goal1.right + 10, int(y1), paddle_w, paddle_h)
            pygame.draw.rect(screen, (255, 255, 255), p1_hitbox)

            p2_hitbox = pygame.Rect(goal2.left - paddle_w - 10, int(y2), paddle_w, paddle_h)
            pygame.draw.rect(screen, (255, 255, 255), p2_hitbox)

            # Draw score at top center
            text = font.render(f"{score1} - {score2}", True, (255, 255, 255))
            screen.blit(text, (width // 2 - text.get_width() // 2, 30))

            # Check goals and reset ball
            goal_col1 = ball_hitbox.colliderect(goal1)
            if goal_col1:
                point_sfx.play()
                score2 += 1
                ball_x = (width - ball_size) / 2.0
                ball_y = (height - ball_size) / 2.0
                ball_vx = random.uniform(250.0, 300.0) * random.choice([-1, 1])
                ball_vy = random.uniform(200.0, 300.0) * random.choice([-1, 1])

            goal_col2 = ball_hitbox.colliderect(goal2)
            if goal_col2:
                point_sfx.play()
                score1 += 1
                ball_x = (width - ball_size) / 2.0
                ball_y = (height - ball_size) / 2.0
                ball_vx = random.uniform(250.0, 300.0) * random.choice([-1, 1])
                ball_vy = random.uniform(200.0, 300.0) * random.choice([-1, 1])

            # Handle paddle hits and speedups
            p_col1 = ball_hitbox.colliderect(p1_hitbox)
            if p_col1:
                bump_sfx.play()
                ball_x = float(p1_hitbox.right)
                ball_vx = min(max_speed, abs(ball_vx) * speed_up)
                ball_vy = bounce_off_paddle(ball_y, ball_size, y1, paddle_h)

            p_col2 = ball_hitbox.colliderect(p2_hitbox)
            if p_col2:
                bump_sfx.play()
                ball_x = float(p2_hitbox.left - ball_size)
                ball_vx = -min(max_speed, abs(ball_vx) * speed_up)
                ball_vy = bounce_off_paddle(ball_y, ball_size, y2, paddle_h)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

            # Check win condition and end
            if score1 >= win_score:
                winner = "PLAYER 1 WINS"
                state = "over"
            elif score2 >= win_score:
                winner = "PLAYER 2 WINS"
                state = "over"

            # Move paddles with input keys
            keys = pygame.key.get_pressed()
            if keys[pygame.K_DOWN]:
                y2 += paddle_v * dlt
            if keys[pygame.K_UP]:
                y2 -= paddle_v * dlt
            if keys[pygame.K_s]:
                y1 += paddle_v * dlt
            if keys[pygame.K_w]:
                y1 -= paddle_v * dlt

            # Keep paddles inside screen bounds
            max_paddle_y = float(height - paddle_h)
            y1 = max(0.0, min(max_paddle_y, y1))
            y2 = max(0.0, min(max_paddle_y, y2))

            # Move ball and bounce walls
            ball_x += ball_vx * dlt
            ball_y += ball_vy * dlt

            if ball_y <= 0:
                ball_y = 0.0
                ball_vy = abs(ball_vy)
                bump_sfx.play()
            elif ball_y + ball_size >= height:
                ball_y = float(height - ball_size)
                ball_vy = -abs(ball_vy)
                bump_sfx.play()

            # Update display and delta time
            pygame.display.flip()
            dlt = clock.tick(60) / 1000.0  # Use the time between frames to make movement frame-rate independent
            dlt = max(0.001, min(0.1, dlt))  # Prevents lag spikes from making you teleport

    # Clean up and run game
    pygame.quit()


if __name__ == '__main__': main()
