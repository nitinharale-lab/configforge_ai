export default function ValidationPanel({ report }: { report: any }) {
  return <pre className='bg-slate-900 p-3 rounded text-xs'>{JSON.stringify(report || {}, null, 2)}</pre>
}
