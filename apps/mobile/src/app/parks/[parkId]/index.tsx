import { useLocalSearchParams } from 'expo-router';
import { StyleSheet, Text, View } from 'react-native';

import { useParkRides } from '@/features/parks/api';
import { RideList } from '@/features/rides/components/RideList';
import { EmptyState } from '@/shared/components/EmptyState';
import { ErrorState } from '@/shared/components/ErrorState';
import { LoadingState } from '@/shared/components/LoadingState';
import { colors } from '@/shared/theme/colors';

export default function ParkRidesScreen() {
  const { parkId: parkIdParam } = useLocalSearchParams<{ parkId: string }>();
  const parkId = Number(parkIdParam ?? '0');

  const { data, isLoading, isError, error, refetch, isFetching } = useParkRides(parkId);

  if (isLoading) return <LoadingState />;

  if (isError) {
    const message = error instanceof Error ? error.message : 'Failed to load rides';
    return <ErrorState message={message} onRetry={() => void refetch()} />;
  }

  const rides = data?.rides ?? [];
  const summary = data?.summary;

  if (rides.length === 0) {
    return <EmptyState message="No rides found for this park" />;
  }

  return (
    <View style={styles.container}>
      {summary && (
        <View style={styles.summary}>
          <Text style={styles.summaryText}>
            {summary.rides_open}/{summary.rides_total} open
            {summary.avg_wait_open != null
              ? ` · avg ${Math.round(summary.avg_wait_open)} min`
              : ''}
          </Text>
        </View>
      )}
      <RideList
        rides={rides}
        onRefresh={() => void refetch()}
        refreshing={isFetching && !isLoading}
      />
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: colors.surfaceMuted,
  },
  summary: {
    backgroundColor: colors.surface,
    paddingHorizontal: 16,
    paddingVertical: 12,
    shadowColor: '#000',
    shadowOpacity: 0.04,
    shadowRadius: 2,
    shadowOffset: { width: 0, height: 1 },
    elevation: 1,
  },
  summaryText: {
    fontSize: 14,
    fontWeight: '500',
    color: colors.foreground,
  },
});
