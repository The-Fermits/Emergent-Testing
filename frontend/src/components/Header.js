import React from 'react';

export const Header = () => {
  const today = new Date().toLocaleDateString('en-US', {
    weekday: 'long',
    year: 'numeric',
    month: 'long',
    day: 'numeric'
  });

  return (
    <header className="mb-12">
      <p className="text-xs font-mono tracking-widest uppercase text-[#737373] mb-2">
        {today}
      </p>
      <h1 className="text-5xl md:text-7xl font-bold tracking-tighter leading-none text-[#0A0A0A]" style={{ fontFamily: 'Space Grotesk, sans-serif' }}>
        TASKS
      </h1>
    </header>
  );
};