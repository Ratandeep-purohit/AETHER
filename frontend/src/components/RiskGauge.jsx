import { motion } from 'framer-motion'
import { AlertTriangle, TrendingUp, Clock } from 'lucide-react'

export default function RiskGauge({ prediction }) {
    const { risk_score, risk_level, predicted_timeline_weeks, confidence } = prediction

    // Color mapping
    const riskColors = {
        Low: { bg: 'from-risk-low/20 to-risk-low/5', text: 'text-risk-low', glow: 'shadow-risk-low' },
        Medium: { bg: 'from-risk-medium/20 to-risk-medium/5', text: 'text-risk-medium', glow: 'shadow-risk-medium' },
        High: { bg: 'from-risk-high/20 to-risk-high/5', text: 'text-risk-high', glow: 'shadow-risk-high' },
        Critical: { bg: 'from-risk-critical/20 to-risk-critical/5', text: 'text-risk-critical', glow: 'shadow-risk-critical' },
    }

    const colors = riskColors[risk_level] || riskColors.Low

    // Calculate gauge rotation (-90 to 90 degrees)
    const rotation = (risk_score / 100) * 180 - 90

    return (
        <div className="glass-strong rounded-3xl p-8 relative overflow-hidden">
            {/* Background gradient */}
            <div className={`absolute inset-0 bg-gradient-to-br ${colors.bg} opacity-50`} />

            <div className="relative z-10">
                {/* Header */}
                <div className="text-center mb-6">
                    <motion.div
                        initial={{ scale: 0 }}
                        animate={{ scale: 1 }}
                        transition={{ type: 'spring', stiffness: 200, damping: 15 }}
                        className="inline-flex items-center gap-2 mb-4"
                    >
                        <AlertTriangle className={`w-8 h-8 ${colors.text}`} />
                        <h2 className="text-3xl font-bold text-white">Burnout Risk Analysis</h2>
                    </motion.div>
                </div>

                {/* Circular Gauge */}
                <div className="flex justify-center items-center mb-6">
                    <div className="relative w-64 h-64">
                        {/* Background arc */}
                        <svg className="w-full h-full transform -rotate-90" viewBox="0 0 200 200">
                            {/* Background track */}
                            <circle
                                cx="100"
                                cy="100"
                                r="80"
                                fill="none"
                                stroke="rgba(255,255,255,0.1)"
                                strokeWidth="12"
                                strokeDasharray="251.2 251.2"
                                strokeDashoffset="62.8"
                            />

                            {/* Animated progress arc */}
                            <motion.circle
                                cx="100"
                                cy="100"
                                r="80"
                                fill="none"
                                stroke={`url(#riskGradient-${risk_level})`}
                                strokeWidth="12"
                                strokeLinecap="round"
                                strokeDasharray="251.2 251.2"
                                initial={{ strokeDashoffset: 251.2 }}
                                animate={{ strokeDashoffset: 251.2 - (risk_score / 100) * 188.4 + 62.8 }}
                                transition={{ duration: 2, ease: 'easeOut' }}
                                className="drop-shadow-2xl"
                            />

                            {/* Gradient definitions */}
                            <defs>
                                <linearGradient id={`riskGradient-${risk_level}`} x1="0%" y1="0%" x2="100%" y2="100%">
                                    <stop offset="0%" stopColor={
                                        risk_level === 'Low' ? '#00ff88' :
                                            risk_level === 'Medium' ? '#ffaa00' :
                                                risk_level === 'High' ? '#ff6600' : '#ff003c'
                                    } />
                                    <stop offset="100%" stopColor={
                                        risk_level === 'Low' ? '#00f0ff' :
                                            risk_level === 'Medium' ? '#ff6600' :
                                                risk_level === 'High' ? '#ff003c' : '#ff0080'
                                    } />
                                </linearGradient>
                            </defs>
                        </svg>

                        {/* Center content */}
                        <div className="absolute inset-0 flex flex-col items-center justify-center">
                            <motion.div
                                initial={{ scale: 0, opacity: 0 }}
                                animate={{ scale: 1, opacity: 1 }}
                                transition={{ delay: 0.5, type: 'spring' }}
                                className="text-center"
                            >
                                <div className={`text-7xl font-bold ${colors.text} mb-2 count-up font-mono`}>
                                    {Math.round(risk_score)}
                                </div>
                                <div className="text-gray-400 text-sm font-medium">Risk Score</div>
                            </motion.div>
                        </div>

                        {/* Needle indicator */}
                        <motion.div
                            className="absolute top-1/2 left-1/2 w-1 h-20 bg-white origin-bottom rounded-full shadow-2xl"
                            style={{ transformOrigin: 'bottom center' }}
                            initial={{ rotate: -90 }}
                            animate={{ rotate: rotation }}
                            transition={{ duration: 2, ease: 'easeOut' }}
                        >
                            <div className="absolute -top-3 left-1/2 -translate-x-1/2 w-3 h-3 bg-white rounded-full shadow-glow" />
                        </motion.div>
                    </div>
                </div>

                <motion.div
                    initial={{ opacity: 0, y: 20 }}
                    animate={{ opacity: 1, y: 0 }}
                    transition={{ delay: 0.8 }}
                    className="text-center mb-6"
                >
                    <div className={`inline-block px-8 py-3 rounded-full bg-gradient-to-r ${colors.bg} border border-current ${colors.text} font-bold text-2xl`}>
                        {risk_level.toUpperCase()} RISK
                    </div>
                </motion.div>

                {/* Stats Grid */}
                <motion.div
                    initial={{ opacity: 0, y: 20 }}
                    animate={{ opacity: 1, y: 0 }}
                    transition={{ delay: 1 }}
                    className="grid grid-cols-3 gap-6 max-w-2xl mx-auto"
                >
                    {/* Confidence */}
                    <div className="glass rounded-xl p-4 text-center">
                        <TrendingUp className="w-6 h-6 text-neon-cyan mx-auto mb-2" />
                        <div className="text-2xl font-bold text-white mb-1">
                            {Math.round(confidence * 100)}%
                        </div>
                        <div className="text-xs text-gray-400">Confidence</div>
                    </div>

                    {/* Timeline */}
                    {predicted_timeline_weeks && (
                        <div className="glass rounded-xl p-4 text-center">
                            <Clock className="w-6 h-6 text-risk-medium mx-auto mb-2" />
                            <div className="text-2xl font-bold text-white mb-1">
                                {predicted_timeline_weeks}w
                            </div>
                            <div className="text-xs text-gray-400">Est. Timeline</div>
                        </div>
                    )}

                    {/* Risk Category */}
                    <div className="glass rounded-xl p-4 text-center">
                        <AlertTriangle className={`w-6 h-6 ${colors.text} mx-auto mb-2`} />
                        <div className={`text-2xl font-bold ${colors.text} mb-1`}>
                            {risk_level}
                        </div>
                        <div className="text-xs text-gray-400">Category</div>
                    </div>
                </motion.div>
            </div>
        </div>
    )
}
