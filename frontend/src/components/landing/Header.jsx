import React, { useState, useEffect } from 'react';
import { Menu, X, Gem } from 'lucide-react';

const Header = () => {
  const [isScrolled, setIsScrolled] = useState(false);
  const [isMobileMenuOpen, setIsMobileMenuOpen] = useState(false);

  useEffect(() => {
    const handleScroll = () => {
      setIsScrolled(window.scrollY > 20);
    };
    window.addEventListener('scroll', handleScroll);
    return () => window.removeEventListener('scroll', handleScroll);
  }, []);

  const scrollToSection = (id) => {
    const element = document.getElementById(id);
    if (element) {
      element.scrollIntoView({ behavior: 'smooth' });
    }
    setIsMobileMenuOpen(false);
  };

  return (
    <header
      className={`fixed top-0 left-0 right-0 z-50 transition-all duration-300 ${
        isScrolled
          ? 'bg-white/95 backdrop-blur-md shadow-sm'
          : 'bg-transparent'
      }`}
    >
      <div className="container mx-auto px-4 md:px-8">
        <div className="flex items-center justify-between h-20">
          {/* Logo */}
          <div className="flex items-center gap-2">
            <div className="w-10 h-10 rounded-full bg-[#232323] flex items-center justify-center">
              <Gem className="w-5 h-5 text-white" />
            </div>
            <span className="font-semibold text-lg text-[#232323] tracking-tight">
              Humara Pandit
            </span>
          </div>

          {/* Desktop Navigation */}
          <nav className="hidden md:flex items-center gap-8">
            <button
              onClick={() => scrollToSection('how-it-works')}
              className="text-sm text-[#353535] hover:text-[#232323] transition-colors"
            >
              How It Works
            </button>
            <button
              onClick={() => scrollToSection('benefits')}
              className="text-sm text-[#353535] hover:text-[#232323] transition-colors"
            >
              Benefits
            </button>
            <button
              onClick={() => scrollToSection('testimonials')}
              className="text-sm text-[#353535] hover:text-[#232323] transition-colors"
            >
              Reviews
            </button>
            <button
              onClick={() => scrollToSection('faq')}
              className="text-sm text-[#353535] hover:text-[#232323] transition-colors"
            >
              FAQ
            </button>
          </nav>

          {/* CTA Button */}
          <div className="hidden md:block">
            <button
              onClick={() => scrollToSection('hero')}
              className="btn-primary"
            >
              Book Now @ ₹251
            </button>
          </div>

          {/* Mobile Menu Toggle */}
          <button
            onClick={() => setIsMobileMenuOpen(!isMobileMenuOpen)}
            className="md:hidden p-2 text-[#232323]"
          >
            {isMobileMenuOpen ? <X className="w-6 h-6" /> : <Menu className="w-6 h-6" />}
          </button>
        </div>

        {/* Mobile Menu */}
        {isMobileMenuOpen && (
          <div className="md:hidden bg-white border-t border-[#E9E1E1] py-4">
            <nav className="flex flex-col gap-4">
              <button
                onClick={() => scrollToSection('how-it-works')}
                className="text-left px-4 py-2 text-[#353535] hover:bg-[#FFF9F2]"
              >
                How It Works
              </button>
              <button
                onClick={() => scrollToSection('benefits')}
                className="text-left px-4 py-2 text-[#353535] hover:bg-[#FFF9F2]"
              >
                Benefits
              </button>
              <button
                onClick={() => scrollToSection('testimonials')}
                className="text-left px-4 py-2 text-[#353535] hover:bg-[#FFF9F2]"
              >
                Reviews
              </button>
              <button
                onClick={() => scrollToSection('faq')}
                className="text-left px-4 py-2 text-[#353535] hover:bg-[#FFF9F2]"
              >
                FAQ
              </button>
              <div className="px-4 pt-2">
                <button
                  onClick={() => scrollToSection('hero')}
                  className="btn-primary w-full"
                >
                  Book Now @ ₹251
                </button>
              </div>
            </nav>
          </div>
        )}
      </div>
    </header>
  );
};

export default Header;
