import React from 'react';
import { Gem, Phone, Mail, MapPin, Shield, AlertTriangle, Heart } from 'lucide-react';

const Footer = () => {
  const currentYear = new Date().getFullYear();

  return (
    <footer className="bg-[#232323] text-white">
      {/* Main Footer */}
      <div className="container mx-auto px-4 md:px-8 py-16">
        <div className="grid md:grid-cols-4 gap-10">
          {/* Brand */}
          <div className="md:col-span-2">
            <div className="flex items-center gap-2 mb-4">
              <div className="w-10 h-10 rounded-full bg-white flex items-center justify-center">
                <Gem className="w-5 h-5 text-[#232323]" />
              </div>
              <span className="font-semibold text-xl">Humara Pandit</span>
            </div>
            <p className="text-white/70 body-small mb-6 max-w-sm">
              India ka trusted faith-tech platform jo authentic gemstone remedies 
              provide karta hai through verified astrologers aur temple-charged stones.
            </p>
            <div className="flex items-center gap-4">
              <div className="flex items-center gap-2 text-white/70">
                <Shield className="w-4 h-4" />
                <span className="text-sm">Verified Astrologers</span>
              </div>
              <div className="flex items-center gap-2 text-white/70">
                <Heart className="w-4 h-4" />
                <span className="text-sm">10,000+ Happy Clients</span>
              </div>
            </div>
          </div>

          {/* Quick Links */}
          <div>
            <h4 className="font-semibold mb-4">Quick Links</h4>
            <ul className="space-y-3">
              <li>
                <a href="#how-it-works" className="text-white/70 hover:text-white transition-colors text-sm">
                  How It Works
                </a>
              </li>
              <li>
                <a href="#benefits" className="text-white/70 hover:text-white transition-colors text-sm">
                  Benefits
                </a>
              </li>
              <li>
                <a href="#testimonials" className="text-white/70 hover:text-white transition-colors text-sm">
                  Reviews
                </a>
              </li>
              <li>
                <a href="#faq" className="text-white/70 hover:text-white transition-colors text-sm">
                  FAQ
                </a>
              </li>
            </ul>
          </div>

          {/* Contact */}
          <div>
            <h4 className="font-semibold mb-4">Contact Us</h4>
            <ul className="space-y-3">
              <li className="flex items-center gap-2 text-white/70 text-sm">
                <Phone className="w-4 h-4" />
                <span>+91 98765 43210</span>
              </li>
              <li className="flex items-center gap-2 text-white/70 text-sm">
                <Mail className="w-4 h-4" />
                <span>support@humarapandit.com</span>
              </li>
              <li className="flex items-start gap-2 text-white/70 text-sm">
                <MapPin className="w-4 h-4 mt-0.5" />
                <span>New Delhi, India</span>
              </li>
            </ul>
          </div>
        </div>
      </div>

      {/* Disclaimers */}
      <div className="border-t border-white/10">
        <div className="container mx-auto px-4 md:px-8 py-8">
          <div className="grid md:grid-cols-2 gap-6">
            {/* Spiritual Disclaimer */}
            <div className="bg-white/5 rounded-xl p-5">
              <div className="flex items-start gap-3">
                <AlertTriangle className="w-5 h-5 text-[#BCA182] shrink-0 mt-0.5" />
                <div>
                  <h5 className="font-semibold text-sm mb-2">Spiritual & Karmic Disclaimer</h5>
                  <p className="text-white/60 text-xs leading-relaxed">
                    Gemstone remedies are based on Vedic astrology principles. Results vary 
                    based on individual karma aur planetary positions. Hum koi medical ya 
                    financial advice nahi dete. Gemstones spiritual tools hain, guaranteed 
                    results ka claim nahi karte.
                  </p>
                </div>
              </div>
            </div>

            {/* Anti-Fraud Warning */}
            <div className="bg-white/5 rounded-xl p-5">
              <div className="flex items-start gap-3">
                <Shield className="w-5 h-5 text-[#768597] shrink-0 mt-0.5" />
                <div>
                  <h5 className="font-semibold text-sm mb-2">Anti-Fraud Warning</h5>
                  <p className="text-white/60 text-xs leading-relaxed">
                    Sirf official Humara Pandit website se hi book karein. Fake accounts 
                    aur unauthorized sellers se bachein. Payment sirf official channels 
                    pe karein. Certificate ke bina koi bhi stone authentic nahi hai.
                  </p>
                </div>
              </div>
            </div>
          </div>

          {/* Refund Policy */}
          <div className="mt-6 text-center">
            <p className="text-white/60 text-xs">
              <span className="font-semibold text-white/80">Refund Policy:</span> Consultation 
              cancel kar sakte hain 24 hours pehle with full refund. Stone order ke baad 
              cancellation possible nahi hai kyunki har stone specifically energize hoke aata hai.
            </p>
          </div>
        </div>
      </div>

      {/* Copyright */}
      <div className="border-t border-white/10">
        <div className="container mx-auto px-4 md:px-8 py-4">
          <div className="flex flex-col md:flex-row items-center justify-between gap-4">
            <p className="text-white/50 text-xs">
              © {currentYear} Humara Pandit. All rights reserved.
            </p>
            <div className="flex items-center gap-6">
              <a href="#" className="text-white/50 hover:text-white/80 text-xs transition-colors">
                Privacy Policy
              </a>
              <a href="#" className="text-white/50 hover:text-white/80 text-xs transition-colors">
                Terms of Service
              </a>
              <a href="#" className="text-white/50 hover:text-white/80 text-xs transition-colors">
                Refund Policy
              </a>
            </div>
          </div>
        </div>
      </div>
    </footer>
  );
};

export default Footer;
