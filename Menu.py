# Brandon Roller, May 16th, 2022
# Menu of clock selections


from tkinter import *  # GUI library, comes pre-installed with python
from Fib import fibonacci
from RGB import rgb
from RGBSpeedrun import rgb_speedrun
from HSL import hsl
from HSLSpeedrun import hsl_speedrun
from Analog import analog
from Digital import digital
from BarChart import bar_chart
from TreeClock import tree
from TreeClockSpeedrun import tree_speedrun
from SinClock import sine
from SinClockSpeedrun import sine_speedrun


class Menu:
    """
    Object that creates a menu for choosing clocks to run
    """
    def __init__(self):
        self.window = Tk()
        self.window.title("Crazy Clocks")

        # Column 1
        Label(text="Standard", font="_ 15 bold").grid(row=0, column=0, sticky="nsew")

        self.analog = Button(text="Analog Clock", command=analog)
        self.analog.grid(row=1, column=0, sticky="nsew")

        self.digital = Button(text="Digital Clock", command=digital)
        self.digital.grid(row=2, column=0, sticky="nsew")

        # Column 2
        Label(text="Interesting", font="_ 15 bold").grid(row=0, column=1, sticky="nsew")

        self.fib = Button(text="Fibonacci Clock", command=fibonacci)
        self.fib.grid(row=1, column=1, sticky="nsew")

        self.bar_chart = Button(text="Bar Chart Clock", command=bar_chart)
        self.bar_chart.grid(row=2, column=1, sticky="nsew")

        self.tree = Button(text="Tree Clock", command=tree)
        self.tree.grid(row=3, column=1, sticky="nsew")

        # Column 3
        Label(text="Obscure", font="_ 15 bold").grid(row=0, column=2, sticky="nsew")

        self.rgb = Button(text="RGB Clock", command=rgb)
        self.rgb.grid(row=1, column=2, sticky="nsew")

        self.hsl = Button(text="HSL Clock", command=hsl)
        self.hsl.grid(row=2, column=2, sticky="nsew")

        self.sine = Button(text="Sine Wave Clock", command=sine)
        self.sine.grid(row=3, column=2, sticky="nsew")

        # Column 4
        Label(text="Speedrun Mode", font="_ 15 bold").grid(row=0, column=3, sticky="nsew")

        self.rgb_speedrun = Button(text="RGB Clock", command=rgb_speedrun)
        self.rgb_speedrun.grid(row=1, column=3, sticky="nsew")

        self.hsl_speedrun = Button(text="HSL Clock", command=hsl_speedrun)
        self.hsl_speedrun.grid(row=2, column=3, sticky="nsew")

        self.tree_speedrun = Button(text="Tree Clock", command=tree_speedrun)
        self.tree_speedrun.grid(row=3, column=3, sticky="nsew")

        self.sine_speedrun = Button(text="Sine Wave Clock", command=sine_speedrun)
        self.sine_speedrun.grid(row=4, column=3, sticky="nsew")

        self.window.mainloop()


if __name__ == "__main__":
    Menu()
    exit(0)
