// Kapitel 10: zählt Things, die nicht erreichbar sind
rules.when().cron('15 * * * * ?').then(() => {
  if (items.OH_Perf_Monitoring.state === 'OFF') return;
  const offline = things.getThings()
    .filter((thing) => thing.isEnabled && thing.status === 'OFFLINE');
  items.OH_Perf_Offline.postUpdate(offline.length);
}).build('Performance Health Check', 'Things offline, einmal pro Minute',
  ['Performance'], 'perf-health');
