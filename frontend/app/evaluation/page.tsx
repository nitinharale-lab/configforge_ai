'use client'
import { useState } from 'react'
import { evaluate } from '@/lib/api'

export default function EvalPage() {
  const [data, setData] = useState<any>(null)
  return (
    <main className='p-6 space-y-4'>
      <h1 className='text-2xl font-bold'>Evaluation Dashboard</h1>
      <button onClick={async () => setData(await evaluate('quality'))} className='bg-blue-600 px-3 py-2 rounded'>Run Benchmark</button>
      <pre className='bg-slate-900 p-3 rounded text-xs overflow-auto max-h-[650px]'>{JSON.stringify(data || {}, null, 2)}</pre>
    </main>
  )
}
