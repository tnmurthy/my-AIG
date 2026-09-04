import React, { useEffect, useState } from 'react'

function App() {
  const [data, setData] = useState([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    fetch('/data/latest_summary.json')
      .then(res => res.json())
      .then(d => {
        setData(d)
        setLoading(false)
      })
      .catch(err => {
        console.error("Error loading data:", err)
        setLoading(false)
      })
  }, [])

  return (
    <div className="min-h-screen bg-slate-100 p-8">
      <header className="max-w-4xl mx-auto mb-12">
        <h1 className="text-3xl font-bold text-telangana-navy mb-2">Telangana.live Civic Portal</h1>
        <p className="text-slate-600">Powered by AIGen — Zero AI Runtime Streaming Engine</p>
      </header>

      <main className="max-w-4xl mx-auto grid grid-cols-1 md:grid-cols-3 gap-6">
        {/* Real-time Rates Card */}
        <div className="md:col-span-2 glass-card rounded-2xl p-6">
          <div className="flex justify-between items-center mb-6">
            <h2 className="text-xl font-bold text-slate-800">Daily Gold Rates (24K)</h2>
            <span className="bg-telangana-teal/10 text-telangana-teal px-3 py-1 rounded-full text-sm font-medium">Live</span>
          </div>

          {loading ? (
            <div className="animate-pulse flex space-y-4 flex-col">
              <div className="h-4 bg-slate-200 rounded w-3/4"></div>
              <div className="h-4 bg-slate-200 rounded w-1/2"></div>
            </div>
          ) : (
            <div className="space-y-4">
              {data.map((item, i) => (
                <div key={i} className="flex justify-between items-center p-4 bg-slate-50 rounded-xl hover:bg-white transition-colors duration-200 border border-transparent hover:border-telangana-teal/20">
                  <span className="font-semibold text-slate-700">{item.city}</span>
                  <span className="text-lg font-bold text-telangana-navy">₹{item.avg_price_24k.toLocaleString()}</span>
                </div>
              ))}
            </div>
          )}
        </div>

        {/* Sidebar Cards */}
        <div className="space-y-6">
          <div className="bg-telangana-navy text-white rounded-2xl p-6 shadow-lg">
            <h3 className="text-lg font-bold mb-2">Emergency Mode</h3>
            <p className="text-blue-100 text-sm mb-4">No active alerts for Hyderabad.</p>
            <button className="w-full py-2 bg-white/10 hover:bg-white/20 rounded-lg text-sm font-semibold transition-colors">
              View NDMA Guidelines
            </button>
          </div>

          <div className="glass-card rounded-2xl p-6">
            <h3 className="text-lg font-bold text-slate-800 mb-2">Metro Crowd</h3>
            <div className="flex items-center space-x-2 text-telangana-teal">
              <div className="w-3 h-3 bg-telangana-teal rounded-full animate-ping"></div>
              <span className="text-sm font-medium">Moderate at Raidurg</span>
            </div>
          </div>
        </div>
      </main>

      <footer className="max-w-4xl mx-auto mt-12 text-center text-slate-400 text-xs">
        &copy; 2026 Team Digi Nexus · AIGen Architecture v4
      </footer>
    </div>
  )
}

export default App
