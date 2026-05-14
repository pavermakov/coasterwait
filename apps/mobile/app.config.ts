import { ExpoConfig, ConfigContext } from 'expo/config';

const ENV = process.env['APP_ENV'] ?? 'development';

const apiBaseUrls: Record<string, string> = {
  development: 'http://localhost:8000',
  staging: 'https://api-staging.example.com',
  production: 'https://api.example.com',
};

export default ({ config }: ConfigContext): ExpoConfig => ({
  ...config,
  name: 'CoasterWait',
  slug: 'coasterwait',
  version: '1.0.0',
  orientation: 'portrait',
  scheme: 'coasterwait',
  userInterfaceStyle: 'automatic',
  newArchEnabled: true,
  ios: {
    supportsTablet: false,
    bundleIdentifier: 'com.coasterwait.app',
  },
  android: {
    package: 'com.coasterwait.app',
    adaptiveIcon: {
      backgroundColor: '#2563EB',
    },
  },
  plugins: ['expo-router'],
  experiments: {
    typedRoutes: true,
  },
  extra: {
    apiBaseUrl: apiBaseUrls[ENV] ?? apiBaseUrls['development'],
    eas: {
      projectId: 'placeholder',
    },
  },
});
