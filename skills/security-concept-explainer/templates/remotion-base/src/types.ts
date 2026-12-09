export interface CaptionWord {
  text: string;
  startMs: number;
  endMs: number;
}

export interface CaptionsData {
  durationSec: number;
  provider: string;
  voice: string;
  wordCount: number;
  words: CaptionWord[];
}

export interface BeatMarker {
  label: string;
  startSec: number;
}
