import React from 'react';
import { StyleSheet, Text, View } from 'react-native';

import type { Ride } from '@/features/parks/types';
import { colors } from '@/shared/theme/colors';

type Props = {
  ride: Ride;
};

export const RideCard = React.memo(function RideCard({ ride }: Props) {
  return (
    <View
      style={styles.card}
      accessibilityLabel={`${ride.name}, ${ride.is_open ? `${ride.wait_time} minutes wait` : 'closed'}`}
    >
      <View style={styles.info}>
        <Text style={styles.name} numberOfLines={1}>
          {ride.name}
        </Text>
        {ride.land_name ? <Text style={styles.land}>{ride.land_name}</Text> : null}
      </View>

      <View style={styles.status}>
        {ride.is_open ? (
          <View style={styles.waitContainer}>
            <Text style={styles.waitTime}>{ride.wait_time}</Text>
            <Text style={styles.waitLabel}>min</Text>
          </View>
        ) : (
          <View style={styles.closedBadge}>
            <Text style={styles.closedText}>Closed</Text>
          </View>
        )}
      </View>
    </View>
  );
});

const styles = StyleSheet.create({
  card: {
    marginHorizontal: 16,
    marginBottom: 12,
    borderRadius: 12,
    backgroundColor: colors.surface,
    padding: 16,
    flexDirection: 'row',
    alignItems: 'center',
    shadowColor: '#000',
    shadowOpacity: 0.06,
    shadowRadius: 4,
    shadowOffset: { width: 0, height: 2 },
    elevation: 2,
  },
  info: {
    flex: 1,
  },
  name: {
    fontSize: 16,
    fontWeight: '600',
    color: colors.foreground,
  },
  land: {
    marginTop: 2,
    fontSize: 12,
    color: colors.muted,
  },
  status: {
    marginLeft: 12,
    alignItems: 'flex-end',
  },
  waitContainer: {
    alignItems: 'flex-end',
  },
  waitTime: {
    fontSize: 20,
    fontWeight: '700',
    color: colors.foreground,
  },
  waitLabel: {
    fontSize: 12,
    color: colors.muted,
  },
  closedBadge: {
    backgroundColor: '#FEE2E2',
    borderRadius: 999,
    paddingHorizontal: 12,
    paddingVertical: 4,
  },
  closedText: {
    fontSize: 12,
    fontWeight: '500',
    color: colors.danger,
  },
});
