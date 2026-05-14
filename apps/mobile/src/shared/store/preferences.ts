import { MMKV } from 'react-native-mmkv';
import { create } from 'zustand';
import { createJSONStorage, persist } from 'zustand/middleware';

const storage = new MMKV({ id: 'preferences' });

const mmkvStorage = {
  getItem: (key: string): string | null => storage.getString(key) ?? null,
  setItem: (key: string, value: string): void => storage.set(key, value),
  removeItem: (key: string): void => storage.delete(key),
};

type PreferencesState = {
  lastViewedParkId: number | null;
  setLastViewedParkId: (id: number) => void;
};

export const usePreferencesStore = create<PreferencesState>()(
  persist(
    set => ({
      lastViewedParkId: null,
      setLastViewedParkId: (id: number) => set({ lastViewedParkId: id }),
    }),
    {
      name: 'preferences',
      storage: createJSONStorage(() => mmkvStorage),
    },
  ),
);
