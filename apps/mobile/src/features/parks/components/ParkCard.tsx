import React from 'react';
import { StyleSheet, Text, TouchableOpacity } from 'react-native';

import { colors } from '@/shared/theme/colors';
import type { Park } from '../types';

type Props = {
  park: Park;
  onPress: (park: Park) => void;
};

export const ParkCard = React.memo(function ParkCard({ park, onPress }: Props) {
  return (
    <TouchableOpacity
      onPress={() => onPress(park)}
      style={styles.card}
      accessibilityRole="button"
      accessibilityLabel={`${park.name}, ${park.country}`}
    >
      <Text style={styles.name} numberOfLines={1}>
        {park.name}
      </Text>
      <Text style={styles.meta}>
        {park.country} · {park.continent}
      </Text>
      <Text style={styles.group}>{park.group.name}</Text>
    </TouchableOpacity>
  );
});

const styles = StyleSheet.create({
  card: {
    marginHorizontal: 16,
    marginBottom: 12,
    borderRadius: 12,
    backgroundColor: colors.surface,
    padding: 16,
    shadowColor: '#000',
    shadowOpacity: 0.06,
    shadowRadius: 4,
    shadowOffset: { width: 0, height: 2 },
    elevation: 2,
  },
  name: {
    fontSize: 16,
    fontWeight: '600',
    color: colors.foreground,
  },
  meta: {
    marginTop: 4,
    fontSize: 14,
    color: colors.muted,
  },
  group: {
    marginTop: 2,
    fontSize: 12,
    color: colors.muted,
  },
});
