# Brandon Roller, May 18th, 2022
# Analog clock resources


"""
This is an analog clock. An analog clock shows time with hour, minute,
and second hands that spin around a labeled circle
"""


from datetime import datetime  # For finding the time
from numpy import sin, cos, pi  # For use in polar coordinate calculations
import pygame  # GUI Library, Use 'pip3 install pygame' in the terminal to install


class Clock:
    @staticmethod
    def draw(window):

        # Draws a circle
        pygame.draw.circle(
            window,
            (0, 0, 0),  # Black
            (400, 250),  # Center at (400, 250)
            200,  # Radius slightly larger than that used for the tic marks
            width=5,  # Line width
        )

        # Draws the hour tic marks and hour numbers
        for x in range(0, 360, 30):

            radians = x*pi/180

            # tick mark
            pygame.draw.line(
                window,
                (0, 0, 0),  # Black color
                (173*cos(radians)+400, 173*sin(radians)+250),  # Starting position
                (198*cos(radians)+400, 198*sin(radians)+250),  # Ending position
                width=5  # Line width
            )

            # Hour number
            font = pygame.font.Font('freesansbold.ttf', 25)
            text = font.render(str(x//30+1), True, (0, 0, 0))
            text_rect = text.get_rect()
            text_rect.center = (155*cos(radians-pi/3)+400, 155*sin(radians-pi/3)+250)
            window.blit(text, text_rect)

        time = datetime.now()  # The time

        seconds = time.second + time.microsecond/1e6
        minutes = time.minute + seconds/60
        hours = time.hour % 12 + minutes/60

        # Hour hand
        radians = (hours / 12) * 2 * pi - pi/2
        pygame.draw.line(
            window,
            (0, 0, 0),  # Black color
            (-20 * cos(radians) + 400, -20 * sin(radians) + 250),  # Starting position
            (90 * cos(radians) + 400, 90 * sin(radians) + 250),  # Ending position
            width=5  # Line width
        )

        # Minute hand
        radians = (minutes/60) * 2 * pi - pi / 2
        pygame.draw.line(
            window,
            (0, 0, 0),  # Black color
            (-20 * cos(radians) + 400, -20 * sin(radians) + 250),  # Starting position
            (160 * cos(radians) + 400, 160 * sin(radians) + 250),  # Ending position
            width=5  # Line width
        )

        # Second hand
        radians = (seconds / 60) * 2 * pi - pi / 2
        pygame.draw.line(
            window,
            (230, 0, 0),  # Black color
            (-20 * cos(radians) + 400, -20 * sin(radians) + 250),  # Starting position
            (160 * cos(radians) + 400, 160 * sin(radians) + 250),  # Ending position
            width=3  # Line width
        )


def analog():
    """
    Sets up the window and draws a Clock object to the window
    :return: Nothing
    """

    pygame.init()

    window = pygame.display.set_mode((800, 500))
    pygame.display.set_caption("Analog Clock")

    clock = Clock()

    run = True
    while run:

        for event in pygame.event.get():
            if event.type == pygame.QUIT:  # User closes the window
                run = False

        window.fill((255, 255, 255))  # Sets the background color to white
        clock.draw(window)
        pygame.display.update()

        pygame.time.Clock().tick(100)  # Frame rate capped at 100 FPS

    pygame.quit()


# Main method
if __name__ == "__main__":
    analog()
    exit(0)
