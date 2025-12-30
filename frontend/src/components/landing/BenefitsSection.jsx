import React from 'react';
import { benefits } from '../../data/mock';
import { TrendingUp, Briefcase, Heart, Shield, Eye, Sparkles } from 'lucide-react';

const BenefitsSection = () => {
  const iconMap = {
    TrendingUp,
    Briefcase,
    Heart,
    Shield,
    Eye,
    Sparkles,
  };

  const accentColors = [
    { bg: 'bg-[#FEEFDC]', icon: 'text-[#BCA182]' },
    { bg: 'bg-[#E4EDF8]', icon: 'text-[#768597]' },
    { bg: 'bg-[#FCC9C7]', icon: 'text-[#987D9C]' },
    { bg: 'bg-[#b8d1ba]', icon: 'text-[#4a7c59]' },
    { bg: 'bg-[#F9E8FA]', icon: 'text-[#987D9C]' },
    { bg: 'bg-[#E9E1E1]', icon: 'text-[#768597]' },
  ];

  return (
    <section id="benefits" className="py-20 bg-[#FFF9F2]">
      <div className="container mx-auto px-4 md:px-8">
        {/* Section Header */}
        <div className="text-center mb-16">
          <span className="inline-block bg-[#b8d1ba] text-[#232323] rounded-full px-4 py-2 mb-4">
            <span className="font-mono text-xs uppercase tracking-wide">Gemstone Benefits</span>
          </span>
          <h2 className="heading-1 text-[#232323]">
            Life Ke Har Problem Ka Solution
          </h2>
          <p className="body-medium text-[#353535] mt-4 max-w-xl mx-auto">
            Sahi gemstone se aapki zindagi ke har area mein improvement possible hai
          </p>
        </div>

        {/* Benefits Grid */}
        <div className="grid sm:grid-cols-2 lg:grid-cols-3 gap-6 max-w-5xl mx-auto">
          {benefits.map((benefit, index) => {
            const IconComponent = iconMap[benefit.icon];
            const colors = accentColors[index % accentColors.length];
            
            return (
              <div
                key={benefit.id}
                className="bg-white rounded-xl p-6 border border-[#E9E1E1] hover:border-[#999999] transition-all hover:shadow-lg hover:-translate-y-1 group"
              >
                <div className={`w-14 h-14 rounded-xl ${colors.bg} flex items-center justify-center mb-4 group-hover:scale-110 transition-transform`}>
                  <IconComponent className={`w-7 h-7 ${colors.icon}`} />
                </div>
                <h3 className="heading-3 text-[#232323] mb-2">{benefit.title}</h3>
                <p className="body-small text-[#353535]">{benefit.description}</p>
              </div>
            );
          })}
        </div>
      </div>
    </section>
  );
};

export default BenefitsSection;
