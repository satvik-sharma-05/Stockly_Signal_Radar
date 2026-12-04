import React, { useState } from 'react'
import axios from 'axios'

function Scanner({ setCompanies, setLoading, setStats, setScanning }) {
    const [query, setQuery] = useState('material planner manufacturing')
    const [location, setLocation] = useState('United States')
    const [showConfig, setShowConfig] = useState(false)
    const [isScanning, setIsScanning] = useState(false)

    const handleScan = async () => {
        setIsScanning(true)
        setScanning(true)
        setLoading(true)
        setShowConfig(false)

        try {
            const response = await axios.post('http://localhost:8000/api/scan', {
                query,
                location,
                max_results: 50,
                sources: ['jobs']
            })

            // Fetch companies
            const companiesRes = await axios.get('http://localhost:8000/api/companies')
            setCompanies(companiesRes.data.companies || [])

            // Fetch stats
            const statsRes = await axios.get('http://localhost:8000/api/stats')
            setStats(statsRes.data)

            // Brief pause to show completion
            await new Promise(resolve => setTimeout(resolve, 500))

        } catch (error) {
            console.error('Scan error:', error)
            const errorMsg = error.response?.data?.detail || error.message
            alert(`Scan Error: ${errorMsg}\n\nPlease check:\n1. Backend is running (port 8000)\n2. API keys are configured\n3. Network connection`)
        } finally {
            setIsScanning(false)
            setScanning(false)
            setLoading(false)
        }
    }

    return (
        <div className="relative">
            <button
                onClick={() => setShowConfig(!showConfig)}
                disabled={isScanning}
                className="btn-primary flex items-center gap-3 group disabled:opacity-50 disabled:cursor-not-allowed"
            >
                {!isScanning ? (
                    <>
                        <span className="text-xl transform group-hover:scale-125 transition-transform duration-300">▶</span>
                        <span>RUN SCAN</span>
                    </>
                ) : (
                    <>
                        <div className="w-4 h-4 border-2 border-white border-t-transparent rounded-full animate-spin"></div>
                        <span>SCANNING...</span>
                    </>
                )}
            </button>

            {/* Config Dropdown */}
            {showConfig && (
                <>
                    <div
                        className="fixed inset-0 z-40 bg-black/40 backdrop-blur-sm animate-fade-in"
                        onClick={() => setShowConfig(false)}
                    ></div>
                    <div className="absolute right-0 mt-4 w-[500px] card-elevated p-8 z-50 animate-slide-in-up">
                        <h3 className="text-2xl font-bold mb-6 text-[#4A3F35]" style={{ fontFamily: 'Georgia, serif' }}>Scan Configuration</h3>

                        <div className="space-y-6">
                            <div>
                                <label className="block text-xs font-bold text-[#7A6F5D] uppercase tracking-wider mb-3">
                                    Search Query
                                </label>
                                <input
                                    type="text"
                                    value={query}
                                    onChange={(e) => setQuery(e.target.value)}
                                    disabled={isScanning}
                                    className="input w-full disabled:opacity-50 disabled:cursor-not-allowed"
                                    placeholder="e.g., material planner manufacturing"
                                />
                            </div>

                            <div>
                                <label className="block text-xs font-bold text-[#7A6F5D] uppercase tracking-wider mb-3">
                                    Location
                                </label>
                                <input
                                    type="text"
                                    value={location}
                                    onChange={(e) => setLocation(e.target.value)}
                                    disabled={isScanning}
                                    className="input w-full disabled:opacity-50 disabled:cursor-not-allowed"
                                    placeholder="e.g., United States"
                                />
                            </div>

                            <div className="pt-6 border-t-2 border-[#E8DCC4] flex gap-3">
                                <button
                                    onClick={() => setShowConfig(false)}
                                    disabled={isScanning}
                                    className="btn-ghost flex-1 disabled:opacity-50 disabled:cursor-not-allowed"
                                >
                                    Cancel
                                </button>
                                <button
                                    onClick={handleScan}
                                    disabled={isScanning}
                                    className="btn-primary flex-1 disabled:opacity-50 disabled:cursor-not-allowed"
                                >
                                    {!isScanning ? '🚀 START SCAN' : 'SCANNING...'}
                                </button>
                            </div>
                        </div>
                    </div>
                </>
            )}
        </div>
    )
}

export default Scanner
