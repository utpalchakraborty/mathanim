from manim import *


class HelloMath(Scene):
    """A simple animation to test the Manim setup."""

    def construct(self):
        # Create a circle
        circle = Circle(color=BLUE, fill_opacity=0.5)

        # Create text
        text = Text("Hello Math!", font_size=48)
        text.next_to(circle, UP)

        # Animate
        self.play(Create(circle))
        self.play(Write(text))
        self.wait(1)

        # Transform circle into a square
        square = Square(color=RED, fill_opacity=0.5)
        self.play(Transform(circle, square))
        self.wait(1)
