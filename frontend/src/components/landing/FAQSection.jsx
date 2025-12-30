import React from 'react';
import { faqs } from '../../data/mock';
import {
  Accordion,
  AccordionContent,
  AccordionItem,
  AccordionTrigger,
} from '../ui/accordion';
import { HelpCircle } from 'lucide-react';

const FAQSection = () => {
  return (
    <section id="faq" className="py-20 bg-white">
      <div className="container mx-auto px-4 md:px-8">
        {/* Section Header */}
        <div className="text-center mb-12">
          <span className="inline-flex items-center gap-2 bg-[#E4EDF8] text-[#768597] rounded-full px-4 py-2 mb-4">
            <HelpCircle className="w-4 h-4" />
            <span className="font-mono text-xs uppercase tracking-wide">Common Questions</span>
          </span>
          <h2 className="heading-1 text-[#232323]">
            Aapke Sawaalon Ke Jawaab
          </h2>
          <p className="body-medium text-[#353535] mt-4 max-w-xl mx-auto">
            Yahan kuch common questions ke answers diye hain
          </p>
        </div>

        {/* FAQ Accordion */}
        <div className="max-w-3xl mx-auto">
          <Accordion type="single" collapsible className="space-y-4">
            {faqs.map((faq) => (
              <AccordionItem
                key={faq.id}
                value={`item-${faq.id}`}
                className="bg-[#FFF9F2] rounded-xl border border-[#E9E1E1] px-6 data-[state=open]:border-[#987D9C] transition-colors"
              >
                <AccordionTrigger className="text-left heading-3 text-[#232323] hover:no-underline py-5">
                  {faq.question}
                </AccordionTrigger>
                <AccordionContent className="body-medium text-[#353535] pb-5">
                  {faq.answer}
                </AccordionContent>
              </AccordionItem>
            ))}
          </Accordion>
        </div>
      </div>
    </section>
  );
};

export default FAQSection;
