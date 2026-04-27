export default function MetricsDashboard({ metrics }: { metrics: any }) {
  return <pre className='bg-slate-900 p-3 rounded text-xs'>{JSON.stringify(metrics || {}, null, 2)}</pre>
}
