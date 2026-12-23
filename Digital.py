# Brandon Roller, May 19th, 2022
# Digital clock resources


"""
This clock displays the time in a format that looks similar to a digital clock
"""


from datetime import datetime  # For finding the time
import pygame  # GUI Library, Use 'pip3 install pygame' in the terminal to install


class Clock:
    """
    An object that knows how to draw the digital clock
    """
    @staticmethod
    def draw(window):

        color = (125, 169, 245)  # Accent color to dark blue background

        # Rectangle border
        pygame.draw.rect(
            window,
            color,
            (50, 125, 700, 250),
            width=5
        )

        time = datetime.now()
        hour = time.hour
        time_of_day = "am"
        if hour >= 12:
            time_of_day = "pm"
        if hour > 12:
            hour -= 12

        time_string = "%02d:%02d" % (hour, time.minute)  # The time formatted in hh:mm

        # Draws time_string to the screen
        font = pygame.font.Font("freesansbold.ttf", 200)
        text = font.render(time_string, True, color)
        text_rect = text.get_rect()
        text_rect.centery = 250
        text_rect.left = 75
        window.blit(text, text_rect)

        # Draws the seconds to the screen
        font = pygame.font.Font("freesansbold.ttf", 75)
        text = font.render("%02d" % time.second, True, color)
        text_rect = text.get_rect()
        text_rect.bottomright = (725, 250)
        window.blit(text, text_rect)

        # Draws am or pm to the screen
        font = pygame.font.Font("freesansbold.ttf", 75)
        text = font.render(time_of_day, True, color)
        text_rect = text.get_rect()
        text_rect.topright = (725, 250)
        window.blit(text, text_rect)


def digital():
    """
    Sets up the window and draws a Clock object to the window
    :return: Nothing
    """

    pygame.init()

    window = pygame.display.set_mode((800, 500))
    pygame.display.set_caption("Digital Clock")

    clock = Clock()

    run = True
    while run:

        for event in pygame.event.get():
            if event.type == pygame.QUIT:  # User closes the window
                run = False

        window.fill((0, 30, 100))  # Sets the background color to a dark blue
        clock.draw(window)
        pygame.display.update()

        pygame.time.Clock().tick(100)  # Frame rate capped at 100 FPS

    pygame.quit()


# Main method
if __name__ == "__main__":
    digital()
    exit(0)
