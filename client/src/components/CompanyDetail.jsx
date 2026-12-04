import React from 'react'

function CompanyDetail({ company, onClose }) {
    if (!company) return null

    return (
        <>
            {/* Modal Backdrop */}
            <div
                className="fixed inset-0 bg-black/60 backdrop-blur-sm z-50 animate-fade-in"
                onClick={onClose}
            ></div>

            {/* Modal Container */}
            <div className="fixed inset-0 flex items-center justify-center z-50 p-6">
                <div className="card-elevated w-full max-w-5xl max-h-[90vh] overflow-auto animate-slide-in-up">
                    {/* Header */}
                    <div className="sticky top-0 bg-[#9D6B53] backdrop-blur-xl p-8 border-b-2 border-[#B08968] flex justify-between items-start">
                        <div className="flex-1">
                            <div className="flex items-center gap-4 mb-3">
                                <h2 className="text-4xl font-black text-[#F5F1E8]" style={{ fontFamily: 'Georgia, serif' }}>
                                    {company.company}
                                </h2>
                                <span className={`badge-${company.tier?.toLowerCase() || 'watch'}`}>
                                    {company.tier}
                                </span>
                                <div className="px-4 py-2 bg-[#B08968] rounded-xl shadow-md">
                                    <span className="text-3xl font-black mono text-[#F5F1E8]">
                                        {company.score.toFixed(2)}
                                    </span>
                                </div>
                            </div>
                            {company.domain && (
                                <a
                                    href={`https://${company.domain}`}
                                    target="_blank"
                                    rel="noopener noreferrer"
                                    className="text-sm text-[#F5F1E8] hover:text-white font-semibold hover:underline flex items-center gap-2"
                                >
                                    <span>{company.domain}</span>
                                    <span>↗</span>
                                </a>
                            )}
                        </div>
                        <button
                            onClick={onClose}
                            className="text-[#F5F1E8]/60 hover:text-[#F5F1E8] text-4xl ml-6 w-12 h-12 flex items-center justify-center rounded-xl hover:bg-black/10 transition-all"
                        >
                            ×
                        </button>
                    </div>

                    {/* Content */}
                    <div className="p-8 space-y-8">
                        {/* Score & Profile */}
                        <div className="grid grid-cols-2 gap-6">
                            <div className="card p-6">
                                <div className="text-xs font-bold text-[#9D6B53] uppercase tracking-wider mb-4">
                                    📊 Score Breakdown
                                </div>
                                <div className="space-y-3">
                                    <div className="flex justify-between items-center">
                                        <span className="text-[#7A6F5D]">Signal Weight</span>
                                        <span className="mono text-[#4A3F35] font-bold text-lg">{company.score.toFixed(2)}</span>
                                    </div>
                                    <div className="flex justify-between items-center">
                                        <span className="text-[#7A6F5D]">Diversity Bonus</span>
                                        <span className="mono text-[#9D6B53] font-bold text-lg">+1.50</span>
                                    </div>
                                    <div className="pt-3 border-t-2 border-[#E8DCC4] flex justify-between items-center">
                                        <span className="text-[#4A3F35] font-bold">TOTAL</span>
                                        <span className={`mono font-black text-2xl ${company.score >= 10 ? 'text-[#9D6B53]' : 'text-[#C1946A]'
                                            }`}>
                                            {company.score.toFixed(2)}
                                        </span>
                                    </div>
                                </div>
                            </div>

                            <div className="card p-6">
                                <div className="text-xs font-bold text-[#C1946A] uppercase tracking-wider mb-4">
                                    🏢 Company Profile
                                </div>
                                <div className="space-y-3">
                                    <div className="flex justify-between">
                                        <span className="text-[#7A6F5D]">Domain</span>
                                        <span className="mono text-[#4A3F35] font-medium">{company.domain || 'N/A'}</span>
                                    </div>
                                    <div className="flex justify-between">
                                        <span className="text-[#7A6F5D]">Industry</span>
                                        <span className="text-[#4A3F35] font-medium">Manufacturing</span>
                                    </div>
                                    <div className="flex justify-between">
                                        <span className="text-[#7A6F5D]">Location</span>
                                        <span className="text-[#4A3F35] font-medium">{company.location || 'Unknown'}</span>
                                    </div>
                                </div>
                            </div>
                        </div>

                        {/* Matched Modules */}
                        {company.matched_modules && company.matched_modules.length > 0 && (
                            <div>
                                <div className="text-xs font-bold text-[#7A6F5D] uppercase tracking-wider mb-4">
                                    🎯 Stockly Modules
                                </div>
                                <div className="flex flex-wrap gap-3">
                                    {company.matched_modules.map((module, idx) => (
                                        <span
                                            key={idx}
                                            className="px-4 py-2 bg-[#FAF8F3] text-[#4A3F35] rounded-xl border-2 border-[#9D6B53]/30 font-semibold text-sm hover:bg-[#9D6B53]/10 transition-all cursor-pointer"
                                        >
                                            {module}
                                        </span>
                                    ))}
                                </div>
                            </div>
                        )}

                        {/* Signals */}
                        <div>
                            <div className="text-xl font-bold text-[#4A3F35] mb-6 flex items-center gap-3" style={{ fontFamily: 'Georgia, serif' }}>
                                <span>🔍 Signals</span>
                                <div className="px-3 py-1 bg-[#9D6B53]/10 rounded-full">
                                    <span className="text-sm font-black text-[#9D6B53]">{company.signals?.length || 0}</span>
                                </div>
                            </div>
                            <div className="space-y-4">
                                {company.signals?.map((signal, idx) => (
                                    <div key={idx} className="card-hot p-6 group hover:shadow-2xl transition-all">
                                        <div className="flex justify-between items-start mb-4">
                                            <div className="flex items-center gap-3">
                                                <div className="w-3 h-3 bg-[#9D6B53] rounded-full"></div>
                                                <span className="text-lg font-bold text-[#4A3F35]">
                                                    {signal.signal_name}
                                                </span>
                                            </div>
                                            <div className="flex gap-2">
                                                <span className={`badge-${signal.strength?.toLowerCase() || 'hot'}`}>
                                                    {signal.strength || 'HIGH'}
                                                </span>
                                                <span className="mono text-xs text-[#9D8B7A] px-2 py-1">
                                                    w={signal.weight || 4}
                                                </span>
                                                <span className="mono text-xs text-[#9D8B7A] px-2 py-1">
                                                    ×{signal.confidence.toFixed(2)}
                                                </span>
                                            </div>
                                        </div>

                                        <p className="text-[#4A3F35] italic mb-4 pl-4 border-l-4 border-[#9D6B53] text-base">
                                            "{signal.evidence_quote}"
                                        </p>

                                        <div className="flex justify-between items-center text-sm text-[#9D8B7A]">
                                            <span>
                                                {signal.source_type} · {signal.match_type} match
                                                {signal.published_at && ` · ${new Date(signal.published_at).toLocaleDateString()}`}
                                            </span>
                                            <a
                                                href={signal.source_url}
                                                target="_blank"
                                                rel="noopener noreferrer"
                                                className="text-[#9D6B53] hover:text-[#B08968] font-bold hover:underline flex items-center gap-2"
                                            >
                                                View Source ↗
                                            </a>
                                        </div>
                                    </div>
                                ))}
                            </div>
                        </div>

                        {/* Actions */}
                        <div className="pt-6 border-t-2 border-[#E8DCC4] flex gap-4">
                            <button
                                onClick={async () => {
                                    try {
                                        const response = await fetch(`http://localhost:8000/api/companies/${company.domain}/handoff`)
                                        const handoff = await response.json()
                                        alert(`Sales Handoff:\n\nBuyer: ${handoff.buyer_persona}\n\nOutreach: ${handoff.outreach_angle}\n\nPain Points:\n${handoff.pain_points.join('\n')}`)
                                    } catch (error) {
                                        alert('Error generating handoff: ' + error.message)
                                    }
                                }}
                                className="btn-primary flex-1"
                            >
                                📝 Generate Sales Handoff
                            </button>
                            <button
                                onClick={async () => {
                                    try {
                                        const response = await fetch('http://localhost:8000/api/export/csv')
                                        const data = await response.json()
                                        const blob = new Blob([data.csv], { type: 'text/csv' })
                                        const url = window.URL.createObjectURL(blob)
                                        const a = document.createElement('a')
                                        a.href = url
                                        a.download = `stockly_signals_${Date.now()}.csv`
                                        a.click()
                                    } catch (error) {
                                        alert('Error exporting: ' + error.message)
                                    }
                                }}
                                className="btn-ghost"
                            >
                                📥 Export
                            </button>
                            <button className="btn-ghost">
                                ✓ Mark Contacted
                            </button>
                        </div>
                    </div>
                </div>
            </div>
        </>
    )
}

export default CompanyDetail
