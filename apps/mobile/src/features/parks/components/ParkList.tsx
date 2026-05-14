import { FlatList, View } from 'react-native';

import { Attribution } from '@/shared/components/Attribution';
import { ParkCard } from './ParkCard';
import type { Park } from '../types';

type Props = {
  parks: readonly Park[];
  onParkPress: (park: Park) => void;
  onRefresh: () => void;
  refreshing: boolean;
};

export function ParkList({ parks, onParkPress, onRefresh, refreshing }: Props) {
  return (
    <FlatList
      data={parks}
      keyExtractor={item => String(item.id)}
      renderItem={({ item }) => <ParkCard park={item} onPress={onParkPress} />}
      contentContainerStyle={{ paddingTop: 12, paddingBottom: 24 }}
      onRefresh={onRefresh}
      refreshing={refreshing}
      ListFooterComponent={<Attribution />}
      ListEmptyComponent={<View />}
    />
  );
}
