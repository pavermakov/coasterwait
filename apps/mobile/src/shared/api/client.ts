import { API_BASE_URL } from './config';
import { AppError, type BackendErrorShape } from './errors';

const TIMEOUT_MS = 10000;

async function get<T>(path: string): Promise<T> {
  const url = `${API_BASE_URL}${path}`;
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), TIMEOUT_MS);

  let response: Response;
  try {
    response = await fetch(url, { signal: controller.signal });
  } catch (err) {
    if (err instanceof Error && err.name === 'AbortError') {
      throw new AppError('timeout', 'Request timed out', 408);
    }
    throw new AppError('network_error', 'Network request failed', 0);
  } finally {
    clearTimeout(timer);
  }

  if (!response.ok) {
    let body: unknown;
    try {
      body = await response.json();
    } catch {
      throw new AppError('unknown_error', `HTTP ${response.status}`, response.status);
    }
    const shaped = body as BackendErrorShape;
    if (shaped?.error?.code) {
      throw new AppError(shaped.error.code, shaped.error.message, response.status);
    }
    throw new AppError('unknown_error', `HTTP ${response.status}`, response.status);
  }

  return response.json() as Promise<T>;
}

export const apiClient = { get };
