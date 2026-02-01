import { motion } from 'framer-motion'
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, Cell } from 'recharts'
import { TrendingUp, TrendingDown } from 'lucide-react'

export default function SHAPVisualization({ shapData, contributors }) {
    // Prepare data for waterfall chart
    const chartData = contributors.map(contrib => ({
        name: contrib.feature,
        value: Math.abs(contrib.shap_value),
        shap: contrib.shap_value,
        direction: contrib.direction,
        impact: contrib.impact,
    }))

    const CustomTooltip = ({ active, payload }) => {
        if (active && payload && payload.length) {
            const data = payload[0].payload
            return (
                <div className="glass-strong rounded-lg p-3 border border-white/20">
                    <p className="font-semibold text-white mb-1">{data.name}</p>
                    <p className="text-sm text-gray-400">
                        SHAP Value: <span className="font-mono text-neon-cyan">{data.shap.toFixed(3)}</span>
                    </p>
                    <p className="text-sm text-gray-400">
                        Impact: <span className="font-medium">{data.impact}</span>
                    </p>
                </div>
            )
        }
        return null
    }

    return (
        <div className="glass-strong rounded-3xl p-6 flex flex-col">
            {/* Header */}
            <div className="mb-4">
                <h3 className="text-2xl font-bold text-white">SHAP Analysis</h3>
                <p className="text-xs text-gray-500">Feature contributions</p>
            </div>

            {/* Top Contributors List */}
            <div className="mb-4">
                <h4 className="text-xs font-semibold text-gray-400 uppercase tracking-wide mb-2">
                    Top Risk Drivers
                </h4>
                <div className="space-y-1.5">
                    {contributors.slice(0, 5).map((contrib, index) => (
                        <motion.div
                            key={index}
                            initial={{ opacity: 0, x: -20 }}
                            animate={{ opacity: 1, x: 0 }}
                            transition={{ delay: 0.2 + index * 0.1 }}
                            className="flex items-center gap-2 p-2 glass rounded-lg hover:bg-white/5 transition-colors text-sm"
                        >
                            <div className={`w-6 h-6 rounded flex items-center justify-center ${contrib.direction === 'Negative'
                                ? 'bg-risk-critical/20 text-risk-critical'
                                : 'bg-risk-low/20 text-risk-low'
                                }`}>
                                {contrib.direction === 'Negative' ? (
                                    <TrendingUp className="w-3 h-3" />
                                ) : (
                                    <TrendingDown className="w-3 h-3" />
                                )}
                            </div>

                            <div className="flex-1 min-w-0">
                                <div className="text-xs font-medium text-white truncate">
                                    {contrib.feature}
                                </div>
                            </div>

                            <div className="text-right">
                                <div className={`text-xs font-mono font-semibold ${contrib.direction === 'Negative' ? 'text-risk-critical' : 'text-risk-low'
                                    }`}>
                                    {contrib.shap_value > 0 ? '+' : ''}{contrib.shap_value.toFixed(2)}
                                </div>
                            </div>
                        </motion.div>
                    ))}
                </div>
            </div>

            {/* SHAP Waterfall Chart */}
            <motion.div
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ delay: 0.8 }}
                className="h-[180px] w-full mt-2"
            >
                <h4 className="text-xs font-semibold text-gray-400 uppercase tracking-wide mb-2">
                    Contribution Chart
                </h4>
                <ResponsiveContainer width="100%" height="100%">
                    <BarChart
                        data={chartData.slice(0, 5)}
                        layout="vertical"
                        margin={{ top: 0, right: 10, left: 40, bottom: 0 }}
                    >
                        <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.05)" />
                        <XAxis
                            type="number"
                            stroke="#444"
                            style={{ fontSize: '10px' }}
                            tick={false}
                            height={10}
                        />
                        <YAxis
                            type="category"
                            dataKey="name"
                            stroke="#444"
                            style={{ fontSize: '9px' }}
                            width={70}
                            interval={0}
                        />
                        <Tooltip content={<CustomTooltip />} cursor={{ fill: 'rgba(255,255,255,0.03)' }} />
                        <Bar dataKey="value" radius={[0, 2, 2, 0]} barSize={15}>
                            {chartData.slice(0, 5).map((entry, index) => (
                                <Cell
                                    key={`cell-${index}`}
                                    fill={entry.direction === 'Negative' ? '#ff003c' : '#00ff88'}
                                    opacity={0.8}
                                />
                            ))}
                        </Bar>
                    </BarChart>
                </ResponsiveContainer>
            </motion.div>

            {/* Info */}
            <div className="mt-3 p-2 glass rounded-lg">
                <p className="text-[10px] text-gray-500 leading-tight">
                    Red increases risk. Green reduces risk.
                </p>
            </div>
        </div>
    )
}
