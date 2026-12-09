import React from 'react';
import { AbsoluteFill, useVideoConfig } from 'remotion';

interface LayoutProps {
  children: React.ReactNode;
  variant?: 'motion' | 'illustrated' | '3d';
}

export const Layout: React.FC<LayoutProps> = ({ children, variant = 'motion' }) => {
  const { width, height } = useVideoConfig();
  const isVertical = height > width;

  const isIllustrated = variant === 'illustrated';
  const bg = isIllustrated ? '#FAF8F5' : variant === '3d' ? '#060913' : '#0B1020';
  const gridColor = isIllustrated ? 'rgba(30, 41, 59, 0.06)' : 'rgba(56, 189, 248, 0.05)';

  return (
    <AbsoluteFill
      style={{
        backgroundColor: bg,
        fontFamily:
          'Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif',
        color: isIllustrated ? '#1E293B' : '#F8FAFC',
        overflow: 'hidden',
      }}
    >
      {variant !== '3d' && (
        <AbsoluteFill
          style={{
            backgroundImage: isIllustrated
              ? `radial-gradient(${gridColor} 1.5px, transparent 1.5px)`
              : `linear-gradient(${gridColor} 1px, transparent 1px), linear-gradient(90deg, ${gridColor} 1px, transparent 1px)`,
            backgroundSize: isIllustrated ? '28px 28px' : '48px 48px',
            pointerEvents: 'none',
          }}
        />
      )}

      {/* Ambient radial vignette for motion graphics */}
      {variant === 'motion' && (
        <AbsoluteFill
          style={{
            background:
              'radial-gradient(circle at 50% 42%, rgba(56, 189, 248, 0.09) 0%, rgba(11, 16, 32, 0) 65%)',
            pointerEvents: 'none',
          }}
        />
      )}

      {/* Safe content area avoiding top ProgressBar and bottom Captions */}
      <AbsoluteFill
        style={{
          paddingTop: isVertical ? 120 : 96,
          paddingBottom: isVertical ? 260 : 176,
          paddingLeft: isVertical ? 56 : 96,
          paddingRight: isVertical ? 56 : 96,
          display: 'flex',
          flexDirection: 'column',
          justifyContent: 'center',
          alignItems: 'center',
        }}
      >
        {children}
      </AbsoluteFill>
    </AbsoluteFill>
  );
};
