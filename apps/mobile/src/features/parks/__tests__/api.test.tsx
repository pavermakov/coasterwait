import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import { renderHook, waitFor } from '@testing-library/react-native';
import React from 'react';

import { useParks } from '../api';

const MOCK_PARKS_RESPONSE = {
  parks: [
    {
      id: 1,
      name: 'Test Park',
      country: 'USA',
      continent: 'North America',
      latitude: 34.0,
      longitude: -118.0,
      timezone: 'America/Los_Angeles',
      group: { id: 10, name: 'Test Group' },
    },
  ],
};

function makeWrapper() {
  const queryClient = new QueryClient({
    defaultOptions: { queries: { retry: false, gcTime: 0 } },
  });
  return {
    queryClient,
    wrapper: function Wrapper({ children }: { children: React.ReactNode }) {
      return <QueryClientProvider client={queryClient}>{children}</QueryClientProvider>;
    },
  };
}

describe('useParks', () => {
  beforeEach(() => {
    jest.resetAllMocks();
  });

  it('fetches and returns parks on success', async () => {
    global.fetch = jest.fn().mockResolvedValue({
      ok: true,
      json: () => Promise.resolve(MOCK_PARKS_RESPONSE),
    } as unknown as Response);

    const { queryClient, wrapper } = makeWrapper();
    const { result } = renderHook(() => useParks(), { wrapper });

    await waitFor(() => expect(result.current.isSuccess).toBe(true));
    expect(result.current.data?.parks).toHaveLength(1);
    expect(result.current.data?.parks[0]?.name).toBe('Test Park');
    queryClient.clear();
  });

  it('returns error state on fetch failure', async () => {
    global.fetch = jest.fn().mockResolvedValue({
      ok: false,
      status: 502,
      json: () =>
        Promise.resolve({ error: { code: 'upstream_unavailable', message: 'API down' } }),
    } as unknown as Response);

    const { queryClient, wrapper } = makeWrapper();
    const { result } = renderHook(() => useParks(), { wrapper });

    await waitFor(() => expect(result.current.isError).toBe(true));
    expect(result.current.error).toBeInstanceOf(Error);
    queryClient.clear();
  });
});
