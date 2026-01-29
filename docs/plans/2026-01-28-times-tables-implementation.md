# Times Tables Visualization Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Build a manim animation that reveals geometric patterns hidden in times tables, morphing from 10 to 100 points.

**Architecture:** Single Scene class with helper methods for circle/point creation, rainbow colors, and hop animations. Six main scene methods following sieve.py patterns.

**Tech Stack:** Manim Community Edition, Python 3.12, uv

---

## Task 1: Scaffold and Hook Scene

**Files:**
- Create: `times_tables.py`

**Step 1: Create file with imports and class skeleton**

```python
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
```

**Step 2: Run preview to verify hook scene**

```bash
uv run manim -pql times_tables.py TimesTablesVisualization
```

Expected: See rainbow cardioid fade in, text appears, then title screen.

**Step 3: Commit**

```bash
git add times_tables.py
git commit -m "feat: add times tables hook scene with cardioid teaser"
```

---

## Task 2: Build 10-Point Circle with Labels

**Files:**
- Modify: `times_tables.py`

**Step 1: Add helper method for rainbow colors**

Add after the class docstring:

```python
    def get_rainbow_color(self, i, n):
        """Return rainbow color for point i out of n points."""
        hue = i / n
        return ManimColor.from_hsv((hue, 0.8, 1.0))
```

**Step 2: Add show_ten_points method**

```python
    def show_ten_points(self):
        """Scene 2: Build circle with 10 labeled points."""
        caption = Text("Let's start with 10 points on a circle", font_size=28)
        caption.to_edge(DOWN)

        # Create and draw circle
        self.circle = Circle(radius=2.5, color=WHITE, stroke_width=2)
        self.play(Create(self.circle), FadeIn(caption), run_time=2)
        self.wait(1.5)

        # Create points and labels
        self.n = 10
        self.points = VGroup()
        self.labels = VGroup()

        for i in range(self.n):
            angle = i * TAU / self.n - PI/2  # Start from top
            pos = self.circle.point_at_angle(angle)

            dot = Dot(pos, radius=0.08, color=WHITE)
            label = Text(str(i), font_size=20)
            label.next_to(dot, direction=pos / np.linalg.norm(pos), buff=0.15)

            self.points.add(dot)
            self.labels.add(label)

        # Update caption
        caption2 = Text("Labeled 0 through 9", font_size=28)
        caption2.to_edge(DOWN)

        self.play(
            FadeOut(caption),
            FadeIn(caption2),
            LaggedStart(*[FadeIn(p) for p in self.points], lag_ratio=0.1),
            LaggedStart(*[FadeIn(l) for l in self.labels], lag_ratio=0.1),
            run_time=3
        )
        self.wait(2)

        self.current_caption = caption2
```

**Step 3: Update construct to call new method**

```python
    def construct(self):
        self.show_hook()
        self.show_ten_points()
```

**Step 4: Run preview**

```bash
uv run manim -pql times_tables.py TimesTablesVisualization
```

Expected: After hook, circle appears with 10 numbered points (0-9) arranged like a clock.

**Step 5: Commit**

```bash
git add times_tables.py
git commit -m "feat: add 10-point circle with labels"
```

---

## Task 3: Animate Visual Hop and First Line

**Files:**
- Modify: `times_tables.py`

**Step 1: Add hop animation helper**

```python
    def animate_hop(self, start_idx, end_idx):
        """Animate visual 'hop' from start to end point around circle."""
        # Create arc path for the hop
        start_angle = start_idx * TAU / self.n - PI/2
        end_angle = end_idx * TAU / self.n - PI/2

        # Determine direction (always go clockwise for multiplier hops)
        if end_angle <= start_angle:
            end_angle += TAU

        # Create hopping dot
        hop_dot = Dot(color=YELLOW, radius=0.12)
        hop_dot.move_to(self.circle.point_at_angle(start_angle))

        self.play(FadeIn(hop_dot), run_time=0.3)

        # Animate along arc
        arc = Arc(
            radius=2.5,
            start_angle=start_angle,
            angle=end_angle - start_angle,
            arc_center=ORIGIN
        )
        self.play(MoveAlongPath(hop_dot, arc), run_time=1.0)
        self.play(FadeOut(hop_dot), run_time=0.3)
```

**Step 2: Add show_times_two_ten method (first line only)**

```python
    def show_times_two_ten(self):
        """Scene 2b: Show ×2 pattern with visual counting on 10 points."""
        self.lines_10 = VGroup()

        # Update caption
        caption = Text("Now let's multiply by 2...", font_size=28)
        caption.to_edge(DOWN)
        self.play(FadeOut(self.current_caption), FadeIn(caption), run_time=1)
        self.wait(1.5)

        # First line: 1 → 2
        self.play(self.points[1].animate.scale(1.3).set_color(YELLOW), run_time=0.5)

        caption2 = Text("1 goes to 2", font_size=28)
        caption2.to_edge(DOWN)
        self.play(FadeOut(caption), FadeIn(caption2), run_time=0.8)

        self.animate_hop(1, 2)

        # Draw the line
        start_pos = self.points[1].get_center()
        end_pos = self.points[2].get_center()
        line = Line(start_pos, end_pos, color=self.get_rainbow_color(1, self.n), stroke_width=3)
        self.lines_10.add(line)

        self.play(Create(line), run_time=0.8)
        self.play(self.points[1].animate.scale(1/1.3).set_color(WHITE), run_time=0.3)
        self.wait(1)

        self.current_caption = caption2
```

**Step 3: Update construct**

```python
    def construct(self):
        self.show_hook()
        self.show_ten_points()
        self.show_times_two_ten()
```

**Step 4: Run preview**

```bash
uv run manim -pql times_tables.py TimesTablesVisualization
```

Expected: Point 1 highlights, yellow dot hops to point 2, line draws.

**Step 5: Commit**

```bash
git add times_tables.py
git commit -m "feat: add hop animation and first ×2 line"
```

---

## Task 4: Complete ×2 Pattern on 10 Points

**Files:**
- Modify: `times_tables.py`

**Step 1: Expand show_times_two_ten to draw all lines**

Replace the show_times_two_ten method with:

```python
    def show_times_two_ten(self):
        """Scene 2b: Show ×2 pattern with visual counting on 10 points."""
        self.lines_10 = VGroup()
        multiplier = 2

        # Update caption
        caption = Text("Now let's multiply by 2...", font_size=28)
        caption.to_edge(DOWN)
        self.play(FadeOut(self.current_caption), FadeIn(caption), run_time=1)
        self.wait(1.5)

        # First few lines with full animation (1, 2, 3, 4)
        slow_points = [1, 2, 3, 4]
        for i in slow_points:
            end_idx = (i * multiplier) % self.n

            self.play(self.points[i].animate.scale(1.3).set_color(YELLOW), run_time=0.4)

            caption_text = f"{i} goes to {end_idx}"
            new_caption = Text(caption_text, font_size=28)
            new_caption.to_edge(DOWN)
            self.play(FadeOut(caption), FadeIn(new_caption), run_time=0.5)
            caption = new_caption

            self.animate_hop(i, end_idx)

            start_pos = self.points[i].get_center()
            end_pos = self.points[end_idx].get_center()
            line = Line(start_pos, end_pos, color=self.get_rainbow_color(i, self.n), stroke_width=3)
            self.lines_10.add(line)

            self.play(Create(line), run_time=0.6)
            self.play(self.points[i].animate.scale(1/1.3).set_color(WHITE), run_time=0.2)
            self.wait(0.5)

        # The wraparound moment: 5 → 0
        i = 5
        end_idx = (i * multiplier) % self.n  # = 0

        self.play(self.points[i].animate.scale(1.3).set_color(YELLOW), run_time=0.4)

        wrap_caption = Text("5 goes to... 0! It wraps around", font_size=28)
        wrap_caption.to_edge(DOWN)
        self.play(FadeOut(caption), FadeIn(wrap_caption), run_time=0.8)

        self.animate_hop(i, end_idx)

        start_pos = self.points[i].get_center()
        end_pos = self.points[end_idx].get_center()
        line = Line(start_pos, end_pos, color=self.get_rainbow_color(i, self.n), stroke_width=3)
        self.lines_10.add(line)

        self.play(Create(line), run_time=0.6)
        self.play(self.points[i].animate.scale(1/1.3).set_color(WHITE), run_time=0.2)
        self.wait(1.5)

        # Speed up remaining lines (6, 7, 8, 9)
        finish_caption = Text("Let's finish the pattern", font_size=28)
        finish_caption.to_edge(DOWN)
        self.play(FadeOut(wrap_caption), FadeIn(finish_caption), run_time=0.8)

        fast_points = [6, 7, 8, 9]
        fast_lines = VGroup()
        for i in fast_points:
            end_idx = (i * multiplier) % self.n
            start_pos = self.points[i].get_center()
            end_pos = self.points[end_idx].get_center()
            line = Line(start_pos, end_pos, color=self.get_rainbow_color(i, self.n), stroke_width=3)
            fast_lines.add(line)
            self.lines_10.add(line)

        self.play(LaggedStart(*[Create(l) for l in fast_lines], lag_ratio=0.2), run_time=2)
        self.wait(1)

        # Also draw line from 0 (0 → 0, a point - skip it as it's trivial)

        # Pause on completed pattern
        pattern_caption = Text("The ×2 pattern with 10 points", font_size=28)
        pattern_caption.to_edge(DOWN)
        self.play(FadeOut(finish_caption), FadeIn(pattern_caption), run_time=1)
        self.wait(3)

        self.current_caption = pattern_caption
```

**Step 2: Run preview**

```bash
uv run manim -pql times_tables.py TimesTablesVisualization
```

Expected: All lines draw with hop animations, wraparound moment highlighted, pattern complete.

**Step 3: Commit**

```bash
git add times_tables.py
git commit -m "feat: complete ×2 pattern on 10 points with wraparound"
```

---

## Task 5: Morph from 10 to 100 Points

**Files:**
- Modify: `times_tables.py`

**Step 1: Add helper to create times table pattern**

```python
    def create_times_table_pattern(self, n, multiplier, circle_radius=2.5):
        """Create a VGroup with circle and all lines for a times table."""
        circle = Circle(radius=circle_radius, color=WHITE, stroke_width=1)
        lines = VGroup()

        for i in range(n):
            end_idx = (i * multiplier) % n
            if i == end_idx:
                continue  # Skip self-connections

            start_angle = i * TAU / n - PI/2
            end_angle = end_idx * TAU / n - PI/2

            start_point = circle.point_at_angle(start_angle)
            end_point = circle.point_at_angle(end_angle)

            hue = i / n
            color = ManimColor.from_hsv((hue, 0.8, 1.0))
            line = Line(start_point, end_point, color=color, stroke_width=1.5)
            lines.add(line)

        return VGroup(circle, lines)
```

**Step 2: Add morph_to_hundred method**

```python
    def morph_to_hundred(self):
        """Scene 3: Morph from 10 to 100 points, revealing cardioid."""
        # Fade out labels
        self.play(FadeOut(self.labels), run_time=1)

        # Caption
        caption = Text("What happens with more points?", font_size=28)
        caption.to_edge(DOWN)
        self.play(FadeOut(self.current_caption), FadeIn(caption), run_time=1)
        self.wait(2)

        # Create current state as a pattern group
        current_pattern = VGroup(self.circle, self.lines_10, self.points)

        # Morph through intermediate steps
        caption2 = Text("100 points...", font_size=28)
        caption2.to_edge(DOWN)
        self.play(FadeOut(caption), FadeIn(caption2), run_time=1)

        # Create patterns at different point counts
        steps = [20, 50, 100]

        for n in steps:
            new_pattern = self.create_times_table_pattern(n, 2)
            self.play(Transform(current_pattern, new_pattern), run_time=2)
            self.wait(0.5)

        self.wait(1)

        # Reveal caption
        reveal_caption = Text("A cardioid — shaped like a heart!", font_size=28)
        reveal_caption.to_edge(DOWN)
        self.play(FadeOut(caption2), FadeIn(reveal_caption), run_time=1)
        self.wait(3)

        self.current_pattern = current_pattern
        self.current_caption = reveal_caption
```

**Step 3: Update construct**

```python
    def construct(self):
        self.show_hook()
        self.show_ten_points()
        self.show_times_two_ten()
        self.morph_to_hundred()
```

**Step 4: Run preview**

```bash
uv run manim -pql times_tables.py TimesTablesVisualization
```

Expected: Pattern smoothly morphs from 10 to 20 to 50 to 100 points, cardioid emerges.

**Step 5: Commit**

```bash
git add times_tables.py
git commit -m "feat: add morph animation from 10 to 100 points"
```

---

## Task 6: Show ×3 Pattern (Nephroid)

**Files:**
- Modify: `times_tables.py`

**Step 1: Add show_times_three method**

```python
    def show_times_three(self):
        """Scene 4: Show ×3 pattern creating a nephroid."""
        # Transition caption
        caption = Text("Now let's try ×3", font_size=28)
        caption.to_edge(DOWN)
        self.play(FadeOut(self.current_caption), FadeIn(caption), run_time=1)
        self.wait(1.5)

        # Create ×3 pattern at 100 points
        times_3_pattern = self.create_times_table_pattern(100, 3)

        # Fade out ×2, fade in ×3
        self.play(FadeOut(self.current_pattern), run_time=1)
        self.play(FadeIn(times_3_pattern), run_time=2)

        # Nephroid caption
        caption2 = Text("A nephroid — two loops!", font_size=28)
        caption2.to_edge(DOWN)
        self.play(FadeOut(caption), FadeIn(caption2), run_time=1)
        self.wait(2)

        # Brief comparison
        caption3 = Text("Different multipliers, different shapes", font_size=28)
        caption3.to_edge(DOWN)
        self.play(FadeOut(caption2), FadeIn(caption3), run_time=1)
        self.wait(2)

        self.times_3_pattern = times_3_pattern
        self.current_caption = caption3
```

**Step 2: Update construct**

```python
    def construct(self):
        self.show_hook()
        self.show_ten_points()
        self.show_times_two_ten()
        self.morph_to_hundred()
        self.show_times_three()
```

**Step 3: Run preview**

```bash
uv run manim -pql times_tables.py TimesTablesVisualization
```

Expected: ×3 nephroid pattern appears, two-lobed shape visible.

**Step 4: Commit**

```bash
git add times_tables.py
git commit -m "feat: add ×3 nephroid pattern"
```

---

## Task 7: The ×99 Surprise

**Files:**
- Modify: `times_tables.py`

**Step 1: Add show_times_99 method**

```python
    def show_times_99(self):
        """Scene 5: The mind-blown moment with ×99."""
        # Setup
        caption = Text("One more pattern... ×99", font_size=28)
        caption.to_edge(DOWN)
        self.play(FadeOut(self.current_caption), FadeIn(caption), run_time=1)
        self.wait(1.5)

        # Create ×99 pattern
        times_99_pattern = self.create_times_table_pattern(100, 99)

        # Fade out ×3, draw ×99
        self.play(FadeOut(self.times_3_pattern), run_time=1)
        self.play(FadeIn(times_99_pattern), run_time=2)
        self.wait(1)

        # Familiar caption
        caption2 = Text("Wait... it looks familiar!", font_size=28)
        caption2.to_edge(DOWN)
        self.play(FadeOut(caption), FadeIn(caption2), run_time=1)
        self.wait(2)

        # Side by side comparison
        times_2_small = self.create_times_table_pattern(100, 2, circle_radius=1.5)
        times_99_small = self.create_times_table_pattern(100, 99, circle_radius=1.5)

        times_2_small.shift(LEFT * 2.5)
        times_99_small.shift(RIGHT * 2.5)

        label_2 = Text("×2", font_size=24)
        label_99 = Text("×99", font_size=24)
        label_2.next_to(times_2_small, UP)
        label_99.next_to(times_99_small, UP)

        self.play(FadeOut(times_99_pattern), run_time=0.5)
        self.play(
            FadeIn(times_2_small), FadeIn(times_99_small),
            FadeIn(label_2), FadeIn(label_99),
            run_time=1.5
        )

        caption3 = Text("×99 is like ×2, but backwards!", font_size=28)
        caption3.to_edge(DOWN)
        self.play(FadeOut(caption2), FadeIn(caption3), run_time=1)
        self.wait(2)

        caption4 = Text("Because 99 + 2 = 101... and we have 100 points", font_size=24)
        caption4.to_edge(DOWN)
        self.play(FadeOut(caption3), FadeIn(caption4), run_time=1)
        self.wait(3)

        self.comparison_group = VGroup(times_2_small, times_99_small, label_2, label_99)
        self.current_caption = caption4
```

**Step 2: Update construct**

```python
    def construct(self):
        self.show_hook()
        self.show_ten_points()
        self.show_times_two_ten()
        self.morph_to_hundred()
        self.show_times_three()
        self.show_times_99()
```

**Step 3: Run preview**

```bash
uv run manim -pql times_tables.py TimesTablesVisualization
```

Expected: ×99 reveals as mirrored cardioid, side-by-side comparison shows relationship.

**Step 4: Commit**

```bash
git add times_tables.py
git commit -m "feat: add ×99 surprise with side-by-side comparison"
```

---

## Task 8: Closing Gallery and End Card

**Files:**
- Modify: `times_tables.py`

**Step 1: Add show_closing method**

```python
    def show_closing(self):
        """Scene 6: Gallery of patterns and end card."""
        # Clear comparison
        self.play(FadeOut(self.comparison_group), FadeOut(self.current_caption), run_time=1)

        # Gallery caption
        caption = Text("Every times table has its own shape", font_size=28)
        caption.to_edge(DOWN)
        self.play(FadeIn(caption), run_time=1)

        # Quick montage through multipliers
        current = self.create_times_table_pattern(100, 2)
        self.play(FadeIn(current), run_time=0.5)

        for mult in [3, 4, 5, 7, 9, 11, 13]:
            new_pattern = self.create_times_table_pattern(100, mult)
            self.play(Transform(current, new_pattern), run_time=0.7)

        self.wait(1)

        # End card
        self.play(FadeOut(current), FadeOut(caption), run_time=1)

        # Final cardioid
        final_cardioid = self.create_times_table_pattern(100, 2)
        self.play(FadeIn(final_cardioid), run_time=1.5)

        end_caption = Text("What patterns will you find?", font_size=32, color=YELLOW)
        end_caption.to_edge(DOWN)
        self.play(FadeIn(end_caption), run_time=1)
        self.wait(4)

        self.play(FadeOut(final_cardioid), FadeOut(end_caption), run_time=2)
```

**Step 2: Update construct**

```python
    def construct(self):
        self.show_hook()
        self.show_ten_points()
        self.show_times_two_ten()
        self.morph_to_hundred()
        self.show_times_three()
        self.show_times_99()
        self.show_closing()
```

**Step 3: Run preview**

```bash
uv run manim -pql times_tables.py TimesTablesVisualization
```

Expected: Quick pattern montage, ending on cardioid with "What patterns will you find?"

**Step 4: Commit**

```bash
git add times_tables.py
git commit -m "feat: add closing gallery and end card"
```

---

## Task 9: Add Makefile Targets

**Files:**
- Modify: `Makefile`

**Step 1: Add times-tables targets**

Add after the sieve targets:

```makefile
# Times Tables Visualization
.PHONY: times-tables times-tables-preview

times-tables:
	uv run manim -qh times_tables.py TimesTablesVisualization
	@echo "Output: media/videos/times_tables/1080p60/TimesTablesVisualization.mp4"

times-tables-preview:
	uv run manim -pql times_tables.py TimesTablesVisualization
```

**Step 2: Run high-quality render**

```bash
make times-tables
```

Expected: Full 1080p60 render completes.

**Step 3: Commit**

```bash
git add Makefile times_tables.py
git commit -m "feat: add Makefile targets for times tables animation"
```

---

## Task 10: Final Review and Polish

**Step 1: Watch the full high-quality render**

Open `media/videos/times_tables/1080p60/TimesTablesVisualization.mp4` and watch for:
- Pacing issues (too fast/slow?)
- Visual glitches
- Caption timing
- Color visibility

**Step 2: Adjust timing if needed**

Common adjustments:
- Increase `self.wait()` durations for key moments
- Adjust `run_time` for animations
- Modify `lag_ratio` for LaggedStart

**Step 3: Final commit**

```bash
git add times_tables.py
git commit -m "polish: adjust timing and finalize animation"
```

---

## Summary

| Task | Description | Key Output |
|------|-------------|------------|
| 1 | Scaffold + Hook | Cardioid teaser, title screen |
| 2 | 10-point circle | Circle with labeled points |
| 3 | Hop animation | First line with visual counting |
| 4 | Complete ×2 | All 10-point lines, wraparound |
| 5 | Morph | 10 → 100 point transformation |
| 6 | ×3 Pattern | Nephroid |
| 7 | ×99 Surprise | Side-by-side comparison |
| 8 | Closing | Pattern gallery, end card |
| 9 | Makefile | Build targets |
| 10 | Polish | Final timing adjustments |
