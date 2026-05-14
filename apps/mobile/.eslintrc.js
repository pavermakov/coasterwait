module.exports = {
  root: true,
  extends: ['expo', 'prettier'],
  plugins: [],
  rules: {
    'no-console': 'warn',
    'expo/use-dom-exports': 'off',
  },
  ignorePatterns: ['node_modules/', '.expo/', 'dist/', 'e2e/'],
  settings: {
    'import/resolver': {
      alias: {
        map: [['@', './src']],
        extensions: ['.ts', '.tsx'],
      },
    },
  },
};
