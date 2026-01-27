# Sieve of Eratosthenes Animation Design

## Overview

A child-friendly (ages 5-8) Manim animation demonstrating the Sieve of Eratosthenes algorithm to find prime numbers from 1-100.

**Target runtime:** 45-60 seconds

## Visual Style

- **Layout:** 10x10 grid (hundred chart style)
- **Prime numbers:** Grow slightly, turn green/blue
- **Non-prime numbers:** Shrink slightly, turn red/gray
- **Pacing:** Slow for young children, first few eliminations shown individually, then speed up

## Animation Sequence

### Scene 1: Opening & Intro (~12 seconds)

1. **Title Screen (3-4s)**
   - "The Sieve of Eratosthenes"
   - Subtitle: "Finding Prime Numbers!"

2. **Eratosthenes Intro (5-6s)**
   - Simple silhouette/illustration of Greek figure
   - Text: "Over 2000 years ago, a Greek mathematician named Eratosthenes invented a clever way to find prime numbers..."

3. **Grid Appears (3-4s)**
   - 10x10 grid builds in with numbers 1-100
   - Number 1 starts grayed out and smaller
   - Label: "1 is special - not prime"

### Scene 2: The Sieving Process (~25-30 seconds)

4. **Prime 2 (10-13s)**
   - 2 highlighted as prime (grow + green)
   - Label: "2 is prime!"
   - Label: "Crossing out multiples of 2..."
   - Eliminate 4, 6, 8 slowly (one at a time)
   - Eliminate 10-100 (evens) faster

5. **Prime 3 (8-10s)**
   - 3 highlighted as prime
   - Label: "3 is prime!"
   - Label: "Crossing out multiples of 3..."
   - Show 9, 15 slowly (6, 12 already crossed)
   - Speed through rest (18, 21, 24...)

6. **Prime 5 (4-5s)**
   - 5 highlighted as prime
   - Label: "Crossing out multiples of 5..."
   - Quick elimination (most already crossed)

7. **Prime 7 (4-5s)**
   - 7 highlighted as prime
   - Label: "Crossing out multiples of 7..."
   - Quick elimination (49, 77, 91 are the only new ones)

8. **Remaining Primes (2-3s)**
   - All remaining uncrossed numbers turn green together
   - Label: "The rest are all prime!"

### Scene 3: Celebration & Ending (~12 seconds)

9. **Celebration (3-4s)**
   - All primes bounce/pulse animation
   - Subtle sparkle or glow effect

10. **Primes Line Up (4-5s)**
    - Primes fly out of grid
    - Arrange in rows at center:
    - 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97

11. **Final Count (3-4s)**
    - Label: "25 Prime Numbers!"
    - Hold, then fade out

## Technical Notes

- Use Manim Community Edition
- Render in high quality for final output
- Colors: Green/blue for primes, red/gray for non-primes
- Font: Clear, child-friendly (Manim default should work)

## Primes 1-100 Reference

2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97

(25 primes total)
