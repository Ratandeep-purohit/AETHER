import { useState } from 'react'
import { motion } from 'framer-motion'
import { Send } from 'lucide-react'

export default function AssessmentForm({ onSubmit, loading }) {
    const [formData, setFormData] = useState({
        // Lifestyle
        sleep_hours_weekday: 7,
        sleep_hours_weekend: 8,
        sleep_consistency_score: 6,
        exercise_frequency: 3,
        caffeine_intake: 2,
        screen_time_hours: 8,

        // Work/Study
        daily_work_hours: 8,
        task_switching_frequency: 20,
        deadline_pressure_score: 5,
        overtime_frequency: 1,
        break_frequency: 5,

        // Digital
        github_commits_per_week: 10,
        github_streak_gaps: 1,
        study_streak_days: 7,
        late_night_activity: false,
        weekend_productivity_score: 3,

        // Psychological
        mood_score: 3,
        motivation_level: 3,
        anxiety_indicator: 3,
        job_satisfaction_score: 3,
        sense_of_purpose_score: 3,
    })

    const handleChange = (field, value) => {
        setFormData(prev => ({ ...prev, [field]: value }))
    }

    const handleSubmit = (e) => {
        e.preventDefault()

        const assessmentData = {
            lifestyle: {
                sleep_hours_weekday: parseFloat(formData.sleep_hours_weekday),
                sleep_hours_weekend: parseFloat(formData.sleep_hours_weekend),
                sleep_consistency_score: parseFloat(formData.sleep_consistency_score),
                exercise_frequency: parseInt(formData.exercise_frequency),
                caffeine_intake: parseInt(formData.caffeine_intake),
                screen_time_hours: parseFloat(formData.screen_time_hours),
            },
            work_study: {
                daily_work_hours: parseFloat(formData.daily_work_hours),
                task_switching_frequency: parseInt(formData.task_switching_frequency),
                deadline_pressure_score: parseFloat(formData.deadline_pressure_score),
                overtime_frequency: parseInt(formData.overtime_frequency),
                break_frequency: parseInt(formData.break_frequency),
            },
            digital: {
                github_commits_per_week: parseInt(formData.github_commits_per_week),
                github_streak_gaps: parseInt(formData.github_streak_gaps),
                study_streak_days: parseInt(formData.study_streak_days),
                late_night_activity: formData.late_night_activity,
                weekend_productivity_score: parseFloat(formData.weekend_productivity_score),
            },
            psychological: {
                mood_score: parseFloat(formData.mood_score),
                motivation_level: parseFloat(formData.motivation_level),
                anxiety_indicator: parseFloat(formData.anxiety_indicator),
                job_satisfaction_score: parseFloat(formData.job_satisfaction_score),
                sense_of_purpose_score: parseFloat(formData.sense_of_purpose_score),
            },
        }

        onSubmit(assessmentData)
    }

    const sections = [
        {
            title: 'Lifestyle & Health',
            icon: '💤',
            fields: [
                { name: 'sleep_hours_weekday', label: 'Weekday Sleep (hours)', min: 0, max: 12, step: 0.5 },
                { name: 'sleep_hours_weekend', label: 'Weekend Sleep (hours)', min: 0, max: 12, step: 0.5 },
                { name: 'sleep_consistency_score', label: 'Sleep Consistency (0-10)', min: 0, max: 10, step: 0.5 },
                { name: 'exercise_frequency', label: 'Exercise (days/week)', min: 0, max: 7, step: 1 },
                { name: 'caffeine_intake', label: 'Caffeine (drinks/day)', min: 0, max: 10, step: 1 },
                { name: 'screen_time_hours', label: 'Screen Time (hours/day)', min: 0, max: 18, step: 0.5 },
            ],
        },
        {
            title: 'Work & Productivity',
            icon: '💼',
            fields: [
                { name: 'daily_work_hours', label: 'Work Hours (per day)', min: 0, max: 16, step: 0.5 },
                { name: 'task_switching_frequency', label: 'Task Switches (per day)', min: 0, max: 100, step: 5 },
                { name: 'deadline_pressure_score', label: 'Deadline Pressure (0-10)', min: 0, max: 10, step: 0.5 },
                { name: 'overtime_frequency', label: 'Overtime (days/week)', min: 0, max: 7, step: 1 },
                { name: 'break_frequency', label: 'Breaks (per day)', min: 0, max: 20, step: 1 },
            ],
        },
        {
            title: 'Digital Behavior',
            icon: '💻',
            fields: [
                { name: 'github_commits_per_week', label: 'GitHub Commits (per week)', min: 0, max: 100, step: 1 },
                { name: 'github_streak_gaps', label: 'Days Since Last Commit', min: 0, max: 30, step: 1 },
                { name: 'study_streak_days', label: 'Study Streak (days)', min: 0, max: 60, step: 1 },
                { name: 'weekend_productivity_score', label: 'Weekend Work Intensity (0-10)', min: 0, max: 10, step: 0.5 },
            ],
        },
        {
            title: 'Psychological Wellbeing',
            icon: '🧠',
            fields: [
                { name: 'mood_score', label: 'Mood (1-5)', min: 1, max: 5, step: 0.5 },
                { name: 'motivation_level', label: 'Motivation (1-5)', min: 1, max: 5, step: 0.5 },
                { name: 'anxiety_indicator', label: 'Anxiety Level (1-5)', min: 1, max: 5, step: 0.5 },
                { name: 'job_satisfaction_score', label: 'Job Satisfaction (1-5)', min: 1, max: 5, step: 0.5 },
                { name: 'sense_of_purpose_score', label: 'Sense of Purpose (1-5)', min: 1, max: 5, step: 0.5 },
            ],
        },
    ]

    return (
        <form onSubmit={handleSubmit} className="space-y-6">
            <div className="grid md:grid-cols-2 gap-5">
                {sections.map((section, sectionIndex) => (
                    <motion.div
                        key={section.title}
                        initial={{ opacity: 0, y: 20 }}
                        animate={{ opacity: 1, y: 0 }}
                        transition={{ delay: sectionIndex * 0.1 }}
                        className="glass rounded-2xl p-6 h-full"
                    >
                        <h3 className="text-lg font-semibold mb-4 flex items-center gap-2 text-white">
                            <span className="text-xl">{section.icon}</span>
                            {section.title}
                        </h3>

                        <div className="grid grid-cols-1 gap-4">
                            {section.fields.map((field) => (
                                <div key={field.name} className="space-y-1.5">
                                    <label className="block text-xs font-medium text-gray-300">
                                        {field.label}
                                    </label>

                                    {field.name === 'late_night_activity' ? (
                                        <div className="flex items-center gap-3">
                                            <button
                                                type="button"
                                                onClick={() => handleChange(field.name, !formData[field.name])}
                                                className={`relative inline-flex h-5 w-9 items-center rounded-full transition-colors ${formData[field.name] ? 'bg-neon-cyan' : 'bg-gray-700'
                                                    }`}
                                            >
                                                <span
                                                    className={`inline-block h-3.5 w-3.5 transform rounded-full bg-white transition-transform ${formData[field.name] ? 'translate-x-5' : 'translate-x-0.5'
                                                        }`}
                                                />
                                            </button>
                                            <span className="text-xs text-gray-400">
                                                {formData[field.name] ? 'Yes' : 'No'}
                                            </span>
                                        </div>
                                    ) : (
                                        <div className="space-y-1">
                                            <input
                                                type="range"
                                                min={field.min}
                                                max={field.max}
                                                step={field.step}
                                                value={formData[field.name]}
                                                onChange={(e) => handleChange(field.name, e.target.value)}
                                                className="w-full h-1.5 bg-gray-700 rounded-lg appearance-none cursor-pointer accent-neon-cyan"
                                            />
                                            <div className="flex justify-between items-center text-[10px] text-gray-500">
                                                <span>{field.min}</span>
                                                <span className="text-sm font-mono font-semibold text-neon-cyan">
                                                    {formData[field.name]}
                                                </span>
                                                <span>{field.max}</span>
                                            </div>
                                        </div>
                                    )}
                                </div>
                            ))}
                        </div>
                    </motion.div>
                ))}
            </div>

            {/* Submit Button */}
            <motion.button
                type="submit"
                disabled={loading}
                whileHover={{ scale: loading ? 1 : 1.02 }}
                whileTap={{ scale: loading ? 1 : 0.98 }}
                className="w-full py-5 bg-gradient-to-r from-neon-cyan to-neon-blue rounded-xl font-semibold text-lg text-void flex items-center justify-center gap-3 shadow-2xl glow-cyan-strong disabled:opacity-50 disabled:cursor-not-allowed transition-all duration-300"
            >
                {loading ? (
                    <>
                        <div className="w-5 h-5 border-2 border-void/30 border-t-void rounded-full animate-spin" />
                        Analyzing...
                    </>
                ) : (
                    <>
                        Analyze Burnout Risk
                        <Send className="w-5 h-5" />
                    </>
                )}
            </motion.button>
        </form>
    )
}
