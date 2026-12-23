# Brandon Roller, June 7th, 2022
# HSL speedrun resources


"""
This clock uses the time(in 24 hour) to display a specific color in the HSL spectrum. As the day goes on,
the hue value increases: it starts at 0 at 12:00am and reaches 360 by 11:59pm with 59 seconds.
"""


import pygame  # GUI Library, Use 'pip3 install pygame' in the terminal to install


class Clock:
    """
    Object that knows how to draw the HSL clock
    """
    def __init__(self):
        """
        Constructor that initializes a speedrun HSL clock with 0 seconds
        """
        self.seconds = 0

    def hsl_value(self) -> tuple[int, int, float]:
        """
        Uses the time to determine the HSL color to display
        :return: a tuple of type [int, int, float] that represents hue, saturation, and lightness respectively
        """

        # There are 86,400 seconds in a day and 360 hues in an HSL color
        return int(360 * (self.seconds / 86_400)), 1, .5

    @staticmethod
    def hsl_to_rgb(hsl_value) -> tuple[int, int, int]:
        """
        Converts an HSL value found to RGB. Pygame takes only RGB which is why this conversion is necessary
        :param hsl_value: The HSL value to be converted to RGB
        :return: A tuple of 3 ints that represent the HSL color converted into RGB
        """

        hue = hsl_value[0]

        # HSL to RGB conversion
        # Assumes S is 100% and L is 50% since those values are hardcoded in
        c = 1
        h = hue/60
        x = 1 - abs(h % 2 - 1)

        pre_rgb = (0, 0, 0)
        if 0 <= h <= 1:
            pre_rgb = (c, x, 0)
        elif 1 <= h <= 2:
            pre_rgb = (x, c, 0)
        elif 2 <= h <= 3:
            pre_rgb = (0, c, x)
        elif 3 <= h <= 4:
            pre_rgb = (0, x, c)
        elif 4 <= h <= 5:
            pre_rgb = (x, 0, c)
        elif 5 <= h <= 6:
            pre_rgb = (c, 0, x)

        return int(pre_rgb[0]*255), int(pre_rgb[1]*255), int(pre_rgb[2]*255)

    @staticmethod
    def contrast_rgb(color: tuple[int, int, int]) -> tuple[int, int, int]:
        """
        Determines whether white or black would be more visible against the inputted color
        :param color: A 3 element tuple representing an RGB value
        :return: A 3 element tuple representing the RGB value for white or black depending on the brightness of color
        """
        # Adds the weighted brightness of rgb. Weights are based on the general brightness of the individual colors
        subjective_brightness = .21*color[0] + .72*color[1] + .07*color[2]

        if subjective_brightness > 126:  # tests if the subjective brightness is over half that of white (255)
            return 0, 0, 0
        else:
            return 255, 255, 255

    def draw(self, window):
        """
        Draws the HSL clock to the screen
        :param window: The window to be drawn on
        :return: Nothing
        """
        hsl_value = self.hsl_value()
        rgb = self.hsl_to_rgb(hsl_value)  # Gets the color for the time
        window.fill(rgb)  # Fills the background with the color c

        # Prepares and displays text showing the current HSL value
        font = pygame.font.Font('freesansbold.ttf', 25)
        text = font.render("HSL: " + str(hsl_value), True, self.contrast_rgb(rgb))
        text_rect = text.get_rect()
        text_rect.topleft = (10, 10)
        window.blit(text, text_rect)

        # Increments the time by 100 seconds
        self.seconds += 100
        self.seconds %= 86_400


def hsl_speedrun():
    """
    Sets up the window and draws a Clock object to the window
    :return: Nothing
    """

    pygame.init()

    window = pygame.display.set_mode((800, 500))  # Dimensions of the window
    pygame.display.set_caption("HSL Clock Speedrun")  # Name of the window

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


if __name__ == "__main__":
    hsl_speedrun()
    exit(0)
