
import { useState, useEffect } from "react"
import axios from "axios"

export default function Home() {
  const [sites, setSites] = useState([])

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) return
    axios.get("http://localhost:8000/sites/", {
      headers: { Authorization: `Bearer ${token}` }
    }).then(res => setSites(res.data))
  }, [])

  return (
    <div style={{padding:40}}>
      <h1>Tenant Portfolio</h1>
      {sites.map(s => (
        <div key={s.id}>
          {s.name} — {s.capacity_mw} MW — ${s.annual_revenue}
        </div>
      ))}
    </div>
  )
}
