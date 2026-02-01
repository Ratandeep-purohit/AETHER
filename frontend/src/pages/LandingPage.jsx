import { motion } from 'framer-motion'
import { useNavigate } from 'react-router-dom'
import { Brain, Zap, Shield, TrendingUp, ArrowRight } from 'lucide-react'

export default function LandingPage() {
    const navigate = useNavigate()

    const features = [
        {
            icon: Brain,
            title: 'AI-Powered Analysis',
            description: 'Advanced XGBoost models with SHAP explainability',
        },
        {
            icon: Zap,
            title: 'Real-Time Prediction',
            description: 'Instant burnout risk assessment in milliseconds',
        },
        {
            icon: Shield,
            title: 'Privacy First',
            description: 'Enterprise-grade security and data protection',
        },
        {
            icon: TrendingUp,
            title: 'Actionable Insights',
            description: 'Personalized recovery plans backed by research',
        },
    ]

    return (
        <div className="min-h-screen relative overflow-hidden">
            {/* Animated background particles */}
            <div className="absolute inset-0 overflow-hidden pointer-events-none">
                {[...Array(50)].map((_, i) => (
                    <motion.div
                        key={i}
                        className="absolute w-1 h-1 bg-neon-cyan rounded-full opacity-30"
                        style={{
                            left: `${Math.random() * 100}%`,
                            top: `${Math.random() * 100}%`,
                        }}
                        animate={{
                            y: [0, -30, 0],
                            opacity: [0.3, 0.6, 0.3],
                        }}
                        transition={{
                            duration: 3 + Math.random() * 2,
                            repeat: Infinity,
                            delay: Math.random() * 2,
                        }}
                    />
                ))}
            </div>

            {/* Hero Section */}
            <div className="relative z-10 container mx-auto px-6 py-20">
                <motion.div
                    initial={{ opacity: 0, y: 30 }}
                    animate={{ opacity: 1, y: 0 }}
                    transition={{ duration: 0.8 }}
                    className="text-center max-w-5xl mx-auto"
                >
                    {/* Logo/Brand */}
                    <motion.div
                        initial={{ scale: 0.8, opacity: 0 }}
                        animate={{ scale: 1, opacity: 1 }}
                        transition={{ duration: 0.6 }}
                        className="mb-8"
                    >
                        <h1 className="text-7xl md:text-8xl font-bold mb-4 gradient-text">
                            BURNOUT-X
                        </h1>
                        <div className="h-1 w-32 mx-auto bg-gradient-to-r from-neon-cyan to-neon-purple rounded-full glow-cyan" />
                    </motion.div>

                    {/* Hero Text */}
                    <motion.h2
                        initial={{ opacity: 0 }}
                        animate={{ opacity: 1 }}
                        transition={{ delay: 0.3, duration: 0.8 }}
                        className="text-4xl md:text-5xl font-light mb-6 text-white"
                    >
                        We don't wait for burnout.
                        <br />
                        <span className="font-semibold text-glow-cyan">We predict it.</span>
                    </motion.h2>

                    <motion.p
                        initial={{ opacity: 0 }}
                        animate={{ opacity: 1 }}
                        transition={{ delay: 0.5, duration: 0.8 }}
                        className="text-xl text-gray-400 mb-12 max-w-3xl mx-auto leading-relaxed"
                    >
                        Enterprise-grade AI system that predicts career burnout risk weeks in advance
                        using multi-modal behavioral, productivity, and psychological signals.
                    </motion.p>

                    {/* CTA Button */}
                    <motion.button
                        initial={{ opacity: 0, y: 20 }}
                        animate={{ opacity: 1, y: 0 }}
                        transition={{ delay: 0.7, duration: 0.6 }}
                        whileHover={{ scale: 1.05 }}
                        whileTap={{ scale: 0.95 }}
                        onClick={() => navigate('/dashboard')}
                        className="group relative px-12 py-5 bg-gradient-to-r from-neon-cyan to-neon-blue rounded-xl font-semibold text-lg text-void overflow-hidden shadow-2xl glow-cyan-strong transition-all duration-300"
                    >
                        <span className="relative z-10 flex items-center gap-3">
                            Analyze Burnout Risk
                            <ArrowRight className="w-5 h-5 group-hover:translate-x-2 transition-transform" />
                        </span>
                        <motion.div
                            className="absolute inset-0 bg-gradient-to-r from-neon-blue to-neon-purple"
                            initial={{ x: '100%' }}
                            whileHover={{ x: 0 }}
                            transition={{ duration: 0.3 }}
                        />
                    </motion.button>

                    {/* Stats */}
                    <motion.div
                        initial={{ opacity: 0 }}
                        animate={{ opacity: 1 }}
                        transition={{ delay: 0.9, duration: 0.8 }}
                        className="mt-16 grid grid-cols-3 gap-8 max-w-2xl mx-auto"
                    >
                        {[
                            { value: '85%', label: 'Prediction Accuracy' },
                            { value: '4 weeks', label: 'Early Detection' },
                            { value: '50+', label: 'Risk Factors Analyzed' },
                        ].map((stat, index) => (
                            <div key={index} className="text-center">
                                <div className="text-3xl md:text-4xl font-bold text-neon-cyan mb-2">
                                    {stat.value}
                                </div>
                                <div className="text-sm text-gray-500 font-medium">{stat.label}</div>
                            </div>
                        ))}
                    </motion.div>
                </motion.div>

                {/* Features Grid */}
                <motion.div
                    initial={{ opacity: 0, y: 40 }}
                    animate={{ opacity: 1, y: 0 }}
                    transition={{ delay: 1.1, duration: 0.8 }}
                    className="mt-32 grid md:grid-cols-2 lg:grid-cols-4 gap-6 max-w-7xl mx-auto"
                >
                    {features.map((feature, index) => (
                        <motion.div
                            key={index}
                            initial={{ opacity: 0, y: 20 }}
                            animate={{ opacity: 1, y: 0 }}
                            transition={{ delay: 1.2 + index * 0.1, duration: 0.6 }}
                            whileHover={{ y: -8 }}
                            className="glass rounded-2xl p-6 card-hover group"
                        >
                            <div className="w-14 h-14 rounded-xl bg-gradient-to-br from-neon-cyan/20 to-neon-purple/20 flex items-center justify-center mb-4 group-hover:scale-110 transition-transform">
                                <feature.icon className="w-7 h-7 text-neon-cyan" />
                            </div>
                            <h3 className="text-xl font-semibold mb-2 text-white">
                                {feature.title}
                            </h3>
                            <p className="text-gray-400 text-sm leading-relaxed">
                                {feature.description}
                            </p>
                        </motion.div>
                    ))}
                </motion.div>

                {/* Disclaimer */}
                <motion.div
                    initial={{ opacity: 0 }}
                    animate={{ opacity: 1 }}
                    transition={{ delay: 1.5, duration: 0.8 }}
                    className="mt-24 text-center max-w-3xl mx-auto"
                >
                    <p className="text-xs text-gray-600 leading-relaxed">
                        <strong className="text-gray-500">Medical Disclaimer:</strong> BURNOUT-X is a
                        predictive analytics tool designed for informational purposes only. It does not
                        provide medical advice, diagnosis, or treatment. Always consult qualified mental
                        health professionals for clinical guidance.
                    </p>
                </motion.div>
            </div>
        </div>
    )
}
