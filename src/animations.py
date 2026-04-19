"""
Trippy Math Animations - Mathematical Psychedelic Visuals for Electronic Music
Starter project using Manim with Fibonacci Spirals as the foundation.
"""

from manim import *
import numpy as np
from math import pi, e


# ============================================================================
# BASE FIBONACCI SPIRAL - FOUNDATION
# ============================================================================

class FibonacciSpiral(Scene):
    """
    A logarithmic spiral based on the Fibonacci sequence and golden ratio.
    This is the foundation for building more complex psychedelic effects.
    
    The spiral follows the parametric equation:
    x = exp(t/10) * cos(t)
    y = exp(t/10) * sin(t)
    
    This creates an ever-expanding spiral that embodies the golden ratio.
    """
    
    def construct(self):
        # Create the basic logarithmic spiral
        spiral = ParametricFunction(
            self._spiral_equation,
            t_range=[0, 6 * PI],
            color=BLUE,
            stroke_width=3,
        )
        
        # Animate the spiral being drawn
        self.play(Create(spiral, run_time=4))
        self.wait(1)
        
        # Rotate the spiral smoothly
        self.play(Rotate(spiral, 2 * PI, run_time=6))
        self.wait(1)
    
    @staticmethod
    def _spiral_equation(t):
        """
        Parametric equation for a logarithmic (Fibonacci) spiral.
        The exponential growth creates the characteristic Fibonacci spiral.
        """
        scale = np.exp(t / 10)
        return np.array([
            scale * np.cos(t),
            scale * np.sin(t),
            0
        ])


# ============================================================================
# ROTATING SPIRAL WITH COLOR GRADIENT
# ============================================================================

class FibonacciSpiralGradient(Scene):
    """
    Enhanced Fibonacci spiral with:
    - Animated color gradient following the spiral
    - Continuous smooth rotation
    - Pulsing effect using ValueTracker for dynamic parameter changes
    """
    
    def construct(self):
        # Create spiral with gradient coloring
        spiral = ParametricFunction(
            FibonacciSpiral._spiral_equation,
            t_range=[0, 6 * PI],
            stroke_width=4,
        )
        
        # Apply a blue-to-purple-to-pink gradient  
        spiral.set_color_by_gradient(BLUE, PURPLE, PINK)
        
        # Add initial spiral animation
        self.play(Create(spiral, run_time=5))
        self.wait(0.5)
        
        # Create a smooth, continuous rotation
        self.play(
            Rotate(spiral, 4 * PI, run_time=8, rate_func=linear),
            spiral.animate.set_stroke(width=5),
            run_time=8
        )
        self.wait(1)


# ============================================================================
# DUAL SPIRALS - STEPPING TOWARDS KALEIDOSCOPIC EFFECTS
# ============================================================================

class DualRotatingSpiralsDance(Scene):
    """
    Two Fibonacci spirals rotating in opposite directions.
    This creates a mesmerizing dance effect and is a step toward
    the kaleidoscopic patterns phase.
    
    Visual concept: Two complementary spirals suggest symmetry and
    recursive self-similarity, which are key to psychedelic animations.
    """
    
    def construct(self):
        # Create first spiral (rotating clockwise)
        spiral1 = ParametricFunction(
            FibonacciSpiral._spiral_equation,
            t_range=[0, 6 * PI],
            stroke_width=3,
        )
        spiral1.set_color_by_gradient(BLUE, PURPLE)
        
        # Create second spiral (offset and counter-rotating)
        spiral2 = ParametricFunction(
            FibonacciSpiral._spiral_equation,
            t_range=[0, 6 * PI],
            stroke_width=3,
        )
        spiral2.set_color_by_gradient(RED, YELLOW)
        spiral2.rotate(PI)  # Flip it 180 degrees for opposite effect
        
        # Add both spirals
        self.add(spiral1, spiral2)
        self.wait(0.5)
        
        # Create the dance: opposite rotations
        self.play(
            Rotate(spiral1, 3 * PI, run_time=6, rate_func=smooth),
            Rotate(spiral2, -3 * PI, run_time=6, rate_func=smooth),
        )
        self.wait(1)
        
        # Zoom out to see the full effect
        self.play(
            spiral1.animate.scale(1.2),
            spiral2.animate.scale(1.2),
            run_time=2
        )
        self.wait(1)


# ============================================================================
# FIBONACCI SPIRAL WITH DOTS TRACING THE PATH
# ============================================================================

class SpiralWithTracingDots(Scene):
    """
    A Fibonacci spiral with animated dots that trace along its path.
    The dots represent points in the sequence and create a pulsing,
    living effect to the spiral.
    
    This demonstrates ValueTracker for parameter animation and
    lays groundwork for more complex mathematical visualizations.
    """
    
    def construct(self):
        # Create the spiral
        spiral = ParametricFunction(
            FibonacciSpiral._spiral_equation,
            t_range=[0, 6 * PI],
            stroke_width=2,
            color=BLUE,
        )
        
        # Draw the spiral
        self.play(Create(spiral, run_time=4))
        self.wait(0.5)
        
        # Create multiple dots at different positions along the spiral
        dot_group = VGroup()
        dot_data = []  # Store (dot, t_val) for animation tracking
        dot_positions = np.linspace(0, 6 * PI, 8, endpoint=False)
        
        for t_val in dot_positions:
            pos = FibonacciSpiral._spiral_equation(t_val)
            dot = Dot(pos, radius=0.15, color=YELLOW)
            dot_group.add(dot)
            dot_data.append((dot, t_val))
            self.add(dot)
        
        self.wait(0.5)
        
        # Create updater function for dots
        time_elapsed = ValueTracker(0)
        
        def update_dot_positions(mobj):
            t = time_elapsed.get_value()
            for idx, (dot, t_val) in enumerate(dot_data):
                # Each dot progresses through the spiral at different speeds
                offset = (t * 2 + idx * 0.5) % (6 * PI)
                new_t = (t_val + offset) % (6 * PI)
                new_pos = FibonacciSpiral._spiral_equation(new_t)
                dot.move_to(new_pos)
        
        # Add updater to track time
        dot_group.add_updater(update_dot_positions)
        
        # Animate time tracker to drive the dot movement
        self.play(time_elapsed.animate.set_value(4), run_time=8, rate_func=linear)
        dot_group.remove_updater(update_dot_positions)
        self.wait(1)


# ============================================================================
# TRIPPY SPIRAL ZOOM - INFINITE RECURSION EFFECT
# ============================================================================

class SpiralZoomInfinity(Scene):
    """
    A spiral that continuously zooms inward, creating the illusion of
    infinite recursion and self-similarity.
    
    This effect:
    - Creates a hypnotic, trance-inducing animation
    - Demonstrates the recursive nature of the Fibonacci spiral
    - Sets the stage for fractal integration in later phases
    """
    
    def construct(self):
        # Create the spiral
        spiral = ParametricFunction(
            FibonacciSpiral._spiral_equation,
            t_range=[0, 6 * PI],
            stroke_width=3,
            color=PURPLE,
        )
        
        spiral.set_color_by_gradient(BLUE, PURPLE, RED, GREEN, YELLOW)
        
        self.add(spiral)
        self.wait(0.5)
        
        # Continuous zoom and rotation effect
        # This creates an infinite tunnel-like visual
        for i in range(4):
            self.play(
                spiral.animate.scale(0.5).rotate(PI / 2),
                run_time=2.5
            )
        
        self.wait(1)


# ============================================================================
# KALEIDOSCOPIC PATTERNS - PHASE 2
# ============================================================================

class BasicKaleidoscope(Scene):
    """
    A fundamental kaleidoscopic pattern using N-fold rotational symmetry.
    Creates a mesmerizing mirror-like effect with rotating geometric shapes.
    
    This demonstrates:
    - Rotational symmetry generation
    - VGroup organization for complex structures
    - Color gradient application to symmetric patterns
    """
    
    def construct(self):
        # Create a basic geometric shape (triangle) as the base unit
        base_shape = Polygon(
            np.array([0, 0, 0]),
            np.array([2, 0, 0]),
            np.array([1, np.sqrt(3), 0]),
            color=BLUE,
            fill_opacity=0.5,
            stroke_width=2,
        )
        
        # Create 6-fold rotational symmetry (hexagonal kaleidoscope)
        n_fold = 6
        kaleidoscope = VGroup()
        
        for i in range(n_fold):
            shape_copy = base_shape.copy()
            # Rotate each copy around the center
            shape_copy.rotate(2 * PI * i / n_fold)
            kaleidoscope.add(shape_copy)
        
        # Apply psychedelic color gradient
        kaleidoscope.set_color_by_gradient(BLUE, PURPLE, RED, YELLOW, GREEN, BLUE)
        
        # Add the kaleidoscope to scene
        self.add(kaleidoscope)
        self.wait(0.5)
        
        # Rotate the entire kaleidoscope smoothly
        self.play(Rotate(kaleidoscope, 4 * PI, run_time=6, rate_func=linear))
        self.wait(1)


# ============================================================================
# 8-FOLD KALEIDOSCOPE WITH PULSING
# ============================================================================

class OctalKaleidoscopeWithPulse(Scene):
    """
    An 8-fold rotational symmetry kaleidoscope with pulsing animation.
    Creates an octagonal symmetry pattern that breathes in and out.
    
    Perfect for: Trance/techno music with regular beat patterns
    """
    
    def construct(self):
        # Create square base shape for 8-fold pattern
        base_shape = Rectangle(
            width=1.5,
            height=1.5,
            color=BLUE,
            fill_opacity=0.4,
            stroke_width=2,
        )
        base_shape.move_to([1.5, 0, 0])  # Offset from center for rotation effect
        
        # Create 8-fold symmetry
        n_fold = 8
        kaleidoscope = VGroup()
        
        for i in range(n_fold):
            shape_copy = base_shape.copy()
            shape_copy.rotate(2 * PI * i / n_fold)
            kaleidoscope.add(shape_copy)
        
        # Apply vibrant gradient
        kaleidoscope.set_color_by_gradient(
            BLUE, PURPLE, RED, YELLOW, GREEN, BLUE, PURPLE, RED
        )
        
        self.add(kaleidoscope)
        self.wait(0.5)
        
        # Create pulsing effect with rotation
        for pulse in range(3):
            self.play(
                kaleidoscope.animate.scale(1.3),
                Rotate(kaleidoscope, PI / 4, run_time=2),
                run_time=2
            )
            self.play(
                kaleidoscope.animate.scale(1 / 1.3),
                run_time=1
            )
        
        self.wait(1)


# ============================================================================
# NESTED KALEIDOSCOPE - RECURSIVE FRACTALS
# ============================================================================

class NestedKaleidoscope(Scene):
    """
    A kaleidoscope within a kaleidoscope - nested concentric patterns.
    Demonstrates the power of recursive symmetry and self-similarity.
    
    Visual effect: Patterns spiraling inward and outward simultaneously
    """
    
    def construct(self):
        # Create outer kaleidoscope (6-fold, larger)
        outer_shape = RegularPolygon(
            n=6,
            radius=1.2,
            color=BLUE,
            fill_opacity=0.3,
            stroke_width=2,
        )
        outer_shape.move_to([2.0, 0, 0])
        
        outer_kaleido = VGroup()
        for i in range(6):
            shape = outer_shape.copy()
            shape.rotate(2 * PI * i / 6)
            outer_kaleido.add(shape)
        
        # Create inner kaleidoscope (8-fold, smaller)
        inner_shape = RegularPolygon(
            n=8,
            radius=0.6,
            color=PURPLE,
            fill_opacity=0.5,
            stroke_width=1.5,
        )
        inner_shape.move_to([1.0, 0, 0])
        
        inner_kaleido = VGroup()
        for i in range(8):
            shape = inner_shape.copy()
            shape.rotate(2 * PI * i / 8)
            inner_kaleido.add(shape)
        
        # Combine patterns
        full_pattern = VGroup(outer_kaleido, inner_kaleido)
        full_pattern.set_color_by_gradient(
            BLUE, PURPLE, RED, YELLOW, PINK, GREEN
        )
        
        self.add(full_pattern)
        self.wait(0.5)
        
        # Create counter-rotating effect
        self.play(
            Rotate(outer_kaleido, 2 * PI, run_time=8, rate_func=linear),
            Rotate(inner_kaleido, -3 * PI, run_time=8, rate_func=linear),
        )
        self.wait(1)


# ============================================================================
# DYNAMIC KALEIDOSCOPE WITH TRANSFORMATIONS
# ============================================================================

class TransformingKaleidoscope(Scene):
    """
    A kaleidoscope that morphs between different symmetry orders.
    Demonstrates: 4-fold → 6-fold → 8-fold transitions
    
    Creates: Progressive complexity building effect
    """
    
    def construct(self):
        # Helper to create n-fold kaleidoscope
        def make_kaleido(n_fold, scale=1.5, color_gradient=None):
            if color_gradient is None:
                color_gradient = [BLUE, PURPLE, RED, YELLOW]
            
            base = RegularPolygon(
                n=n_fold,
                radius=scale,
                color=BLUE,
                fill_opacity=0.4,
                stroke_width=2,
            )
            base.move_to([scale + 0.5, 0, 0])
            
            kaleido = VGroup()
            for i in range(n_fold):
                shape = base.copy()
                shape.rotate(2 * PI * i / n_fold)
                kaleido.add(shape)
            
            kaleido.set_color_by_gradient(*color_gradient)
            return kaleido
        
        # Start with 4-fold
        kaleido = make_kaleido(4, color_gradient=[BLUE, PURPLE, RED, YELLOW])
        self.add(kaleido)
        self.wait(0.5)
        
        # Rotate 4-fold
        self.play(Rotate(kaleido, PI / 2, run_time=2))
        self.wait(0.5)
        
        # Transition to 6-fold
        kaleido_6 = make_kaleido(6, color_gradient=[BLUE, PURPLE, GREEN, RED, YELLOW, PINK])
        self.play(
            Transform(kaleido, kaleido_6),
            run_time=2
        )
        self.wait(0.5)
        
        # Rotate 6-fold
        self.play(Rotate(kaleido, PI / 3, run_time=2))
        self.wait(0.5)
        
        # Transition to 8-fold
        kaleido_8 = make_kaleido(8, color_gradient=[BLUE, PURPLE, RED, GREEN, YELLOW, PINK, TEAL, ORANGE])
        self.play(
            Transform(kaleido, kaleido_8),
            run_time=2
        )
        self.wait(0.5)
        
        # Final rotation
        self.play(Rotate(kaleido, PI / 4, run_time=3, rate_func=smooth))
        self.wait(1)


# ============================================================================
# HYPNOTIC MANDALA - COMBINED EFFECTS
# ============================================================================

class HypnoticMandala(Scene):
    """
    A complex mandala pattern combining:
    - Multiple concentric kaleidoscopes
    - Counter-rotating layers
    - Pulsing and scaling effects
    - Gradient color cycling
    
    Purpose: Ultimate psychedelic effect - perfect for music videos
    """
    
    def construct(self):
        # Layer 1: 6-fold outer mandala
        layer1_base = RegularPolygon(
            n=6, radius=2.0, fill_opacity=0.2, stroke_width=2, color=BLUE
        )
        layer1_base.move_to([2.5, 0, 0])
        
        layer1 = VGroup()
        for i in range(6):
            shape = layer1_base.copy()
            shape.rotate(2 * PI * i / 6)
            layer1.add(shape)
        
        # Layer 2: 8-fold middle mandala
        layer2_base = RegularPolygon(
            n=8, radius=1.4, fill_opacity=0.3, stroke_width=1.5, color=PURPLE
        )
        layer2_base.move_to([1.8, 0, 0])
        
        layer2 = VGroup()
        for i in range(8):
            shape = layer2_base.copy()
            shape.rotate(2 * PI * i / 8)
            layer2.add(shape)
        
        # Layer 3: 12-fold inner mandala
        layer3_base = RegularPolygon(
            n=12, radius=0.8, fill_opacity=0.4, stroke_width=1, color=RED
        )
        layer3_base.move_to([1.0, 0, 0])
        
        layer3 = VGroup()
        for i in range(12):
            shape = layer3_base.copy()
            shape.rotate(2 * PI * i / 12)
            layer3.add(shape)
        
        # Combine and color
        mandala = VGroup(layer1, layer2, layer3)
        mandala.set_color_by_gradient(
            BLUE, PURPLE, RED, YELLOW, GREEN, PINK, TEAL, ORANGE
        )
        
        self.add(mandala)
        self.wait(1)
        
        # Complex animation: all layers moving differently
        self.play(
            Rotate(layer1, 2 * PI, run_time=8, rate_func=linear),
            Rotate(layer2, -2 * PI, run_time=6, rate_func=linear),
            Rotate(layer3, 3 * PI, run_time=7, rate_func=linear),
            mandala.animate.scale(1.1),
            run_time=8
        )
        
        self.wait(0.5)
        
        # Pulse effect
        for _ in range(2):
            self.play(mandala.animate.scale(0.95), run_time=0.5)
            self.play(mandala.animate.scale(1.05), run_time=0.5)
        
        self.wait(1)


# ============================================================================
# HELPER FUNCTIONS FOR FUTURE EXPANSION
# ============================================================================

def apply_psychedelic_colors(mobject, color_list=None):
    """
    Helper to apply psychedelic color gradients to any mobject.
    Default uses trippy colors: blue -> purple -> red -> yellow -> green
    """
    if color_list is None:
        color_list = [BLUE, PURPLE, RED, YELLOW, GREEN]
    mobject.set_color_by_gradient(*color_list)
    return mobject


# ============================================================================
# FRACTAL ANIMATIONS - PHASE 3
# ============================================================================

class SierpinskiTriangle(Scene):
    """
    The Sierpinski Triangle - a classic fractal created through recursive
    subdivision. This animation shows progressive iterations revealing the
    self-similar nature of fractals.
    
    Mathematical property: Each iteration creates a fractal with increased
    complexity while maintaining the same pattern at all scales.
    """
    
    def construct(self):
        # Helper to create Sierpinski triangle at depth n
        def sierpinski(depth, scale=2.0, pos=np.array([0, 0, 0])):
            if depth == 0:
                # Base case: equilateral triangle
                triangle = Polygon(
                    pos + np.array([-scale/2, -scale*np.sqrt(3)/6, 0]),
                    pos + np.array([scale/2, -scale*np.sqrt(3)/6, 0]),
                    pos + np.array([0, scale*np.sqrt(3)/3, 0]),
                    color=BLUE,
                    fill_opacity=0.7,
                    stroke_width=0.5,
                )
                return VGroup(triangle)
            else:
                # Recursive case: 3 smaller triangles
                smaller_scale = scale / 2
                triangles = VGroup()
                
                # Bottom left
                triangles.add(sierpinski(
                    depth - 1, smaller_scale,
                    pos + np.array([-scale/4, -scale*np.sqrt(3)/12, 0])
                ))
                # Bottom right
                triangles.add(sierpinski(
                    depth - 1, smaller_scale,
                    pos + np.array([scale/4, -scale*np.sqrt(3)/12, 0])
                ))
                # Top
                triangles.add(sierpinski(
                    depth - 1, smaller_scale,
                    pos + np.array([0, scale*np.sqrt(3)/6, 0])
                ))
                
                return triangles
        
        # Build progressively deeper iterations
        for depth in range(5):
            # Create sierpinski at this depth
            fractal = sierpinski(depth, scale=5.0)
            fractal.set_color_by_gradient(BLUE, PURPLE, RED, YELLOW)
            
            # Animate the appearance
            self.add(fractal)
            self.wait(0.3)
            
            # Scale and rotate for visual effect
            if depth > 0:
                self.play(
                    fractal.animate.rotate(PI/6),
                    fractal.animate.scale(0.9),
                    run_time=0.5
                )
        
        self.wait(1)


class KochSnowflake(Scene):
    """
    The Koch Snowflake - an infinitely long fractal curve with finite area.
    This animation shows the iterative construction process revealing the
    beautiful complexity emerging from simple rules.
    """
    
    def construct(self):
        # Helper to recursively subdivide a line segment into Koch curve
        def koch_line(start, end, depth):
            if depth == 0:
                return VGroup(Line(start, end, color=BLUE, stroke_width=1))
            
            # Subdivide line into 4 segments
            p1 = start + (end - start) / 3
            p2 = start + 2 * (end - start) / 3
            
            # Find the third point (peak of triangle)
            mid = (p1 + p2) / 2
            direction = np.array([-(end[1] - start[1]), end[0] - start[0], 0])
            direction = direction / (np.linalg.norm(direction) + 1e-6)
            height = np.linalg.norm(p2 - p1) * np.sqrt(3) / 2
            p3 = mid + direction * height
            
            # Recursively create 4 Koch segments
            result = VGroup()
            result.add(koch_line(start, p1, depth - 1))
            result.add(koch_line(p1, p3, depth - 1))
            result.add(koch_line(p3, p2, depth - 1))
            result.add(koch_line(p2, end, depth - 1))
            
            return result
        
        # Create snowflake with 3 sides
        snowflake = VGroup()
        
        # Three equilateral triangle vertices
        vertices = [
            np.array([-2, -1.2, 0]),
            np.array([2, -1.2, 0]),
            np.array([0, 2, 0])
        ]
        
        # Create Koch curve for each side
        for i in range(3):
            start = vertices[i]
            end = vertices[(i + 1) % 3]
            side = koch_line(start, end, 3)
            snowflake.add(side)
        
        snowflake.set_color_by_gradient(BLUE, PURPLE, RED, YELLOW, GREEN)
        
        # Animate construction
        self.play(Create(snowflake, run_time=4))
        self.wait(0.5)
        
        # Rotate the snowflake
        self.play(Rotate(snowflake, 2*PI, run_time=5, rate_func=linear))
        self.wait(1)


class FractalZoomIntoInfinity(Scene):
    """
    A Julia Set-like zoom animation showing infinite recursion into fractal
    detail. Creates the illusion of zooming infinitely deeper into a
    mathematical landscape.
    
    This demonstrates: Self-similarity at all scales
    """
    
    def construct(self):
        # Create a complex pattern that looks fractal-like
        center_group = VGroup()
        
        for scale_factor in [1.0, 0.6, 0.36]:
            # Create spiraling triangles at different scales
            for i in range(6):
                tri = Polygon(
                    np.array([-1, -0.5, 0]) * scale_factor,
                    np.array([1, -0.5, 0]) * scale_factor,
                    np.array([0, 1.5, 0]) * scale_factor,
                    color=BLUE,
                    fill_opacity=0.3,
                    stroke_width=1,
                )
                tri.rotate(i * PI / 3)
                center_group.add(tri)
        
        center_group.set_color_by_gradient(BLUE, PURPLE, RED, YELLOW, GREEN)
        self.add(center_group)
        
        # Create the zoom effect by scaling and rotating
        self.wait(0.5)
        
        # Infinite zoom simulation
        for zoom_level in range(4):
            self.play(
                center_group.animate.scale(0.5).rotate(PI/4),
                run_time=2,
                rate_func=smooth
            )
        
        self.wait(1)


class MandelbrotZoom(Scene):
    """
    A visualization of zooming into the Mandelbrot set. Creates a hypnotic
    zoom effect by recursively showing the same pattern at different scales,
    with color mapping based on mathematical depth.
    
    This demonstrates: The beauty of complex numbers and iteration.
    """
    
    def construct(self):
        # Create a visual representation of Mandelbrot-like zoom
        # Using concentric shapes that change color by "depth"
        
        container = VGroup()
        
        # Create 5 layers of nested hexagons representing zoom levels
        for zoom_depth in range(5):
            num_sides = 6 + zoom_depth * 2
            radius = 2.0 / (zoom_depth + 1)
            
            hexagon = RegularPolygon(
                n=num_sides,
                radius=radius,
                fill_opacity=0.3,
                stroke_width=1,
            )
            
            container.add(hexagon)
        
        # Apply psychedelic color gradient based on depth
        container.set_color_by_gradient(
            BLUE, PURPLE, RED, YELLOW, GREEN, PINK, BLUE
        )
        
        self.add(container)
        self.wait(0.5)
        
        # Animate zoom by scaling and rotating
        self.play(
            container.animate.scale(2.0).rotate(PI),
            run_time=4,
            rate_func=lambda t: t**0.5  # Square root easing for zoom feel
        )
        
        self.wait(0.5)
        
        # Zoom back out
        self.play(
            container.animate.scale(0.5).rotate(-PI),
            run_time=4,
            rate_func=lambda t: t**2  # Quadratic easing
        )
        
        self.wait(1)


class FractalKaleidoscopeCombo(Scene):
    """
    The ultimate psychedelic effect: Combining fractal recursion with
    kaleidoscopic symmetry. Multiple layers of fractals in rotational
    symmetry patterns create a hypnotic, infinite-looking visualization.
    
    Perfect for: Electronic music with complex rhythmic patterns
    """
    
    def construct(self):
        # Create base fractal element
        base_fractal = VGroup()
        for i in range(3):
            triangle = Polygon(
                np.array([-0.5, -0.3, 0]),
                np.array([0.5, -0.3, 0]),
                np.array([0, 0.6, 0]),
                color=BLUE,
                fill_opacity=0.4,
                stroke_width=1,
            )
            triangle.shift([0.8 * np.cos(i * 2 * PI / 3), 
                           0.8 * np.sin(i * 2 * PI / 3), 0])
            base_fractal.add(triangle)
        
        # Apply kaleidoscopic symmetry (6-fold)
        mandala = VGroup()
        for fold in range(6):
            fractal_copy = base_fractal.copy()
            fractal_copy.rotate(fold * PI / 3)
            mandala.add(fractal_copy)
        
        # Apply color gradient
        mandala.set_color_by_gradient(
            BLUE, PURPLE, RED, YELLOW, GREEN, PINK, BLUE
        )
        
        self.add(mandala)
        self.wait(0.5)
        
        # Complex animation: rotate, pulse, scale
        self.play(
            Rotate(mandala, 3 * PI, run_time=6, rate_func=linear),
            mandala.animate.scale(1.2),
            run_time=6
        )
        
        self.wait(0.5)
        
        # Pulsing effect
        for _ in range(2):
            self.play(mandala.animate.scale(0.9), run_time=0.4)
            self.play(mandala.animate.scale(1.1), run_time=0.4)
        
        self.wait(1)


# Run with: manim -ql -p animations.py FibonacciSpiral
# Preview with: manim -ql -p animations.py SierpinskiTriangle
# Preview Phase 3: manim -ql -p animations.py FractalKaleidoscopeCombo
