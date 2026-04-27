'use client'
import { useState } from 'react'
import PromptInput from '@/components/PromptInput'
import ModeSelector from '@/components/ModeSelector'
import PipelineTrace from '@/components/PipelineTrace'
import JsonOutputViewer from '@/components/JsonOutputViewer'
import ValidationPanel from '@/components/ValidationPanel'
import RuntimePanel from '@/components/RuntimePanel'
import MetricsDashboard from '@/components/MetricsDashboard'
import AssumptionsPanel from '@/components/AssumptionsPanel'
import { generate } from '@/lib/api'

export default function HomePage() {
  const [prompt, setPrompt] = useState('Build a CRM with login, contacts, dashboard, role-based access, and premium plan with payments. Admins can see analytics.')
  const [mode, setMode] = useState<'fast' | 'quality'>('quality')
  const [result, setResult] = useState<any>(null)

  const onGenerate = async () => setResult(await generate(prompt, mode))
  const onDownload = () => {
    const blob = new Blob([JSON.stringify(result?.final_config || {}, null, 2)], { type: 'application/json' })
    const url = URL.createObjectURL(blob)
    const a = document.createElement('a')
    a.href = url
    a.download = 'configforge-final-config.json'
    a.click()
  }

  return (
    <main className='p-6 space-y-4'>
      <h1 className='text-3xl font-bold'>ConfigForge AI</h1>
      <p className='text-slate-300'>Compiler-style AI app generator</p>
      <PromptInput value={prompt} onChange={setPrompt} />
      <div className='flex gap-3 items-center'>
        <ModeSelector mode={mode} onChange={setMode} />
        <button onClick={onGenerate} className='bg-green-600 px-3 py-2 rounded'>Generate</button>
        <button onClick={onDownload} className='bg-slate-700 px-3 py-2 rounded'>Download JSON</button>
      </div>
      <h2 className='font-semibold'>Pipeline Trace</h2><PipelineTrace trace={result?.final_config?.pipeline_trace || []} />
      <h2 className='font-semibold'>Final JSON</h2><JsonOutputViewer data={result?.final_config} />
      <h2 className='font-semibold'>Validation Report</h2><ValidationPanel report={result?.validation_report} />
      <h2 className='font-semibold'>Repair Report</h2><ValidationPanel report={result?.repair_report} />
      <h2 className='font-semibold'>Runtime Report</h2><RuntimePanel report={result?.runtime_report} />
      <h2 className='font-semibold'>Metrics</h2><MetricsDashboard metrics={result?.metrics} />
      <h2 className='font-semibold'>Assumptions & Warnings</h2><AssumptionsPanel config={result?.final_config} />
    </main>
  )
}
