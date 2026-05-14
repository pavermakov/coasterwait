import { Linking, StyleSheet, Text, TouchableOpacity, View } from 'react-native';

import { colors } from '@/shared/theme/colors';

const QUEUE_TIMES_URL = 'https://queue-times.com';

export function Attribution() {
  return (
    <View style={styles.container}>
      <TouchableOpacity
        onPress={() => Linking.openURL(QUEUE_TIMES_URL)}
        accessibilityRole="link"
        accessibilityLabel="Powered by Queue-Times.com"
      >
        <Text style={styles.text}>Powered by Queue-Times.com</Text>
      </TouchableOpacity>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    alignItems: 'center',
    paddingVertical: 16,
  },
  text: {
    fontSize: 12,
    color: colors.muted,
  },
});
