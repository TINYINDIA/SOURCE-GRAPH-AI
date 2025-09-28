import React, {useState} from 'react'

export default function App(){
  const [q, setQ] = useState('')
  const [hits, setHits] = useState([])
  async function doSearch(){
    const r = await fetch('/api/search/semantic', {method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify({q, k:10})})
    const j = await r.json()
    setHits(j.results || j.hits || [])
  }
  return (
    <div style={{padding:20}}>
      <h2>SG Starter — Search</h2>
      <input value={q} onChange={e=>setQ(e.target.value)} placeholder="Search..." style={{width:'60%'}} />
      <button onClick={doSearch}>Search</button>
      <ul>
        {hits.map((h,i)=>(<li key={i}><b>{h.get('path') or h.get('title') or ''}</b><pre>{(h.get('preview') or h.get('text') or '').slice(0,200)}</pre></li>))}
      </ul>
    </div>
  )
}
