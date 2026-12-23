# Brandon Roller, May 18th, 2022
# RGB speedrun resources


"""
This clock uses the time(in 24 hour) to display a specific color. The intensity of red, green, and
blue reflect how many hours have passed in the day, how many minutes have passed in the hour, and how
many seconds have passed in the minute respectively. For example, at exactly 7:30am the red would be
at 30% intensity, the green would be at 51% intensity, and blue would be at 0%. The clock starts at
solid black (0, 0, 0 in RGB) at 12:00am and reaches solid white(255, 255, 255) at 11:59pm with 59 seconds.
"""


import pygame  # GUI Library, Use 'pip3 install pygame' in the terminal to install


class Clock:
    """
    An object that knows how to draw the RGB clock
    """
    def __init__(self):
        """
        Constructor that initializes a speedrun RGB clock with 0 seconds
        """
        self.seconds = 0

    def get_color(self) -> tuple[int, int, int]:
        """
        Uses the time to determine the RGB value
        :param: none
        :return: A tuple of 3 ints that represent the time's red, green, and blue values
        """

        s = self.seconds % 60
        m = self.seconds // 60
        h = m // 60
        m %= 60

        return int(255*(h/23)), int(255*(m/59)), int(255*(s/59))

    @staticmethod
    def get_contrast(color: tuple[int, int, int]) -> tuple[int, int, int]:
        """
        Determines whether white or black would be more visible against the inputted color
        :param color: A 3 element tuple representing an RGB value
        :return: A 3 element tuple representing the RGB value for white or black depending on the brightness of color
        """
        # Adds the weighted brightness of rgb. Weight are based on the general brightness of the individual colors
        subjective_brightness = .21*color[0] + .72*color[1] + .07*color[2]

        if subjective_brightness > 126:  # tests if the subjective brightness is over half that of white, 255
            return 0, 0, 0
        else:
            return 255, 255, 255

    def draw(self, window):
        """
        Draws the RGB clock to the screen
        :param window: The pygame surface to draw in
        :return: Nothing
        """
        c = self.get_color()  # Gets the color for the time
        window.fill(c)  # Fills the background with the color c

        # Prepares and displays text showing the current RGB value
        font = pygame.font.Font('freesansbold.ttf', 20)
        text = font.render("RGB: " + str(c), True, self.get_contrast(c))
        text_rect = text.get_rect()
        text_rect.topleft = (10, 10)
        window.blit(text, text_rect)

        # Increments the time by 30 seconds
        self.seconds += 30
        self.seconds %= 86_400


def rgb_speedrun():
    """
    Sets up the window and draws a Clock object to the window
    :return: Nothing
    """

    pygame.init()

    window = pygame.display.set_mode((800, 500))  # Dimensions of the window
    pygame.display.set_caption("RGB Clock Speedrun")  # Name of the window

    clock = Clock()

    run = True
    while run:

        for event in pygame.event.get():
            if event.type == pygame.QUIT:  # User closes the window
                run = False

        clock.draw(window)
        pygame.display.update()

        pygame.time.Clock().tick(100)  # Frame rate capped at 100 FPS

    pygame.quit()


# Main method
if __name__ == "__main__":
    rgb_speedrun()
    exit(0)
