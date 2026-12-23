# Brandon Roller, June 2nd, 2022
# Tree clock resources


"""
This clock displays time in 24 hour by the number of leaves on a tree. Leaves will fill up
from left to right in the morning and fall off from left to right in the afternoon. During each
hour, there will be 1 full day-night cycle. Also, during the morning, leaves turn from pink to green
to show Spring going to Summer, then the leaves turn red throughout the afternoon to show Summer to Fall.
No leaves show Winter.
"""


from datetime import datetime  # GUI Library, Use 'pip3 install pygame' in the terminal to install
from numpy import sin, cos, pi, arange  # For use in polar coordinate calculations and creating an iterable list
import pygame  # For use in calculating the sine function


class Clock:
    brown = (97, 56, 2)

    @staticmethod
    def leaf_color() -> tuple[int]:
        """
        Uses the time of day to determine the right leaf color.
        :return: a tuple representing an RGB value
        """

        pink = 214, 139, 155
        green = 97, 138, 61
        red = 148, 37, 46

        time = datetime.now()
        hour = time.hour
        minute = hour * 60 + time.minute
        second = minute * 60 + time.second

        color = []

        for x in range(0, 3):
            if second < 43_200:  # 12 hours is 43,200 seconds
                color.append(int(pink[x] + (green[x] - pink[x]) * second / 43_200))
            else:
                color.append(int(green[x] + (red[x] - green[x]) * (second - 43_200) / 43_200))

        return tuple(color)

    def fractal(self, window, depth, location, angle, leaves, reverse):
        """
        Recursive function that draws branches for a tree and leaves at the ends
        :param window: The window to draw the tree branch on
        :param depth: How many more branches to draw. Used for the escape case and branch width
        :param location: The coordinates of the start of the tree branch
        :param angle: The angle of rotation the line segment is drawn at
        :param leaves: The number of leaves a branch has to display
        :param reverse: Boolean that tells the function to draw right branch before left branch
        :return: Nothing
        """

        length = 25*2**depth  # Each child branch is half the length of the parent
        end_x = location[0] + length*cos(angle)
        end_y = location[1] + length*sin(angle)
        pygame.draw.line(
            window,
            self.brown,
            location,
            (end_x, end_y),
            width=depth+1
        )
        if depth == 0:  # Recursion escape case
            if leaves > 0:
                pygame.draw.ellipse(
                    window,
                    self.leaf_color(),
                    (end_x - 10, end_y - 30, 20, 30)
                )
        else:
            # Recursive calls
            if reverse:
                # Draw right branch then left branch
                self.fractal(
                    window,
                    depth - 1,
                    (end_x, end_y),
                    angle + pi / 4,
                    leaves,
                    True
                )
                leaves -= depth
                self.fractal(
                    window,
                    depth - 1,
                    (end_x, end_y),
                    angle - pi / 4,
                    leaves,
                    True
                )
            else:
                # Draw left branch then right branch
                self.fractal(
                    window,
                    depth - 1,
                    (end_x, end_y),
                    angle - pi / 4,
                    leaves,
                    False
                )
                leaves -= depth
                self.fractal(
                    window,
                    depth - 1,
                    (end_x, end_y),
                    angle + pi / 4,
                    leaves,
                    False
                )

    @staticmethod
    def sky_color():
        """
        Uses the time to determine the color of the sky
        :return: Nothing
        """
        day = 135, 206, 255
        night = 0, 0, 100

        time = datetime.now()
        minute = time.minute
        second = minute * 60 + time.second

        color = []
        for x in range(0, 3):
            if second < 1800:  # 30 minutes is 1800 seconds
                color.append(int(night[x] + (day[x] - night[x]) * second / 1800))
            else:
                color.append(int(day[x] + (night[x] - day[x]) * (second - 1800) / 1800))

        return tuple(color)

    def draw_sky(self, window):
        """
        Draws the sky to the window. Includes a background color, the sun, and the moon
        :param window: The window to draw on
        :return: Nothing
        """
        window.fill(self.sky_color())
        time = datetime.now()
        minute = time.minute
        second = minute * 60 + time.second

        # Sun and moon location
        x = 400 * cos(pi*second/1800 - pi/2)
        y = 400 * sin(pi*second/1800 - pi/2)

        # Sun
        pygame.draw.circle(
            window,
            (255, 255, 0),
            (400 - x, 500 - y),
            20
        )

        # Moon
        pygame.draw.circle(
            window,
            (255, 255, 255),
            (400 + x, 500 + y),
            20
        )
        # Moon shadow
        pygame.draw.circle(
            window,
            self.sky_color(),
            (410 + x, 497 + y),
            20
        )

    def draw(self, window):
        """
        Main draw function. Stitches helper methods together, draws the tree trunk,
        grass hill, and determines the number of petals
        """

        self.draw_sky(window)

        hour = datetime.now().hour
        time_of_day = "am"
        angles = arange(7*pi/6, 11*pi/6 + pi/3, pi/3)  # a range of 3 radian angles separated by pi/3
        if hour > 12:  # Reverses drawing order if after noon
            hour = 12 - (hour - 12)
            time_of_day = "pm"
            angles = arange(11*pi/6, 7*pi/6 - pi/3, -pi/3)

        for angle in angles:
            self.fractal(
                window,
                2,
                (400, 250),
                angle,
                4 if hour > 4 else hour,
                time_of_day == "pm"
            )
            hour = 0 if hour < 4 else hour - 4  # Decrements hour by 4 in a way that Prevents negative hours

        # Tree trunk
        pygame.draw.line(
            window,
            self.brown,
            (400, 250),
            (400, 500),
            width=4
        )
        # Grass hill
        pygame.draw.ellipse(
            window,
            (86, 125, 70),
            (0, 400, 800, 200),
            width=0
        )


def tree():
    """
    Sets up the window and draws a Clock object to the window
    :return: Nothing
    """

    pygame.init()

    window = pygame.display.set_mode((800, 500))
    pygame.display.set_caption("Tree Clock")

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
    tree()
    exit(0)
