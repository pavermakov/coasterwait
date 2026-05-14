import { useMemo } from 'react';
import { FlatList } from 'react-native';

import type { Ride } from '@/features/parks/types';
import { Attribution } from '@/shared/components/Attribution';
import { RideCard } from './RideCard';

type Props = {
  rides: readonly Ride[];
  onRefresh: () => void;
  refreshing: boolean;
};

function sortRides(rides: readonly Ride[]): Ride[] {
  return [...rides].sort((a, b) => {
    if (a.is_open !== b.is_open) return a.is_open ? -1 : 1;
    return b.wait_time - a.wait_time;
  });
}

export function RideList({ rides, onRefresh, refreshing }: Props) {
  const sorted = useMemo(() => sortRides(rides), [rides]);

  return (
    <FlatList
      data={sorted}
      keyExtractor={item => String(item.id)}
      renderItem={({ item }) => <RideCard ride={item} />}
      contentContainerStyle={{ paddingTop: 12, paddingBottom: 24 }}
      onRefresh={onRefresh}
      refreshing={refreshing}
      ListFooterComponent={<Attribution />}
    />
  );
}
