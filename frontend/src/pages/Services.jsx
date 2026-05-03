import React, { useRef, useEffect, useState } from 'react';
import { getServices } from '../services/servicesAPI';

const ServiceCard = ({ number, title, description, color, delay, priceRange, icon }) => {
  const panelRef = useRef(null);

  useEffect(() => {
    const panel = panelRef.current;
    if (!panel) return;

    const handleMouseMove = (e) => {
      const rect = panel.getBoundingClientRect();
      const x = e.clientX - rect.left;
      const y = e.clientY - rect.top;

      panel.style.background = `
        radial-gradient(circle at ${x}px ${y}px, rgba(0, 229, 255, 0.15), rgba(255, 255, 255, 0.02))
      `;
    };

    const handleMouseLeave = () => {
      panel.style.background = 'rgba(255, 255, 255, 0.05)';
    };

    panel.addEventListener('mousemove', handleMouseMove);
    panel.addEventListener('mouseleave', handleMouseLeave);

    return () => {
      panel.removeEventListener('mousemove', handleMouseMove);
      panel.removeEventListener('mouseleave', handleMouseLeave);
    };
  }, []);

  const textColor = color === 'cyan' ? 'text-neon-cyan' : 'text-neon-red';

  return (
    <div ref={panelRef} className="glass-panel" style={{ animationDelay: delay }}>
      <div className={`${textColor} text-xs mb-4 uppercase tracking-widest`}>
        {icon && <span className="mr-2">{icon}</span>}
        {number}
      </div>
      <h3 className="text-xl font-semibold mb-3">{title}</h3>
      <p className="text-gray-300 text-sm mb-4">{description}</p>
      {priceRange && (
        <p className="text-gray-400 text-xs mb-4">
          <span className="text-neon-cyan">Budget:</span> {priceRange}
        </p>
      )}
      <div className={`flex items-center ${textColor} text-xs cursor-pointer hover:gap-2 transition`}>
        Explore <span className="ml-2">→</span>
      </div>
    </div>
  );
};

const Services = () => {
  const [services, setServices] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    const fetchServices = async () => {
      try {
        setLoading(true);
        const data = await getServices();
        setServices(data);
        setError(null);
      } catch (err) {
        console.error('Failed to fetch services:', err);
        setError('Failed to load services. Please try again later.');
        // Fallback to demo services if API fails
        setServices([
          {
            id: 1,
            number: '01',
            title: 'Web Applications',
            description: 'Scalable, high-performance web apps tailored to your business goals',
            category: 'web',
            price_range: '$5,000 - $15,000',
            icon: '🌐',
            color: 'cyan',
          },
          {
            id: 2,
            number: '02',
            title: 'AI-Powered Systems',
            description: 'Smart applications with automation, AI insights, and intelligent workflows',
            category: 'ai',
            price_range: '$10,000 - $25,000',
            icon: '🤖',
            color: 'red',
          },
          {
            id: 3,
            number: '03',
            title: 'SaaS Platforms',
            description: 'Full-stack SaaS products with authentication, billing, and dashboards',
            category: 'saas',
            price_range: '$15,000 - $50,000',
            icon: '☁️',
            color: 'cyan',
          },
          {
            id: 4,
            number: '04',
            title: 'Custom Dashboards',
            description: 'Data-driven dashboards with analytics, reporting, and real-time updates',
            category: 'dashboard',
            price_range: '$5,000 - $20,000',
            icon: '📊',
            color: 'red',
          },
        ]);
      } finally {
        setLoading(false);
      }
    };

    fetchServices();
  }, []);

  // Map backend data to component format
  const formattedServices = services.map((service, idx) => ({
    ...service,
    number: String(idx + 1).padStart(2, '0'),
    color: idx % 2 === 0 ? 'cyan' : 'red',
    delay: `${idx * 0.1}s`,
  }));

  return (
    <section className="min-h-screen flex items-center justify-center relative py-20" id="services">
      <div className="max-w-7xl mx-auto px-8 w-full">
        <h2 className="text-4xl font-light mb-4 text-center">
          <span className="neon-text">What We</span> Build
        </h2>
        <p className="text-gray-400 text-center mb-16 max-w-2xl mx-auto">
          We design and develop scalable digital products tailored to your idea
        </p>

        {loading && (
          <div className="flex items-center justify-center py-20">
            <div className="text-neon-cyan text-lg">Loading services...</div>
          </div>
        )}

        {error && (
          <div className="text-neon-red text-center py-8 mb-8">
            <p>{error}</p>
            <p className="text-sm text-gray-400 mt-2">Showing demo services below</p>
          </div>
        )}

        {!loading && formattedServices.length > 0 && (
          <div className="grid grid-cols-1 md:grid-cols-2 gap-8 lg:gap-12">
            {formattedServices.map((service) => (
              <ServiceCard
                key={service.id}
                number={service.number}
                title={service.title}
                description={service.description}
                priceRange={service.price_range}
                icon={service.icon}
                color={service.color}
                delay={service.delay}
              />
            ))}
          </div>
        )}

        {!loading && formattedServices.length === 0 && (
          <div className="text-center py-20">
            <p className="text-gray-400">No services found</p>
          </div>
        )}
      </div>
    </section>
  );
};

export default Services;
