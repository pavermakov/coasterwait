import { apiClient } from '../client';
import { AppError } from '../errors';

const MOCK_BASE = 'http://localhost:8000';

describe('apiClient.get', () => {
  beforeEach(() => {
    jest.resetAllMocks();
  });

  it('returns parsed JSON on success', async () => {
    global.fetch = jest.fn().mockResolvedValue({
      ok: true,
      json: () => Promise.resolve({ parks: [] }),
    } as unknown as Response);

    const result = await apiClient.get<{ parks: unknown[] }>('/v1/parks');
    expect(result.parks).toEqual([]);
    expect(fetch).toHaveBeenCalledWith(`${MOCK_BASE}/v1/parks`, expect.any(Object));
  });

  it('throws AppError with backend error shape on non-ok response', async () => {
    global.fetch = jest.fn().mockResolvedValue({
      ok: false,
      status: 502,
      json: () =>
        Promise.resolve({ error: { code: 'upstream_unavailable', message: 'API down' } }),
    } as unknown as Response);

    let caught: unknown;
    try {
      await apiClient.get('/v1/parks');
    } catch (err) {
      caught = err;
    }
    expect(caught).toBeInstanceOf(AppError);
    expect((caught as AppError).code).toBe('upstream_unavailable');
    expect((caught as AppError).status).toBe(502);
  });

  it('throws AppError with code "network_error" on fetch failure', async () => {
    global.fetch = jest.fn().mockRejectedValue(new TypeError('Network request failed'));

    let caught: unknown;
    try {
      await apiClient.get('/v1/parks');
    } catch (err) {
      caught = err;
    }
    expect(caught).toBeInstanceOf(AppError);
    expect((caught as AppError).code).toBe('network_error');
  });
});
