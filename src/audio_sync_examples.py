"""
Atmospheric 3D Grid Animation — ReactiveGeometry
--------------------------------------------------
- Refactored for a slow, ambient, continuous glide.
- Camera smoothly and constantly orbits the structure.
- Audio reactivity is softened to gentle color/ripple pulsing 
  rather than violent axis or speed rerolls.
- Cube edges remain bright white.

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

config.renderer = "cairo"


# ============================================================================
# AUDIO FILE CONFIGURATION
# ============================================================================

def get_audio_file_path():
    env_path = os.environ.get("AUDIO_FILE")
    if env_path:
        return env_path
    for arg in sys.argv:
        if any(arg.lower().endswith(e) for e in
               ('.wav', '.mp3', '.m4a', '.flac', '.aiff', '.ogg')):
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

AUDIO_FILE        = get_audio_file_path()
DURATION_OVERRIDE = get_duration_override()

try:
    from audio_sync import AudioAnalyzer
    AUDIO_AVAILABLE = True
except ImportError:
    AUDIO_AVAILABLE = False
    print("Warning: audio_sync not found.")


# ============================================================================
# HELPERS
# ============================================================================

def hex_to_rgb(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i+2], 16) / 255.0 for i in (0, 2, 4))

def rgb_to_hex(r, g, b):
    return '#{:02X}{:02X}{:02X}'.format(
        int(min(1.0, max(0.0, r)) * 255),
        int(min(1.0, max(0.0, g)) * 255),
        int(min(1.0, max(0.0, b)) * 255),
    )

def blend_colors(c1, c2, t):
    t = max(0.0, min(1.0, t))
    t = t * t * (3.0 - 2.0 * t)   # smoothstep
    r1, g1, b1 = hex_to_rgb(c1)
    r2, g2, b2 = hex_to_rgb(c2)
    return rgb_to_hex(r1+(r2-r1)*t, g1+(g2-g1)*t, b1+(b2-b1)*t)

def slow_sine(t, period, phase=0.0):
    """[0, 1] sine oscillating at the given period."""
    return (1.0 - np.cos(2.0 * pi * t / period + phase)) / 2.0

def lerp(a, b, t):
    return a + (b - a) * max(0.0, min(1.0, t))

def smoothstep(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3.0 - 2.0 * t)


# ============================================================================
# REACTIVE GEOMETRY (ATMOSPHERIC REFACTOR)
# ============================================================================

class ReactiveGeometry(ThreeDScene):

    # ── Grid ─────────────────────────────────────────────────────────────────
    GRID_X    = 5
    GRID_Y    = 5
    GRID_Z    = 4
    SPACING   = 1.8
    CUBE_SIZE = 0.42

    # ── Compact cube ──────────────────────────────────────────────────────────
    COMPACT_SPACING  = 0.44
    # Vastly elongated state machine for slow transitions
    COMPACT_FREE_DURATION = 35.0
    COMPACT_RAMP_DURATION = 12.0
    COMPACT_HOLD_DURATION =  8.0

    # ── Per-cube rotation ─────────────────────────────────────────────────────
    # Drastically slowed down for a gliding effect
    SPEED_MIN      = 0.01
    SPEED_MAX      = 0.05
    ROLL_SPEED_MIN = 0.02
    ROLL_SPEED_MAX = 0.06

    # ── Global mass rotation ──────────────────────────────────────────────────
    # Extremely slow, ambient drift
    GLOBAL_SPEED_BASE = 0.025
    
    # ── Sphere ────────────────────────────────────────────────────────────────
    SPHERE_COLOR          = "#00D9FF"
    SPHERE_FILL_OPACITY   = 0.04
    SPHERE_STROKE_OPACITY = 0.20
    SPHERE_STROKE_WIDTH   = 1.0
    RIPPLE_OPACITY        = 0.60
    RIPPLE_WIDTH          = 2.0
    RIPPLE_DECAY          = 2.0

    # ── Breathing ────────────────────────────────────────────────────────────
    # Lowered virtual BPM so the core breathing loop is majestic, not erratic
    TRACK_BPM       = 15.0
    BEATS_PER_CYCLE = 4
    EXPAND_DISTANCE = 3.2
    PHASE_STAGGER   = pi * 0.72

    # ── Cube appearance ───────────────────────────────────────────────────────
    CUBE_FILL_OPACITY = 0.82
    EDGE_COLOR        = "#FFFFFF"
    EDGE_WIDTH        = 3.5
    EDGE_OPACITY      = 0.90 

    # ── Camera ───────────────────────────────────────────────────────────────
    ZOOM_BASE        = 0.60
    # Disabled the violent beat punch
    ZOOM_BEAT        = 0.00
    ZOOM_DECAY       = 1.0

    # ── Bass hit detection ────────────────────────────────────────────────────
    # Retained for subtle pulse, but decoupled from speed/axis rerolls
    HIT_THRESHOLD = 0.55
    ROLL_COOLDOWN = 1.00

    # ── Color palette ─────────────────────────────────────────────────────────
    COLORS = [
        "#FF006E", "#00D9FF", "#BF5FFF", "#FB5607",
        "#8338EC", "#3A86FF", "#06FFA5", "#FF1744",
        "#AEEA00", "#F50057", "#00E5FF", "#FF9100",
    ]

    # ── Slow modulation periods ───────────────────────────────────────────────
    # Doubled/Tripled the periods to make background shifts imperceptibly slow
    MOD_ROTATION_PERIOD    = 35.0
    MOD_BREATH_PERIOD      = 45.0
    MOD_OPACITY_PERIOD     = 25.0
    MOD_SPHERE_ROT_PERIOD  = 60.0
    MOD_COLOR_BLEND_PERIOD = 30.0

    # ─────────────────────────────────────────────────────────────────────────

    def construct(self):
        self.camera.background_color = "#030008"

        hx = (self.GRID_X - 1) * self.SPACING / 2.0
        hy = (self.GRID_Y - 1) * self.SPACING / 2.0
        hz = (self.GRID_Z - 1) * self.SPACING / 2.0
        self.sphere_r_rest = float(
            np.sqrt(hx**2 + hy**2 + hz**2) + self.CUBE_SIZE * 0.9
        )

        self.breath_omega_base = (
            2.0 * pi * self.TRACK_BPM / 60.0
        ) / self.BEATS_PER_CYCLE

        self.compact_homes = self._compute_compact_homes()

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
                print(f"✓ Audio: {AUDIO_FILE}  ({duration:.1f}s)")
            except Exception as exc:
                print(f"✗ Audio load error: {exc}")

        # Start camera with a decent view
        self.set_camera_orientation(phi=65 * DEGREES, theta=45 * DEGREES)
        self.camera.set_zoom(self.ZOOM_BASE)

        self.wait(0.3)
        self._run(mass, cube_grid, meta_list, sphere,
                  audio_analyzer, duration)
        self.wait(0.3)

    # ── Compact homes ─────────────────────────────────────────────────────────

    def _compute_compact_homes(self):
        nx, ny, nz = self.GRID_X, self.GRID_Y, self.GRID_Z
        s  = self.COMPACT_SPACING
        ox = -(nx - 1) * s / 2.0
        oy = -(ny - 1) * s / 2.0
        oz = -(nz - 1) * s / 2.0
        out = []
        for ix in range(nx):
            for iy in range(ny):
                for iz in range(nz):
                    out.append(np.array([ox+ix*s, oy+iy*s, oz+iz*s]))
        return out

    # ── Compact state machine ─────────────────────────────────────────────────

    def _make_compact_machine(self):
        FREE  = 0
        RAMP_IN  = 1
        HOLD  = 2
        RAMP_OUT = 3

        state = {'phase': HOLD, 'phase_t': 0.0, 'last_t': 0.0}

        def compact_norm(t):
            dt = t - state['last_t']
            state['last_t'] = t
            state['phase_t'] += dt

            ph  = state['phase']
            pt  = state['phase_t']

            if ph == HOLD:
                if pt >= self.COMPACT_HOLD_DURATION:
                    state['phase']   = RAMP_OUT
                    state['phase_t'] = 0.0
                return 1.0

            elif ph == RAMP_OUT:
                frac = pt / self.COMPACT_RAMP_DURATION
                if frac >= 1.0:
                    state['phase']   = FREE
                    state['phase_t'] = 0.0
                    return 0.0
                return 1.0 - smoothstep(frac)

            elif ph == FREE:
                if pt >= self.COMPACT_FREE_DURATION:
                    state['phase']   = RAMP_IN
                    state['phase_t'] = 0.0
                return 0.0

            else:  # RAMP_IN
                frac = pt / self.COMPACT_RAMP_DURATION
                if frac >= 1.0:
                    state['phase']   = HOLD
                    state['phase_t'] = 0.0
                    return 1.0
                return smoothstep(frac)

        return compact_norm

    # ── Sphere ────────────────────────────────────────────────────────────────

    def _build_sphere(self):
        s = Sphere(radius=self.sphere_r_rest, resolution=(48, 48))
        s.set_fill(self.SPHERE_COLOR, opacity=self.SPHERE_FILL_OPACITY)
        s.set_stroke(self.SPHERE_COLOR,
                     width=self.SPHERE_STROKE_WIDTH,
                     opacity=self.SPHERE_STROKE_OPACITY)
        return s

    def _resize_sphere(self, sphere, new_r, r_ref):
        if abs(new_r - r_ref[0]) > 1e-5:
            sphere.scale(new_r / r_ref[0], about_point=ORIGIN)
            r_ref[0] = new_r

    # ── Environment ───────────────────────────────────────────────────────────

    def _build_environment(self):
        rng = np.random.default_rng(seed=7)
        stars = VGroup()
        for _ in range(350):
            dot = Dot(radius=rng.uniform(0.006, 0.022))
            dot.set_color(WHITE)
            dot.set_opacity(rng.uniform(0.08, 0.45))
            dot.move_to([rng.uniform(-22, 22),
                         rng.uniform(-15, 15),
                         rng.uniform(-18, -5)])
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
                    cube = Cube(
                        side_length=self.CUBE_SIZE,
                        fill_color=self.COLORS[0],
                        fill_opacity=self.CUBE_FILL_OPACITY,
                        stroke_width=0,
                        stroke_opacity=0,
                    )

                    for face in cube.family_members_with_points():
                        face.set_stroke(
                            color=self.EDGE_COLOR,
                            width=self.EDGE_WIDTH,
                            opacity=self.EDGE_OPACITY,
                        )

                    compact_pos = self.compact_homes[ix * ny * nz + iy * nz + iz]
                    cube.move_to(compact_pos)

                    free_home = np.array([
                        ox + ix * self.SPACING,
                        oy + iy * self.SPACING,
                        oz + iz * self.SPACING,
                    ])
                    dist = np.linalg.norm(free_home)
                    outward = free_home / dist if dist > 1e-4 else self._random_axis(rng)

                    cube_idx     = ix * ny * nz + iy * nz + iz
                    phase_offset = (cube_idx / n_cubes) * self.PHASE_STAGGER

                    meta = {
                        'free_home':    free_home.copy(),
                        'outward':      outward,
                        'current_pos':  compact_pos.copy(),
                        'axis':         self._random_axis(rng),
                        'speed':        float(rng.uniform(self.SPEED_MIN, self.SPEED_MAX))
                                        * int(rng.choice([-1, 1])),
                        'last_roll_t':  -999.0,
                        'phase_offset': phase_offset,
                    }
                    cube_group.add(cube)
                    meta_list.append(meta)

        print(f"✓ Grid: {nx}x{ny}x{nz} = {n_cubes} cubes")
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

    def _apply_camera(self, t, duration, zoom_extra, mod_zoom):
        """
        Refactored to be a slow, persistent, atmospheric pan around the geometry.
        """
        # Slow orbit: roughly 4 degrees per second
        theta = (45.0 + (t * 4.0)) * DEGREES 
        
        # Gentle nod up and down over a very long period
        phi = (65.0 + 15.0 * np.sin(t * pi / 40.0)) * DEGREES 
        
        # Subtle drift in and out
        zoom = self.ZOOM_BASE + 0.15 * mod_zoom + zoom_extra

        self.camera.set_phi(phi)
        self.camera.set_theta(theta)
        self.camera.set_zoom(max(0.15, zoom))

    # ── Main engine ───────────────────────────────────────────────────────────

    def _run(self, mass, cube_grid, meta_list, sphere,
             analyzer, duration):

        c1, c2 = random.sample(self.COLORS, 2)
        global_state = {
            'axis':             self._random_axis(),
            'speed':            self.GLOBAL_SPEED_BASE,
            'last_roll_t':      -999.0,
            'hit_count':        0,
            'color_contracted': c1,
            'color_expanded':   c2,
        }

        sphere_axis  = self._random_axis()
        sphere_r_ref = [self.sphere_r_rest]
        ripple = {
            'opacity': self.SPHERE_STROKE_OPACITY,
            'width':   self.SPHERE_STROKE_WIDTH,
        }
        state = {
            'elapsed':     0.0,
            'prev_signal': 0.0,
            'zoom_extra':  0.0,
        }

        compact_norm = self._make_compact_machine()

        def updater(mobject, dt):
            state['elapsed'] += dt
            t = state['elapsed']
            if t > duration:
                return

            # ── Slow modulation ───────────────────────────────────────────────
            mod_rotation   = slow_sine(t, self.MOD_ROTATION_PERIOD,   phase=0.0)
            mod_breath     = slow_sine(t, self.MOD_BREATH_PERIOD,      phase=1.1)
            mod_opacity    = slow_sine(t, self.MOD_OPACITY_PERIOD,     phase=0.7)
            mod_sphere_rot = slow_sine(t, self.MOD_SPHERE_ROT_PERIOD,  phase=3.1)
            mod_color_bias = slow_sine(t, self.MOD_COLOR_BLEND_PERIOD, phase=1.8)
            mod_zoom       = slow_sine(t, 25.0,                        phase=2.3)

            # Global speeds are much tighter and lower now
            global_speed_mod = lerp(0.01, 0.035, mod_rotation)
            breath_omega     = self.breath_omega_base * lerp(0.80, 1.20, mod_breath)
            fill_opacity     = lerp(0.55, 0.85, mod_opacity)
            sphere_rot_speed = lerp(0.01, 0.04, mod_sphere_rot)

            # ── Audio ─────────────────────────────────────────────────────────
            if analyzer:
                signal = min(1.0,
                             analyzer.get_onset_at_time(t) * 0.65
                             + analyzer.get_bass_at_time(t) * 0.45)
            else:
                signal = max(0.0, np.sin(2 * pi * 2.0 * t))

            is_hit = (signal >= self.HIT_THRESHOLD
                      and state['prev_signal'] < self.HIT_THRESHOLD)
            state['prev_signal'] = signal

            # ── Bass hit (Neutered for atmosphere) ────────────────────────────
            if is_hit and t - global_state['last_roll_t'] >= self.ROLL_COOLDOWN:
                global_state['hit_count']  += 1
                global_state['last_roll_t'] = t

                # Smoothly transition colors on hit instead of chaotic movement
                global_state['color_contracted'], global_state['color_expanded'] = \
                    random.sample(self.COLORS, 2)

                # Gentle ripple instead of a zoom punch
                ripple['opacity'] = self.RIPPLE_OPACITY
                ripple['width']   = self.RIPPLE_WIDTH

            # ── Ripple + zoom decay ───────────────────────────────────────────
            ripple['opacity'] = max(self.SPHERE_STROKE_OPACITY,
                                    ripple['opacity'] - self.RIPPLE_DECAY * dt)
            ripple['width']   = max(self.SPHERE_STROKE_WIDTH,
                                    ripple['width']   - self.RIPPLE_DECAY * dt)
            state['zoom_extra'] = max(0.0, state['zoom_extra'] - self.ZOOM_DECAY * dt)

            # ── Global rotation ───────────────────────────────────────────────
            # Drift is now constant and atmospheric
            target_spd = global_speed_mod * (np.sign(global_state['speed']) or 1.0)
            global_state['speed'] += (target_spd - global_state['speed']) * dt * 0.1
            mass.rotate(global_state['speed'] * dt,
                        axis=global_state['axis'],
                        about_point=ORIGIN)

            sphere.rotate(sphere_rot_speed * dt,
                          axis=sphere_axis,
                          about_point=ORIGIN)

            # ── Compact norm from state machine ───────────────────────────────
            c_norm = compact_norm(t)

            # ── Per-cube update ───────────────────────────────────────────────
            max_reach = 0.1

            for i, cube in enumerate(cube_grid):
                meta = meta_list[i]

                phase         = breath_omega * t - meta['phase_offset']
                breath_norm   = (1.0 - np.cos(phase)) / 2.0
                breath_offset = self.EXPAND_DISTANCE * breath_norm

                breath_target  = meta['free_home'] + meta['outward'] * breath_offset
                compact_target = self.compact_homes[i]
                target_pos     = lerp(breath_target, compact_target, c_norm)

                cube.shift(target_pos - meta['current_pos'])
                meta['current_pos'] = target_pos.copy()

                wd = float(np.linalg.norm(cube.get_center()))
                if wd > max_reach:
                    max_reach = wd

                spin_scale = lerp(1.0, 0.08, c_norm)
                cube.rotate(meta['speed'] * spin_scale * dt,
                            axis=meta['axis'],
                            about_point=cube.get_center())

                # ── Fill color: two-tone blend ────────────────────────────────
                blend_t = breath_norm * lerp(0.3, 1.0, mod_color_bias)
                blend_t *= (1.0 - c_norm * 0.9)
                display_color = blend_colors(
                    global_state['color_contracted'],
                    global_state['color_expanded'],
                    blend_t,
                )
                cube_opacity = fill_opacity + 0.08 * breath_norm
                cube.set_fill(display_color, opacity=min(1.0, cube_opacity))

                for face in cube.family_members_with_points():
                    face.set_stroke(
                        color=self.EDGE_COLOR,
                        width=self.EDGE_WIDTH,
                        opacity=self.EDGE_OPACITY,
                    )

            # ── Sphere resize + ripple ────────────────────────────────────────
            target_r = max_reach + self.CUBE_SIZE * 0.65
            self._resize_sphere(sphere, target_r, sphere_r_ref)
            sphere.set_stroke(self.SPHERE_COLOR,
                               width=ripple['width'],
                               opacity=ripple['opacity'])

            # ── Camera ───────────────────────────────────────────────────────
            self._apply_camera(t, duration, state['zoom_extra'], mod_zoom)

        mass.add_updater(updater)
        self.wait(duration)
        mass.remove_updater(updater)