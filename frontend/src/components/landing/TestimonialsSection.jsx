import React, { useState } from 'react';
import { Star, ChevronLeft, ChevronRight, Quote } from 'lucide-react';

const testimonials = [
  {
    id: 1,
    name: "Rohit Sharma",
    city: "Delhi",
    rating: 5,
    text: "Got my job within 3 months... Two other astrologers had given me the wrong stone before. Humara Pandit did exact birth chart analysis and recommended Blue Sapphire."
  },
  {
    id: 2,
    name: "Priya Verma",
    city: "Mumbai",
    rating: 5,
    text: "Was waiting for marriage for 5 years. Got the perfect match within 4 months of wearing Yellow Sapphire. Very grateful!"
  },
  {
    id: 3,
    name: "Amit Gupta",
    city: "Bangalore",
    rating: 5,
    text: "My business was having continuous losses. The Emerald stone changed my life. Now profits have doubled."
  },
  {
    id: 4,
    name: "Neha Joshi",
    city: "Jaipur",
    rating: 5,
    text: "Had many health issues with no clear reason. After the Pearl stone recommendation, everything started getting better. The astrologer was very knowledgeable."
  },
  {
    id: 5,
    name: "Vikram Singh",
    city: "Pune",
    rating: 5,
    text: "Earlier I bought a stone online, it didn't work at all. Got a certified stone from here and got promoted within 2 months!"
  },
  {
    id: 6,
    name: "Sunita Devi",
    city: "Lucknow",
    rating: 5,
    text: "There was too much negativity at home, constant fights. After wearing Gomed stone, peace has returned. Temple-charged stone has a different effect."
  }
];

const TestimonialsSection = () => {
  const [currentIndex, setCurrentIndex] = useState(0);

  const nextTestimonial = () => {
    setCurrentIndex((prev) => (prev + 1) % testimonials.length);
  };

  const prevTestimonial = () => {
    setCurrentIndex((prev) => (prev - 1 + testimonials.length) % testimonials.length);
  };

  return (
    <section id="testimonials" className="py-20 bg-white">
      <div className="container mx-auto px-4 md:px-8">
        {/* Section Header */}
        <div className="text-center mb-16">
          <span className="inline-block bg-[#FEEFDC] text-[#BCA182] rounded-full px-4 py-2 mb-4">
            <span className="font-mono text-xs uppercase tracking-wide">Real Stories</span>
          </span>
          <h2 className="heading-1 text-[#232323]">
            Real Experiences from Real People
          </h2>
          <p className="body-medium text-[#353535] mt-4 max-w-xl mx-auto">
            Over 10,000 people have transformed their lives with Humara Pandit
          </p>
        </div>

        {/* Desktop Grid */}
        <div className="hidden md:grid md:grid-cols-2 lg:grid-cols-3 gap-6 max-w-6xl mx-auto">
          {testimonials.map((testimonial) => (
            <div
              key={testimonial.id}
              className="bg-[#FFF9F2] rounded-xl p-6 border border-[#E9E1E1] hover:border-[#987D9C] transition-all hover:shadow-lg"
            >
              <Quote className="w-8 h-8 text-[#E9E1E1] mb-4" />
              
              {/* Stars */}
              <div className="flex gap-1 mb-4">
                {[...Array(5)].map((_, i) => (
                  <Star
                    key={i}
                    className="w-4 h-4 text-[#BCA182]"
                    fill="#BCA182"
                  />
                ))}
              </div>

              <p className="body-medium text-[#353535] mb-6 leading-relaxed">
                "{testimonial.text}"
              </p>

              <div className="border-t border-[#E9E1E1] pt-4">
                <p className="font-semibold text-[#232323]">{testimonial.name}</p>
                <p className="caption text-[#353535]">{testimonial.city}</p>
              </div>
            </div>
          ))}
        </div>

        {/* Mobile Carousel */}
        <div className="md:hidden">
          <div className="bg-[#FFF9F2] rounded-xl p-6 border border-[#E9E1E1]">
            <Quote className="w-8 h-8 text-[#E9E1E1] mb-4" />
            
            <div className="flex gap-1 mb-4">
              {[...Array(5)].map((_, i) => (
                <Star
                  key={i}
                  className="w-4 h-4 text-[#BCA182]"
                  fill="#BCA182"
                />
              ))}
            </div>

            <p className="body-medium text-[#353535] mb-6 leading-relaxed">
              "{testimonials[currentIndex].text}"
            </p>

            <div className="border-t border-[#E9E1E1] pt-4">
              <p className="font-semibold text-[#232323]">
                {testimonials[currentIndex].name}
              </p>
              <p className="caption text-[#353535]">
                {testimonials[currentIndex].city}
              </p>
            </div>
          </div>

          {/* Navigation */}
          <div className="flex items-center justify-center gap-4 mt-6">
            <button
              onClick={prevTestimonial}
              className="btn-nav"
              aria-label="Previous testimonial"
            >
              <ChevronLeft className="w-5 h-5" />
            </button>
            <div className="flex gap-2">
              {testimonials.map((_, index) => (
                <button
                  key={index}
                  onClick={() => setCurrentIndex(index)}
                  className={`w-2 h-2 rounded-full transition-colors ${
                    index === currentIndex
                      ? 'bg-[#232323]'
                      : 'bg-[#E9E1E1]'
                  }`}
                  aria-label={`Go to testimonial ${index + 1}`}
                />
              ))}
            </div>
            <button
              onClick={nextTestimonial}
              className="btn-nav"
              aria-label="Next testimonial"
            >
              <ChevronRight className="w-5 h-5" />
            </button>
          </div>
        </div>
      </div>
    </section>
  );
};

export default TestimonialsSection;
