import React, { useState } from 'react'

function CompanyList({ companies, loading, onSelectCompany, selectedCompany, scanning }) {
    const [tierFilter, setTierFilter] = useState('all')
    const [expandedRow, setExpandedRow] = useState(null)

    const filteredCompanies = tierFilter === 'all'
        ? companies
        : companies.filter(c => c.tier === tierFilter)

    const getTierBadge = (tier) => {
        switch (tier) {
            case 'Hot': return 'badge-hot'
            case 'Warm': return 'badge-warm'
            case 'Watch': return 'badge-watch'
            default: return 'badge-watch'
        }
    }

    const getSignalDots = (numSignals) => {
        const dots = []
        for (let i = 0; i < 5; i++) {
            dots.push(
                <span
                    key={i}
                    className={i < numSignals ? 'signal-dot-filled' : 'signal-dot-empty'}
                    style={{ animationDelay: `${i * 0.1}s` }}
                ></span>
            )
        }
        return dots
    }

    if (loading) {
        return (
            <div className="card p-12">
                <div className="mb-6 text-center">
                    <div className="inline-flex items-center gap-3 px-6 py-3 bg-[#FAF8F3] rounded-xl border-2 border-[#9D6B53]">
                        <div className="w-5 h-5 border-3 border-[#9D6B53] border-t-transparent rounded-full animate-spin"></div>
                        <span className="text-[#4A3F35] font-semibold">Loading results...</span>
                    </div>
                </div>
                <div className="space-y-4">
                    {[1, 2, 3, 4, 5].map(i => (
                        <div key={i} className="h-20 bg-gradient-to-r from-[#FAF8F3] via-white to-[#FAF8F3] animate-shimmer rounded-xl border-2 border-[#E8DCC4]"></div>
                    ))}
                </div>
                <p className="mt-6 text-center text-[#7A6F5D] font-medium">
                    Analyzing companies and detecting signals...
                </p>
            </div>
        )
    }

    if (companies.length === 0) {
        return (
            <div className="card p-16 text-center">
                <div className="text-6xl mb-6">🎯</div>
                <div className="text-3xl font-bold text-[#4A3F35] mb-4" style={{ fontFamily: 'Georgia, serif' }}>
                    No companies scanned yet
                </div>
                <p className="text-[#7A6F5D] mb-8 max-w-md mx-auto">
                    Click the <span className="font-bold text-[#9D6B53]">RUN SCAN</span> button above to discover companies with buying signals
                </p>
                <div className="inline-flex items-center gap-3 px-6 py-3 bg-[#FAF8F3] rounded-xl border-2 border-[#E8DCC4]">
                    <span className="text-[#9D8B7A] text-sm">Expected: ~40 companies · ~120 docs</span>
                </div>
            </div>
        )
    }

    return (
        <div className="card">
            {/* Header */}
            <div className="p-6 border-b-2 border-[#E8DCC4] flex justify-between items-center bg-[#FAF8F3]">
                <div className="flex items-center gap-4">
                    <h2 className="text-2xl font-black text-[#4A3F35]" style={{ fontFamily: 'Georgia, serif' }}>Companies</h2>
                    <div className="px-4 py-2 bg-[#9D6B53] rounded-xl shadow-sm">
                        <span className="text-lg font-black mono text-[#F5F1E8]">{filteredCompanies.length}</span>
                    </div>
                </div>

                <div className="flex gap-3">
                    <select
                        value={tierFilter}
                        onChange={(e) => setTierFilter(e.target.value)}
                        disabled={scanning || loading}
                        className="input px-4 py-2 cursor-pointer font-semibold disabled:opacity-50 disabled:cursor-not-allowed"
                    >
                        <option value="all">All Tiers</option>
                        <option value="Hot">Hot</option>
                        <option value="Warm">Warm</option>
                        <option value="Watch">Watch</option>
                    </select>
                    <button
                        onClick={async () => {
                            try {
                                const response = await fetch('http://localhost:8000/api/export/csv')
                                const data = await response.json()
                                const blob = new Blob([data.csv], { type: 'text/csv' })
                                const url = window.URL.createObjectURL(blob)
                                const a = document.createElement('a')
                                a.href = url
                                a.download = `stockly_signals_${new Date().toISOString().split('T')[0]}.csv`
                                a.click()
                                window.URL.revokeObjectURL(url)
                            } catch (error) {
                                alert('Error exporting: ' + error.message)
                            }
                        }}
                        disabled={scanning || loading || companies.length === 0}
                        className="btn-ghost px-4 py-2 disabled:opacity-50 disabled:cursor-not-allowed"
                    >
                        📥 Export CSV
                    </button>
                </div>
            </div>

            {/* Companies */}
            <div className="divide-y-2 divide-[#E8DCC4]">
                {filteredCompanies.map((company, idx) => (
                    <div
                        key={company.domain || idx}
                        className="animate-fade-in"
                        style={{ animationDelay: `${idx * 0.1}s` }}
                    >
                        <div
                            onClick={() => setExpandedRow(expandedRow === idx ? null : idx)}
                            className="table-row p-6 grid grid-cols-12 gap-4 items-center"
                        >
                            {/* Company Name */}
                            <div className="col-span-5">
                                <div className="text-lg font-bold text-[#4A3F35] mb-2 hover:text-[#9D6B53] transition-colors">
                                    {company.company}
                                </div>
                                <div className="flex flex-wrap gap-2">
                                    {company.top_signals.slice(0, 3).map((signal, i) => (
                                        <span
                                            key={i}
                                            className="px-2 py-1 bg-[#FAF8F3] rounded-lg text-xs text-[#7A6F5D] border border-[#E8DCC4]"
                                        >
                                            {signal}
                                        </span>
                                    ))}
                                </div>
                            </div>

                            {/* Score */}
                            <div className="col-span-2 text-right">
                                <div className={`text-3xl font-black mono ${company.score >= 10 ? 'text-[#9D6B53]' :
                                    company.score >= 5 ? 'text-[#C1946A]' :
                                        'text-[#9D8B7A]'
                                    }`}>
                                    {company.score.toFixed(2)}
                                </div>
                            </div>

                            {/* Tier */}
                            <div className="col-span-2">
                                <span className={getTierBadge(company.tier)}>
                                    {company.tier}
                                </span>
                            </div>

                            {/* Signal Dots */}
                            <div className="col-span-2 flex items-center gap-2">
                                {getSignalDots(company.num_signals)}
                            </div>

                            {/* Confidence */}
                            <div className="col-span-1 text-right">
                                <span className="mono text-sm font-bold text-[#9D8B7A]">
                                    {(company.avg_confidence || 0.85).toFixed(2)}
                                </span>
                            </div>
                        </div>

                        {/* Expanded Row */}
                        {expandedRow === idx && (
                            <div className="bg-[#FAF8F3] p-8 border-t-2 border-[#9D6B53]/30 animate-slide-in-up">
                                <div className="text-sm font-bold text-[#9D6B53] uppercase tracking-wider mb-4" style={{ fontFamily: 'Georgia, serif' }}>
                                    🔍 Signal Evidence
                                </div>

                                <div className="space-y-4">
                                    {company.signals?.slice(0, 3).map((signal, sidx) => (
                                        <div key={sidx} className="card p-6 border-l-4 border-[#9D6B53] hover:shadow-xl transition-shadow">
                                            <div className="flex justify-between items-start mb-3">
                                                <span className="text-base font-bold text-[#4A3F35]">
                                                    {signal.signal_name}
                                                </span>
                                                <div className="flex gap-2">
                                                    <span className="px-2 py-1 bg-[#9D6B53]/10 rounded text-xs font-bold text-[#9D6B53]">
                                                        {signal.strength || 'HIGH'}
                                                    </span>
                                                    <span className="mono text-xs text-[#9D8B7A]">
                                                        ×{signal.confidence.toFixed(2)}
                                                    </span>
                                                </div>
                                            </div>
                                            <p className="text-[#4A3F35] italic mb-3 pl-4 border-l-2 border-[#E8DCC4]">
                                                "{signal.evidence_quote}"
                                            </p>
                                            <div className="flex justify-between items-center text-xs text-[#9D8B7A]">
                                                <span>
                                                    {signal.source_type} · {signal.match_type}
                                                </span>
                                                <a
                                                    href={signal.source_url}
                                                    target="_blank"
                                                    rel="noopener noreferrer"
                                                    className="text-[#9D6B53] hover:text-[#B08968] font-bold hover:underline flex items-center gap-1"
                                                    onClick={(e) => e.stopPropagation()}
                                                >
                                                    View Source ↗
                                                </a>
                                            </div>
                                        </div>
                                    ))}
                                </div>

                                <div className="mt-6 flex gap-3">
                                    <button
                                        onClick={(e) => {
                                            e.stopPropagation()
                                            onSelectCompany(company)
                                        }}
                                        className="btn-primary"
                                    >
                                        📊 View Full Details
                                    </button>
                                    <button className="btn-ghost">
                                        ✓ Mark Contacted
                                    </button>
                                </div>
                            </div>
                        )}
                    </div>
                ))}
            </div>
        </div>
    )
}

export default CompanyList
