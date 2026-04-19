# Trippy Math Animations 🎆

Mathematical psychedelic animation sequences for electronic music using **Manim** - a mathematical animation engine.

## Quick Start (2 Minutes)

```bash
# Install dependencies
pip install manim librosa scipy soundfile

# Run a simple animation
manim -ql -p src/animations.py FibonacciSpiral

# Run with your music (3 ways to specify audio)
AUDIO_FILE=~/Music/song.mp3 manim -ql -p src/audio_sync_examples.py BassSyncedThreeDMandala
```

## What You Get

- **29 total animations**: 2D spirals, kaleidoscopes, fractals, 3D shapes, and audio-reactive visuals
- **3D geometric patterns**: Spheres, cubes, toruses with complex choreography
- **Real-time audio sync**: Animations respond to bass frequencies of your music
- **Professional quality**: Renders from 480p to 1440p

Perfect for: Music videos, VJ performances, live streaming, meditation content, electronic music visualizers.

## Project Structure

```
trippy-math/
├── src/                           # All source code
│   ├── animations.py              # Phase 1-3: 2D spirals, kaleidoscopes, fractals
│   ├── three_d_animations.py      # Phase 4-5: 3D shapes and fractals
│   ├── audio_sync.py              # Audio analysis module
│   ├── audio_sync_examples.py     # Music-synced animations
│   └── custom_animation_template.py  # Template patterns for custom work
├── examples/
│   └── render_audio_animations.sh # Batch rendering script
├── media/                         # Generated video files
├── venv/                          # Python virtual environment
└── README.md                      # This file
```

## Setup

### Requirements
- Python 3.9+
- FFmpeg
- Manim Community Edition

### macOS Installation
```bash
# Navigate to project
cd trippy-math

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install system dependencies
brew install ffmpeg pkg-config cairo

# Install Python packages
pip install --upgrade pip setuptools wheel
pip install manim

# Optional: Install audio analysis (for music sync)
pip install librosa scipy soundfile
```

### Linux Installation
```bash
source venv/bin/activate
pip install --upgrade pip setuptools wheel
pip install manim librosa scipy soundfile

# Install system packages (Ubuntu/Debian)
sudo apt-get install ffmpeg pkg-config
```

## All 29 Animations

### Phase 1: 2D Fibonacci Spirals (5 animations)

**1. FibonacciSpiral** - Basic golden ratio spiral
```bash
manim -ql -p src/animations.py FibonacciSpiral
```

**2. FibonacciSpiralGradient** - Spiral with color gradient
```bash
manim -ql -p src/animations.py FibonacciSpiralGradient
```

**3. DualRotatingSpiralsDance** - Two counter-rotating spirals
```bash
manim -ql -p src/animations.py DualRotatingSpiralsDance
```

**4. SpiralWithTracingDots** - Spiral with animated dots
```bash
manim -ql -p src/animations.py SpiralWithTracingDots
```

**5. SpiralZoomInfinity** - Infinite zoom tunnel effect
```bash
manim -ql -p src/animations.py SpiralZoomInfinity
```

### Phase 2: 2D Kaleidoscopic Patterns (5 animations)

**6. BasicKaleidoscope** - 6-fold rotational symmetry
```bash
manim -ql -p src/animations.py BasicKaleidoscope
```

**7. OctalKaleidoscopeWithPulse** - 8-fold with pulsing
```bash
manim -ql -p src/animations.py OctalKaleidoscopeWithPulse
```

**8. NestedKaleidoscope** - Nested concentric patterns
```bash
manim -ql -p src/animations.py NestedKaleidoscope
```

**9. TransformingKaleidoscope** - Progressive 4→6→8 fold transitions
```bash
manim -ql -p src/animations.py TransformingKaleidoscope
```

**10. HypnoticMandala** - Ultimate 3-layer mandala (6/8/12-fold)
```bash
manim -ql -p src/animations.py HypnoticMandala
```

### Phase 3: 2D Fractals (5 animations)

**11. SierpinskiTriangle** - Recursive fractal
```bash
manim -ql -p src/animations.py SierpinskiTriangle
```

**12. KochSnowflake** - Infinitely long fractal curve
```bash
manim -ql -p src/animations.py KochSnowflake
```

**13. FractalZoomIntoInfinity** - Infinite zoom simulation
```bash
manim -ql -p src/animations.py FractalZoomIntoInfinity
```

**14. MandelbrotZoom** - Mandelbrot set visualization
```bash
manim -ql -p src/animations.py MandelbrotZoom
```

**15. FractalKaleidoscopeCombo** - Fractal + 6-fold kaleidoscope
```bash
manim -ql -p src/animations.py FractalKaleidoscopeCombo
```

### Phase 4: 3D Geometric Shapes (7 animations)

**16. ThreeDSpherePulse** - 3D pulsing sphere
```bash
manim -ql -p src/three_d_animations.py ThreeDSpherePulse
```

**17. ThreeDCubeConstellation** - 6 cubes with multi-axis rotation
```bash
manim -ql -p src/three_d_animations.py ThreeDCubeConstellation
```

**18. ThreeDTorusChain** - 5 stacked rotating toruses
```bash
manim -ql -p src/three_d_animations.py ThreeDTorusChain
```

**19. ThreeDGeometricKaleidoscope** - Octahedral symmetry with spheres
```bash
manim -ql -p src/three_d_animations.py ThreeDGeometricKaleidoscope
```

**20. ThreeDCubeMandala** - 3-layer cube mandala
```bash
manim -ql -p src/three_d_animations.py ThreeDCubeMandala
```

**21. ThreeDPulsingMandala** - Complex multi-layer structure
```bash
manim -ql -p src/three_d_animations.py ThreeDPulsingMandala
```

**22. ThreeDFractalMirrorBurst** - Ultimate 3D effect
```bash
manim -ql -p src/three_d_animations.py ThreeDFractalMirrorBurst
```

### Phase 5: 3D Fractals (4 animations)

**23. ThreeDMengerSponge** - 3D recursive fractal
```bash
manim -ql -p src/three_d_animations.py ThreeDMengerSponge
```

**24. ThreeDSphereTree** - Branching fractal tree
```bash
manim -ql -p src/three_d_animations.py ThreeDSphereTree
```

**25. ThreeDMirroredKaleidoscope** - 3D with mirror symmetry
```bash
manim -ql -p src/three_d_animations.py ThreeDMirroredKaleidoscope
```

**26. ThreeDCubeLattice** - 3D checkerboard lattice
```bash
manim -ql -p src/three_d_animations.py ThreeDCubeLattice
```

### Phase 6: Audio-Synced Animations (3 animations)

**27. BassSyncedThreeDMandala** - Mandala responding to bass
```bash
AUDIO_FILE=~/Music/song.mp3 manim -ql -p src/audio_sync_examples.py BassSyncedThreeDMandala
```

**28. BassReactiveGeometricBurst** - Shapes bursting to beats
```bash
AUDIO_FILE=~/Music/song.mp3 manim -ql -p src/audio_sync_examples.py BassReactiveGeometricBurst
```

**29. ThreeDFractalAudioVisualization** - Fractal responding to audio
```bash
AUDIO_FILE=~/Music/song.mp3 manim -ql -p src/audio_sync_examples.py ThreeDFractalAudioVisualization
```

## Audio Synchronization

### How It Works (NEW!)

Audio-synced animations now respond **in real-time** to your music:

- **Shape Scaling**: Bass energy modulates object size (±30% variation)
- **Rotation Speed**: Beat onsets accelerate rotation (up to 2x speed)
- **Full Duration**: Animations automatically match your audio file length
- **Frame-by-Frame Reactivity**: Updates compute every frame for smooth, natural motion

When you play a 4-minute song, the animation renders for the full 4 minutes - not capped at 30 seconds anymore.

### Three Ways to Specify Audio Files

**Option 1: Environment Variable (Recommended)**
```bash
AUDIO_FILE=~/Music/track.mp3 manim -ql -p src/audio_sync_examples.py BassSyncedThreeDMandala
```

**Option 2: CLI Argument**
```bash
manim -ql -p src/audio_sync_examples.py BassSyncedThreeDMandala -- --audio ~/Music/track.mp3
```

**Option 3: Default (music.wav in project root)**
```bash
manim -ql -p src/audio_sync_examples.py BassSyncedThreeDMandala
```

### Optional Duration Override

By default, animations use the full audio file length. Override for shorter clips:
```bash
manim -ql -p src/audio_sync_examples.py BassSyncedThreeDMandala -- --audio track.mp3 --duration 60
```

### Audio Features
- **Bass Energy (20-200 Hz)**: Drives shape scaling and pulsing
- **Onset Strength**: Beat/percussion detection for rotation acceleration
- **Spectral Analysis**: Available for custom effect creation

### Supported Audio Formats
WAV, MP3, FLAC, OGG, M4A

### Tips for Best Results
- Use electronic/EDM music for clearest bass response (like Tipper!)
- 4/4 time signature syncs most naturally
- 120-140 BPM has best visual-audio alignment
- Music with clear kick drums produces most visible effects

## Rendering

### Quality Levels

```bash
# Fast preview (480p, 15fps)
manim -ql -p src/animations.py FibonacciSpiral

# Medium quality (720p, 30fps)
manim -qm -p src/animations.py FibonacciSpiral

# High quality (1080p, 60fps)
manim -qh -p src/animations.py FibonacciSpiral

# Production quality (1440p, 60fps)
manim -qp -p src/animations.py FibonacciSpiral
```

### Performance Notes

For audio-synced animations:
- **4:15 minute song at -ql (480p)**: ~10-15 minutes render time
- **4:15 minute song at -qm (720p)**: ~25-40 minutes render time
- **4:15 minute song at -qh (1080p)**: ~60-90 minutes render time

Start with `-ql` for testing, upgrade to higher quality for final output.

### Batch Rendering

Use the provided script:
```bash
# Render all MP3s in a folder with 3 different animations
./examples/render_audio_animations.sh ~/Music/tracks -ql
```

Or manually:
```bash
for file in ~/Music/*.mp3; do 
  AUDIO_FILE="$file" manim -ql src/audio_sync_examples.py BassSyncedThreeDMandala
done
```

### Output Location
Rendered videos save to: `media/videos/animations/`

## Customization

### Change Colors
```python
# Edit src/animations.py, three_d_animations.py, etc.
sphere = Sphere(radius=1.0, color=PURPLE)  # Change BLUE to any Manim color
```

Available colors: `RED`, `BLUE`, `GREEN`, `PURPLE`, `YELLOW`, `TEAL`, `ORANGE`, `PINK`, `WHITE`, `BLACK`, etc.

### Adjust Animation Speed
```python
self.play(Rotate(shape, 2*PI, axis=UP, run_time=10))  # Change run_time
```

### Create Custom Animations
Use `src/custom_animation_template.py` as a starting point with 5 ready-to-use templates:
1. Simple 3D shape
2. Multi-shape arrangement
3. Kaleidoscopic pattern
4. Fractal structure
5. Audio-synced animation

## Common Commands

```bash
# List all scenes in a file
manim --list-scenes src/animations.py

# Render specific quality
manim -qh -p src/three_d_animations.py ThreeDPulsingMandala

# With audio file
AUDIO_FILE=song.wav manim -qh -p src/audio_sync_examples.py BassSyncedThreeDMandala

# Dry run (check syntax, no render)
manim --dry_run src/animations.py FibonacciSpiral
```

## Troubleshooting

**"Command not found: manim"**
```bash
source venv/bin/activate
```

**"No module named librosa" (audio sync disabled)**
```bash
pip install librosa scipy soundfile
```

**"Audio file not found"**
- Check file path: `ls ~/Music/song.mp3`
- Use absolute path: `AUDIO_FILE=/full/path/to/song.mp3`
- On macOS, use `~` for home: `AUDIO_FILE=~/Music/song.mp3`

**Slow rendering**
- Use `-ql` instead of `-qh`
- Close other applications
- Use shorter audio files (under 15 seconds)

**Memory issues**
- Use `-ql` quality
- Close other applications
- Render shorter clips

## Mathematical Concepts

### Fibonacci Spiral
Based on logarithmic spiral with exponential growth:
- Embodies the golden ratio (φ ≈ 1.618)
- Found throughout nature
- Represents harmonious growth patterns

### Rotational Symmetry (Kaleidoscopes)
- 6-fold: Hexagonal symmetry (60° increments)
- 8-fold: Octagonal symmetry (45° increments)
- 12-fold: Dodecagonal symmetry (30° increments)

### Fractals
- Self-similar patterns at all scales
- Infinite complexity from simple rules
- Found in nature (snowflakes, coastlines, trees)

## Project Timeline

- **Phase 1 ✅**: Fibonacci spirals (5 animations)
- **Phase 2 ✅**: Kaleidoscopic patterns (5 animations)
- **Phase 3 ✅**: Fractal integration (5 animations)
- **Phase 4 ✅**: 3D geometric shapes (7 animations)
- **Phase 5 ✅**: 3D fractals (4 animations)
- **Phase 6 ✅**: Audio synchronization (3 animations)
- **Phase 7 (Proposed)**: Advanced effects (real-time, GPU acceleration, VJ mode)

## Code Statistics

- **Total Animations**: 29
- **Lines of Code**: ~2,100
- **Audio Analysis**: Complete bass/beat extraction
- **Template Patterns**: 5 reusable templates
- **Supported Formats**: WAV, MP3, FLAC, OGG, M4A

## Next Steps

1. **Explore animations**: Try different scenes with `-ql` flag
2. **Create your first sync**: Use `AUDIO_FILE=song.mp3` with an audio-synced animation
3. **Batch render**: Use the script to process multiple tracks
4. **Customize**: Modify colors, shapes, and timing to match your style
5. **Share**: Render high quality and share on YouTube/TikTok

## Resources

- [Manim Documentation](https://docs.manim.community/)
- [Librosa Audio Analysis](https://librosa.org/)
- [Manim Community GitHub](https://github.com/ManimCommunity/manim)

## License

Uses Manim Community Edition (MIT Licensed).

---

**Status**: Production Ready  
**Last Updated**: April 2026  
**Created**: April 2026
