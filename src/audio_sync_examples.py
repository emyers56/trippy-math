from manim import *
import numpy as np
from math import pi
import warnings
import os
import sys
import random

warnings.filterwarnings('ignore')

# ============================================================================
# AUDIO PATH DETECTION (FIXED)
# ============================================================================

def get_audio_file_path():
    """
    Greedily finds the audio file path from the command line arguments.
    This ensures that whatever path render.sh passes is captured correctly.
    """
    audio_extensions = ('.wav', '.mp3', '.aiff', '.flac', '.ogg')
    for arg in sys.argv:
        if arg.lower().endswith(audio_extensions):
            return arg
    # If no path is found in args, return a placeholder to prevent crash
    # but the error you saw was specifically because it couldn't find the arg.
    return 'music.wav'

# ============================================================================
# REACTIVE GEOMETRY: ATMOSPHERIC BREATHING EDITION
# ============================================================================

class ReactiveGeometry(ThreeDScene):
    # ── Grid Settings ──
    GRID_X, GRID_Y, GRID_Z = 5, 5, 4
    SPACING, CUBE_SIZE = 1.6, 0.38

    # ── Rotation Speeds ──
    SPEED_MIN, SPEED_MAX = 0.10, 0.45
    ROLL_SPEED_MIN, ROLL_SPEED_MAX = 0.30, 1.20
    GLOBAL_SPEED_MIN, GLOBAL_SPEED_MAX = 0.05, 0.18
    GLOBAL_ROLL_SPEED_MIN, GLOBAL_ROLL_SPEED_MAX = 0.15, 0.55

    # ── Zoom & Beat Logic ──
    ZOOM_FAR, ZOOM_CLOSE, ZOOM_BEAT = 0.38, 0.72, 0.12
    ZOOM_DECAY = 3.5
    HIT_THRESHOLD = 0.45
    ROLL_COOLDOWN = 0.22 

    # ── Breathing Ghost Settings ──
    BREATH_PERIOD = 2.5        
    GHOST_LIFESPAN = 3.0       
    GHOST_EXPANSION = 1.4      
    GHOST_MAX_OPACITY = 0.2    
    GHOST_MAX_STROKE = 0.8     

    COLORS = ["#FF006E", "#00D9FF", "#BF5FFF", "#FB5607", "#8338EC", "#3A86FF", "#06FFA5"]

    def construct(self):
        self.camera.background_color = "#030008"

        self._build_environment()
        self.cube_grid, self.meta_list = self._build_grid()
        
        self.mass = VGroup(self.cube_grid)
        self.add(self.mass)

        self.echo_group = VGroup()
        self.active_echoes = []
        self.add(self.echo_group)

        # Audio Setup
        duration = 8.0
        analyzer = None
        audio_path = get_audio_file_path()

        try:
            from audio_sync import AudioAnalyzer
            if os.path.exists(audio_path):
                analyzer = AudioAnalyzer(audio_path)
                duration = analyzer.duration
            else:
                print(f"Warning: Audio file not found at {audio_path}. Using fallback.")
        except ImportError:
            print("Warning: audio_sync module not found. Using sine fallback.")

        waypoints = self._build_camera_path(duration)
        self.set_camera_orientation(phi=62*DEGREES, theta=38*DEGREES)

        self._run_engine(analyzer, duration, waypoints)

    def _spawn_breath_ghost(self):
        """Creates a translucent, atmospheric wireframe artifact."""
        echo = self.mass.copy()
        ghost_color = random.choice(["#00D9FF", "#8338EC"]) 

        for mobj in echo.family_members_with_points():
            if isinstance(mobj, Cube):
                mobj.set_fill(opacity=0)
                mobj.set_stroke(
                    color=ghost_color, 
                    width=self.GHOST_MAX_STROKE, 
                    opacity=self.GHOST_MAX_OPACITY
                )

        self.echo_group.add(echo)
        self.active_echoes.append({
            'mobj': echo,
            'time_lived': 0.0,
        })

    def _update_echoes(self, dt):
        """Animates the growth and fading of the ghosts."""
        for echo in self.active_echoes[:]:
            echo['time_lived'] += dt
            progress = echo['time_lived'] / self.GHOST_LIFESPAN

            if progress >= 1.0:
                self.echo_group.remove(echo['mobj'])
                self.active_echoes.remove(echo)
                continue

            scale_val = 1 + (self.GHOST_EXPANSION * dt / self.GHOST_LIFESPAN) * (1 - progress)
            echo['mobj'].scale(scale_val, about_point=ORIGIN)

            rem_life = (1.0 - progress) ** 2.2
            current_opacity = self.GHOST_MAX_OPACITY * rem_life
            current_stroke = self.GHOST_MAX_STROKE * rem_life

            for mobj in echo['mobj'].family_members_with_points():
                mobj.set_stroke(opacity=current_opacity, width=current_stroke)

    def _run_engine(self, analyzer, duration, waypoints):
        g_state = {'axis': self._random_axis(), 'speed': self.GLOBAL_SPEED_MIN, 'last_roll': -1}
        state = {
            'elapsed': 0.0, 
            'prev_sig': 0.0, 
            'zoom_ext': 0.0,
            'last_breath': 0.0 
        }

        def updater(mobj, dt):
            state['elapsed'] += dt
            t = state['elapsed']
            if t > duration: return

            if t - state['last_breath'] >= self.BREATH_PERIOD:
                self._spawn_breath_ghost()
                state['last_breath'] = t

            if analyzer:
                sig = min(1.0, analyzer.get_onset_at_time(t)*0.7 + analyzer.get_bass_at_time(t)*0.4)
            else:
                sig = max(0.0, np.sin(2 * PI * 2.0 * t))

            is_hit = (sig >= self.HIT_THRESHOLD and state['prev_sig'] < self.HIT_THRESHOLD)
            state['prev_sig'] = sig

            if is_hit:
                if t - g_state['last_roll'] >= self.ROLL_COOLDOWN:
                    g_state['axis'] = self._random_axis()
                    g_state['speed'] = random.uniform(self.GLOBAL_ROLL_SPEED_MIN, self.GLOBAL_ROLL_SPEED_MAX) * random.choice([-1, 1])
                    g_state['last_roll'] = t
                state['zoom_ext'] = self.ZOOM_BEAT

            self._update_echoes(dt)

            state['zoom_ext'] = max(0.0, state['zoom_ext'] - self.ZOOM_DECAY * dt)
            self.mass.rotate(g_state['speed'] * dt, axis=g_state['axis'], about_point=ORIGIN)
            
            for i, cube in enumerate(self.cube_grid):
                meta = self.meta_list[i]
                if is_hit: 
                    self._dice_roll(meta, t)
                    cube.set_fill(random.choice(self.COLORS), opacity=0.92)
                cube.rotate(meta['speed'] * dt, axis=meta['axis'], about_point=cube.get_center())

            self._apply_camera(waypoints, t, duration, state['zoom_ext'])

        self.mass.add_updater(updater)
        self.wait(duration)

    def _build_environment(self):
        rng = np.random.default_rng(seed=7)
        self.stars = VGroup(*[
            Dot(radius=rng.uniform(0.01, 0.03), color=WHITE).set_opacity(rng.uniform(0.1, 0.4))
            .move_to([rng.uniform(-15, 15), rng.uniform(-10, 10), rng.uniform(-12, 0)])
            for _ in range(250)
        ])
        self.add(self.stars)

    def _build_grid(self):
        group, metas = VGroup(), []
        ox, oy, oz = -(self.GRID_X-1)*self.SPACING/2, -(self.GRID_Y-1)*self.SPACING/2, -(self.GRID_Z-1)*self.SPACING/2
        for ix in range(self.GRID_X):
            for iy in range(self.GRID_Y):
                for iz in range(self.GRID_Z):
                    c = Cube(side_length=self.CUBE_SIZE, fill_color=random.choice(self.COLORS), fill_opacity=0.92)
                    p = np.array([ox+ix*self.SPACING, oy+iy*self.SPACING, oz+iz*self.SPACING])
                    c.move_to(p)
                    group.add(c)
                    metas.append({'axis': self._random_axis(), 'speed': random.uniform(0.1, 0.4), 'last_roll': -1})
        return group, metas

    def _random_axis(self):
        v = np.random.standard_normal(3)
        return v / np.linalg.norm(v)

    def _dice_roll(self, meta, t):
        if t - meta['last_roll'] < self.ROLL_COOLDOWN: return
        meta['axis'], meta['speed'], meta['last_roll'] = self._random_axis(), random.uniform(0.3, 1.2), t

    def _build_camera_path(self, duration):
        return [(62*DEGREES, (38 + (i/4)*150)*DEGREES) for i in range(5)]

    def _apply_camera(self, waypoints, t, duration, zoom_extra):
        prog = min(t/duration, 1.0)
        idx = int(prog * (len(waypoints)-1))
        self.camera.set_phi(waypoints[idx][0])
        self.camera.set_theta(waypoints[idx][1])
        base_zoom = self.ZOOM_FAR + (self.ZOOM_CLOSE - self.ZOOM_FAR) * np.sin(prog * PI)
        self.camera.set_zoom(base_zoom + zoom_extra)