import { useRouter } from 'expo-router';
import { StyleSheet, View } from 'react-native';

import { useParks } from '@/features/parks/api';
import { ParkList } from '@/features/parks/components/ParkList';
import type { Park } from '@/features/parks/types';
import { EmptyState } from '@/shared/components/EmptyState';
import { ErrorState } from '@/shared/components/ErrorState';
import { LoadingState } from '@/shared/components/LoadingState';
import { colors } from '@/shared/theme/colors';

export default function ParksListScreen() {
  const router = useRouter();
  const { data, isLoading, isError, error, refetch, isFetching } = useParks();

  if (isLoading) return <LoadingState />;

  if (isError) {
    const message = error instanceof Error ? error.message : 'Failed to load parks';
    return <ErrorState message={message} onRetry={() => void refetch()} />;
  }

  const parks = data?.parks ?? [];

  if (parks.length === 0) {
    return <EmptyState message="No parks found" />;
  }

  function handleParkPress(park: Park) {
    router.push(`/parks/${park.id}`);
  }

  return (
    <View style={styles.container}>
      <ParkList
        parks={parks}
        onParkPress={handleParkPress}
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
});
