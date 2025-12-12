import { motion } from 'framer-motion';
import { ScanLine, Database, BarChart3, Lock } from 'lucide-react';

const Features = () => {
    const customFeatures = [
        {
            icon: <ScanLine className="w-8 h-8 text-primary" />,
            title: "ATS Simulation Engine",
            description: "Our ATS Simulation Engine is constructed with advanced automation capabilities, keywords matching algorithms, and completeness checks."
        },
        {
            icon: <Database className="w-8 h-8 text-secondary" />,
            title: "NLP Keyword Extraction",
            description: "Proprietary NLP extraction isolates skills from your education using custom spaCy models for precise results."
        },
        {
            icon: <BarChart3 className="w-8 h-8 text-primary" />,
            title: "Scoring & Benchmarking",
            description: "Provides a comprehensive numeric match score & detailed feedback for grammar, formatting, and content."
        },
        {
            icon: <Lock className="w-8 h-8 text-secondary" />,
            title: "Privacy First Analysis",
            description: "Privacy First Analysis ensures your data never leaves your device and is processed locally for maximum security."
        }
    ];

    return (
        <div className="min-h-screen pt-24 px-6 pb-12 flex flex-col items-center">
            <motion.h1
                initial={{ opacity: 0, y: -20 }}
                animate={{ opacity: 1, y: 0 }}
                className="text-4xl font-bold text-white mb-12"
            >
                Features
            </motion.h1>

            <div className="grid md:grid-cols-2 gap-8 max-w-5xl w-full">
                {customFeatures.map((feature, index) => (
                    <motion.div
                        key={index}
                        initial={{ opacity: 0, y: 20 }}
                        whileInView={{ opacity: 1, y: 0 }}
                        transition={{ delay: index * 0.1 }}
                        viewport={{ once: true }}
                        className="glass-card p-8 rounded-2xl group hover:bg-slate-800/50 hover:border-blue-500/30 hover:shadow-[0_0_20px_rgba(14,165,233,0.15)] transition-all duration-300 flex flex-col items-center text-center"
                    >
                        <div className="w-14 h-14 bg-slate-800 rounded-xl flex items-center justify-center mb-6 group-hover:scale-110 transition-transform shadow-lg shadow-black/20">
                            {feature.icon}
                        </div>
                        <h3 className="text-xl font-bold text-white mb-3">{feature.title}</h3>
                        <p className="text-slate-400 leading-relaxed">
                            {feature.description}
                        </p>
                    </motion.div>
                ))}
            </div>
        </div>
    );
};

export default Features;
