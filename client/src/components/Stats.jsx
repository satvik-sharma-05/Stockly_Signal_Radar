import React from 'react'

function Stats({ stats }) {
    if (!stats) return null

    const tierCounts = stats.tier_distribution || stats.by_tier || { Hot: 0, Warm: 0, Watch: 0 }
    const total = tierCounts.Hot + tierCounts.Warm + tierCounts.Watch

    const getPercentage = (count) => {
        return total > 0 ? ((count / total) * 100).toFixed(0) : 0
    }

    return (
        <div className="space-y-6">
            {/* KPI Cards - Dashboard Style */}
            <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
                {/* HOT */}
                <div className="card-hot p-8 group hover:shadow-2xl transition-all duration-300">
                    <div className="flex items-start justify-between mb-4">
                        <div className="text-xs font-bold text-[#9D6B53] uppercase tracking-wider" style={{ fontFamily: 'Georgia, serif' }}>
                            Hot Leads
                        </div>
                        <div className="bg-[#9D6B53]/10 px-3 py-1 rounded-full">
                            <span className="text-xs font-bold text-[#9D6B53]">URGENT</span>
                        </div>
                    </div>
                    <div className="text-6xl font-black text-[#4A3F35] mono leading-none mb-4">
                        {tierCounts.Hot}
                    </div>
                    <div className="text-sm text-[#7A6F5D] font-medium">
                        {getPercentage(tierCounts.Hot)}% of total leads
                    </div>
                </div>

                {/* WARM */}
                <div className="card p-8 hover:shadow-2xl transition-all duration-300 group">
                    <div className="flex items-start justify-between mb-4">
                        <div className="text-xs font-bold text-[#C1946A] uppercase tracking-wider" style={{ fontFamily: 'Georgia, serif' }}>
                            Warm Leads
                        </div>
                        <div className="bg-[#C1946A]/10 px-3 py-1 rounded-full">
                            <span className="text-xs font-bold text-[#C1946A]">FOLLOW UP</span>
                        </div>
                    </div>
                    <div className="text-6xl font-black text-[#4A3F35] mono leading-none mb-4">
                        {tierCounts.Warm}
                    </div>
                    <div className="text-sm text-[#7A6F5D] font-medium">
                        {getPercentage(tierCounts.Warm)}% of total leads
                    </div>
                </div>

                {/* WATCH */}
                <div className="card p-8 hover:shadow-2xl transition-all duration-300 group">
                    <div className="flex items-start justify-between mb-4">
                        <div className="text-xs font-bold text-[#7A6F5D] uppercase tracking-wider" style={{ fontFamily: 'Georgia, serif' }}>
                            Watch List
                        </div>
                        <div className="bg-[#E8DCC4] px-3 py-1 rounded-full">
                            <span className="text-xs font-bold text-[#7A6F5D]">MONITOR</span>
                        </div>
                    </div>
                    <div className="text-6xl font-black text-[#4A3F35] mono leading-none mb-4">
                        {tierCounts.Watch}
                    </div>
                    <div className="text-sm text-[#7A6F5D] font-medium">
                        {getPercentage(tierCounts.Watch)}% of total leads
                    </div>
                </div>
            </div>

            {/* Distribution Bar - Vintage Dashboard Style */}
            <div className="card p-8">
                <h3 className="text-xl font-bold text-[#4A3F35] mb-6" style={{ fontFamily: 'Georgia, serif' }}>Lead Distribution</h3>

                {/* Stacked Bar Chart */}
                <div className="relative h-16 flex rounded-lg overflow-hidden shadow-inner mb-6 border-2 border-[#E8DCC4]">
                    <div
                        className="bg-[#9D6B53] flex items-center justify-center text-[#F5F1E8] font-black text-lg transition-all duration-1000 ease-out"
                        style={{ width: `${getPercentage(tierCounts.Hot)}%` }}
                    >
                        {tierCounts.Hot > 0 && tierCounts.Hot}
                    </div>
                    <div
                        className="bg-[#C1946A] flex items-center justify-center text-[#F5F1E8] font-black text-lg transition-all duration-1000 ease-out"
                        style={{ width: `${getPercentage(tierCounts.Warm)}%`, transitionDelay: '0.1s' }}
                    >
                        {tierCounts.Warm > 0 && tierCounts.Warm}
                    </div>
                    <div
                        className="bg-[#E8DCC4] flex items-center justify-center text-[#4A3F35] font-black text-lg transition-all duration-1000 ease-out"
                        style={{ width: `${getPercentage(tierCounts.Watch)}%`, transitionDelay: '0.2s' }}
                    >
                        {tierCounts.Watch > 0 && tierCounts.Watch}
                    </div>
                </div>

                {/* Legend */}
                <div className="flex flex-wrap gap-6">
                    <div className="flex items-center gap-3">
                        <div className="w-6 h-6 bg-[#9D6B53] rounded shadow-sm"></div>
                        <span className="text-[#7A6F5D] font-medium">
                            Hot · <span className="font-bold text-[#4A3F35]">{tierCounts.Hot}</span> <span className="text-[#9D8B7A]">({getPercentage(tierCounts.Hot)}%)</span>
                        </span>
                    </div>
                    <div className="flex items-center gap-3">
                        <div className="w-6 h-6 bg-[#C1946A] rounded shadow-sm"></div>
                        <span className="text-[#7A6F5D] font-medium">
                            Warm · <span className="font-bold text-[#4A3F35]">{tierCounts.Warm}</span> <span className="text-[#9D8B7A]">({getPercentage(tierCounts.Warm)}%)</span>
                        </span>
                    </div>
                    <div className="flex items-center gap-3">
                        <div className="w-6 h-6 bg-[#E8DCC4] rounded shadow-sm"></div>
                        <span className="text-[#7A6F5D] font-medium">
                            Watch · <span className="font-bold text-[#4A3F35]">{tierCounts.Watch}</span> <span className="text-[#9D8B7A]">({getPercentage(tierCounts.Watch)}%)</span>
                        </span>
                    </div>
                </div>
            </div>
        </div>
    )
}

export default Stats
