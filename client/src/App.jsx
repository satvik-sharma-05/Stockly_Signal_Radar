import React, { useState } from 'react'
import Scanner from './components/Scanner'
import CompanyList from './components/CompanyList'
import CompanyDetail from './components/CompanyDetail'
import Stats from './components/Stats'

function App() {
    const [companies, setCompanies] = useState([])
    const [selectedCompany, setSelectedCompany] = useState(null)
    const [loading, setLoading] = useState(false)
    const [stats, setStats] = useState(null)
    const [scanning, setScanning] = useState(false)

    return (
        <div className="min-h-screen bg-[#F5F1E8] relative overflow-hidden">
            {/* Subtle paper texture overlay */}
            <div className="fixed inset-0 pointer-events-none opacity-30">
                <div className="absolute inset-0" style={{
                    backgroundImage: `url("data:image/svg+xml,%3Csvg width='60' height='60' viewBox='0 0 60 60' xmlns='http://www.w3.org/2000/svg'%3E%3Cg fill='none' fill-rule='evenodd'%3E%3Cg fill='%239D6B53' fill-opacity='0.05'%3E%3Cpath d='M36 34v-4h-2v4h-4v2h4v4h2v-4h4v-2h-4zm0-30V0h-2v4h-4v2h4v4h2V6h4V4h-4zM6 34v-4H4v4H0v2h4v4h2v-4h4v-2H6zM6 4V0H4v4H0v2h4v4h2V6h4V4H6z'/%3E%3C/g%3E%3C/g%3E%3C/svg%3E")`
                }}></div>
            </div>

            {/* Content */}
            <div className="relative z-10">
                {/* Header */}
                <header className="border-b-2 border-[#D6C9B8] bg-white/80 backdrop-blur-sm sticky top-0 z-50 shadow-sm">
                    <div className="container mx-auto px-6 py-6">
                        <div className="flex items-center justify-between">
                            <div className="flex items-center gap-4 animate-slide-in-right">
                                <div className="w-12 h-12 bg-[#9D6B53] rounded-lg shadow-md flex items-center justify-center transition-transform duration-300 hover:scale-110">
                                    <span className="text-2xl">🎯</span>
                                </div>
                                <div>
                                    <h1 className="text-3xl font-black gradient-text" style={{ fontFamily: 'Georgia, serif' }}>
                                        Stockly Signal Radar
                                    </h1>
                                    <p className="text-[#7A6F5D] text-sm font-medium">AI-Powered Buying Signal Detector</p>
                                </div>
                            </div>

                            <div className="flex items-center gap-4">
                                {scanning && (
                                    <div className="flex items-center gap-3 px-4 py-2 bg-[#FAF8F3] rounded-xl border-2 border-[#9D6B53] animate-fade-in">
                                        <div className="relative">
                                            <div className="w-3 h-3 bg-[#9D6B53] rounded-full animate-ping absolute"></div>
                                            <div className="w-3 h-3 bg-[#9D6B53] rounded-full"></div>
                                        </div>
                                        <span className="text-sm font-semibold text-[#4A3F35]">Scanning...</span>
                                    </div>
                                )}
                                <Scanner
                                    setCompanies={setCompanies}
                                    setLoading={setLoading}
                                    setStats={setStats}
                                    setScanning={setScanning}
                                />
                            </div>
                        </div>
                    </div>
                </header>

                {/* Main content */}
                <main className="container mx-auto px-6 py-8">
                    {/* Beautiful Loading Overlay */}
                    {scanning && (
                        <div className="fixed inset-0 z-50 flex items-center justify-center bg-black/60 backdrop-blur-md animate-fade-in">
                            <div className="card-elevated p-12 max-w-md w-full mx-6 text-center animate-slide-in-up">
                                {/* Animated Scanner Icon */}
                                <div className="relative w-32 h-32 mx-auto mb-8">
                                    {/* Outer rotating ring */}
                                    <div className="absolute inset-0 border-4 border-[#9D6B53]/20 rounded-full"></div>
                                    <div className="absolute inset-0 border-4 border-transparent border-t-[#9D6B53] rounded-full animate-spin"></div>

                                    {/* Middle rotating ring */}
                                    <div className="absolute inset-4 border-4 border-[#C1946A]/20 rounded-full"></div>
                                    <div className="absolute inset-4 border-4 border-transparent border-t-[#C1946A] rounded-full animate-spin" style={{ animationDirection: 'reverse', animationDuration: '1.5s' }}></div>

                                    {/* Center icon */}
                                    <div className="absolute inset-0 flex items-center justify-center">
                                        <div className="text-5xl animate-pulse">🎯</div>
                                    </div>
                                </div>

                                {/* Status Text */}
                                <h2 className="text-2xl font-bold text-[#4A3F35] mb-3" style={{ fontFamily: 'Georgia, serif' }}>
                                    Scanning for Signals
                                </h2>
                                <p className="text-[#7A6F5D] mb-6">
                                    Analyzing job postings and detecting buying signals...
                                </p>

                                {/* Animated dots */}
                                <div className="flex justify-center gap-2 mb-6">
                                    <div className="w-3 h-3 bg-[#9D6B53] rounded-full animate-bounce"></div>
                                    <div className="w-3 h-3 bg-[#C1946A] rounded-full animate-bounce" style={{ animationDelay: '0.1s' }}></div>
                                    <div className="w-3 h-3 bg-[#B08968] rounded-full animate-bounce" style={{ animationDelay: '0.2s' }}></div>
                                </div>

                                {/* Progress steps */}
                                <div className="space-y-3 text-sm text-left">
                                    <div className="flex items-center gap-3 text-[#7A6F5D]">
                                        <div className="w-2 h-2 bg-[#9D6B53] rounded-full animate-pulse"></div>
                                        <span>Fetching job postings from APIs...</span>
                                    </div>
                                    <div className="flex items-center gap-3 text-[#7A6F5D]">
                                        <div className="w-2 h-2 bg-[#9D6B53] rounded-full animate-pulse" style={{ animationDelay: '0.2s' }}></div>
                                        <span>Detecting buying signals with AI...</span>
                                    </div>
                                    <div className="flex items-center gap-3 text-[#7A6F5D]">
                                        <div className="w-2 h-2 bg-[#9D6B53] rounded-full animate-pulse" style={{ animationDelay: '0.4s' }}></div>
                                        <span>Scoring and ranking companies...</span>
                                    </div>
                                </div>

                                {/* Subtle background pattern */}
                                <div className="absolute inset-0 opacity-5 pointer-events-none" style={{
                                    backgroundImage: `url("data:image/svg+xml,%3Csvg width='60' height='60' viewBox='0 0 60 60' xmlns='http://www.w3.org/2000/svg'%3E%3Cg fill='none' fill-rule='evenodd'%3E%3Cg fill='%239D6B53' fill-opacity='1'%3E%3Cpath d='M36 34v-4h-2v4h-4v2h4v4h2v-4h4v-2h-4zm0-30V0h-2v4h-4v2h4v4h2V6h4V4h-4zM6 34v-4H4v4H0v2h4v4h2v-4h4v-2H6zM6 4V0H4v4H0v2h4v4h2V6h4V4H6z'/%3E%3C/g%3E%3C/g%3E%3C/svg%3E")`
                                }}></div>
                            </div>
                        </div>
                    )}

                    {/* Stats Dashboard */}
                    {stats && (
                        <div className="animate-slide-in-up">
                            <Stats stats={stats} />
                        </div>
                    )}

                    {/* Companies List */}
                    <div className="mt-8 animate-slide-in-up" style={{ animationDelay: '0.2s' }}>
                        <CompanyList
                            companies={companies}
                            loading={loading}
                            scanning={scanning}
                            onSelectCompany={setSelectedCompany}
                            selectedCompany={selectedCompany}
                        />
                    </div>
                </main>
            </div>

            {/* Company Detail Modal */}
            {selectedCompany && (
                <CompanyDetail
                    company={selectedCompany}
                    onClose={() => setSelectedCompany(null)}
                />
            )}
        </div>
    )
}

export default App
