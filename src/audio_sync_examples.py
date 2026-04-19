"""
Audio-Synced 3D Grid Animation — ReactiveGeometry
--------------------------------------------------
The translucent sphere breathes with the cubes. 
Cubes transition between a global 'contracted' color and an 'expanded' color
based on their individual breath phase. These two global colors randomize 
on every bass hit/beat, creating a cohesive, rolling two-tone mass.

Run via render.sh:
    ./render.sh ~/Music/song.mp3 ReactiveGeometry ql
"""

from manim import *
import numpy as np
from math import pi
import warnings
import os
import sys
import random

warnings.filterwarnings('ignore')


# ============================================================================
# AUDIO FILE CONFIGURATION
# ============================================================================

def get_audio_file_path():
    env_path = os.environ.get("AUDIO_FILE")
    if env_path:
        return env_path
    audio_extensions = ('.wav', '.mp3', '.m4a', '.flac', '.aiff', '.ogg')
    for arg in sys.argv:
        if arg.lower().endswith(audio_extensions):
            return arg
    return "music.wav"

def get_duration_override():
    if '--duration' in sys.argv:
        idx = sys.argv.index('--duration')
        if idx + 1 < len(sys.argv):
            try:
                return float(sys.argv[idx + 1])
            except ValueError:
                pass
    return None

AUDIO_FILE = get_audio_file_path()
DURATION_OVERRIDE = get_duration_override()

try:
    from audio_sync import AudioAnalyzer
    AUDIO_AVAILABLE = True
except ImportError:
    AUDIO_AVAILABLE = False
    print("Warning: audio_sync not found. Install librosa: pip install librosa scipy")


# ============================================================================
# COLOR HELPERS
# ============================================================================

def hex_to_rgb(hex_color):
    """Convert '#RRGGBB' to (r, g, b) floats in [0, 1]."""
    h = hex_color.lstrip('#')
    return tuple(int(h[i:i+2], 16) / 255.0 for i in (0, 2, 4))

def rgb_to_hex(r, g, b):
    """Convert (r, g, b) floats in [0, 1] to '#RRGGBB'."""
    return '#{:02X}{:02X}{:02X}'.format(
        int(min(1.0, r) * 255),
        int(min(1.0, g) * 255),
        int(min(1.0, b) * 255),
    )

def blend_colors(hex1, hex2, t):
    """
    Interpolate from hex1 to hex2 by factor t in [0, 1].
    t=0 → hex1, t=1 → hex2.
    Uses a subtle gamma-correction for smoother, perceptual brightness blends.
    """
    r1, g1, b1 = hex_to_rgb(hex1)
    r2, g2, b2 = hex_to_rgb(hex2)
    
    # Simple perceptual blend
    t2 = t ** 0.8 
    
    return rgb_to_hex(r1 + (r2 - r1) * t2,
                      g1 + (g2 - g1) * t2,
                      b1 + (b2 - b1) * t2)


# ============================================================================
# REACTIVE GEOMETRY
# ============================================================================

class ReactiveGeometry(ThreeDScene):
    """
    The sphere is a living membrane that breathes with the cubes.
    
    Cubes:
      - Staggered sinusoidal expansion (rolling wave across grid)
      - Interpolate smoothly between a global 'contracted' and 'expanded' color.
      - Global colors swap out on bass hits.
    """

    # ── Grid ─────────────────────────────────────────────────────────────────
    GRID_X    = 5
    GRID_Y    = 5
    GRID_Z    = 4
    SPACING   = 1.6
    CUBE_SIZE = 0.38

    # ── Per-cube rotation ─────────────────────────────────────────────────────
    SPEED_MIN      = 0.10
    SPEED_MAX      = 0.45
    ROLL_SPEED_MIN = 0.30
    ROLL_SPEED_MAX = 1.20

    # ── Global mass rotation ──────────────────────────────────────────────────
    GLOBAL_SPEED_MIN      = 0.05
    GLOBAL_SPEED_MAX      = 0.18
    GLOBAL_ROLL_SPEED_MIN = 0.15
    GLOBAL_ROLL_SPEED_MAX = 0.55

    # ── Sphere ────────────────────────────────────────────────────────────────
    SPHERE_COLOR          = "#00D9FF"
    SPHERE_FILL_OPACITY   = 0.05    
    SPHERE_STROKE_OPACITY = 0.28    
    SPHERE_STROKE_WIDTH   = 0.7
    SPHERE_ROTATION_SPEED = 0.06    

    # ── Sphere ripple on bass hit ─────────────────────────────────────────────
    RIPPLE_OPACITY = 0.85
    RIPPLE_WIDTH   = 2.8
    RIPPLE_DECAY   = 7.0    

    # ── Breathing ────────────────────────────────────────────────────────────
    TRACK_BPM       = 150.0   # ← set to your track's BPM
    BEATS_PER_CYCLE = 4       
    EXPAND_DISTANCE = 2.4     
    PHASE_STAGGER   = pi * 0.7

    # ── Cube Opacity ─────────────────────────────────────────────────────────
    OPACITY_REST    = 0.92
    OPACITY_PEAK    = 1.00

    # ── Zoom ─────────────────────────────────────────────────────────────────
    ZOOM_FAR   = 0.32
    ZOOM_CLOSE = 0.68
    ZOOM_BEAT  = 0.10
    ZOOM_DECAY = 3.5

    # ── Bass hit detection ────────────────────────────────────────────────────
    HIT_THRESHOLD = 0.45
    ROLL_COOLDOWN = 0.20

    # ── Color palette ─────────────────────────────────────────────────────────
    COLORS = [
        "#FF006E", "#00D9FF", "#BF5FFF", "#FB5607",
        "#8338EC", "#3A86FF", "#06FFA5", "#FF1744",
        "#AEEA00", "#F50057", "#00E5FF", "#FF9100",
    ]

    # ─────────────────────────────────────────────────────────────────────────

    def construct(self):
        self.camera.background_color = "#030008"

        half_x = (self.GRID_X - 1) * self.SPACING / 2.0
        half_y = (self.GRID_Y - 1) * self.SPACING / 2.0
        half_z = (self.GRID_Z - 1) * self.SPACING / 2.0
        self.sphere_radius_rest = float(
            np.sqrt(half_x**2 + half_y**2 + half_z**2) + self.CUBE_SIZE * 0.7
        )
        self.sphere_radius_max = self.sphere_radius_rest + self.EXPAND_DISTANCE
        self.breath_omega = (2.0 * pi * self.TRACK_BPM / 60.0) / self.BEATS_PER_CYCLE

        self._build_environment()
        cube_grid, meta_list = self._build_grid()
        sphere = self._build_sphere()

        mass = VGroup(cube_grid)
        self.add(mass)
        self.add(sphere)   

        audio_analyzer = None
        duration = 8.0

        if AUDIO_AVAILABLE:
            try:
                audio_analyzer = AudioAnalyzer(AUDIO_FILE)
                duration = DURATION_OVERRIDE or audio_analyzer.duration
            except Exception as exc:
                print(f"✗ Audio load error: {exc}")

        waypoints = self._build_camera_path(duration)
        phi0, theta0 = waypoints[0]
        self.set_camera_orientation(phi=phi0, theta=theta0)
        self.camera.set_zoom(self.ZOOM_FAR + (self.ZOOM_CLOSE - self.ZOOM_FAR) * 0.3)

        self.wait(0.3)
        self._run(mass, cube_grid, meta_list, sphere,
                  audio_analyzer, duration, waypoints)
        self.wait(0.3)

    # ── Sphere ────────────────────────────────────────────────────────────────

    def _build_sphere(self):
        s = Sphere(radius=self.sphere_radius_rest, resolution=(36, 36))
        s.set_fill(self.SPHERE_COLOR, opacity=self.SPHERE_FILL_OPACITY)
        s.set_stroke(self.SPHERE_COLOR,
                     width=self.SPHERE_STROKE_WIDTH,
                     opacity=self.SPHERE_STROKE_OPACITY)
        return s

    def _resize_sphere(self, sphere, new_radius, current_radius_ref):
        if abs(new_radius - current_radius_ref[0]) > 1e-5:
            scale_factor = new_radius / current_radius_ref[0]
            sphere.scale(scale_factor, about_point=ORIGIN)
            current_radius_ref[0] = new_radius

    # ── Environment ───────────────────────────────────────────────────────────

    def _build_environment(self):
        rng = np.random.default_rng(seed=7)
        stars = VGroup()
        for _ in range(300):
            dot = Dot(radius=rng.uniform(0.007, 0.025))
            dot.set_color(WHITE)
            dot.set_opacity(rng.uniform(0.10, 0.50))
            dot.move_to([rng.uniform(-20, 20),
                         rng.uniform(-14, 14),
                         rng.uniform(-16, -4)])
            stars.add(dot)
        self.add(stars)

    # ── Grid ──────────────────────────────────────────────────────────────────

    def _build_grid(self):
        cube_group = VGroup()
        meta_list  = []

        nx, ny, nz = self.GRID_X, self.GRID_Y, self.GRID_Z
        ox = -(nx - 1) * self.SPACING / 2.0
        oy = -(ny - 1) * self.SPACING / 2.0
        oz = -(nz - 1) * self.SPACING / 2.0
        rng = np.random.default_rng(seed=42)
        n_cubes = nx * ny * nz

        for ix in range(nx):
            for iy in range(ny):
                for iz in range(nz):
                    # Initial color doesn't strictly matter now as it gets overwritten, but we set a default
                    color = self.COLORS[0]
                    cube = Cube(
                        side_length=self.CUBE_SIZE,
                        fill_color=color,
                        fill_opacity=self.OPACITY_REST,
                        stroke_width=0.4,
                        stroke_color=WHITE,
                        stroke_opacity=0.12,
                    )
                    home = np.array([ox + ix * self.SPACING,
                                     oy + iy * self.SPACING,
                                     oz + iz * self.SPACING])
                    cube.move_to(home)

                    dist = np.linalg.norm(home)
                    outward = home / dist if dist > 1e-4 else self._random_axis(rng)

                    cube_idx     = ix * ny * nz + iy * nz + iz
                    phase_offset = (cube_idx / n_cubes) * self.PHASE_STAGGER

                    meta = {
                        'home':          home.copy(),
                        'outward':       outward,
                        'current_pos':   home.copy(),
                        'axis':          self._random_axis(rng),
                        'speed':         float(rng.uniform(self.SPEED_MIN, self.SPEED_MAX))
                                         * int(rng.choice([-1, 1])),
                        'last_roll_t':   -999.0,
                        'phase_offset':  phase_offset,
                        'home_dist':     float(dist),
                    }
                    cube_group.add(cube)
                    meta_list.append(meta)

        return cube_group, meta_list

    # ── Helpers ───────────────────────────────────────────────────────────────

    @staticmethod
    def _random_axis(rng=None):
        v = (np.array([random.gauss(0, 1) for _ in range(3)])
             if rng is None else rng.standard_normal(3))
        n = np.linalg.norm(v)
        return v / n if n > 1e-6 else np.array([0.0, 1.0, 0.0])

    def _dice_roll(self, meta, t):
        if t - meta['last_roll_t'] < self.ROLL_COOLDOWN:
            return
        meta['axis']        = self._random_axis()
        meta['speed']       = (random.uniform(self.ROLL_SPEED_MIN, self.ROLL_SPEED_MAX)
                                * random.choice([-1, 1]))
        meta['last_roll_t'] = t

    # ── Camera ────────────────────────────────────────────────────────────────

    def _build_camera_path(self, duration):
        n = max(4, int(duration / 5))
        waypoints, phi_deg, theta_deg = [], 62.0, 38.0
        for i in range(n):
            p = i / max(n - 1, 1)
            phi_deg   = phi_deg   * 0.6 + (50.0 + 25.0 * np.sin(p * pi * 1.3)) * 0.4
            theta_deg = theta_deg * 0.6 + (30.0 + p * 150.0)                    * 0.4
            waypoints.append((phi_deg * DEGREES, theta_deg * DEGREES))
        return waypoints

    def _apply_camera(self, waypoints, t, duration, zoom_extra):
        if len(waypoints) >= 2:
            prog = min(t / duration, 1.0)
            fi   = prog * (len(waypoints) - 1)
            lo, hi = int(fi), min(int(fi) + 1, len(waypoints) - 1)
            frac = fi - lo
            phi_lo, theta_lo = waypoints[lo]
            phi_hi, theta_hi = waypoints[hi]
            self.camera.set_phi(phi_lo  + frac * (phi_hi  - phi_lo))
            self.camera.set_theta(theta_lo + frac * (theta_hi - theta_lo))
        prog = min(t / duration, 1.0)
        self.camera.set_zoom(
            self.ZOOM_FAR + (self.ZOOM_CLOSE - self.ZOOM_FAR) * np.sin(prog * pi)
            + zoom_extra
        )

    # ── Main animation engine ─────────────────────────────────────────────────

    def _run(self, mass, cube_grid, meta_list, sphere,
             analyzer, duration, waypoints):

        # Initial global colors
        c1, c2 = random.sample(self.COLORS, 2)
        
        global_state = {
            'axis':             self._random_axis(),
            'speed':            random.uniform(self.GLOBAL_SPEED_MIN, self.GLOBAL_SPEED_MAX) * random.choice([-1, 1]),
            'last_roll_t':      -999.0,
            'color_contracted': c1,
            'color_expanded':   c2
        }
        
        sphere_axis  = self._random_axis()
        sphere_r_ref = [self.sphere_radius_rest]   

        ripple = {
            'opacity': self.SPHERE_STROKE_OPACITY,
            'width':   self.SPHERE_STROKE_WIDTH,
        }
        state = {
            'elapsed':     0.0,
            'prev_signal': 0.0,
            'zoom_extra':  0.0,
        }

        def updater(mobject, dt):
            state['elapsed'] += dt
            t = state['elapsed']
            if t > duration:
                return

            if analyzer:
                signal = min(1.0,
                             analyzer.get_onset_at_time(t) * 0.65
                             + analyzer.get_bass_at_time(t) * 0.45)
            else:
                signal = max(0.0, np.sin(2 * pi * 2.0 * t))

            is_hit = (signal >= self.HIT_THRESHOLD
                      and state['prev_signal'] < self.HIT_THRESHOLD)
            state['prev_signal'] = signal

            # ── Bass hit ────────────────────────────────────────────────────
            if is_hit:
                if t - global_state['last_roll_t'] >= self.ROLL_COOLDOWN:
                    global_state['axis']  = self._random_axis()
                    global_state['speed'] = (
                        random.uniform(self.GLOBAL_ROLL_SPEED_MIN,
                                       self.GLOBAL_ROLL_SPEED_MAX)
                        * random.choice([-1, 1]))
                    global_state['last_roll_t'] = t
                    
                    # Randomize the two global mass colors on beat
                    new_contracted, new_expanded = random.sample(self.COLORS, 2)
                    global_state['color_contracted'] = new_contracted
                    global_state['color_expanded'] = new_expanded

                state['zoom_extra'] = min(state['zoom_extra'] + self.ZOOM_BEAT,
                                          self.ZOOM_BEAT)
                ripple['opacity'] = self.RIPPLE_OPACITY
                ripple['width']   = self.RIPPLE_WIDTH

            ripple['opacity'] = max(self.SPHERE_STROKE_OPACITY,
                                    ripple['opacity'] - self.RIPPLE_DECAY * dt)
            ripple['width']   = max(self.SPHERE_STROKE_WIDTH,
                                    ripple['width']   - self.RIPPLE_DECAY * dt)

            state['zoom_extra'] = max(0.0, state['zoom_extra'] - self.ZOOM_DECAY * dt)

            mass.rotate(global_state['speed'] * dt,
                        axis=global_state['axis'],
                        about_point=ORIGIN)

            sphere.rotate(self.SPHERE_ROTATION_SPEED * dt,
                          axis=sphere_axis,
                          about_point=ORIGIN)

            max_reach = self.sphere_radius_rest

            for i, cube in enumerate(cube_grid):
                meta = meta_list[i]

                if is_hit:
                    # Reroll the individual spin axes on beat, but colors are handled globally now
                    self._dice_roll(meta, t)

                # Staggered breathing
                phase         = self.breath_omega * t - meta['phase_offset']
                breath_norm   = (1.0 - np.cos(phase)) / 2.0        # 0–1
                breath_offset = self.EXPAND_DISTANCE * breath_norm

                target_pos = meta['home'] + meta['outward'] * breath_offset
                cube.shift(target_pos - meta['current_pos'])
                meta['current_pos'] = target_pos.copy()

                reach = meta['home_dist'] + breath_offset
                if reach > max_reach:
                    max_reach = reach

                cube.rotate(meta['speed'] * dt,
                            axis=meta['axis'],
                            about_point=cube.get_center())

                # ── Two-Tone Interpolation ───────────────────────────────────
                # Calculate display color bridging between the global contracted/expanded states
                display_color = blend_colors(global_state['color_contracted'],
                                             global_state['color_expanded'], 
                                             breath_norm)
                
                opacity = (self.OPACITY_REST
                             + (self.OPACITY_PEAK - self.OPACITY_REST) * breath_norm)
                cube.set_fill(display_color, opacity=opacity)

                stroke_opacity = 0.12 + 0.35 * breath_norm
                cube.set_stroke(display_color, width=0.4, opacity=stroke_opacity)

            target_r = max_reach + self.CUBE_SIZE * 0.5
            self._resize_sphere(sphere, target_r, sphere_r_ref)

            sphere.set_stroke(self.SPHERE_COLOR,
                               width=ripple['width'],
                               opacity=ripple['opacity'])

            self._apply_camera(waypoints, t, duration, state['zoom_extra'])

        mass.add_updater(updater)
        self.wait(duration)
        mass.remove_updater(updater)