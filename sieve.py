from manim import *

# Colors
PRIME_COLOR = RED
NON_PRIME_COLOR = "#555555"  # Darker gray for more contrast
SPECIAL_ONE_COLOR = "#444444"
HIGHLIGHT_COLOR = YELLOW


class SieveOfEratosthenes(Scene):
    """Child-friendly animation of the Sieve of Eratosthenes for ages 5-8."""

    def construct(self):
        self.show_title()
        self.show_intro()
        self.show_grid_and_sieve()
        self.show_celebration()

    def show_title(self):
        """Scene 1a: Title screen."""
        title = Text("The Sieve of Eratosthenes", font_size=48)
        subtitle = Text("Finding Prime Numbers!", font_size=32, color=YELLOW)
        subtitle.next_to(title, DOWN, buff=0.5)

        self.play(Write(title), run_time=2.5)
        self.play(FadeIn(subtitle), run_time=1.5)
        self.wait(3)
        self.play(FadeOut(title), FadeOut(subtitle), run_time=1.5)

    def show_intro(self):
        """Scene 1b: Brief intro about Eratosthenes."""
        # Simple Greek figure silhouette (just a circle for head and text)
        figure = VGroup(
            Circle(radius=0.4, color=WHITE, fill_opacity=0.3),
            Triangle(fill_opacity=0.3, color=WHITE).scale(0.8).next_to(
                Circle(radius=0.4), DOWN, buff=-0.1
            ),
        ).shift(UP * 1.5)

        intro_text = Text(
            "Over 2000 years ago,\na Greek mathematician named\nEratosthenes invented a clever way\nto find prime numbers...",
            font_size=28,
            line_spacing=1.2,
        ).shift(DOWN * 0.8)

        self.play(FadeIn(figure), run_time=1.5)
        self.play(Write(intro_text), run_time=5)
        self.wait(4)
        self.play(FadeOut(figure), FadeOut(intro_text), run_time=1.5)

    def show_grid_and_sieve(self):
        """Scene 2: Build the grid and run the sieve."""
        # Create 10x10 grid of numbers
        self.numbers = {}
        self.number_objects = VGroup()
        self.crossed_out = set()  # Track which numbers are crossed out

        grid = VGroup()
        for i in range(1, 101):
            row = (i - 1) // 10
            col = (i - 1) % 10
            num = Text(str(i), font_size=24)
            num.move_to(
                np.array([col * 0.65 - 2.9, 2.2 - row * 0.55, 0])
            )
            self.numbers[i] = num
            self.number_objects.add(num)
            grid.add(num)

        # Build grid with animation
        self.play(LaggedStart(*[FadeIn(n) for n in grid], lag_ratio=0.03), run_time=4)
        self.wait(1.5)

        # Gray out 1 immediately
        self.crossed_out.add(1)
        one_label = Text("1 is special - not prime", font_size=24, color=SPECIAL_ONE_COLOR)
        one_label.to_edge(DOWN)
        self.play(
            self.numbers[1].animate.set_color(SPECIAL_ONE_COLOR).scale(0.8),
            FadeIn(one_label),
            run_time=1.5,
        )
        self.wait(2)
        self.play(FadeOut(one_label), run_time=1)

        # Run the sieve
        self.sieve_prime(2, slow_count=5)
        self.sieve_prime(3, slow_count=4)
        self.sieve_prime(5, slow_count=3)
        self.sieve_prime(7, slow_count=3)

        # Highlight remaining primes
        remaining_primes = [
            n for n in range(11, 101) if self.is_still_candidate(n)
        ]
        self.highlight_remaining_primes(remaining_primes)

    def is_still_candidate(self, n):
        """Check if number hasn't been crossed out yet."""
        return n not in self.crossed_out

    def sieve_prime(self, prime, slow_count=3):
        """Highlight a prime and cross out its multiples."""
        # Highlight the prime
        prime_label = Text(f"{prime} is prime!", font_size=28, color=PRIME_COLOR)
        prime_label.to_edge(DOWN)

        self.play(
            self.numbers[prime].animate.set_color(PRIME_COLOR).scale(1.2),
            FadeIn(prime_label),
            run_time=1.5,
        )
        self.wait(1.5)
        self.play(FadeOut(prime_label), run_time=0.8)

        # Cross out multiples
        multiples_label = Text(
            f"Crossing out multiples of {prime}...", font_size=24, color=WHITE
        )
        multiples_label.to_edge(DOWN)
        self.play(FadeIn(multiples_label), run_time=1)

        # Get multiples that haven't been crossed yet
        multiples = []
        for m in range(prime * 2, 101, prime):
            if self.is_still_candidate(m):
                multiples.append(m)

        # Animate slow ones individually
        for m in multiples[:slow_count]:
            self.crossed_out.add(m)
            self.play(
                self.numbers[m].animate.set_color(NON_PRIME_COLOR).scale(0.8),
                run_time=1.0,
            )
            self.wait(0.3)

        # Animate rest at moderate speed
        if len(multiples) > slow_count:
            for m in multiples[slow_count:]:
                self.crossed_out.add(m)
            fast_anims = [
                self.numbers[m].animate.set_color(NON_PRIME_COLOR).scale(0.8)
                for m in multiples[slow_count:]
            ]
            self.play(LaggedStart(*fast_anims, lag_ratio=0.15), run_time=3)

        self.play(FadeOut(multiples_label), run_time=0.8)
        self.wait(1)

    def highlight_remaining_primes(self, primes):
        """Highlight all remaining primes at once."""
        label = Text("The rest are all prime!", font_size=28, color=PRIME_COLOR)
        label.to_edge(DOWN)

        anims = [
            self.numbers[p].animate.set_color(PRIME_COLOR).scale(1.2)
            for p in primes
        ]
        self.play(FadeIn(label), run_time=1)
        self.play(LaggedStart(*anims, lag_ratio=0.08), run_time=3)
        self.wait(2)
        self.play(FadeOut(label), run_time=1)

    def show_celebration(self):
        """Scene 3: Celebration and line up primes."""
        primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]

        # Bounce animation for primes
        bounce_anims = []
        for p in primes:
            bounce_anims.append(
                self.numbers[p].animate.shift(UP * 0.15).set_color(YELLOW)
            )
        self.play(LaggedStart(*bounce_anims, lag_ratio=0.05), run_time=2)

        bounce_back = [self.numbers[p].animate.shift(DOWN * 0.15).set_color(PRIME_COLOR) for p in primes]
        self.play(LaggedStart(*bounce_back, lag_ratio=0.05), run_time=1.5)

        self.wait(1.5)

        # Fade out non-primes
        non_prime_nums = [n for n in range(1, 101) if n not in primes]
        fade_anims = [FadeOut(self.numbers[n]) for n in non_prime_nums]
        self.play(*fade_anims, run_time=2)

        # Move primes to center in rows
        prime_copies = VGroup()
        for i, p in enumerate(primes):
            prime_copies.add(self.numbers[p])

        # Arrange in 2 rows
        row1 = primes[:13]  # First 13 primes
        row2 = primes[13:]  # Remaining 12 primes

        target_positions = []
        for i, p in enumerate(row1):
            x = i * 0.55 - 3.3
            target_positions.append((p, np.array([x, 0.5, 0])))

        for i, p in enumerate(row2):
            x = i * 0.55 - 3.0
            target_positions.append((p, np.array([x, -0.5, 0])))

        move_anims = [
            self.numbers[p].animate.move_to(pos).scale(1 / 1.2)  # Reset scale
            for p, pos in target_positions
        ]
        self.play(LaggedStart(*move_anims, lag_ratio=0.08), run_time=4)

        # Final count
        final_label = Text("25 Prime Numbers!", font_size=42, color=YELLOW)
        final_label.to_edge(DOWN, buff=1)

        self.play(Write(final_label), run_time=2)
        self.wait(4)

        # Fade out
        self.play(
            FadeOut(prime_copies),
            FadeOut(final_label),
            run_time=2,
        )
