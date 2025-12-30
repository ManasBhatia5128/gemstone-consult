import React, { useState } from 'react';
import { Gem, User, Calendar, Clock, MapPin, Phone, Loader2, CheckCircle } from 'lucide-react';

const BookingForm = () => {
  const [formData, setFormData] = useState({
    name: '',
    phone: '',
    birthDate: '',
    birthTime: '',
    birthPlace: '',
    problem: '',
  });
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [isSubmitted, setIsSubmitted] = useState(false);

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData((prev) => ({ ...prev, [name]: value }));
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setIsSubmitting(true);
    
    // Simulate API call
    await new Promise((resolve) => setTimeout(resolve, 2000));
    
    setIsSubmitting(false);
    setIsSubmitted(true);
    
    // Reset after showing success
    setTimeout(() => {
      setIsSubmitted(false);
      setFormData({
        name: '',
        phone: '',
        birthDate: '',
        birthTime: '',
        birthPlace: '',
        problem: '',
      });
    }, 5000);
  };

  if (isSubmitted) {
    return (
      <section id="booking-form" className="py-20 bg-gradient-to-b from-[#FFF9F2] to-[#FEEFDC]">
        <div className="container mx-auto px-4 md:px-8">
          <div className="max-w-xl mx-auto text-center">
            <div className="bg-white rounded-2xl p-10 border border-[#E9E1E1] shadow-lg">
              <div className="w-20 h-20 rounded-full bg-[#b8d1ba] flex items-center justify-center mx-auto mb-6">
                <CheckCircle className="w-10 h-10 text-[#232323]" />
              </div>
              <h3 className="heading-2 text-[#232323] mb-4">
                Booking Successful!
              </h3>
              <p className="body-medium text-[#353535] mb-6">
                Aapki consultation request receive ho gayi hai. Humari team aapko 
                <span className="font-semibold"> 30 minutes ke andar</span> call karegi 
                appointment confirm karne ke liye.
              </p>
              <div className="bg-[#FFF9F2] rounded-xl p-4 border border-[#E9E1E1]">
                <p className="caption text-[#353535]">
                  Payment link bhi WhatsApp pe bheja jayega
                </p>
              </div>
            </div>
          </div>
        </div>
      </section>
    );
  }

  return (
    <section id="booking-form" className="py-20 bg-gradient-to-b from-[#FFF9F2] to-[#FEEFDC]">
      <div className="container mx-auto px-4 md:px-8">
        <div className="max-w-xl mx-auto">
          {/* Section Header */}
          <div className="text-center mb-10">
            <span className="inline-flex items-center gap-2 bg-[#232323] text-white rounded-full px-4 py-2 mb-4">
              <Gem className="w-4 h-4" />
              <span className="font-mono text-xs uppercase tracking-wide">Book Now</span>
            </span>
            <h2 className="heading-1 text-[#232323]">
              Start Your Sacred Consultation
            </h2>
            <p className="body-medium text-[#353535] mt-4">
              Fill karein apni details aur book karein ₹251 mein personal consultation
            </p>
          </div>

          {/* Form */}
          <form onSubmit={handleSubmit} className="bg-white rounded-2xl p-8 border border-[#E9E1E1] shadow-lg">
            <div className="space-y-5">
              {/* Name */}
              <div>
                <label className="block body-small text-[#232323] mb-2 font-medium">
                  Aapka Naam
                </label>
                <div className="relative">
                  <User className="absolute left-4 top-1/2 -translate-y-1/2 w-5 h-5 text-[#999999]" />
                  <input
                    type="text"
                    name="name"
                    value={formData.name}
                    onChange={handleChange}
                    placeholder="Full name enter karein"
                    required
                    className="w-full pl-12 pr-4 py-3 border border-[#999999] rounded-xl bg-white text-[#232323] placeholder:text-[#999999] focus:border-[#4D4D4D] focus:outline-none focus:ring-2 focus:ring-[#4D4D4D]/20 transition-all"
                  />
                </div>
              </div>

              {/* Phone */}
              <div>
                <label className="block body-small text-[#232323] mb-2 font-medium">
                  Phone Number
                </label>
                <div className="relative">
                  <Phone className="absolute left-4 top-1/2 -translate-y-1/2 w-5 h-5 text-[#999999]" />
                  <input
                    type="tel"
                    name="phone"
                    value={formData.phone}
                    onChange={handleChange}
                    placeholder="10 digit mobile number"
                    required
                    pattern="[0-9]{10}"
                    className="w-full pl-12 pr-4 py-3 border border-[#999999] rounded-xl bg-white text-[#232323] placeholder:text-[#999999] focus:border-[#4D4D4D] focus:outline-none focus:ring-2 focus:ring-[#4D4D4D]/20 transition-all"
                  />
                </div>
              </div>

              {/* Birth Date & Time */}
              <div className="grid grid-cols-2 gap-4">
                <div>
                  <label className="block body-small text-[#232323] mb-2 font-medium">
                    Birth Date
                  </label>
                  <div className="relative">
                    <Calendar className="absolute left-4 top-1/2 -translate-y-1/2 w-5 h-5 text-[#999999]" />
                    <input
                      type="date"
                      name="birthDate"
                      value={formData.birthDate}
                      onChange={handleChange}
                      required
                      className="w-full pl-12 pr-4 py-3 border border-[#999999] rounded-xl bg-white text-[#232323] focus:border-[#4D4D4D] focus:outline-none focus:ring-2 focus:ring-[#4D4D4D]/20 transition-all"
                    />
                  </div>
                </div>
                <div>
                  <label className="block body-small text-[#232323] mb-2 font-medium">
                    Birth Time
                  </label>
                  <div className="relative">
                    <Clock className="absolute left-4 top-1/2 -translate-y-1/2 w-5 h-5 text-[#999999]" />
                    <input
                      type="time"
                      name="birthTime"
                      value={formData.birthTime}
                      onChange={handleChange}
                      className="w-full pl-12 pr-4 py-3 border border-[#999999] rounded-xl bg-white text-[#232323] focus:border-[#4D4D4D] focus:outline-none focus:ring-2 focus:ring-[#4D4D4D]/20 transition-all"
                    />
                  </div>
                </div>
              </div>

              {/* Birth Place */}
              <div>
                <label className="block body-small text-[#232323] mb-2 font-medium">
                  Birth Place
                </label>
                <div className="relative">
                  <MapPin className="absolute left-4 top-1/2 -translate-y-1/2 w-5 h-5 text-[#999999]" />
                  <input
                    type="text"
                    name="birthPlace"
                    value={formData.birthPlace}
                    onChange={handleChange}
                    placeholder="City/Town where you were born"
                    required
                    className="w-full pl-12 pr-4 py-3 border border-[#999999] rounded-xl bg-white text-[#232323] placeholder:text-[#999999] focus:border-[#4D4D4D] focus:outline-none focus:ring-2 focus:ring-[#4D4D4D]/20 transition-all"
                  />
                </div>
              </div>

              {/* Problem Description */}
              <div>
                <label className="block body-small text-[#232323] mb-2 font-medium">
                  Main Problem (Optional)
                </label>
                <textarea
                  name="problem"
                  value={formData.problem}
                  onChange={handleChange}
                  placeholder="Briefly batayein kaunsi problem solve karna chahte ho..."
                  rows={3}
                  className="w-full px-4 py-3 border border-[#999999] rounded-xl bg-white text-[#232323] placeholder:text-[#999999] focus:border-[#4D4D4D] focus:outline-none focus:ring-2 focus:ring-[#4D4D4D]/20 transition-all resize-none"
                />
              </div>
            </div>

            {/* Price Info */}
            <div className="mt-6 p-4 bg-[#FFF9F2] rounded-xl border border-[#E9E1E1]">
              <div className="flex items-center justify-between">
                <span className="body-medium text-[#353535]">Consultation Fee</span>
                <div className="text-right">
                  <span className="line-through text-[#999999] text-sm mr-2">₹999</span>
                  <span className="heading-2 text-[#232323]">₹251</span>
                </div>
              </div>
              <p className="caption text-[#353535] mt-2">
                Includes: Video Call + Kundli Analysis + Stone Recommendation + Free Bonuses
              </p>
            </div>

            {/* Submit Button */}
            <button
              type="submit"
              disabled={isSubmitting}
              className="btn-primary w-full mt-6 py-4 text-base flex items-center justify-center gap-2 disabled:opacity-70 disabled:cursor-not-allowed"
            >
              {isSubmitting ? (
                <>
                  <Loader2 className="w-5 h-5 animate-spin" />
                  <span>Processing...</span>
                </>
              ) : (
                <>
                  <Gem className="w-5 h-5" />
                  <span>Book My Consultation @ ₹251</span>
                </>
              )}
            </button>

            <p className="caption text-center text-[#353535] mt-4">
              100% secure • No spam calls • Money back guarantee
            </p>
          </form>
        </div>
      </div>
    </section>
  );
};

export default BookingForm;
