import { Link, useLocation } from 'react-router-dom';
import { Zap } from 'lucide-react';

const Navbar = () => {
    const location = useLocation();

    const isActive = (path) => location.pathname === path;

    return (
        <nav className="fixed top-0 w-full z-50 px-6 py-4">
            <div className="max-w-7xl mx-auto flex justify-between items-center bg-transparent">
                {/* Logo */}
                <Link to="/" className="flex items-center gap-2 group">
                    <span className="text-2xl font-semibold text-white tracking-tight group-hover:drop-shadow-[0_0_8px_rgba(168,85,247,0.5)] transition-all duration-300 font-sans">
                        ⚡ AI Resume Architect
                    </span>
                </Link>

                {/* Links */}
                <div className="hidden md:flex gap-8 items-center">
                    {['Home', 'Features', 'About'].map((item) => {
                        const path = item === 'Home' ? '/' : `/${item.toLowerCase()}`;
                        return (
                            <Link
                                key={item}
                                to={path}
                                className={`text-sm font-medium transition-all duration-300 ${isActive(path)
                                    ? 'text-white drop-shadow-[0_0_5px_rgba(255,255,255,0.5)]'
                                    : 'text-white/70 hover:text-white hover:drop-shadow-[0_0_8px_rgba(255,255,255,0.3)]'
                                    }`}
                            >
                                {item}
                            </Link>
                        );
                    })}
                </div>
            </div>
        </nav>
    );
};

export default Navbar;
