import React from 'react';

interface IconProps {
  size?: number;
  color?: string;
}

export const BrowserIcon: React.FC<IconProps> = ({ size = 48, color = '#38BDF8' }) => (
  <svg width={size} height={size} viewBox="0 0 24 24" fill="none" stroke={color} strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round">
    <rect x="2" y="4" width="20" height="16" rx="2.5" />
    <line x1="2" y1="9" x2="22" y2="9" />
    <circle cx="5.5" cy="6.5" r="0.7" fill={color} />
    <circle cx="8.5" cy="6.5" r="0.7" fill={color} />
    <circle cx="11.5" cy="6.5" r="0.7" fill={color} />
  </svg>
);

export const ServerIcon: React.FC<IconProps> = ({ size = 48, color = '#38BDF8' }) => (
  <svg width={size} height={size} viewBox="0 0 24 24" fill="none" stroke={color} strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round">
    <rect x="3" y="3" width="18" height="7" rx="2" />
    <rect x="3" y="14" width="18" height="7" rx="2" />
    <line x1="7" y1="6.5" x2="7.01" y2="6.5" strokeWidth="2.5" />
    <line x1="7" y1="17.5" x2="7.01" y2="17.5" strokeWidth="2.5" />
    <line x1="11" y1="6.5" x2="17" y2="6.5" />
    <line x1="11" y1="17.5" x2="17" y2="17.5" />
  </svg>
);

export const ShieldCheckIcon: React.FC<IconProps> = ({ size = 48, color = '#10B981' }) => (
  <svg width={size} height={size} viewBox="0 0 24 24" fill="none" stroke={color} strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round">
    <path d="M12 2.5L4 6v6c0 5.2 3.4 9.6 8 10.8 4.6-1.2 8-5.6 8-10.8V6l-8-3.5z" />
    <polyline points="8.5 12.5 11 15 15.5 9.5" />
  </svg>
);

export const AlertIcon: React.FC<IconProps> = ({ size = 48, color = '#F43F5E' }) => (
  <svg width={size} height={size} viewBox="0 0 24 24" fill="none" stroke={color} strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round">
    <path d="M10.29 3.86L1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0z" />
    <line x1="12" y1="9" x2="12" y2="13" />
    <line x1="12" y1="17" x2="12.01" y2="17" strokeWidth="2.5" />
  </svg>
);

export const CookieIcon: React.FC<IconProps> = ({ size = 48, color = '#F59E0B' }) => (
  <svg width={size} height={size} viewBox="0 0 24 24" fill="none" stroke={color} strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round">
    <path d="M12 2a10 10 0 1 0 10 10 4 4 0 0 1-5-5 4 4 0 0 1-5-5" />
    <circle cx="8.5" cy="10.5" r="1" fill={color} />
    <circle cx="10.5" cy="15.5" r="1" fill={color} />
    <circle cx="15.5" cy="14.5" r="1" fill={color} />
  </svg>
);

export const CodeIcon: React.FC<IconProps> = ({ size = 48, color = '#38BDF8' }) => (
  <svg width={size} height={size} viewBox="0 0 24 24" fill="none" stroke={color} strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round">
    <polyline points="16 18 22 12 16 6" />
    <polyline points="8 6 2 12 8 18" />
    <line x1="14" y1="4" x2="10" y2="20" />
  </svg>
);

export const LockIcon: React.FC<IconProps> = ({ size = 48, color = '#10B981' }) => (
  <svg width={size} height={size} viewBox="0 0 24 24" fill="none" stroke={color} strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round">
    <rect x="4" y="11" width="16" height="10" rx="2" />
    <path d="M8 11V7a4 4 0 0 1 8 0v4" />
    <circle cx="12" cy="16" r="1" fill={color} />
  </svg>
);
