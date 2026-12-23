# Brandon Roller, May 31st, 2022
# Bar chart clock resources


"""
This clock displays the time in 24 hour by plotting the seconds, minutes, and hours
in a bar graph
"""


from datetime import datetime  # For finding the time
import pygame  # GUI Library, Use 'pip3 install pygame' in the terminal to install


class Clock:
    """
    An object that knows how to draw the bar chart clock
    """
    @staticmethod
    def draw(window):
        for x in range(50, 451, 100):
            pygame.draw.line(
                window,
                (125, 125, 125),
                (200, x),
                (600, x),
                width=1
            )
            font = pygame.font.Font("freesansbold.ttf", 15)
            text = font.render(str(int(60-60*((x-50)/400))), True, (0, 0, 0))
            text_rect = text.get_rect()
            text_rect.centerx = 175
            text_rect.centery = x
            window.blit(text, text_rect)

        time = datetime.now()

        # Second bar
        pygame.draw.rect(
            window,
            (0, 0, 255),
            (215, 451 - 400 * time.second / 60, 100, 400 * time.second / 60),
            width=0
        )

        font = pygame.font.Font("freesansbold.ttf", 15)
        text = font.render("Seconds", True, (0, 0, 0))
        text_rect = text.get_rect()
        text_rect.centerx = 265
        text_rect.centery = 470
        window.blit(text, text_rect)

        # Minute bar
        pygame.draw.rect(
            window,
            (0, 255, 0),
            (348, 451 - 400 * time.minute / 60, 100, 400 * time.minute / 60),
            width=0
        )

        font = pygame.font.Font("freesansbold.ttf", 15)
        text = font.render("Minutes", True, (0, 0, 0))
        text_rect = text.get_rect()
        text_rect.centerx = 398
        text_rect.centery = 470
        window.blit(text, text_rect)

        # Hour bar
        pygame.draw.rect(
            window,
            (255, 0, 0),
            (481, 451 - 400 * time.hour / 60, 100, 400 * time.hour / 60),
            width=0
        )

        font = pygame.font.Font("freesansbold.ttf", 15)
        text = font.render("Hours", True, (0, 0, 0))
        text_rect = text.get_rect()
        text_rect.centerx = 531
        text_rect.centery = 470
        window.blit(text, text_rect)

        # X and Y axis
        pygame.draw.line(
            window,
            (0, 0, 0),
            (200, 50),
            (200, 450),
            width=3
        )
        pygame.draw.line(
            window,
            (0, 0, 0),
            (200, 450),
            (600, 450),
            width=3
        )


def bar_chart():
    """
    Sets up the window and draws a Clock object to the window
    :return: Nothing
    """

    pygame.init()

    window = pygame.display.set_mode((800, 500))
    pygame.display.set_caption("Bar Chart Clock")

    clock = Clock()

    run = True
    while run:

        for event in pygame.event.get():
            if event.type == pygame.QUIT:  # User closes the window
                run = False

        window.fill((255, 255, 255))  # Sets the background color to white
        clock.draw(window)
        pygame.display.update()

        pygame.time.Clock().tick(10)  # Frame rate capped at 100 FPS

    pygame.quit()


# Main method
if __name__ == "__main__":
    bar_chart()
    exit(0)
