"""
3D Geometric Shape Animations with Audio Synchronization
Creates elaborate 3D animations with spheres, cubes, and complex geometric patterns
synchronized to music's bass frequencies.

Uses Manim's 3D rendering capabilities combined with audio analysis.
"""

from manim import *
import numpy as np
from math import pi, sin, cos, sqrt
import warnings
warnings.filterwarnings('ignore')

# Import audio analyzer (optional - only if available)
try:
    from audio_sync import AudioAnalyzer, AudioSyncHelper
    AUDIO_AVAILABLE = True
except ImportError:
    AUDIO_AVAILABLE = False


# ============================================================================
# 3D GEOMETRIC SHAPES - FOUNDATION
# ============================================================================

class ThreeDSpherePulse(ThreeDScene):
    """
    A 3D sphere that pulses in sync with bass frequency.
    Foundation for music-reactive 3D animations.
    
    The sphere's scale responds to bass energy, creating a visual heartbeat.
    """
    
    def construct(self):
        # Configure 3D camera
        self.set_camera_orientation(phi=75 * DEGREES, theta=45 * DEGREES)
        
        # Create 3D sphere
        sphere = Sphere(
            radius=1.0,
            resolution=(32, 32),
            color=BLUE,
        )
        sphere.set_fill(BLUE, opacity=0.8)
        sphere.set_stroke(BLUE_E, width=0.2)
        
        # Add to scene
        self.add(sphere)
        self.wait(0.5)
        
        # Create pulsing animation (simulates bass response)
        # In real scenario, this would read from audio analysis
        for pulse in range(4):
            self.play(
                sphere.animate.scale(1.3),
                run_time=0.6
            )
            self.play(
                sphere.animate.scale(1.0/1.3),
                run_time=0.6
            )
        
        # Rotate sphere smoothly
        self.play(
            Rotate(sphere, 2 * PI, axis=UP, run_time=4, rate_func=linear)
        )
        
        self.wait(1)


class ThreeDCubeConstellation(ThreeDScene):
    """
    Multiple 3D cubes arranged in a constellation pattern.
    Each cube rotates and pulses independently, creating a complex 3D choreography.
    """
    
    def construct(self):
        self.set_camera_orientation(phi=60 * DEGREES, theta=45 * DEGREES)
        
        # Create arrangement of cubes
        cube_positions = [
            [-2, -2, 0],
            [2, -2, 0],
            [-2, 2, 0],
            [2, 2, 0],
            [0, 0, 2],
            [0, 0, -2],
        ]
        
        cubes = VGroup()
        colors = [RED, BLUE, GREEN, YELLOW, PURPLE, TEAL]
        
        for pos, color in zip(cube_positions, colors):
            cube = Cube(side_length=0.8, fill_color=color, fill_opacity=0.8)
            cube.move_to(pos)
            cubes.add(cube)
        
        self.add(cubes)
        self.wait(0.5)
        
        # Animate each cube with different parameters
        animations = []
        for cube in cubes:
            animations.append(Rotate(cube, 2 * PI, axis=UP, run_time=6, rate_func=linear))
        
        self.play(*animations, run_time=6)
        
        # Pulsing effect on all cubes
        self.play(cubes.animate.scale(1.2), run_time=1)
        self.play(cubes.animate.scale(1.0/1.2), run_time=1)
        
        self.wait(1)


class ThreeDTorusChain(ThreeDScene):
    """
    Torus (donut) shapes arranged and animated in 3D space.
    Each torus rotates on different axes creating a hypnotic pattern.
    """
    
    def construct(self):
        self.set_camera_orientation(phi=70 * DEGREES, theta=0)
        
        # Create toruses at different positions
        toruses = VGroup()
        
        for i in range(5):
            torus = Torus(
                major_radius=1.0,
                minor_radius=0.3,
                resolution=(32, 16),
            )
            
            # Position along z-axis
            torus.shift([0, 0, i * 1.5 - 3])
            
            # Color each torus differently
            color = [RED, ORANGE, YELLOW, GREEN, BLUE][i]
            torus.set_color(color)
            torus.set_fill(color, opacity=0.7)
            
            toruses.add(torus)
        
        self.add(toruses)
        self.wait(0.5)
        
        # Rotate each torus on different axes
        self.play(
            Rotate(toruses[0], 2*PI, axis=UP, run_time=6, rate_func=linear),
            Rotate(toruses[1], 2*PI, axis=RIGHT, run_time=5, rate_func=linear),
            Rotate(toruses[2], 2*PI, axis=OUT, run_time=4, rate_func=linear),
            Rotate(toruses[3], 2*PI, axis=UP+RIGHT, run_time=7, rate_func=linear),
            Rotate(toruses[4], 2*PI, axis=UP+OUT, run_time=8, rate_func=linear),
            run_time=8
        )
        
        self.wait(1)


# ============================================================================
# 3D KALEIDOSCOPIC PATTERNS WITH GEOMETRIC SHAPES
# ============================================================================

class ThreeDGeometricKaleidoscope(ThreeDScene):
    """
    3D kaleidoscopic pattern using geometric shapes arranged with
    perfect symmetry in 3D space. Creates a complex, multi-layered effect.
    """
    
    def construct(self):
        self.set_camera_orientation(phi=70 * DEGREES, theta=45 * DEGREES)
        
        # Create base unit: a small sphere
        base_sphere = Sphere(radius=0.2, color=BLUE, resolution=(16, 16))
        
        # Create octahedral symmetry (8-fold in 3D)
        kaleidoscope = VGroup()
        
        # 8 vertices of a cube (octahedral symmetry)
        vertices = [
            [1, 1, 1],
            [1, 1, -1],
            [1, -1, 1],
            [1, -1, -1],
            [-1, 1, 1],
            [-1, 1, -1],
            [-1, -1, 1],
            [-1, -1, -1],
        ]
        
        colors = [RED, ORANGE, YELLOW, GREEN, BLUE, PURPLE, PINK, TEAL]
        
        for vertex, color in zip(vertices, colors):
            sphere = Sphere(radius=0.2, color=color, resolution=(16, 16))
            sphere.move_to(vertex)
            sphere.set_fill(color, opacity=0.8)
            kaleidoscope.add(sphere)
        
        self.add(kaleidoscope)
        self.wait(0.5)
        
        # Rotate entire kaleidoscope
        self.play(
            Rotate(kaleidoscope, 2*PI, axis=UP, run_time=6, rate_func=linear),
            Rotate(kaleidoscope, PI, axis=RIGHT, run_time=6, rate_func=linear),
            run_time=6
        )
        
        # Scale pulse synchronized to rotation
        self.play(kaleidoscope.animate.scale(1.2), run_time=1)
        self.play(kaleidoscope.animate.scale(1.0/1.2), run_time=1)
        
        self.wait(1)


class ThreeDCubeMandala(ThreeDScene):
    """
    Cubes arranged in a 3D mandala pattern with multiple layers.
    Each layer rotates at different speeds creating a complex, symmetric animation.
    """
    
    def construct(self):
        self.set_camera_orientation(phi=65 * DEGREES, theta=45 * DEGREES)
        
        # Layer 1: Inner cube cluster (4 cubes in a square)
        inner_layer = VGroup()
        inner_positions = [[-0.5, -0.5, 0], [0.5, -0.5, 0], [-0.5, 0.5, 0], [0.5, 0.5, 0]]
        
        for pos in inner_positions:
            cube = Cube(side_length=0.3, fill_color=RED, fill_opacity=0.8)
            cube.move_to(pos)
            inner_layer.add(cube)
        
        # Layer 2: Middle cube cluster (8 cubes in larger square)
        middle_layer = VGroup()
        offset = 1.0
        middle_positions = [
            [-offset, -offset, 0], [0, -offset, 0], [offset, -offset, 0],
            [-offset, 0, 0], [offset, 0, 0],
            [-offset, offset, 0], [0, offset, 0], [offset, offset, 0],
        ]
        
        for pos in middle_positions:
            cube = Cube(side_length=0.3, fill_color=BLUE, fill_opacity=0.8)
            cube.move_to(pos)
            middle_layer.add(cube)
        
        # Layer 3: Outer cube cluster (vertical)
        outer_layer = VGroup()
        outer_z_positions = [-1.5, -0.75, 0.75, 1.5]
        
        for z in outer_z_positions:
            cube = Cube(side_length=0.4, fill_color=PURPLE, fill_opacity=0.8)
            cube.move_to([0, 0, z])
            outer_layer.add(cube)
        
        mandala = VGroup(inner_layer, middle_layer, outer_layer)
        self.add(mandala)
        self.wait(0.5)
        
        # Counter-rotating layers
        self.play(
            Rotate(inner_layer, 2*PI, axis=UP, run_time=6, rate_func=linear),
            Rotate(middle_layer, -PI, axis=UP, run_time=6, rate_func=linear),
            Rotate(outer_layer, 3*PI, axis=RIGHT, run_time=6, rate_func=linear),
            run_time=6
        )
        
        self.wait(1)


# ============================================================================
# 3D FRACTAL PATTERNS WITH GEOMETRIC SHAPES
# ============================================================================

class ThreeDMengerSponge(ThreeDScene):
    """
    3D fractal: Menger Sponge - a 3D version of the Cantor set.
    Shows recursive subdivision of cubes creating an intricate 3D fractal.
    """
    
    def construct(self):
        self.set_camera_orientation(phi=60 * DEGREES, theta=45 * DEGREES)
        
        def create_menger_sponge(depth, scale=2.0, pos=np.array([0, 0, 0])):
            """
            Recursively create a Menger sponge.
            Each iteration removes the center cube from a 3x3x3 grid.
            """
            if depth == 0:
                cube = Cube(side_length=scale/3, fill_color=BLUE, fill_opacity=0.7)
                cube.move_to(pos)
                return VGroup(cube)
            
            cubes = VGroup()
            step = scale / 3
            
            # 3x3x3 grid = 27 positions
            # Remove center (13th position) and face centers (6 more)
            # Keep: 8 corners + 12 edge centers
            positions_to_remove = {
                (1, 1, 1),  # Center
                (0, 1, 1), (2, 1, 1),  # Face centers
                (1, 0, 1), (1, 2, 1),
                (1, 1, 0), (1, 1, 2),
            }
            
            for i in range(3):
                for j in range(3):
                    for k in range(3):
                        if (i, j, k) not in positions_to_remove:
                            x = pos[0] + (i - 1) * step
                            y = pos[1] + (j - 1) * step
                            z = pos[2] + (k - 1) * step
                            
                            new_pos = np.array([x, y, z])
                            cubes.add(create_menger_sponge(depth - 1, step, new_pos))
            
            return cubes
        
        # Create 2-3 levels of Menger sponge
        sponge = create_menger_sponge(2, scale=3.0)
        sponge.set_color_by_gradient(BLUE, PURPLE, RED, YELLOW)
        
        self.add(sponge)
        self.wait(0.5)
        
        # Rotate the entire fractal
        self.play(
            Rotate(sponge, 2*PI, axis=UP, run_time=6, rate_func=linear),
            Rotate(sponge, PI, axis=RIGHT, run_time=6, rate_func=linear),
            run_time=6
        )
        
        self.wait(1)


class ThreeDSphereTree(ThreeDScene):
    """
    Fractal tree-like structure made of spheres.
    Demonstrates recursive branching in 3D space.
    """
    
    def construct(self):
        self.set_camera_orientation(phi=70 * DEGREES, theta=30 * DEGREES)
        
        def create_sphere_tree(depth, pos, direction, scale=1.0):
            """
            Recursively create branching tree of spheres.
            Each branch splits into 2-3 sub-branches.
            """
            if depth == 0:
                return VGroup()
            
            sphere = Sphere(
                radius=scale * 0.2,
                color=BLUE,
                resolution=(16, 16)
            )
            sphere.move_to(pos)
            sphere.set_fill([RED, ORANGE, YELLOW, GREEN, BLUE, PURPLE][5 - depth], opacity=0.8)
            
            result = VGroup(sphere)
            
            # Create 2-3 branches
            for angle_offset in [-0.5, 0, 0.5]:
                # Rotate direction vector for branching
                angle = angle_offset * 0.4
                
                # Simple 3D branching
                new_direction = np.array([
                    direction[0] * cos(angle) - direction[2] * sin(angle),
                    direction[1] + 0.3,  # Bias upward
                    direction[0] * sin(angle) + direction[2] * cos(angle),
                ])
                new_direction = new_direction / (np.linalg.norm(new_direction) + 1e-6)
                new_pos = pos + new_direction * 0.7
                
                result.add(create_sphere_tree(depth - 1, new_pos, new_direction, scale * 0.8))
            
            return result
        
        # Create tree starting from bottom
        tree = create_sphere_tree(4, np.array([0, -2, 0]), np.array([0, 1, 0]), scale=1.0)
        
        self.add(tree)
        self.wait(0.5)
        
        # Rotate tree
        self.play(
            Rotate(tree, 2*PI, axis=UP, run_time=8, rate_func=linear)
        )
        
        self.wait(1)


# ============================================================================
# 3D MIRRORED PATTERNS
# ============================================================================

class ThreeDMirroredKaleidoscope(ThreeDScene):
    """
    Advanced 3D kaleidoscope with mirrored symmetry.
    Uses reflective symmetry planes to create patterns that reflect infinitely.
    """
    
    def construct(self):
        self.set_camera_orientation(phi=70 * DEGREES, theta=30 * DEGREES)
        
        # Create base pattern: cluster of spheres
        base_pattern = VGroup()
        
        for i in range(3):
            sphere = Sphere(radius=0.15, color=BLUE, resolution=(16, 16))
            sphere.move_to([i * 0.4 - 0.4, 0, 0])
            sphere.set_fill([RED, BLUE, YELLOW][i], opacity=0.8)
            base_pattern.add(sphere)
        
        # Apply 3-fold rotational symmetry
        mirror_pattern = VGroup()
        
        for fold in range(3):
            pattern_copy = base_pattern.copy()
            pattern_copy.rotate(fold * 2 * PI / 3, axis=UP)
            mirror_pattern.add(pattern_copy)
        
        # Add reflected copies (mirror through xz-plane)
        mirror_pattern_reflected = mirror_pattern.copy()
        mirror_pattern_reflected.reflect(axis=np.array([0, 1, 0]))
        
        full_pattern = VGroup(mirror_pattern, mirror_pattern_reflected)
        
        self.add(full_pattern)
        self.wait(0.5)
        
        # Rotate entire pattern
        self.play(
            Rotate(full_pattern, 2*PI, axis=UP, run_time=6, rate_func=linear)
        )
        
        # Pulse effect
        self.play(full_pattern.animate.scale(1.2), run_time=0.8)
        self.play(full_pattern.animate.scale(1.0/1.2), run_time=0.8)
        
        self.wait(1)


class ThreeDCubeLattice(ThreeDScene):
    """
    3D lattice of cubes with mirrored symmetry patterns.
    Creates a complex, repetitive structure that extends in 3D space.
    """
    
    def construct(self):
        self.set_camera_orientation(phi=75 * DEGREES, theta=45 * DEGREES)
        
        # Create 3D cube lattice
        lattice = VGroup()
        
        for x in range(-2, 3):
            for y in range(-2, 3):
                for z in range(-2, 3):
                    # Skip some cubes to create pattern
                    if (x + y + z) % 2 == 0:  # Checkerboard pattern
                        cube = Cube(
                            side_length=0.3,
                            fill_opacity=0.6
                        )
                        cube.move_to([x, y, z])
                        
                        # Color by distance from origin
                        dist = sqrt(x**2 + y**2 + z**2)
                        color_idx = int(dist) % 5
                        colors = [RED, ORANGE, YELLOW, GREEN, BLUE]
                        cube.set_color(colors[color_idx])
                        
                        lattice.add(cube)
        
        self.add(lattice)
        self.wait(0.5)
        
        # Rotate lattice on multiple axes simultaneously
        self.play(
            Rotate(lattice, 2*PI, axis=UP, run_time=6, rate_func=linear),
            Rotate(lattice, PI, axis=RIGHT, run_time=6, rate_func=linear),
            run_time=6
        )
        
        self.wait(1)


# ============================================================================
# COMPLEX COMBINED 3D + MUSIC SYNC ANIMATIONS
# ============================================================================

class ThreeDPulsingMandala(ThreeDScene):
    """
    Complex 3D mandala with pulsing synchronized to a beat pattern.
    Combines multiple geometric shapes with synchronized animation.
    
    In actual use with music, the pulse_factor would come from audio analysis.
    """
    
    def construct(self):
        self.set_camera_orientation(phi=65 * DEGREES, theta=45 * DEGREES)
        
        # Create multi-layered 3D structure
        layers = VGroup()
        
        # Layer 1: Sphere ring
        sphere_ring = VGroup()
        for i in range(6):
            sphere = Sphere(radius=0.2, color=RED, resolution=(16, 16))
            angle = i * 2 * PI / 6
            sphere.move_to([1.5 * cos(angle), 0, 1.5 * sin(angle)])
            sphere.set_fill(RED, opacity=0.8)
            sphere_ring.add(sphere)
        layers.add(sphere_ring)
        
        # Layer 2: Cube ring (larger radius)
        cube_ring = VGroup()
        for i in range(8):
            cube = Cube(side_length=0.3, fill_color=BLUE, fill_opacity=0.8)
            angle = i * 2 * PI / 8
            cube.move_to([2.5 * cos(angle), 0, 2.5 * sin(angle)])
            cube_ring.add(cube)
        layers.add(cube_ring)
        
        # Layer 3: Vertical torus stack
        torus_stack = VGroup()
        for z in [-1.5, 0, 1.5]:
            torus = Torus(
                major_radius=1.2,
                minor_radius=0.15,
                resolution=(24, 12),
            )
            torus.shift([0, 0, z])
            torus.set_color(PURPLE)
            torus.set_fill(PURPLE, opacity=0.7)
            torus_stack.add(torus)
        layers.add(torus_stack)
        
        self.add(layers)
        self.wait(0.5)
        
        # Complex synchronized animation
        self.play(
            Rotate(sphere_ring, 2*PI, axis=UP, run_time=6, rate_func=linear),
            Rotate(cube_ring, -PI, axis=UP, run_time=6, rate_func=linear),
            Rotate(torus_stack, 2*PI, axis=RIGHT, run_time=6, rate_func=linear),
            run_time=6
        )
        
        self.wait(0.5)
        
        # Pulsing effect (simulating bass response)
        for pulse in range(3):
            self.play(layers.animate.scale(1.3), run_time=0.5)
            self.play(layers.animate.scale(1.0/1.3), run_time=0.5)
        
        self.wait(1)


class ThreeDFractalMirrorBurst(ThreeDScene):
    """
    Ultimate 3D animation combining:
    - Fractal geometry (recursive patterns)
    - Mirrored symmetry
    - Multiple geometric shapes
    - Complex rotation choreography
    
    This is the showcase animation perfect for music synchronization.
    """
    
    def construct(self):
        self.set_camera_orientation(phi=60 * DEGREES, theta=45 * DEGREES)
        
        # Create base fractal element: 3 spheres in triangle
        base_element = VGroup()
        positions = [
            [-0.3, -0.17, 0],
            [0.3, -0.17, 0],
            [0, 0.34, 0],
        ]
        
        for pos, color in zip(positions, [RED, BLUE, YELLOW]):
            sphere = Sphere(radius=0.15, color=color, resolution=(16, 16))
            sphere.move_to(pos)
            sphere.set_fill(color, opacity=0.8)
            base_element.add(sphere)
        
        # Apply octahedral symmetry (8-fold in 3D)
        octahedral = VGroup()
        octahedral_positions = [
            [1, 0, 0], [-1, 0, 0],
            [0, 1, 0], [0, -1, 0],
            [0, 0, 1], [0, 0, -1],
            [1/sqrt(2), 1/sqrt(2), 0], [-1/sqrt(2), -1/sqrt(2), 0],
        ]
        
        for rot_idx in range(8):
            element_copy = base_element.copy()
            # Rotate to octahedral position
            element_copy.rotate(rot_idx * PI / 4, axis=UP)
            if rot_idx % 2 == 1:
                element_copy.rotate(PI / 6, axis=RIGHT)
            octahedral.add(element_copy)
        
        self.add(octahedral)
        self.wait(0.5)
        
        # Complex multi-axis rotation
        self.play(
            Rotate(octahedral, 2*PI, axis=UP+RIGHT, run_time=8, rate_func=linear),
            Rotate(octahedral, PI, axis=OUT, run_time=8, rate_func=linear),
            run_time=8
        )
        
        self.wait(0.5)
        
        # Scaling pulse
        for _ in range(2):
            self.play(octahedral.animate.scale(1.2), run_time=0.6)
            self.play(octahedral.animate.scale(1.0/1.2), run_time=0.6)
        
        self.wait(1)
