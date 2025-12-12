import { motion } from 'framer-motion';

const About = () => {
    return (
        <div className="min-h-screen pt-24 px-6 pb-12 flex items-center justify-center">
            <motion.div
                initial={{ opacity: 0, scale: 0.95 }}
                animate={{ opacity: 1, scale: 1 }}
                className="glass-card max-w-5xl w-full rounded-2xl p-10 md:p-14"
            >
                <div className="max-w-4xl mx-auto text-center">
                    <h1 className="text-3xl font-bold text-white mb-8 border-b border-slate-700 pb-4 inline-block px-12">
                        About The Project
                    </h1>

                    <div className="space-y-6 text-slate-300 leading-relaxed text-lg text-justify md:text-center">
                        <p>
                            AI Resume Architect is a sophisticated, full-stack application designed to
                            demystify the automated hiring process. It uses state-of-the-art Natural Language
                            Processing (NLP) to analyze resumes just like Fortune 500 ATS systems do.
                        </p>
                        <p>
                            This project includes interconnected API services: ATS simulation, scoring algorithms,
                            and resume improvement recommendations. It serves as a comprehensive demonstration of
                            integrating advanced AI models with modern web architectures.
                        </p>
                        <p>
                            As a final year BS AI Subject Project, this tool aims to provide transparency to job seekers,
                            helping them optimize their profiles for the algorithmic age of recruitment.
                        </p>
                    </div>

                    <div className="mt-12 flex flex-col items-center">
                        <h3 className="text-xl font-semibold text-white mb-6">The Tech Stack</h3>
                        <ul className="grid grid-cols-1 md:grid-cols-2 gap-4 text-left">
                            <li className="flex items-center gap-3 text-slate-300 bg-slate-800/50 p-3 rounded-lg border border-slate-700/50">
                                <span className="w-2 h-2 bg-primary rounded-full shrink-0" />
                                <span><strong>Frontend:</strong> React + Vite</span>
                            </li>
                            <li className="flex items-center gap-3 text-slate-300 bg-slate-800/50 p-3 rounded-lg border border-slate-700/50">
                                <span className="w-2 h-2 bg-secondary rounded-full shrink-0" />
                                <span><strong>Styling:</strong> TailwindCSS</span>
                            </li>
                            <li className="flex items-center gap-3 text-slate-300 bg-slate-800/50 p-3 rounded-lg border border-slate-700/50">
                                <span className="w-2 h-2 bg-green-500 rounded-full shrink-0" />
                                <span><strong>NLP + Parsing Engine</strong></span>
                            </li>
                            <li className="flex items-center gap-3 text-slate-300 bg-slate-800/50 p-3 rounded-lg border border-slate-700/50">
                                <span className="w-2 h-2 bg-yellow-500 rounded-full shrink-0" />
                                <span><strong>ATS Simulation Models</strong></span>
                            </li>
                        </ul>
                    </div>

                    <div className="mt-16 text-center pt-8 border-t border-slate-700/50">
                        <p className="text-sm text-slate-500">Created by Toqeer Ahmed for BS AI Subject Project</p>
                    </div>
                </div>
            </motion.div>
        </div>
    );
};

export default About;
