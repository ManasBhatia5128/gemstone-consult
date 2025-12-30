import React from 'react';
import { AlertTriangle, CheckCircle, XCircle, Shield } from 'lucide-react';

const PainSolutionSection = () => {
  const painPoints = [
    { icon: XCircle, text: 'Random gemstones fail kyunki kundli match nahi hota' },
    { icon: XCircle, text: 'Paise waste hote hain fake stones pe' },
    { icon: XCircle, text: 'Galat stone se problems aur badh jati hain' },
    { icon: XCircle, text: 'Bina energization ke stone bekaar hota hai' },
  ];

  const solutions = [
    { icon: CheckCircle, text: 'Kundli based exact stone selection' },
    { icon: CheckCircle, text: '100% authentic certified gemstones' },
    { icon: CheckCircle, text: 'Temple mein pran pratishtha hoke aata hai' },
    { icon: CheckCircle, text: 'Expert astrologer se personal guidance' },
  ];

  return (
    <section className="py-20 bg-[#FFF9F2]">
      <div className="container mx-auto px-4 md:px-8">
        {/* Section Header */}
        <div className="text-center mb-12">
          <span className="inline-flex items-center gap-2 bg-[#FEEFDC] text-[#BCA182] rounded-full px-4 py-2 mb-4">
            <AlertTriangle className="w-4 h-4" />
            <span className="font-mono text-xs uppercase tracking-wide">Why Most Gemstones Fail</span>
          </span>
          <h2 className="heading-1 text-[#232323]">
            Kya Aap Bhi Yeh Galtiyan Kar Rahe Ho?
          </h2>
        </div>

        <div className="grid md:grid-cols-2 gap-8 max-w-5xl mx-auto">
          {/* Pain Points */}
          <div className="bg-white rounded-xl p-8 border border-[#E9E1E1]">
            <h3 className="heading-3 text-[#232323] mb-6 flex items-center gap-2">
              <span className="w-8 h-8 rounded-full bg-[#FCC9C7] flex items-center justify-center">
                <XCircle className="w-4 h-4 text-[#232323]" />
              </span>
              Common Problems
            </h3>
            <div className="space-y-4">
              {painPoints.map((point, index) => (
                <div key={index} className="flex items-start gap-3">
                  <point.icon className="w-5 h-5 text-[#BCA182] shrink-0 mt-0.5" />
                  <p className="body-medium text-[#353535]">{point.text}</p>
                </div>
              ))}
            </div>
          </div>

          {/* Solutions */}
          <div className="bg-white rounded-xl p-8 border border-[#E9E1E1]">
            <h3 className="heading-3 text-[#232323] mb-6 flex items-center gap-2">
              <span className="w-8 h-8 rounded-full bg-[#b8d1ba] flex items-center justify-center">
                <Shield className="w-4 h-4 text-[#232323]" />
              </span>
              Humara Pandit Solution
            </h3>
            <div className="space-y-4">
              {solutions.map((solution, index) => (
                <div key={index} className="flex items-start gap-3">
                  <solution.icon className="w-5 h-5 text-[#768597] shrink-0 mt-0.5" />
                  <p className="body-medium text-[#353535]">{solution.text}</p>
                </div>
              ))}
            </div>
          </div>
        </div>

        {/* Trust Statement */}
        <div className="text-center mt-12">
          <p className="body-large text-[#232323] max-w-2xl mx-auto">
            Humara Pandit aapko deta hai <span className="font-semibold">ethical, scientific aur sacred approach</span> — 
            jisme kundli analysis, expert consultation aur temple-charged stones sab included hai.
          </p>
        </div>
      </div>
    </section>
  );
};

export default PainSolutionSection;
