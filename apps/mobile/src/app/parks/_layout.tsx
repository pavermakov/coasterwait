import { Stack } from 'expo-router';

export default function ParksLayout() {
  return (
    <Stack>
      <Stack.Screen
        name="index"
        options={{
          title: 'Parks',
          headerShown: true,
        }}
      />
      <Stack.Screen
        name="[parkId]/index"
        options={{
          title: 'Rides',
          headerShown: true,
          headerBackTitle: 'Parks',
        }}
      />
    </Stack>
  );
}
