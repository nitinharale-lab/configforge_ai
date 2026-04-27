export default function AssumptionsPanel({ config }: { config: any }) {
  return <pre className='bg-slate-900 p-3 rounded text-xs'>{JSON.stringify({ assumptions: config?.metadata?.assumptions || [], warnings: config?.metadata?.warnings || [] }, null, 2)}</pre>
}
