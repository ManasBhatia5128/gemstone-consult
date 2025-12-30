import React from 'react';
import { bonuses } from '../../data/mock';
import { Palette, BookOpen, Sparkles, Gift } from 'lucide-react';

const BonusesSection = () => {
  const icons = [Palette, BookOpen, Sparkles];

  return (
    <section className="py-20 bg-[#FFF9F2]">
      <div className="container mx-auto px-4 md:px-8">
        {/* Section Header */}
        <div className="text-center mb-12">
          <span className="inline-flex items-center gap-2 bg-[#F9E8FA] text-[#987D9C] rounded-full px-4 py-2 mb-4">
            <Gift className="w-4 h-4" />
            <span className="font-mono text-xs uppercase tracking-wide">Free Bonuses</span>
          </span>
          <h2 className="heading-1 text-[#232323]">
            Consultation Ke Saath FREE Milega
          </h2>
          <p className="body-medium text-[#353535] mt-4 max-w-xl mx-auto">
            ₹251 ke consultation mein yeh sab extra bonuses included hain
          </p>
        </div>

        {/* Bonuses Grid */}
        <div className="grid md:grid-cols-3 gap-6 max-w-5xl mx-auto">
          {bonuses.map((bonus, index) => {
            const IconComponent = icons[index];
            return (
              <div
                key={bonus.id}
                className="relative bg-white rounded-xl p-6 border border-[#E9E1E1] hover:border-[#987D9C] transition-all hover:shadow-lg group overflow-hidden"
              >
                {/* Value Badge */}
                <div className="absolute top-4 right-4 bg-[#b8d1ba] text-[#232323] rounded-full px-3 py-1">
                  <span className="font-mono text-xs">{bonus.value}</span>
                </div>

                <div className="w-14 h-14 rounded-xl bg-[#F9E8FA] flex items-center justify-center mb-4 group-hover:scale-110 transition-transform">
                  <IconComponent className="w-7 h-7 text-[#987D9C]" />
                </div>

                <h3 className="heading-3 text-[#232323] mb-2 pr-16">{bonus.title}</h3>
                <p className="body-small text-[#353535]">{bonus.description}</p>
              </div>
            );
          })}
        </div>

        {/* Total Value */}
        <div className="text-center mt-10">
          <p className="body-medium text-[#353535]">
            Total Value: <span className="line-through">₹997</span>
            <span className="font-semibold text-[#232323] ml-2">Aapko FREE milega!</span>
          </p>
        </div>
      </div>
    </section>
  );
};

export default BonusesSection;
