import React from 'react';
import { AbsoluteFill, useCurrentFrame, useVideoConfig } from 'remotion';
import { BeatMarker } from '../types';

interface ProgressBarProps {
  beats?: BeatMarker[];
  accentColor?: string;
}

const DEFAULT_BEATS: BeatMarker[] = [
  { label: 'Definition', startSec: 0 },
  { label: 'How It Works', startSec: 8 },
  { label: 'Defense', startSec: 28 },
  { label: 'Takeaway', startSec: 48 },
];

export const ProgressBar: React.FC<ProgressBarProps> = ({
  beats = DEFAULT_BEATS,
  accentColor = '#38BDF8',
}) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames, width, height } = useVideoConfig();
  const isVertical = height > width;
  const currentSec = frame / fps;
  const progressPct = Math.min(100, Math.max(0, (frame / Math.max(1, durationInFrames - 1)) * 100));

  let activeBeatIdx = 0;
  for (let i = 0; i < beats.length; i++) {
    if (currentSec >= beats[i].startSec) {
      activeBeatIdx = i;
    }
  }

  return (
    <AbsoluteFill
      style={{
        justifyContent: 'flex-start',
        alignItems: 'center',
        paddingTop: isVertical ? 36 : 24,
        paddingLeft: isVertical ? 40 : 72,
        paddingRight: isVertical ? 40 : 72,
        pointerEvents: 'none',
      }}
    >
      <div style={{ width: '100%', display: 'flex', flexDirection: 'column', gap: 10 }}>
        {/* Beat labels */}
        <div
          style={{
            display: 'flex',
            justifyContent: 'space-between',
            alignItems: 'center',
            width: '100%',
          }}
        >
          {beats.map((beat, idx) => {
            const isActive = idx === activeBeatIdx;
            const isPassed = idx < activeBeatIdx;
            return (
              <div
                key={beat.label}
                style={{
                  display: 'flex',
                  alignItems: 'center',
                  gap: 8,
                  opacity: isActive ? 1 : isPassed ? 0.72 : 0.42,
                }}
              >
                <div
                  style={{
                    width: 8,
                    height: 8,
                    borderRadius: 999,
                    backgroundColor: isActive ? accentColor : isPassed ? '#10B981' : '#64748B',
                    boxShadow: isActive ? `0 0 10px ${accentColor}` : 'none',
                  }}
                />
                <span
                  style={{
                    fontSize: isVertical ? 18 : 16,
                    fontWeight: isActive ? 700 : 500,
                    letterSpacing: '0.03em',
                    textTransform: 'uppercase',
                    color: isActive ? '#F8FAFC' : '#94A3B8',
                  }}
                >
                  {beat.label}
                </span>
              </div>
            );
          })}
        </div>

        {/* Continuous thin progress bar */}
        <div
          style={{
            width: '100%',
            height: 4,
            borderRadius: 999,
            backgroundColor: 'rgba(148, 163, 184, 0.2)',
            overflow: 'hidden',
          }}
        >
          <div
            style={{
              width: `${progressPct}%`,
              height: '100%',
              backgroundColor: accentColor,
              boxShadow: `0 0 12px ${accentColor}`,
            }}
          />
        </div>
      </div>
    </AbsoluteFill>
  );
};
