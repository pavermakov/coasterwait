import Constants from 'expo-constants';

function getApiBaseUrl(): string {
  const url = Constants.expoConfig?.extra?.['apiBaseUrl'];
  if (typeof url !== 'string' || !url) {
    throw new Error('apiBaseUrl is not configured in app.config.ts');
  }
  return url;
}

export const API_BASE_URL = getApiBaseUrl();
