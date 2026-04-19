#!/bin/bash
# Quick rendering script for batch audio-synced animations
# Usage: ./render_audio_animations.sh /path/to/tracks

TRACKS_DIR="${1:-.}"  # Use current dir if no arg provided
QUALITY="${2:-ql}"    # Default to low quality, can pass "qm" or "qh"

echo "🎬 Audio-Synced Animation Renderer"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "Scanning directory: $TRACKS_DIR"
echo "Quality: -$QUALITY"
echo ""

# Find all audio files
audio_files=($(find "$TRACKS_DIR" -type f \( -iname "*.mp3" -o -iname "*.wav" -o -iname "*.flac" -o -iname "*.m4a" \) | sort))

if [ ${#audio_files[@]} -eq 0 ]; then
    echo "❌ No audio files found in $TRACKS_DIR"
    exit 1
fi

echo "Found ${#audio_files[@]} audio file(s)"
echo ""

# Array of animations to cycle through
animations=(
    "BassSyncedThreeDMandala"
    "BassReactiveGeometricBurst"
    "ThreeDFractalAudioVisualization"
)

# Render each audio file
for i in "${!audio_files[@]}"; do
    file="${audio_files[$i]}"
    filename=$(basename "$file")
    anim_idx=$((i % ${#animations[@]}))
    anim="${animations[$anim_idx]}"
    
    echo "[$((i+1))/${#audio_files[@]}] 🎵 $filename"
    echo "           🎬 Animation: $anim"
    echo "           ⏳ Starting render..."
    
    AUDIO_FILE="$file" manim -q$QUALITY -p ../src/audio_sync_examples.py "$anim"
    
    if [ $? -eq 0 ]; then
        echo "           ✅ Complete!"
    else
        echo "           ❌ Failed!"
    fi
    echo ""
done

echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "🎉 All renders complete!"
echo ""
echo "Videos saved to: media/videos/animations/*/"
