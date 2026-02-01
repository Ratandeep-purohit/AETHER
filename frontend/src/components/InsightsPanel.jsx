import { motion } from 'framer-motion'
import { Lightbulb, AlertCircle, CheckCircle2, ArrowRight } from 'lucide-react'

export default function InsightsPanel({ insights }) {
    const { summary, key_findings, recommendations, warning_signals } = insights

    const priorityColors = {
        Critical: 'from-risk-critical/20 to-risk-critical/5 border-risk-critical text-risk-critical',
        High: 'from-risk-high/20 to-risk-high/5 border-risk-high text-risk-high',
        Medium: 'from-risk-medium/20 to-risk-medium/5 border-risk-medium text-risk-medium',
        Low: 'from-risk-low/20 to-risk-low/5 border-risk-low text-risk-low',
    }

    return (
        <div className="glass-strong rounded-3xl p-6 h-full flex flex-col">
            {/* Header */}
            <div className="mb-4">
                <h3 className="text-2xl font-bold text-white">AI Insights</h3>
            </div>

            {/* Summary */}
            <motion.div
                initial={{ opacity: 0, y: 10 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ delay: 0.2 }}
                className="mb-4 p-4 glass rounded-xl"
            >
                <p className="text-sm text-gray-300 leading-relaxed">{summary}</p>
            </motion.div>

            {/* Key Findings */}
            {key_findings && key_findings.length > 0 && (
                <motion.div
                    initial={{ opacity: 0, x: -10 }}
                    animate={{ opacity: 1, x: 0 }}
                    transition={{ delay: 0.3 }}
                    className="mb-4"
                >
                    <h4 className="text-xs font-semibold text-gray-400 uppercase tracking-wide mb-2">
                        Key Findings
                    </h4>
                    <div className="space-y-1.5">
                        {key_findings.map((finding, index) => (
                            <div key={index} className="flex items-start gap-2 text-sm text-gray-300">
                                <CheckCircle2 className="w-4 h-4 text-neon-cyan flex-shrink-0 mt-0.5" />
                                <span>{finding}</span>
                            </div>
                        ))}
                    </div>
                </motion.div>
            )}

            {/* Warning Signals */}
            {warning_signals && warning_signals.length > 0 && (
                <motion.div
                    initial={{ opacity: 0, x: -10 }}
                    animate={{ opacity: 1, x: 0 }}
                    transition={{ delay: 0.5 }}
                    className="mb-4"
                >
                    <h4 className="text-xs font-semibold text-gray-400 uppercase tracking-wide mb-2">
                        Warning Signals
                    </h4>
                    <div className="space-y-1.5">
                        {warning_signals.map((warning, index) => (
                            <div key={index} className="flex items-start gap-2 p-2 bg-risk-critical/10 border border-risk-critical/20 rounded-lg text-sm text-gray-300">
                                <AlertCircle className="w-4 h-4 text-risk-critical flex-shrink-0 mt-0.5" />
                                <span>{warning}</span>
                            </div>
                        ))}
                    </div>
                </motion.div>
            )}

            {/* Recommendations */}
            {recommendations && recommendations.length > 0 && (
                <div className="flex-1">
                    <h4 className="text-xs font-semibold text-gray-400 uppercase tracking-wide mb-2">
                        Action Plan
                    </h4>
                    <div className="space-y-3">
                        {recommendations.slice(0, 3).map((rec, index) => (
                            <div
                                key={index}
                                className={`p-3 rounded-lg bg-gradient-to-br ${priorityColors[rec.priority] || priorityColors.Medium} border border-white/10`}
                            >
                                <div className="flex items-center justify-between mb-1">
                                    <h5 className="text-sm font-semibold text-white">{rec.recommendation}</h5>
                                    <span className="text-[10px] px-1.5 py-0.5 rounded bg-white/10">{rec.priority}</span>
                                </div>
                                <p className="text-[11px] text-gray-400 mb-2">{rec.expected_impact}</p>
                                <div className="space-y-1">
                                    {rec.actionable_steps.slice(0, 2).map((step, sIdx) => (
                                        <div key={sIdx} className="flex items-center gap-1.5 text-[11px] text-gray-300">
                                            <ArrowRight className="w-3 h-3 opacity-50" />
                                            <span>{step}</span>
                                        </div>
                                    ))}
                                </div>
                            </div>
                        ))}
                    </div>
                </div>
            )}
        </div>
    )
}
