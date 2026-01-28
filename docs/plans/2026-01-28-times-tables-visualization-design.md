# Times Tables Visualization Design

## Overview

Reveal the hidden geometric beauty in times tables by drawing lines on a circle. Start simple with 10 points to teach the concept, then morph to 100+ points for stunning cardioid and nephroid patterns. Include a "mind-blown" moment with ×99.

**Target audience:** Ages 7-9 (bright kids who can handle depth)

**Target runtime:** 2:30-3:00 minutes

## Visual Style

- **Background:** Dark (black or deep navy) to make colors pop
- **Circle:** White or light gray outline, points marked clearly
- **Lines:** Rainbow gradient based on starting point position (0=red → 9=violet for 10 points; smooth spectrum for 100 points)
- **Text captions:** Bottom of screen, clear readable font, white with subtle shadow for contrast
- **Points:** Small dots with numbers beside them (for 10-point version), dots only for 100-point version

### Color Mapping

For a point at position `i` out of `n` total points:
- Hue = `i / n` (0.0 to 1.0 mapped to red → orange → yellow → green → cyan → blue → violet)
- Full saturation and brightness

This creates a natural rainbow that shows the "flow" of the pattern.

---

## Animation Sequence

### Scene 1: Hook & Title (~8 seconds)

1. **Teaser (3-4s)**
   - Fade in: completed 100-point ×2 cardioid in full rainbow glory, slowly rotating
   - Caption: "What if times tables could make art?"

2. **Title (3-4s)**
   - Fade to title: "Times Tables Patterns"
   - Subtitle: "Hidden shapes in multiplication"
   - Fade out

### Scene 2: Building the 10-Point Circle (~40 seconds)

3. **Circle appears (3-4s)**
   - Draw circle outline
   - Caption: "Let's start with 10 points on a circle"

4. **Points appear (4-5s)**
   - Points 0-9 appear one by one around the circle (like a clock, starting at top)
   - Each point labeled with its number
   - Caption: "Labeled 0 through 9"

5. **Introduce ×2 rule (5-6s)**
   - Caption: "Now let's multiply by 2..."
   - Highlight point 1
   - Show visual "hop" — animated arc jumping 2 positions (1 → 2 → landing)
   - Caption: "1 goes to 2"
   - Draw line from 1 to 2 in orange (point 1's rainbow color)

6. **First few lines with visual counting (10-12s)**
   - Point 2: hop-hop-hop-hop → lands on 4. Draw line 2→4
   - Point 3: hop animation → lands on 6. Draw line 3→6
   - Point 4: hop animation → lands on 8. Draw line 4→8
   - Caption updates: "2 goes to 4", "3 goes to 6", etc.

7. **The wraparound moment (4-5s)**
   - Point 5: hop animation goes past 9, wraps to 0
   - Caption: "5 goes to... 0! It wraps around"
   - Draw line 5→0
   - This is the key insight — modular arithmetic without calling it that

8. **Speed up remaining lines (4-5s)**
   - Points 6, 7, 8, 9 draw quickly (6→2, 7→4, 8→6, 9→8)
   - Lines appear with slight stagger, rainbow colors filling in
   - Caption: "Let's finish the pattern"

9. **Pause on completed pattern (3-4s)**
   - All lines visible, creating a simple star/geometric shape
   - Caption: "The ×2 pattern with 10 points"
   - Brief pause to appreciate

### Scene 3: Transformation (~12 seconds)

10. **Introduce the morph (3-4s)**
    - Caption: "What happens with more points?"
    - Pause beat

11. **Animated morph (6-8s)**
    - The 10 points smoothly multiply — 10 → 20 → 50 → 100
    - Lines redraw continuously as point count increases
    - The simple star shape gradually transforms into the smooth cardioid curve
    - Rainbow colors flow around the emerging heart shape
    - Caption: "100 points..."

12. **Reveal moment (3-4s)**
    - Hold on completed 100-point ×2 cardioid
    - Caption: "A cardioid — shaped like a heart!"
    - Let the beauty sink in

### Scene 4: The ×3 Pattern (~15 seconds)

13. **Transition to ×3 (3-4s)**
    - Fade out ×2 lines (keep circle and points)
    - Caption: "Now let's try ×3"

14. **Draw ×3 pattern (6-8s)**
    - Lines draw in with rainbow gradient, faster pace
    - A nephroid (two-lobed kidney shape) emerges
    - Caption: "A nephroid — two loops!"

15. **Compare shapes (4-5s)**
    - Brief side-by-side or overlay showing ×2 vs ×3
    - Caption: "Different multipliers, different shapes"

### Scene 5: The Mind-Blown Moment (~18 seconds)

16. **Set up the surprise (3-4s)**
    - Fade out ×3, back to empty 100-point circle
    - Caption: "One more pattern... ×99"

17. **Draw ×99 (6-8s)**
    - Lines draw in with rainbow gradient
    - A cardioid emerges — but mirrored/reversed from ×2
    - Caption: "Wait... it looks familiar!"

18. **The reveal (6-8s)**
    - Show ×2 and ×99 side by side (or overlay with different colors)
    - Caption: "×99 is like ×2, but backwards!"
    - Caption: "Because 99 + 2 = 101... and we have 100 points"
    - Let kids wonder about this connection

### Scene 6: Closing (~10 seconds)

19. **Gallery of patterns (4-5s)**
    - Quick montage: flash through ×2, ×3, ×4, ×5... patterns morphing
    - Caption: "Every times table has its own shape"

20. **End card (4-5s)**
    - Final cardioid fades in
    - Caption: "What patterns will you find?"
    - Fade out

---

## Technical Notes

### File Structure

- `times_tables.py` — Single self-contained animation file (following sieve.py pattern)

### Class Structure

```python
class TimesTablesVisualization(Scene):
    def construct(self):
        self.show_hook()           # Teaser + title
        self.show_ten_points()     # Build 10-point circle
        self.show_times_two_ten()  # ×2 with visual counting
        self.morph_to_hundred()    # 10 → 100 point transformation
        self.show_times_three()    # ×3 nephroid
        self.show_times_99()       # The surprise
        self.show_closing()        # Gallery + end card
```

### Key Helper Methods (inside class)

- `create_circle_points(n)` — Generate n evenly-spaced points
- `get_rainbow_color(i, n)` — Return hue for point i of n
- `draw_times_table(multiplier, points)` — Draw all lines for a multiplier
- `animate_hop(start, end, n)` — Visual counting arc animation

### Dependencies

- Manim Community Edition (same as Sieve)
- No additional packages needed

---

## Reference

### Patterns at 100 points

- ×2: Cardioid (heart shape)
- ×3: Nephroid (two loops)
- ×99: Cardioid (mirrored, because 99 ≡ -1 mod 100, so ×99 ≈ ×(-1) × ×2 visually relates)

### The ×99 insight

With 100 points, multiplying by 99 is equivalent to multiplying by -1 (since 99 ≡ -1 mod 100). So ×99 creates the same pattern as ×2 but "going the other way" around the circle. This is why they look like mirror images.
