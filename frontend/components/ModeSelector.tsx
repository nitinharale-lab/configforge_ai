'use client'
import { Mode } from '@/lib/types'
export default function ModeSelector({ mode, onChange }: { mode: Mode; onChange: (m: Mode) => void }) {
  return (
    <div className='flex gap-3'>
      {(['fast', 'quality'] as Mode[]).map((m) => (
        <button key={m} onClick={() => onChange(m)} className={`px-3 py-1 rounded ${mode === m ? 'bg-blue-600' : 'bg-slate-700'}`}>{m}</button>
      ))}
    </div>
  )
}
