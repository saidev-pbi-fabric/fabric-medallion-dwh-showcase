// Mount the authenticated explorer after its decision cache loads. Run npm run build at the app root.
import { useEffect, useState } from 'react';
import shell from './explorer/shell.html?raw';
import { startExplorer } from './explorer/main';
import { rayfinStore } from './explorer/rayfin-store';
import type { DecisionStore } from './explorer/decisions';
import { loadLiveSnapshot } from './explorer/live';
import { setSnapshot } from './explorer/data';

function Explorer({ store }: { store: DecisionStore }) {
  useEffect(() => { startExplorer(store); }, [store]);
  return <div id="explorer" dangerouslySetInnerHTML={{ __html: shell }} />;
}
function App() {
  const [store, setStore] = useState<DecisionStore | null>(null);
  const [error, setError] = useState<Error | null>(null);
  const [attempt, setAttempt] = useState(0);
  useEffect(() => {
    let active = true;
    const next = rayfinStore();
    Promise.all([loadLiveSnapshot(), next.load()]).then(([snapshot]) => {
      if (active) { setSnapshot(snapshot); setStore(next); }
    }).catch((e: unknown) => { if (active) setError(e instanceof Error ? e : new Error('Could not load data.')); });
    return () => { active = false; };
  }, [attempt]);
  if (error) {
    const diagnostic = error as Error & {category?: string; code?: string};
    return <div role="alert"><p>{error.message} (category: {diagnostic.category ?? 'unknown'}, code: {diagnostic.code ?? 'unknown'})</p><button onClick={() => { setError(null); setStore(null); setAttempt(value => value + 1); }}>Retry</button></div>;
  }
  return store ? <Explorer store={store} /> : <p role="status">Loading from the semantic model</p>;
}
export default App;
