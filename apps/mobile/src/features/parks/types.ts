export type ParkGroup = {
  readonly id: number;
  readonly name: string;
};

export type Park = {
  readonly id: number;
  readonly name: string;
  readonly country: string;
  readonly continent: string;
  readonly latitude: number;
  readonly longitude: number;
  readonly timezone: string;
  readonly group: ParkGroup;
};

export type ParksResponse = {
  readonly parks: readonly Park[];
};

export type RidesSummary = {
  readonly rides_total: number;
  readonly rides_open: number;
  readonly rides_closed: number;
  readonly avg_wait_open: number | null;
  readonly max_wait: number;
  readonly last_updated: string;
};

export type Ride = {
  readonly id: number;
  readonly name: string;
  readonly land_id: number | null;
  readonly land_name: string | null;
  readonly is_open: boolean;
  readonly wait_time: number;
  readonly last_updated: string;
};

export type ParkRidesResponse = {
  readonly park_id: number;
  readonly summary: RidesSummary;
  readonly rides: readonly Ride[];
};
