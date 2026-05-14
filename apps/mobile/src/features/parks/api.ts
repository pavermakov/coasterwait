import { useQuery } from '@tanstack/react-query';
import { apiClient } from '@/shared/api/client';
import type { ParkRidesResponse, ParksResponse } from './types';

export function useParks() {
  return useQuery({
    queryKey: ['parks'] as const,
    queryFn: () => apiClient.get<ParksResponse>('/v1/parks'),
  });
}

export function useParkRides(parkId: number) {
  return useQuery({
    queryKey: ['parks', parkId, 'rides'] as const,
    queryFn: () => apiClient.get<ParkRidesResponse>(`/v1/parks/${parkId}/rides`),
    enabled: parkId > 0,
  });
}
