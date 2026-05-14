export const colors = {
  primary: '#2563EB',
  primaryForeground: '#FFFFFF',
  surface: '#FFFFFF',
  surfaceMuted: '#F1F5F9',
  border: '#E2E8F0',
  foreground: '#0F172A',
  muted: '#64748B',
  success: '#22C55E',
  warning: '#F59E0B',
  danger: '#EF4444',
} as const;

export type ColorKey = keyof typeof colors;
