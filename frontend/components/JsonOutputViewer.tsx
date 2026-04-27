export default function JsonOutputViewer({ data }: { data: any }) {
  return <pre className='bg-slate-900 p-3 rounded text-xs overflow-auto max-h-[480px]'>{JSON.stringify(data || {}, null, 2)}</pre>
}
