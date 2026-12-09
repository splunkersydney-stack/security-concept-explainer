#!/usr/bin/env bash
set -euo pipefail

if [[ $# -lt 2 ]]; then
  echo "Usage: $0 <script.txt> <out-dir> [voice] [rate]" >&2
  exit 1
fi

SCRIPT_PATH="$1"
OUT_DIR="$2"
VOICE="${3:-}"
RATE="${4:-168}"

if [[ ! -f "$SCRIPT_PATH" ]]; then
  echo "Error: script file not found: $SCRIPT_PATH" >&2
  exit 1
fi

mkdir -p "$OUT_DIR"

# Auto-pick a clean English voice if none specified
if [[ -z "$VOICE" ]]; then
  VOICES_LIST="$(say -v '?' 2>/dev/null || true)"
  if echo "$VOICES_LIST" | grep -q '^Samantha '; then
    VOICE="Samantha"
  elif echo "$VOICES_LIST" | grep -q '^Daniel '; then
    VOICE="Daniel"
  elif echo "$VOICES_LIST" | grep -q '^Alex '; then
    VOICE="Alex"
  else
    VOICE="$(echo "$VOICES_LIST" | awk 'NR==1 {print $1}')"
  fi
fi

AIFF_PATH="$OUT_DIR/narration.aiff"
M4A_PATH="$OUT_DIR/narration.m4a"
JS_PATH="$OUT_DIR/narration-data.js"

# Collapse newlines/extra spaces for clean continuous speech
CLEAN_TEXT="$(tr '\r\n' '  ' < "$SCRIPT_PATH" | sed -E 's/[[:space:]]+/ /g; s/^ //; s/ $//')"

if [[ -n "$VOICE" ]]; then
  say -v "$VOICE" -r "$RATE" -o "$AIFF_PATH" "$CLEAN_TEXT"
else
  say -r "$RATE" -o "$AIFF_PATH" "$CLEAN_TEXT"
  VOICE="default"
fi

afconvert -f m4af -d aac "$AIFF_PATH" "$M4A_PATH"
rm -f "$AIFF_PATH"

DURATION_SEC="$(afinfo "$M4A_PATH" | awk '/estimated duration:/ {print $3; exit}')"
if [[ -z "$DURATION_SEC" ]]; then
  echo "Error: failed to read audio duration via afinfo." >&2
  exit 1
fi

AUDIO_B64="$(base64 -i "$M4A_PATH" | tr -d '\r\n')"
ESCAPED_SCRIPT="$(printf '%s' "$CLEAN_TEXT" | sed -e 's/\\/\\\\/g' -e 's/"/\\"/g')"
ESCAPED_VOICE="$(printf '%s' "$VOICE" | sed -e 's/\\/\\\\/g' -e 's/"/\\"/g')"

cat > "$JS_PATH" <<EOF
window.NARRATION_DATA = {
  durationSec: ${DURATION_SEC},
  voice: "${ESCAPED_VOICE}",
  rate: ${RATE},
  script: "${ESCAPED_SCRIPT}",
  mimeType: "audio/mp4",
  audioBase64: "${AUDIO_B64}"
};
EOF

echo "Generated $M4A_PATH and $JS_PATH (voice=$VOICE, duration=${DURATION_SEC}s)"
