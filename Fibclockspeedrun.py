# Brandon Roller, May 16th, 2022
# Fibonacci clock resources


"""
A fibonacci clock uses colored squares with side lengths 1, 1, 2, 3, and 5 to indicate the time that passed.
A square with red in the color displayed indicates the same number of hours as its side length, green is 5
minutes for each unit of length, and blue is 5 seconds for the side length. Colors will combine to indicate
hours, minutes and seconds simultaneously as needed.
"""


from datetime import datetime  # For finding the time
import pygame  # GUI Library, Use 'pip3 install pygame' in the terminal to install


# Not the actual fibonacci sequence because of logic errors with indexes. This is corrected for in Clock.draw
sequence = [0, 1, 2, 3, 5]  # items in the fibonacci sequence
sequence_reverse = [5, 3, 2, 1, 0]  # Fibonacci sequence in reverse


class Tile:
    """
    An object that assists with drawing the tiles for the Fibonacci clock
    """
    def __init__(self, width, coords):
        """
        Creates a tile with all colors initially turned off
        :param width: int, the width in pixels of the tile
        :param coords: tuple of ints, the location of the tile
        """
        self.width = width
        self.coords = coords
        self.colors = {"red": 0, "green": 0, "blue": 0}

    def activate_color(self, color):
        """
        Turns a specified color on in the tile
        :param color: str, the color to be turned on
        :return: Nothing
        """
        self.colors[color] = 255

    def deactivate_color(self, color):
        """
        Turns a specified off on in the tile
        :param color: str, the color to be turned off
        :return: Nothing
        """
        self.colors[color] = 0

    def draw(self, win):
        """
        Draws the tile on the screen
        :param win: The pygame surface to be drawn on
        :return: Nothing
        """
        pygame.draw.rect(win, (self.colors["red"], self.colors["green"], self.colors["blue"]),
                         pygame.Rect(self.coords[0], self.coords[1], self.width, self.width))


class Clock:
    """
    An object that changes the color of tiles and draws them
    """
    def __init__(self):
        """
        Creates a clock object
        """

        self.second = 0

        self.tiles: list[Tile] = [
            Tile(100, (200, 100)),
            Tile(100, (200, 0)),
            Tile(200, (0, 0)),
            Tile(300, (0, 200)),
            Tile(500, (300, 0))
        ]

    def draw(self, window):
        """
        Draws the whole fibonacci clock to the screen
        :param window: The window to be drawn on
        :return: Nothing
        """

        second = self.second % 60
        minute = self.second // 60
        hour = minute // 60
        minute %= 60

        for x in sequence_reverse:
            # Change red in tiles

            index = sequence.index(x)  # temporary index
            x += int(x == 0)  # sets x to 1 if it is 0

            # Change red in tiles
            if hour >= x:
                self.tiles[index].activate_color("red")
                hour -= x
            else:
                self.tiles[index].deactivate_color("red")

            # Change green in tiles
            if minute >= x:
                self.tiles[index].activate_color("green")
                minute -= x
            else:
                self.tiles[index].deactivate_color("green")

            # Activate blue in tiles
            if second >= x:
                self.tiles[index].activate_color("blue")
                second -= x
            else:
                self.tiles[index].deactivate_color("blue")

        for t in self.tiles:
            t.draw(window)


def fibonacci():
    """
    Sets up the window and draws a Clock object to the window
    :return: Nothing
    """

    pygame.init()

    window = pygame.display.set_mode((800, 500))
    pygame.display.set_caption("Tree Clock Speedrun")

    clock = Clock()

    run = True
    while run:

        for event in pygame.event.get():
            if event.type == pygame.QUIT:  # User closes the window
                run = False

        clock.draw(window)
        pygame.display.update()
        clock.second += 5
        clock.second %= 86_400

        pygame.time.Clock().tick(100)  # Frame rate capped at 100 FPS

    pygame.quit()


# Main method
if __name__ == "__main__":
    fibonacci()
    exit(0)