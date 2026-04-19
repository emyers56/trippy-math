#!/bin/bash
# ─────────────────────────────────────────────────────────────────────────────
# render.sh — Render a Manim audio-sync animation and open it in QuickTime
#
# Usage:
#   ./render.sh <audio_file> <animation> <quality>
#
# Quality flags:  ql (480p/15fps)  qm (720p/30fps)  qh (1080p/60fps)  qp (1440p/60fps)
#
# Examples:
#   ./render.sh ~/Music/song.mp3 ReactiveGeometry ql
#   ./render.sh ~/Music/song.mp3 ReactiveGeometry qh
# ─────────────────────────────────────────────────────────────────────────────

set -euo pipefail

# ── Argument validation ───────────────────────────────────────────────────────
if [ $# -lt 3 ]; then
  echo ""
  echo "  Usage:  ./render.sh <audio_file> <animation> <quality>"
  echo ""
  echo "  Quality:  ql (480p)  qm (720p)  qh (1080p)  qp (1440p)"
  echo ""
  echo "  Available animations:"
  echo "    ReactiveGeometry"
  echo ""
  echo "  Example: ./render.sh ~/Music/song.mp3 ReactiveGeometry ql"
  echo ""
  exit 1
fi

AUDIO_FILE="$1"
ANIMATION="$2"
QUALITY="$3"

# Strip leading dash if user passed "-ql" instead of "ql"
QUALITY="${QUALITY#-}"

# ── Validate inputs ───────────────────────────────────────────────────────────
if [ ! -f "$AUDIO_FILE" ]; then
  echo "❌  Audio file not found: $AUDIO_FILE"
  exit 1
fi

VALID_QUALITIES="ql qm qh qp"
if ! echo "$VALID_QUALITIES" | grep -qw "$QUALITY"; then
  echo "❌  Unknown quality '$QUALITY'. Valid options: $VALID_QUALITIES"
  exit 1
fi

# ── Derive quality label for output path ─────────────────────────────────────
case "$QUALITY" in
  ql) QUALITY_DIR="480p15"   ;;
  qm) QUALITY_DIR="720p30"   ;;
  qh) QUALITY_DIR="1080p60"  ;;
  qp) QUALITY_DIR="2160p60"  ;;
esac

# ── Render ─────────────────────────────────────────────────────────────────────
echo ""
echo "🎬  Rendering $ANIMATION  [quality: -$QUALITY]"
echo "    Audio: $AUDIO_FILE"
echo ""

export AUDIO_FILE="$AUDIO_FILE"
manim "-$QUALITY" --disable_caching src/audio_sync_examples.py "$ANIMATION"

# ── Locate rendered video ─────────────────────────────────────────────────────
VIDEO_FILE=$(find media/videos/audio_sync_examples -name "${ANIMATION}.mp4" -type f 2>/dev/null | head -1)

if [ -z "$VIDEO_FILE" ]; then
  echo ""
  echo "❌  Rendered video not found. Videos present:"
  find media/videos -name "*.mp4" -type f 2>/dev/null || echo "    (none)"
  exit 1
fi

echo ""
echo "✅  Render complete: $VIDEO_FILE"

# ── Combine audio + video ─────────────────────────────────────────────────────
# Build an output filename alongside the audio file for easy discovery
AUDIO_BASENAME=$(basename "$AUDIO_FILE" | sed 's/\.[^.]*$//')
OUTPUT_FILE="${ANIMATION}_${AUDIO_BASENAME}.mp4"

echo "🎵  Combining audio and video → $OUTPUT_FILE"
echo ""

ffmpeg -y \
  -i "$VIDEO_FILE" \
  -i "$AUDIO_FILE" \
  -c:v libx264 -preset fast \
  -c:a aac -b:a 192k \
  -shortest \
  "$OUTPUT_FILE"

if [ $? -ne 0 ]; then
  echo "❌  FFmpeg failed to combine audio and video."
  exit 1
fi

echo ""
echo "✅  Final video: $OUTPUT_FILE  ($(du -sh "$OUTPUT_FILE" | cut -f1))"
echo ""

# ── Open in QuickTime Player ──────────────────────────────────────────────────
echo "🎞   Opening in QuickTime Player..."
open -a "QuickTime Player" "$OUTPUT_FILE"