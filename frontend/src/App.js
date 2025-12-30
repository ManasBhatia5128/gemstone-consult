import "./App.css";
import { BrowserRouter, Routes, Route } from "react-router-dom";
import {
  Header,
  HeroSection,
  TrustBar,
  PainSolutionSection,
  HowItWorksSection,
  BenefitsSection,
  TestimonialsSection,
  BonusesSection,
  UrgencySection,
  FAQSection,
  BookingForm,
  CTAStrip,
  Footer,
} from "./components/landing";
import AdminDashboard from "./pages/AdminDashboard";

const LandingPage = () => {
  return (
    <div className="min-h-screen bg-[#FFF9F2]">
      <Header />
      <main>
        <HeroSection />
        <TrustBar />
        <PainSolutionSection />
        <HowItWorksSection />
        <BenefitsSection />
        <TestimonialsSection />
        <BonusesSection />
        <UrgencySection />
        <BookingForm />
        <FAQSection />
        <CTAStrip />
      </main>
      <Footer />
    </div>
  );
};

function App() {
  return (
    <div className="App">
      <BrowserRouter>
        <Routes>
          <Route path="/" element={<LandingPage />} />
          <Route path="/admin" element={<AdminDashboard />} />
        </Routes>
      </BrowserRouter>
    </div>
  );
}

export default App;
