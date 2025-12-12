import { useEffect } from 'react';
import { useLocation, useNavigate } from 'react-router-dom';
import { motion } from 'framer-motion';
import { AlertTriangle, CheckCircle, ArrowRight, Download } from 'lucide-react';

const Dashboard = () => {
    const location = useLocation();
    const navigate = useNavigate();
    const { results } = location.state || {};

    useEffect(() => {
        if (!results) {
            navigate('/');
        }
    }, [results, navigate]);

    if (!results) return null;

    const matchScore = results.matches && results.matches.length > 0 ? results.matches[0].score : 0;
    const scoreColor = matchScore >= 70 ? 'text-green-500' : matchScore >= 40 ? 'text-yellow-500' : 'text-red-500';
    const scoreRingColor = matchScore >= 70 ? '#22c55e' : matchScore >= 40 ? '#eab308' : '#ef4444';

    return (
        <div className="min-h-screen pt-24 px-6 pb-12">
            <div className="max-w-7xl mx-auto space-y-8">
                {/* Header */}
                <header className="flex flex-col md:flex-row justify-between items-start md:items-center">
                    <div>
                        <h1 className="text-3xl font-bold font-heading text-white mb-2">Analysis Results</h1>
                        <p className="text-slate-400">Detailed breakdown of your AI compatibility score.</p>
                    </div>
                    <button
                        onClick={() => navigate('/')}
                        className="mt-4 md:mt-0 flex items-center gap-2 px-6 py-2.5 rounded-lg bg-blue-600 hover:bg-blue-500 text-white font-medium transition-all shadow-lg hover:shadow-blue-500/25"
                    >
                        <Download className="w-4 h-4" /> Upload New Resume
                    </button>
                </header>

                {/* Top Row: Score & Executive Summary */}
                <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
                    {/* Score Card */}
                    <motion.div
                        initial={{ opacity: 0, scale: 0.9 }}
                        animate={{ opacity: 1, scale: 1 }}
                        className="glass-card p-8 rounded-2xl flex flex-col items-center justify-center relative overflow-hidden h-full min-h-[320px]"
                    >
                        <div className="relative w-56 h-56 flex items-center justify-center">
                            {/* SVG Circle Gauge - Gradient Ring */}
                            <svg className="w-full h-full -rotate-90">
                                {/* Track */}
                                <circle
                                    cx="112" cy="112" r="96"
                                    className="stroke-slate-800"
                                    strokeWidth="20"
                                    fill="transparent"
                                />
                                {/* Progress Ring */}
                                <circle
                                    cx="112" cy="112" r="96"
                                    className={`shadow-[0_0_25px_currentColor] transition-all duration-1000 ease-out ${scoreColor}`}
                                    stroke="currentColor"
                                    strokeWidth="20"
                                    fill="transparent"
                                    strokeDasharray={2 * Math.PI * 96}
                                    strokeDashoffset={2 * Math.PI * 96 * (1 - matchScore / 100)}
                                    strokeLinecap="round"
                                />
                            </svg>
                            <div className="absolute inset-0 flex flex-col items-center justify-center">
                                <span className={`text-7xl font-bold font-heading ${scoreColor} drop-shadow-lg`}>{Math.round(matchScore)}</span>
                                <span className="text-lg text-slate-400 font-medium mt-2">Score</span>
                            </div>
                        </div>
                    </motion.div>

                    {/* Executive Summary Card */}
                    <motion.div
                        initial={{ opacity: 0, x: 20 }}
                        animate={{ opacity: 1, x: 0 }}
                        transition={{ delay: 0.1 }}
                        className="lg:col-span-2 glass-card p-10 rounded-2xl flex flex-col justify-center h-full min-h-[320px] relative overflow-hidden"
                    >
                        <div className="absolute top-0 left-0 w-1 h-full bg-gradient-to-b from-blue-500 to-purple-500" />
                        <h2 className="text-2xl font-bold text-white mb-6 font-heading flex items-center gap-3">
                            Executive Summary
                            <span className="text-sm font-normal px-3 py-1 rounded-full bg-blue-500/10 text-blue-300 border border-blue-500/20">AI-Generated</span>
                        </h2>
                        <div className="text-slate-300 space-y-4 text-lg leading-relaxed">
                            <p>
                                Your resume for <strong className="text-white bg-white/5 px-2 py-0.5 rounded">{results.matches && results.matches.length > 0 ? results.matches[0].role : 'Professional'}</strong> shows a strong potential match score of <strong className={scoreColor}>{Math.round(matchScore)}%</strong>.
                            </p>
                            <p>
                                You demonstrate proficiency in key areas, particularly <strong className="text-blue-300">{results.skills.slice(0, 3).join(', ')}</strong>.
                                However, to maximize your ATS ranking, we recommend incorporating missing keywords and addressing the formatting issues highlighted below.
                            </p>
                        </div>
                    </motion.div>
                </div>

                {/* Bottom Row: 3 Columns Details */}
                <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
                    {/* Col 1: Detected Keywords */}
                    <motion.div initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: 0.2 }} className="glass-card p-6 rounded-2xl h-full border-t-2 border-t-blue-500/30">
                        <div className="flex items-center gap-3 mb-6">
                            <div className="p-2.5 bg-blue-500/10 rounded-lg text-blue-400">
                                <CheckCircle className="w-5 h-5" />
                            </div>
                            <h3 className="text-lg font-bold text-white font-heading">Detected Keywords</h3>
                        </div>
                        <div className="flex flex-wrap gap-2">
                            {results.skills.length > 0 ? results.skills.slice(0, 15).map((skill, index) => (
                                <span key={index} className="px-3 py-1.5 bg-blue-600/10 border border-blue-500/30 text-blue-200 rounded-lg text-sm font-medium hover:bg-blue-600/20 transition-colors">
                                    {skill}
                                </span>
                            )) : <span className="text-slate-500 italic">None detected</span>}
                        </div>
                    </motion.div>

                    {/* Col 2: Recommended Missing Keywords */}
                    <motion.div initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: 0.3 }} className="glass-card p-6 rounded-2xl h-full border-t-2 border-t-purple-500/30">
                        <div className="flex items-center gap-3 mb-6">
                            <div className="p-2.5 bg-purple-500/10 rounded-lg text-purple-400">
                                <AlertTriangle className="w-5 h-5" />
                            </div>
                            <h3 className="text-lg font-bold text-white font-heading">Recommended Keywords</h3>
                        </div>
                        <div className="flex flex-wrap gap-2">
                            {results.matches && results.matches[0] && results.matches[0].missing_skills && results.matches[0].missing_skills.length > 0 ?
                                results.matches[0].missing_skills.slice(0, 10).map((skill, index) => (
                                    <span key={index} className="px-3 py-1.5 border border-dashed border-purple-400/50 text-purple-200 rounded-lg text-sm font-medium hover:border-purple-400 hover:bg-purple-500/5 transition-colors cursor-default">
                                        + {skill}
                                    </span>
                                )) : <span className="text-slate-500 italic">No missing keywords</span>
                            }
                        </div>
                    </motion.div>

                    {/* Col 3: Critical Formatting Issues */}
                    <motion.div initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: 0.4 }} className="glass-card p-6 rounded-2xl h-full border-t-2 border-t-red-500/30">
                        <div className="flex items-center gap-3 mb-6">
                            <div className="p-2.5 bg-red-500/10 rounded-lg text-red-400">
                                <AlertCircle className="w-5 h-5" />
                            </div>
                            <h3 className="text-lg font-bold text-white font-heading">Critical Formatting</h3>
                        </div>
                        <ul className="space-y-3">
                            {results.feedback.length > 0 ? results.feedback.slice(0, 5).map((item, index) => (
                                <li key={index} className="flex gap-3 text-slate-300 text-sm p-3 bg-red-500/5 rounded-lg border border-red-500/10">
                                    <span className="w-2 h-2 rounded-full bg-red-500 mt-1.5 shrink-0 shadow-[0_0_8px_rgba(239,68,68,0.5)]" />
                                    {item}
                                </li>
                            )) : (
                                <>
                                    <li className="flex gap-3 text-slate-300 text-sm p-3 bg-slate-800/30 rounded-lg border border-slate-700/50">
                                        <CheckCircle className="w-4 h-4 text-green-500 shrink-0 mt-0.5" />
                                        Contact info in header
                                    </li>
                                    <li className="flex gap-3 text-slate-300 text-sm p-3 bg-slate-800/30 rounded-lg border border-slate-700/50">
                                        <CheckCircle className="w-4 h-4 text-green-500 shrink-0 mt-0.5" />
                                        Standard fonts used
                                    </li>
                                </>
                            )}
                        </ul>
                    </motion.div>
                </div>
            </div>
        </div>
    );
};

export default Dashboard;
