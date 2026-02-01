import { useState } from 'react'
import { motion, AnimatePresence } from 'framer-motion'
import { ArrowLeft, Activity, Loader2 } from 'lucide-react'
import { useNavigate } from 'react-router-dom'
import toast from 'react-hot-toast'

import AssessmentForm from '../components/AssessmentForm'
import RiskGauge from '../components/RiskGauge'
import InsightsPanel from '../components/InsightsPanel'
import SHAPVisualization from '../components/SHAPVisualization'
import { burnoutAPI } from '../services/api'

export default function Dashboard() {
    const navigate = useNavigate()
    const [loading, setLoading] = useState(false)
    const [showResults, setShowResults] = useState(false)
    const [report, setReport] = useState(null)

    const handleAssessmentSubmit = async (assessmentData) => {
        setLoading(true)

        try {
            toast.loading('Analyzing burnout risk...', { id: 'analysis' })

            // Get comprehensive report
            const reportData = await burnoutAPI.getReport(assessmentData)

            setReport(reportData)
            setShowResults(true)

            toast.success('Analysis complete!', { id: 'analysis' })
        } catch (error) {
            console.error('Analysis error:', error)
            toast.error('Analysis failed. Please try again.', { id: 'analysis' })
        } finally {
            setLoading(false)
        }
    }

    const handleReset = () => {
        setShowResults(false)
        setReport(null)
    }

    return (
        <div className="min-h-screen relative">
            {/* Header */}
            <motion.header
                initial={{ y: -20, opacity: 0 }}
                animate={{ y: 0, opacity: 1 }}
                className="glass-strong border-b border-white/10 sticky top-0 z-50 backdrop-blur-xl"
            >
                <div className="container mx-auto px-6 py-4 flex items-center justify-between">
                    <button
                        onClick={() => navigate('/')}
                        className="flex items-center gap-2 text-gray-400 hover:text-neon-cyan transition-colors"
                    >
                        <ArrowLeft className="w-5 h-5" />
                        <span className="font-medium">Back</span>
                    </button>

                    <div className="flex items-center gap-3">
                        <Activity className="w-6 h-6 text-neon-cyan animate-pulse" />
                        <h1 className="text-2xl font-bold gradient-text">BURNOUT-X</h1>
                    </div>

                    <div className="w-20" /> {/* Spacer for centering */}
                </div>
            </motion.header>

            {/* Main Content */}
            <div className="container mx-auto px-6 py-8">
                <AnimatePresence mode="wait">
                    {!showResults ? (
                        <motion.div
                            key="form"
                            initial={{ opacity: 0, y: 20 }}
                            animate={{ opacity: 1, y: 0 }}
                            exit={{ opacity: 0, y: -20 }}
                            transition={{ duration: 0.5 }}
                        >
                            <div className="max-w-5xl mx-auto">
                                <div className="text-center mb-12">
                                    <h2 className="text-4xl font-bold mb-4 text-white">
                                        Burnout Risk Assessment
                                    </h2>
                                    <p className="text-gray-400 text-lg">
                                        Provide your current metrics for AI-powered analysis
                                    </p>
                                </div>

                                <AssessmentForm
                                    onSubmit={handleAssessmentSubmit}
                                    loading={loading}
                                />
                            </div>
                        </motion.div>
                    ) : (
                        <motion.div
                            key="results"
                            initial={{ opacity: 0, scale: 0.95 }}
                            animate={{ opacity: 1, scale: 1 }}
                            exit={{ opacity: 0, scale: 0.95 }}
                            transition={{ duration: 0.5 }}
                        >
                            {report && (
                                <div className="space-y-5">
                                    {/* Risk Gauge - Hero Section */}
                                    <motion.div
                                        initial={{ opacity: 0, y: 30 }}
                                        animate={{ opacity: 1, y: 0 }}
                                        transition={{ delay: 0.2 }}
                                    >
                                        <RiskGauge prediction={report.prediction} />
                                    </motion.div>

                                    {/* Insights and SHAP - Two Column Layout */}
                                    <div className="grid lg:grid-cols-2 gap-5 h-full items-start">
                                        <motion.div
                                            initial={{ opacity: 0, x: -30 }}
                                            animate={{ opacity: 1, x: 0 }}
                                            transition={{ delay: 0.4 }}
                                            className="h-full"
                                        >
                                            <InsightsPanel insights={report.insights} />
                                        </motion.div>

                                        <motion.div
                                            initial={{ opacity: 0, x: 30 }}
                                            animate={{ opacity: 1, x: 0 }}
                                            transition={{ delay: 0.6 }}
                                            className="h-full"
                                        >
                                            <SHAPVisualization
                                                shapData={report.shap_explanation}
                                                contributors={report.prediction.top_contributors}
                                            />
                                        </motion.div>
                                    </div>

                                    {/* Reset Button */}
                                    <motion.div
                                        initial={{ opacity: 0 }}
                                        animate={{ opacity: 1 }}
                                        transition={{ delay: 0.8 }}
                                        className="text-center pt-4"
                                    >
                                        <button
                                            onClick={handleReset}
                                            className="px-8 py-3 glass rounded-xl hover:bg-white/10 transition-all duration-300 font-medium"
                                        >
                                            New Assessment
                                        </button>
                                    </motion.div>
                                </div>
                            )}
                        </motion.div>
                    )}
                </AnimatePresence>

                {/* Loading Overlay */}
                <AnimatePresence>
                    {loading && (
                        <motion.div
                            initial={{ opacity: 0 }}
                            animate={{ opacity: 1 }}
                            exit={{ opacity: 0 }}
                            className="fixed inset-0 bg-void/80 backdrop-blur-sm flex items-center justify-center z-50"
                        >
                            <div className="glass-strong rounded-2xl p-12 text-center">
                                <Loader2 className="w-16 h-16 text-neon-cyan animate-spin mx-auto mb-4" />
                                <p className="text-xl font-medium text-white mb-2">
                                    Analyzing Burnout Risk
                                </p>
                                <p className="text-gray-400 font-mono text-sm">
                                    Processing multi-modal signals...
                                </p>
                            </div>
                        </motion.div>
                    )}
                </AnimatePresence>
            </div>
        </div>
    )
}
