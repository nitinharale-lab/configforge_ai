export default function PipelineTrace({ trace }: { trace: any[] }) {
  return <pre className='bg-slate-900 p-3 rounded text-xs overflow-auto'>{JSON.stringify(trace || [], null, 2)}</pre>
}
