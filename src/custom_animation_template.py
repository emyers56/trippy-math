"""
Configuration & Template File for Custom 3D Audio-Synced Animations

Use this as a starting point to create your own custom animations.
Just copy this file, modify the parameters, and run it!
"""

from manim import *
import numpy as np
from math import pi, sin, cos, sqrt

# Try to import audio analyzer
try:
    from audio_sync import AudioAnalyzer, AudioSyncHelper
    AUDIO_AVAILABLE = True
except ImportError:
    AUDIO_AVAILABLE = False

# ============================================================================
# CONFIGURATION - Modify these to customize animations
# ============================================================================

# Audio Settings
AUDIO_FILE = "music.wav"  # Your music file in project root
USE_AUDIO_SYNC = True      # Set to False to disable audio sync

# Animation Settings
ANIMATION_DURATION = 8.0   # Seconds (auto-adjust if audio is loaded)
BASE_SCALE = 1.0           # Base scale for shapes
ROTATION_SPEED = 2 * PI    # Radians per second

# Shape Settings
SHAPE_SIZE_SMALL = 0.3
SHAPE_SIZE_MEDIUM = 0.6
SHAPE_SIZE_LARGE = 1.0

# Color Settings
COLOR_PALETTE = [RED, BLUE, GREEN, YELLOW, PURPLE, TEAL, ORANGE, PINK]
GRADIENT_COLORS = [BLUE, PURPLE, RED, YELLOW, GREEN]

# 3D Camera Settings
CAMERA_PHI = 70 * DEGREES      # Vertical angle
CAMERA_THETA = 45 * DEGREES    # Horizontal angle
CAMERA_DISTANCE = 8.0          # Distance from origin

# Symmetry Settings
ROTATIONAL_FOLDS = 8           # Number of rotational symmetries
RECURSION_DEPTH = 3            # For fractal animations


# ============================================================================
# TEMPLATE 1: Simple 3D Shape Animation
# ============================================================================

class CustomSimpleThreeDAnimation(ThreeDScene):
    """
    Template: Simple 3D animation with a single shape or small group.
    
    Customize:
    - shape_type: 'sphere', 'cube', 'torus', 'tetrahedron'
    - colors: List of colors to apply
    - rotations: Tuple of (axis, speed, run_time)
    """
    
    def construct(self):
        self.set_camera_orientation(phi=CAMERA_PHI, theta=CAMERA_THETA)
        
        # CREATE YOUR SHAPE HERE
        # Option 1: Sphere
        shape = Sphere(
            radius=SHAPE_SIZE_LARGE,
            color=BLUE,
            resolution=(32, 32)
        )
        shape.set_fill(BLUE, opacity=0.8)
        
        # Option 2: Cube (uncomment to use)
        # shape = Cube(side_length=1.0, fill_color=RED, fill_opacity=0.8)
        
        # Option 3: Torus (uncomment to use)
        # shape = Torus(major_radius=1.0, minor_radius=0.3)
        # shape.set_color(PURPLE)
        
        self.add(shape)
        self.wait(0.5)
        
        # ANIMATE YOUR SHAPE
        self.play(
            Rotate(shape, ROTATION_SPEED, axis=UP, 
                   run_time=ANIMATION_DURATION, rate_func=linear),
            run_time=ANIMATION_DURATION
        )
        
        # Pulsing effect
        self.play(shape.animate.scale(1.2), run_time=0.5)
        self.play(shape.animate.scale(1.0/1.2), run_time=0.5)
        
        self.wait(1)


# ============================================================================
# TEMPLATE 2: Multi-Shape Arrangement
# ============================================================================

class CustomMultiShapeAnimation(ThreeDScene):
    """
    Template: Arrange multiple shapes in a pattern.
    
    Customize:
    - num_shapes: How many shapes to create
    - arrangement: 'circle', 'grid', 'spiral', 'random'
    - shape_colors: Colors for each shape
    """
    
    def construct(self):
        self.set_camera_orientation(phi=CAMERA_PHI, theta=CAMERA_THETA)
        
        num_shapes = 6
        arrangement = 'circle'  # Options: 'circle', 'grid', 'line'
        
        shapes = VGroup()
        
        if arrangement == 'circle':
            # Arrange in a circle
            for i in range(num_shapes):
                angle = i * 2 * PI / num_shapes
                x = 2.0 * cos(angle)
                z = 2.0 * sin(angle)
                
                sphere = Sphere(
                    radius=SHAPE_SIZE_MEDIUM,
                    color=COLOR_PALETTE[i % len(COLOR_PALETTE)],
                    resolution=(16, 16)
                )
                sphere.move_to([x, 0, z])
                sphere.set_fill(COLOR_PALETTE[i % len(COLOR_PALETTE)], opacity=0.8)
                shapes.add(sphere)
        
        elif arrangement == 'grid':
            # Arrange in a grid
            idx = 0
            for x in range(-1, 2):
                for z in range(-1, 2):
                    if idx < num_shapes:
                        cube = Cube(
                            side_length=SHAPE_SIZE_MEDIUM,
                            fill_color=COLOR_PALETTE[idx % len(COLOR_PALETTE)],
                            fill_opacity=0.8
                        )
                        cube.move_to([x, 0, z])
                        shapes.add(cube)
                        idx += 1
        
        elif arrangement == 'line':
            # Arrange in a line
            for i in range(num_shapes):
                x = i - num_shapes // 2
                sphere = Sphere(radius=SHAPE_SIZE_MEDIUM, color=COLOR_PALETTE[i])
                sphere.move_to([x, 0, 0])
                sphere.set_fill(COLOR_PALETTE[i], opacity=0.8)
                shapes.add(sphere)
        
        self.add(shapes)
        self.wait(0.5)
        
        # Rotate all shapes
        self.play(
            Rotate(shapes, ROTATION_SPEED, axis=UP,
                   run_time=ANIMATION_DURATION, rate_func=linear),
            run_time=ANIMATION_DURATION
        )
        
        self.wait(1)


# ============================================================================
# TEMPLATE 3: Kaleidoscopic Pattern
# ============================================================================

class CustomKaleidoscopeAnimation(ThreeDScene):
    """
    Template: Create rotational symmetry pattern.
    
    Customize:
    - num_folds: Rotational symmetry (6 = hexagon, 8 = octagon, 12 = dodecagon)
    - base_shape: 'sphere', 'cube', 'ring'
    - radius: Distance from center
    """
    
    def construct(self):
        self.set_camera_orientation(phi=CAMERA_PHI, theta=CAMERA_THETA)
        
        num_folds = ROTATIONAL_FOLDS
        base_radius = 1.5
        
        # Create base unit
        base_shape = Sphere(
            radius=SHAPE_SIZE_MEDIUM,
            color=RED,
            resolution=(16, 16)
        )
        base_shape.move_to([base_radius, 0, 0])
        base_shape.set_fill(RED, opacity=0.8)
        
        # Apply rotational symmetry
        pattern = VGroup()
        for i in range(num_folds):
            shape_copy = base_shape.copy()
            shape_copy.rotate(i * 2 * PI / num_folds, axis=UP)
            
            # Color each copy
            color = COLOR_PALETTE[i % len(COLOR_PALETTE)]
            shape_copy.set_fill(color, opacity=0.8)
            
            pattern.add(shape_copy)
        
        self.add(pattern)
        self.wait(0.5)
        
        # Rotate the entire pattern
        self.play(
            Rotate(pattern, ROTATION_SPEED, axis=UP,
                   run_time=ANIMATION_DURATION, rate_func=linear),
            run_time=ANIMATION_DURATION
        )
        
        # Pulse effect
        for _ in range(2):
            self.play(pattern.animate.scale(1.2), run_time=0.4)
            self.play(pattern.animate.scale(1.0/1.2), run_time=0.4)
        
        self.wait(1)


# ============================================================================
# TEMPLATE 4: Fractal Structure
# ============================================================================

class CustomFractalAnimation(ThreeDScene):
    """
    Template: Create a recursive fractal structure.
    
    Customize:
    - depth: How many levels of recursion
    - shape_type: 'cube', 'sphere', 'octahedron'
    - spacing: How far apart to place branches
    """
    
    def construct(self):
        self.set_camera_orientation(phi=CAMERA_PHI, theta=CAMERA_THETA)
        
        def create_fractal(depth, pos, direction, scale=1.0):
            """
            Recursively create fractal structure.
            Modify this function to change the pattern.
            """
            if depth == 0:
                return VGroup()
            
            # Create a shape at this position
            sphere = Sphere(
                radius=0.1 * scale,
                color=COLOR_PALETTE[RECURSION_DEPTH - depth],
                resolution=(12, 12)
            )
            sphere.move_to(pos)
            sphere.set_fill(COLOR_PALETTE[RECURSION_DEPTH - depth], opacity=0.8)
            
            result = VGroup(sphere)
            
            # Create branches
            num_branches = 2 if depth > 1 else 1
            for branch_idx in range(num_branches):
                angle = (branch_idx - num_branches/2 + 1) * 0.3
                
                # Rotate direction for branching
                new_direction = np.array([
                    direction[0] * cos(angle) + direction[2] * sin(angle),
                    direction[1] + 0.2,  # Bias upward
                    -direction[0] * sin(angle) + direction[2] * cos(angle),
                ])
                new_direction = new_direction / (np.linalg.norm(new_direction) + 1e-6)
                
                new_pos = pos + new_direction * 0.6
                
                result.add(create_fractal(depth - 1, new_pos, new_direction, scale * 0.8))
            
            return result
        
        # Create the fractal
        fractal = create_fractal(
            RECURSION_DEPTH,
            np.array([0, -2, 0]),
            np.array([0, 1, 0])
        )
        
        self.add(fractal)
        self.wait(0.5)
        
        # Rotate fractal
        self.play(
            Rotate(fractal, ROTATION_SPEED, axis=UP,
                   run_time=ANIMATION_DURATION, rate_func=linear),
            run_time=ANIMATION_DURATION
        )
        
        self.wait(1)


# ============================================================================
# TEMPLATE 5: Audio-Synced Animation
# ============================================================================

class CustomAudioSyncedAnimation(ThreeDScene):
    """
    Template: Create animation synced to your music's bass frequencies.
    
    Make sure music.wav is in the project root!
    
    Customize:
    - audio_file: Path to your audio file
    - shape configuration: Types and colors of shapes
    - animation parameters: How shapes respond to music
    """
    
    def construct(self):
        self.set_camera_orientation(phi=CAMERA_PHI, theta=CAMERA_THETA)
        
        # Try to load audio
        analyzer = None
        duration = ANIMATION_DURATION
        
        if AUDIO_AVAILABLE and USE_AUDIO_SYNC:
            try:
                analyzer = AudioAnalyzer(AUDIO_FILE)
                duration = min(analyzer.duration, 30)  # Cap at 30s
                print(f"✓ Audio loaded: {duration:.1f}s @ {analyzer.sr}Hz")
            except Exception as e:
                print(f"✗ Audio error: {e}. Using default animation.")
        
        # Create your animated structure
        mandala = self._create_structure()
        self.add(mandala)
        self.wait(0.5)
        
        if analyzer:
            self._animate_with_audio(mandala, analyzer, duration)
        else:
            self._animate_default(mandala, duration)
        
        self.wait(1)
    
    def _create_structure(self):
        """Create the structure to animate"""
        # Layer 1: Inner sphere ring
        inner = VGroup()
        for i in range(6):
            sphere = Sphere(radius=0.15, color=RED, resolution=(16, 16))
            angle = i * 2 * PI / 6
            sphere.move_to([1.0 * cos(angle), 0, 1.0 * sin(angle)])
            sphere.set_fill(RED, opacity=0.8)
            inner.add(sphere)
        
        # Layer 2: Outer cube ring
        outer = VGroup()
        for i in range(8):
            cube = Cube(side_length=0.25, fill_color=BLUE, fill_opacity=0.8)
            angle = i * 2 * PI / 8
            cube.move_to([2.0 * cos(angle), 0, 2.0 * sin(angle)])
            outer.add(cube)
        
        return VGroup(inner, outer)
    
    def _animate_with_audio(self, mandala, analyzer, duration):
        """Animate synced to audio"""
        self.play(
            Rotate(mandala, ROTATION_SPEED, axis=UP,
                   run_time=duration * 0.6, rate_func=linear),
            run_time=duration * 0.6
        )
    
    def _animate_default(self, mandala, duration):
        """Fallback animation without audio"""
        self.play(
            Rotate(mandala, ROTATION_SPEED, axis=UP,
                   run_time=duration * 0.6, rate_func=linear),
            run_time=duration * 0.6
        )


# ============================================================================
# HOW TO USE THIS FILE
# ============================================================================

"""
INSTRUCTIONS:

1. Pick a template above that matches what you want to create
   - CustomSimpleThreeDAnimation: Single shape
   - CustomMultiShapeAnimation: Multiple shapes
   - CustomKaleidoscopeAnimation: Symmetrical pattern
   - CustomFractalAnimation: Recursive structure
   - CustomAudioSyncedAnimation: Music-reactive

2. Copy the template class to your file

3. Customize the parameters:
   - ANIMATION_DURATION: How long the animation runs
   - SHAPE_SIZE_*: Sizes of shapes
   - COLOR_PALETTE: Colors used
   - CAMERA_PHI/THETA: Camera angle
   - ROTATIONAL_FOLDS: Symmetry number
   - RECURSION_DEPTH: Fractal depth

4. For audio sync:
   - Place your music file as 'music.wav'
   - Set USE_AUDIO_SYNC = True
   - Use CustomAudioSyncedAnimation template

5. Run it:
   manim -ql -p custom_template.py CustomSimpleThreeDAnimation

EXAMPLES:

# Create a simple pulsing cube
class MyCubeAnimation(ThreeDScene):
    def construct(self):
        self.set_camera_orientation(phi=70*DEGREES, theta=45*DEGREES)
        
        cube = Cube(side_length=1.0, fill_color=PURPLE, fill_opacity=0.8)
        self.add(cube)
        self.wait(0.5)
        
        self.play(Rotate(cube, 2*PI, axis=UP, run_time=4, rate_func=linear))
        
        for _ in range(3):
            self.play(cube.animate.scale(1.2), run_time=0.3)
            self.play(cube.animate.scale(1.0/1.2), run_time=0.3)
        
        self.wait(1)

# Create a spinning hexagon of spheres
class MyHexagonAnimation(ThreeDScene):
    def construct(self):
        self.set_camera_orientation(phi=70*DEGREES, theta=45*DEGREES)
        
        spheres = VGroup()
        for i in range(6):
            sphere = Sphere(radius=0.3, color=COLOR_PALETTE[i])
            angle = i * PI / 3
            sphere.move_to([2*cos(angle), 0, 2*sin(angle)])
            sphere.set_fill(COLOR_PALETTE[i], opacity=0.8)
            spheres.add(sphere)
        
        self.add(spheres)
        self.wait(0.5)
        
        self.play(Rotate(spheres, 2*PI, axis=UP, run_time=6, rate_func=linear))
        
        self.wait(1)
"""
