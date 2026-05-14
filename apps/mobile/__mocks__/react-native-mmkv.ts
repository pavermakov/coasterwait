const store = new Map<string, string>();

export const MMKV = jest.fn().mockImplementation(() => ({
  getString: (key: string) => store.get(key),
  set: (key: string, value: string) => store.set(key, value),
  delete: (key: string) => store.delete(key),
  contains: (key: string) => store.has(key),
  clearAll: () => store.clear(),
}));
