// Run three aggregate semantic model checks. Requires the configured connector and authentication; run npm run dev to see counts and diagnostics.
import { useCallback, useEffect, useRef, useState } from 'react';
import { querySemanticModel } from '@/hooks/use-semantic-model-query';
import { getErrorCause } from '@/lib/semantic-model-errors';
import q1 from '@/queries/spike/q1_totals_2013.dax?raw';
import q2 from '@/queries/spike/q2_touring_helmets_2013.dax?raw';
import q3 from '@/queries/spike/q3_addon_only_2013.dax?raw';
import { checkTable, type Check } from '@/spike/checks';

type Outcome = { check: Check; ms: number };
type Problem = { query: number; status: string; category: string; code: string; message: string; cause: string };
const queries = [q1, q2, q3];
const labels = [
  { name: 'Q1 New buyers in 2013', expected: '12521' },
  { name: 'Q2 Touring orders with helmets', expected: '41.1% (885 of 2154)' },
  { name: 'Q3 Returned within 90 days', expected: '11.0% (826 of 7500)' },
];
const causeText = (cause: unknown) => cause instanceof Error ? cause.message : cause === undefined ? '(none)' : String(cause);

export default function App() {
  const [outcomes, setOutcomes] = useState<Outcome[]>([]);
  const [problems, setProblems] = useState<Problem[]>([]);
  const [running, setRunning] = useState(true);
  const [total, setTotal] = useState<number | null>(null);
  const [runNumber, setRunNumber] = useState(0);
  const started = useRef(false);

  const run = useCallback(async () => {
    setRunning(true);
    setOutcomes([]);
    setProblems([]);
    setTotal(null);
    setRunNumber((n) => n + 1);
    const start = performance.now();
    let lastResult = start;
    for (const [i, query] of queries.entries()) {
      const queryStart = performance.now();
      try {
        const data = await querySemanticModel('sm_dwh_sales', query);
        lastResult = performance.now();
        const ms = lastResult - queryStart;
        if (data.status !== 'success') {
          setOutcomes((current) => [...current, { check: { ...labels[i], actual: 'Unavailable', pass: false }, ms }]);
          setProblems((current) => [...current, { query: i + 1, status: data.status, category: data.error.category, code: data.error.code ?? '(none)', message: data.error.message, cause: causeText(getErrorCause(data.error)) }]);
          continue;
        }
        const check = checkTable(i + 1, data.table);
        setOutcomes((current) => [...current, { check, ms }]);
        if (!check.pass) setProblems((current) => [...current, { query: i + 1, status: 'success', category: '(none)', code: '(none)', message: `Check failed: expected ${check.expected}; actual ${check.actual}.`, cause: '(none)' }]);
      } catch (error) {
        lastResult = performance.now();
        setOutcomes((current) => [...current, { check: { ...labels[i], actual: 'Unavailable', pass: false }, ms: lastResult - queryStart }]);
        setProblems((current) => [...current, { query: i + 1, status: 'exception', category: '(none)', code: '(none)', message: error instanceof Error ? error.message : String(error), cause: causeText(error instanceof Error ? error.cause : undefined) }]);
      }
    }
    setTotal(lastResult - start);
    setRunning(false);
  }, []);

  useEffect(() => {
    if (!started.current) { started.current = true; void run(); }
  }, [run]);

  return <main>
    <h1>Live query spike</h1>
    <p>{runNumber <= 1 ? 'First run' : `Re-run ${runNumber - 1}`} {running ? 'in progress' : 'complete'}</p>
    <button type="button" onClick={() => void run()} disabled={running}>Run again</button>
    <p>Total: {total === null ? 'Pending' : `${total.toFixed(1)} ms`}</p>
    <table><thead><tr><th>Check</th><th>Expected</th><th>Actual</th><th>Result</th><th>Milliseconds</th></tr></thead>
      <tbody>{outcomes.map(({ check, ms }) => <tr key={check.name}><td>{check.name}</td><td>{check.expected}</td><td>{check.actual}</td><td>{check.pass ? 'PASS' : 'FAIL'}</td><td>{ms.toFixed(1)}</td></tr>)}</tbody>
    </table>
    {problems.map((problem) => <div role="alert" key={problem.query}>
      <p>Q{problem.query}: {problem.status !== 'success' ? `data.status is ${problem.status}` : 'Check failed'}</p>
      <p>Category: {problem.category}</p><p>Code: {problem.code}</p><p>Message: {problem.message}</p><p>Cause: {problem.cause}</p>
    </div>)}
  </main>;
}
