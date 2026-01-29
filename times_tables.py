from manim import *
import numpy as np


class TimesTablesVisualization(Scene):
    """Reveal geometric patterns hidden in times tables."""

    def construct(self):
        self.show_hook()

    def show_hook(self):
        """Scene 1: Teaser showing beautiful cardioid, then title."""
        # Teaser - show a completed 100-point cardioid
        teaser_text = Text("What if times tables could make art?", font_size=32)
        teaser_text.to_edge(DOWN)

        # Create 100-point cardioid preview
        circle = Circle(radius=2.5, color=WHITE, stroke_width=1)
        n = 100
        multiplier = 2

        lines = VGroup()
        for i in range(n):
            start_angle = i * TAU / n - PI/2  # Start from top
            end_idx = (i * multiplier) % n
            end_angle = end_idx * TAU / n - PI/2

            start_point = circle.point_at_angle(start_angle)
            end_point = circle.point_at_angle(end_angle)

            # Rainbow color based on position
            hue = i / n
            color = ManimColor.from_hsv((hue, 0.8, 1.0))

            line = Line(start_point, end_point, color=color, stroke_width=1.5)
            lines.add(line)

        cardioid = VGroup(circle, lines)

        self.play(FadeIn(cardioid), run_time=2)
        self.play(FadeIn(teaser_text), run_time=1.5)
        self.wait(3)
        self.play(FadeOut(cardioid), FadeOut(teaser_text), run_time=1.5)

        # Title
        title = Text("Times Tables Patterns", font_size=48)
        subtitle = Text("Hidden shapes in multiplication", font_size=28, color=YELLOW)
        subtitle.next_to(title, DOWN, buff=0.5)

        self.play(Write(title), run_time=2)
        self.play(FadeIn(subtitle), run_time=1.5)
        self.wait(3)
        self.play(FadeOut(title), FadeOut(subtitle), run_time=1.5)
