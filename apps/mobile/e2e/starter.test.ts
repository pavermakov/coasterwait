describe('Parks list smoke test', () => {
  beforeAll(async () => {
    await device.launchApp({ newInstance: true });
  });

  afterAll(async () => {
    await device.terminateApp();
  });

  it('should display at least one park card after launch', async () => {
    await waitFor(element(by.id('parks-list')))
      .toBeVisible()
      .withTimeout(10000);

    await expect(element(by.id('park-card')).atIndex(0)).toBeVisible();
  });
});
