import { fireEvent, render, screen } from '@testing-library/react-native';
import React from 'react';

import { ParkCard } from '../ParkCard';
import type { Park } from '../../types';

const MOCK_PARK: Park = {
  id: 1,
  name: 'Six Flags Magic Mountain',
  country: 'United States',
  continent: 'North America',
  latitude: 34.4247,
  longitude: -118.5974,
  timezone: 'America/Los_Angeles',
  group: { id: 10, name: 'Six Flags Group' },
};

describe('ParkCard', () => {
  it('renders park name and country', () => {
    render(<ParkCard park={MOCK_PARK} onPress={jest.fn()} />);
    expect(screen.getByText('Six Flags Magic Mountain')).toBeTruthy();
    expect(screen.getByText('United States · North America')).toBeTruthy();
  });

  it('renders group name', () => {
    render(<ParkCard park={MOCK_PARK} onPress={jest.fn()} />);
    expect(screen.getByText('Six Flags Group')).toBeTruthy();
  });

  it('calls onPress with the park when tapped', () => {
    const onPress = jest.fn();
    render(<ParkCard park={MOCK_PARK} onPress={onPress} />);
    fireEvent.press(screen.getByRole('button'));
    expect(onPress).toHaveBeenCalledTimes(1);
    expect(onPress).toHaveBeenCalledWith(MOCK_PARK);
  });
});
