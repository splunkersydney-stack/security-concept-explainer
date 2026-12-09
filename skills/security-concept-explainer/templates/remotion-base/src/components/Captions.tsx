import React, { useMemo } from 'react';
import { AbsoluteFill, useCurrentFrame, useVideoConfig } from 'remotion';
import { CaptionWord } from '../types';

interface CaptionsProps {
  words: CaptionWord[];
  accentColor?: string;
  bgColor?: string;
  textColor?: string;
  chunkSize?: number;
}

interface WordChunk {
  words: CaptionWord[];
  startMs: number;
  endMs: number;
}

export const Captions: React.FC<CaptionsProps> = ({
  words,
  accentColor = '#38BDF8',
  bgColor = 'rgba(11, 16, 32, 0.88)',
  textColor = '#F8FAFC',
  chunkSize = 6,
}) => {
  const frame = useCurrentFrame();
  const { fps, width, height } = useVideoConfig();
  const isVertical = height > width;
  const currentMs = (frame / fps) * 1000;

  const chunks = useMemo<WordChunk[]>(() => {
    const grouped: WordChunk[] = [];
    let current: CaptionWord[] = [];

    for (let i = 0; i < words.length; i++) {
      const w = words[i];
      current.push(w);
      const endsSentence = /[.!?]$/.test(w.text);
      const isLast = i === words.length - 1;

      if (current.length >= chunkSize || (endsSentence && current.length >= 3) || isLast) {
        grouped.push({
          words: current,
          startMs: current[0].startMs,
          endMs: current[current.length - 1].endMs,
        });
        current = [];
      }
    }
    return grouped;
  }, [words, chunkSize]);

  const activeChunk = useMemo(() => {
    for (let i = 0; i < chunks.length; i++) {
      const chunk = chunks[i];
      const nextStart = i < chunks.length - 1 ? chunks[i + 1].startMs : chunk.endMs + 800;
      if (currentMs >= chunk.startMs - 80 && currentMs < nextStart) {
        return chunk;
      }
    }
    return null;
  }, [chunks, currentMs]);

  if (!activeChunk) {
    return null;
  }

  return (
    <AbsoluteFill
      style={{
        justifyContent: 'flex-end',
        alignItems: 'center',
        paddingBottom: isVertical ? 96 : 44,
        paddingLeft: 48,
        paddingRight: 48,
        pointerEvents: 'none',
      }}
    >
      <div
        style={{
          backgroundColor: bgColor,
          border: '1px solid rgba(148, 163, 184, 0.25)',
          borderRadius: 16,
          padding: isVertical ? '16px 24px' : '14px 28px',
          maxWidth: isVertical ? '92%' : '76%',
          boxShadow: '0 12px 32px rgba(0, 0, 0, 0.45)',
          display: 'flex',
          flexWrap: 'wrap',
          justifyContent: 'center',
          gap: '8px 10px',
          backdropFilter: 'blur(8px)',
        }}
      >
        {activeChunk.words.map((word, idx) => {
          const isActive = currentMs >= word.startMs && currentMs <= word.endMs + 120;
          const isSpoken = currentMs > word.endMs + 120;

          return (
            <span
              key={`${word.startMs}-${idx}`}
              style={{
                fontSize: isVertical ? 34 : 30,
                fontWeight: isActive ? 800 : 600,
                lineHeight: 1.3,
                color: isActive ? accentColor : isSpoken ? textColor : 'rgba(248, 250, 252, 0.72)',
                transform: isActive ? 'scale(1.04)' : 'scale(1)',
                transition: 'color 80ms ease',
              }}
            >
              {word.text}
            </span>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};
