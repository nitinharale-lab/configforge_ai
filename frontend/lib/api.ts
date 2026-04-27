const API_BASE = process.env.NEXT_PUBLIC_API_BASE || 'http://localhost:8000'

export async function generate(prompt: string, mode: 'fast' | 'quality') {
  const res = await fetch(`${API_BASE}/generate`, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ prompt, mode }) })
  return res.json()
}

export async function evaluate(mode: 'fast' | 'quality') {
  const res = await fetch(`${API_BASE}/evaluate`, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ mode }) })
  return res.json()
}
