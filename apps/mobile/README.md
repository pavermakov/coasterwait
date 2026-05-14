# CoasterWait Mobile

React Native (Expo) app showing live rollercoaster wait times.

## Prerequisites

- **Node 20+** and **npm**
- **Xcode** (for iOS simulator)
- **Expo CLI** — installed automatically via `npx`
- **Backend running** — see `backend/` at repo root

## Quick start

```bash
npm install
cp .env.example .env
npx expo start
# Press i to open iOS simulator
```

## Commands

| Command | Action |
|---|---|
| `npm start` | Start Expo dev server |
| `npm run ios` | Run on iOS simulator |
| `npm test` | Jest unit/component tests |
| `npm run lint` | ESLint |
| `npm run typecheck` | TypeScript check |
| `npm run format` | Prettier |
| `npm run e2e:build` | Build for Detox |
| `npm run e2e:test` | Run Detox E2E tests |

## Reaching the local backend

The API base URL is set per `APP_ENV` in `app.config.ts`:

| Target | URL |
|---|---|
| iOS Simulator | `http://localhost:8000` (default) |
| Android Emulator | `http://10.0.2.2:8000` |
| Real device (Wi-Fi) | `http://<mac-lan-ip>:8000` |

For a real device, also start the backend with:
```bash
uv run uvicorn app.main:app --host 0.0.0.0 --reload
```

Set `APP_ENV=staging` or `APP_ENV=production` to switch API targets.

## Project structure

```
src/
  app/              Expo Router screens and layouts
  features/         Feature-scoped code (api, components, types)
    parks/          Park list + rides feature
    rides/          Ride display components
  shared/           Cross-feature primitives
    api/            Fetch client, error mapping, config
    components/     LoadingState, ErrorState, EmptyState, Attribution
    hooks/          useDebouncedValue
    store/          Zustand stores (preferences)
    theme/          Color design tokens
e2e/                Detox E2E tests
```
