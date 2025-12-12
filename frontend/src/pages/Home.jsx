import { useState, useRef } from 'react';
import { Upload, FileText, CheckCircle, AlertCircle, Loader2, Brain } from 'lucide-react';
import { useNavigate } from 'react-router-dom';
import axios from 'axios';
import { motion } from 'framer-motion';

const Home = () => {
    const [isDragging, setIsDragging] = useState(false);
    const [file, setFile] = useState(null);
    const [text, setText] = useState("");
    const [isLoading, setIsLoading] = useState(false);
    const [error, setError] = useState("");
    const fileInputRef = useRef(null);
    const navigate = useNavigate();

    const handleDragOver = (e) => {
        e.preventDefault();
        setIsDragging(true);
    };

    const handleDragLeave = () => setIsDragging(false);

    const handleDrop = (e) => {
        e.preventDefault();
        setIsDragging(false);
        const droppedFile = e.dataTransfer.files[0];
        if (droppedFile && (droppedFile.type === 'application/pdf' || droppedFile.name.endsWith('.docx') || droppedFile.name.endsWith('.doc'))) {
            setFile(droppedFile);
            setError("");
        } else {
            setError("Please upload a PDF or DOCX file.");
        }
    };

    const handleFileSelect = (e) => {
        const selectedFile = e.target.files[0];
        if (selectedFile) {
            setFile(selectedFile);
            setError("");
        }
    };

    const handleSubmit = async () => {
        if (!file && !text) {
            setError("Please upload a resume or paste text.");
            return;
        }

        setIsLoading(true);
        setError("");

        const formData = new FormData();
        if (file) formData.append('file', file);
        if (text) formData.append('text', text);

        try {
            const response = await axios.post('http://localhost:8000/analyze', formData, {
                headers: {
                    'Content-Type': 'multipart/form-data',
                }
            });
            navigate('/dashboard', { state: { results: response.data } });
        } catch (err) {
            console.error(err);
            if (err.response && err.response.data && err.response.data.detail) {
                setError(`Analysis Error: ${err.response.data.detail}`);
            } else {
                setError("Analysis failed. Please ensure backend is running.");
            }
        } finally {
            setIsLoading(false);
        }
    };

    if (isLoading) {
        return (
            <div className="min-h-screen flex flex-col items-center justify-center bg-[#0f0f16] relative overflow-hidden">
                <div className="absolute top-0 left-0 w-full h-full pointer-events-none">
                    <div className="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-[500px] h-[500px] bg-blue-500/10 blur-[100px] rounded-full animate-pulse-glow" />
                </div>
                <div className="relative z-10 flex flex-col items-center">
                    <div className="relative w-32 h-32 mb-8">
                        <div className="absolute inset-0 rounded-full border-4 border-t-blue-500 border-r-purple-500 border-b-transparent border-l-transparent animate-spin" />
                        <div className="absolute inset-2 rounded-full border-4 border-t-transparent border-r-transparent border-b-blue-400 border-l-purple-400 animate-spin-slow" />
                        <div className="absolute inset-0 flex items-center justify-center">
                            <Brain className="w-12 h-12 text-white animate-pulse" />
                        </div>
                    </div>
                    <h2 className="text-3xl font-bold bg-clip-text text-transparent bg-gradient-to-r from-blue-400 to-purple-500 mb-2 font-heading">Processing Document...</h2>
                    <p className="text-slate-400 font-mono text-sm">Running AI/LP detection and ATS compliance checks</p>
                </div>
            </div>
        );
    }

    return (
        <div className="min-h-screen pt-28 px-4 pb-20 flex flex-col items-center relative w-full overflow-x-hidden">

            {/* MAIN HEADING */}
            <motion.div
                initial={{ opacity: 0, y: -20 }}
                animate={{ opacity: 1, y: 0 }}
                className="text-center w-full max-w-4xl mx-auto z-10"
            >
                <h1 className="text-[32px] md:text-[48px] font-bold font-heading text-white mb-[20px] drop-shadow-[0_0_15px_rgba(255,255,255,0.1)] leading-tight">
                    Is your resume <br className="md:hidden" />
                    <span className="bg-gradient-to-r from-blue-400 via-purple-400 to-pink-400 bg-clip-text text-transparent drop-shadow-[0_0_25px_rgba(139,92,246,0.3)]">
                        AI-Ready?
                    </span>
                </h1>

                {/* SUBTEXT */}
                <p className="text-gray-400 text-lg md:text-xl font-light max-w-[90%] md:max-w-[70%] mx-auto leading-relaxed mb-[30px]">
                    Analyze your resume against thousands of job descriptions using our advanced NLP & BERT engine. Get instant feedback on ATS compatibility.
                </p>
            </motion.div>

            {/* UPLOAD AREA */}
            <motion.div
                initial={{ opacity: 0, scale: 0.95 }}
                animate={{ opacity: 1, scale: 1 }}
                transition={{ delay: 0.1 }}
                className="w-[90%] md:w-[80%] z-10 flex flex-col items-center"
            >
                <div
                    className={`relative w-full h-[250px] border-2 border-dotted border-[#bfbfbf] rounded-xl flex flex-col items-center justify-center cursor-pointer transition-all duration-300 bg-transparent hover:shadow-[0_0_20px_rgba(150,150,255,0.4)] shadow-[0_0_20px_rgba(150,150,255,0.2)] group ${isDragging ? 'border-blue-400 bg-blue-500/5' : ''}`}
                    onDragOver={handleDragOver}
                    onDragLeave={handleDragLeave}
                    onDrop={handleDrop}
                    onClick={() => fileInputRef.current?.click()}
                >
                    <input
                        type="file"
                        ref={fileInputRef}
                        className="hidden"
                        accept=".pdf,.docx"
                        onChange={handleFileSelect}
                    />

                    {file ? (
                        <div className="flex flex-col items-center animate-in fade-in zoom-in duration-300">
                            <div className="w-16 h-16 bg-green-500/20 rounded-full flex items-center justify-center mb-4 border border-green-500 shadow-[0_0_15px_rgba(34,197,94,0.3)]">
                                <CheckCircle className="w-8 h-8 text-green-400" />
                            </div>
                            <p className="font-bold text-white text-lg font-heading">{file.name}</p>
                            <p className="text-sm text-gray-400 mt-1">{(file.size / 1024 / 1024).toFixed(2)} MB</p>
                            <button
                                onClick={(e) => { e.stopPropagation(); setFile(null); }}
                                className="mt-3 text-sm text-red-400 hover:text-red-300 underline font-medium"
                            >
                                Remove File
                            </button>
                        </div>
                    ) : (
                        <>
                            <div className="w-16 h-16 rounded-full border border-white/60 flex items-center justify-center mb-4 group-hover:scale-110 transition-transform shadow-[0_0_10px_rgba(255,255,255,0.2)]">
                                <Upload className="w-8 h-8 text-white drop-shadow-[0_0_5px_rgba(255,255,255,0.5)]" />
                            </div>
                            <h3 className="text-xl font-medium text-white mb-4">
                                Drag & drop or click to upload resume
                            </h3>
                            <span className="px-4 py-1.5 rounded-full border border-blue-400/50 text-blue-200 text-xs font-medium bg-blue-500/10 shadow-[inset_0_0_10px_rgba(59,130,246,0.2)]">
                                PDF / DOCX
                            </span>
                        </>
                    )}
                </div>

                {/* BADGES LIST */}
                <div className="flex flex-wrap justify-center gap-[12px] mt-[15px] mb-[25px]">
                    {[
                        { icon: CheckCircle, text: "ATS Compatible Check", color: "text-blue-400" },
                        { icon: Brain, text: "Keyword Extraction", color: "text-purple-400" },
                        { icon: FileText, text: "Format Analysis", color: "text-pink-400" }
                    ].map((badge, idx) => (
                        <div key={idx} className="flex items-center gap-2 px-5 py-2 rounded-full bg-[#111] border border-white/20 shadow-[0_0_10px_rgba(255,255,255,0.05)]">
                            <badge.icon className={`w-4 h-4 ${badge.color} drop-shadow-[0_0_8px_currentColor]`} />
                            <span className="text-white text-sm font-medium">{badge.text}</span>
                        </div>
                    ))}
                </div>

                {/* PASTE TEXT SECTION */}
                <div className="w-full mb-[30px]">
                    <div className="flex items-center gap-2 mb-3">
                        <FileText className="w-4 h-4 text-gray-400" />
                        <h3 className="text-lg text-white font-medium">Or paste text</h3>
                    </div>

                    <textarea
                        value={text}
                        onChange={(e) => setText(e.target.value)}
                        placeholder="Paste your resume content here..."
                        className="w-full h-[120px] bg-transparent border border-gray-700/50 rounded-lg p-4 text-white placeholder-gray-600 focus:outline-none focus:border-blue-500/50 focus:shadow-[inset_0_0_20px_rgba(0,0,0,0.5)] transition-all resize-none text-sm font-mono"
                    />

                    {error && (
                        <div className="flex items-center gap-2 text-red-300 bg-red-900/20 p-3 rounded-lg text-sm border border-red-500/30 mt-3">
                            <AlertCircle className="w-4 h-4" />
                            {error}
                        </div>
                    )}
                </div>

                {/* RUN ANALYSIS BUTTON */}
                <button
                    onClick={handleSubmit}
                    disabled={(!file && !text) || isLoading}
                    className="w-full h-[50px] rounded-lg bg-transparent border border-purple-500 text-white font-bold text-lg tracking-wide relative overflow-hidden group hover:shadow-[0_0_30px_rgba(168,85,247,0.6)] transition-all duration-300 disabled:opacity-50 disabled:cursor-not-allowed"
                >
                    <div className="absolute inset-0 bg-purple-600/20 group-hover:bg-purple-600/40 transition-colors" />
                    <span className="relative z-10 drop-shadow-[0_0_10px_rgba(255,255,255,0.5)]">Run Analysis</span>
                </button>
            </motion.div>
        </div>
    );
};

export default Home;
