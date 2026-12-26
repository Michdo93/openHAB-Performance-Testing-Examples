// Kapitel 10: Heap, Threads und Garbage Collection direkt aus der JVM lesen
const Factory = Java.type('java.lang.management.ManagementFactory');
const MB = 1024 * 1024;

rules.when().cron('0/30 * * * * ?').then(() => {
  if (items.OH_Perf_Monitoring.state === 'OFF') return;

  const heap = Factory.getMemoryMXBean().getHeapMemoryUsage().getUsed() / MB;
  const threads = Factory.getThreadMXBean().getThreadCount();
  let gcMs = 0;
  Java.from(Factory.getGarbageCollectorMXBeans()).forEach((gc) => {
    gcMs += Math.max(0, gc.getCollectionTime());
  });

  // Der Zähler wächst seit dem Start; aussagekräftig ist erst die Differenz
  const jetzt = Date.now();
  const vorher = cache.private.get('gc');
  if (vorher) {
    const anteil = (gcMs - vorher.gcMs) / (jetzt - vorher.zeit) * 100;
    items.OH_Perf_GC.postUpdate(anteil.toFixed(3));
  }
  cache.private.put('gc', { gcMs, zeit: jetzt });

  items.OH_Perf_Heap.postUpdate(heap.toFixed(0));
  items.OH_Perf_Threads.postUpdate(threads);
}).build('Performance JVM Monitor', 'Heap, Threads und GC alle 30 s',
  ['Performance'], 'perf-jvm-monitor');
