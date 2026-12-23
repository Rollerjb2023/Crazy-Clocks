# Brandon Roller, June 7th, 2022
# Sine wave speedrun resources


"""
This clock displays the time in 24 hour by graphing the sum of 3 sine functions.
One function has a period that represents the hours, one for the minutes, and one for the seconds
"""


import pygame  # GUI Library, Use 'pip3 install pygame' in the terminal to install
from numpy import sin, pi  # For use in calculating the sine function


class Clock:
    """
    An object that knows how to draw the sine wave clock
    """
    gray = 120, 120, 120

    def __init__(self):
        """
        Constructor that initializes a speedrun Sine clock with 0 seconds
        """
        self.seconds = 0

    @staticmethod
    def b(t):
        """
        Uses the period, t, and the formula t = 2pi/B to find the "B" value
        :param t: The period of the sine graph
        :return: The "B" value for a sine graph with a period t
        """
        return 2*pi/t

    def sin_x(self, x, period):
        """
        Finds the y value on the screen given an x value
        :param x: The X coordinate
        :param period: The period of the sine graph
        :return: The Y coordinate
        """
        b = self.b(period)/6
        return -75 * sin(b*x - 45*b)

    def draw_grid(self, window):
        """
        Draws and labels the X, Y coordinate plane
        :param window: The window to draw on
        :return: Nothing
        """
        for x in range(135, 800, 90):
            pygame.draw.line(
                window,
                self.gray,
                (x, 0),
                (x, 500),
                width=2
            )
            font = pygame.font.Font("freesansbold.ttf", 17)
            text = font.render(str((x-45)//6), True, (0, 0, 0), (255, 255, 255))
            text_rect = text.get_rect()
            text_rect.centerx = x
            text_rect.centery = 270
            window.blit(text, text_rect)

        for y in range(325, 500, 75):
            pygame.draw.line(
                window,
                self.gray,
                (0, y),
                (800, y),
                width=2
            )
            font = pygame.font.Font("freesansbold.ttf", 17)
            text = font.render(str((250 - y) // 75), True, (0, 0, 0), (255, 255, 255))
            text_rect = text.get_rect()
            text_rect.centerx = 65
            text_rect.centery = y
            window.blit(text, text_rect)

            pygame.draw.line(
                window,
                self.gray,
                (0, 500-y),
                (800, 500-y),
                width=2
            )
            font = pygame.font.Font("freesansbold.ttf", 17)
            text = font.render(str((y - 250) // 75), True, (0, 0, 0), (255, 255, 255))
            text_rect = text.get_rect()
            text_rect.centerx = 65
            text_rect.centery = 500-y
            window.blit(text, text_rect)

    def graph(self, window):
        """
        Uses the time to graph the sum of sine functions
        :param window: The window to draw on
        :return: Nothing
        """
        s = self.seconds % 60
        m = self.seconds // 60
        h = m // 60
        m %= 60

        for x in range(0, 800):

            start = x, self.sin_x(x, s+1) + self.sin_x(x, m+1) + self.sin_x(x, h+1) + 250
            end = x+1, self.sin_x(x+1, s+1) + self.sin_x(x+1, m+1) + self.sin_x(x+1, h+1) + 250

            pygame.draw.line(
                window,
                (255, 0, 0),
                start,
                end,
                width=2
            )

    def draw(self, window):
        """
        Master function for drawing. uses draw_grid() and graph().
        Draws X and Y axis
        :param window: The window to draw on
        :return: Nothing
        """
        self.draw_grid(window)

        # X and Y axis
        pygame.draw.line(
            window,
            (0, 0, 0),
            (45, 0),
            (45, 500),
            width=3
        )
        pygame.draw.line(
            window,
            (0, 0, 0),
            (0, 250),
            (800, 250),
            width=3
        )
        self.graph(window)

        self.seconds += 62
        self.seconds %= 86_400


def sine_speedrun():
    """
    Sets up the window and draws a Clock object to the window
    :return: Nothing
    """

    pygame.init()

    window = pygame.display.set_mode((800, 500))
    pygame.display.set_caption("Sine Wave Clock Speedrun")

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
    sine_speedrun()
    exit(0)
