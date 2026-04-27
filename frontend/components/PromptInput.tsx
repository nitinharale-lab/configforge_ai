'use client'
export default function PromptInput({ value, onChange }: { value: string; onChange: (v: string) => void }) {
  return <textarea value={value} onChange={(e) => onChange(e.target.value)} placeholder='Describe your app requirements...' className='w-full h-36 p-3 rounded bg-slate-900 border border-slate-700' />
}
