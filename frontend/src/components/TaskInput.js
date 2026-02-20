import React, { useState } from 'react';
import { Plus } from 'lucide-react';

export const TaskInput = ({ onAddTask }) => {
  const [text, setText] = useState('');
  const [isFocused, setIsFocused] = useState(false);

  const handleSubmit = (e) => {
    e.preventDefault();
    if (text.trim()) {
      onAddTask(text.trim());
      setText('');
    }
  };

  return (
    <form onSubmit={handleSubmit} className="mb-8">
      <div className="relative">
        <input
          type="text"
          value={text}
          onChange={(e) => setText(e.target.value)}
          onFocus={() => setIsFocused(true)}
          onBlur={() => setIsFocused(false)}
          placeholder="What needs to be done?"
          data-testid="task-input"
          className="w-full bg-transparent border-0 border-b-2 px-0 py-4 text-base md:text-lg leading-relaxed text-[#0A0A0A] placeholder:text-[#737373] focus:outline-none"
          style={{
            fontFamily: 'DM Sans, sans-serif',
            borderColor: isFocused ? '#0047AB' : '#0A0A0A',
            transition: 'border-color 0.2s ease'
          }}
        />
        <button
          type="submit"
          data-testid="add-task-button"
          className="absolute right-0 top-1/2 -translate-y-1/2 p-2 text-[#0047AB] hover:bg-[#F4F4F5] rounded-sm"
          style={{ transition: 'background-color 0.2s ease' }}
        >
          <Plus size={20} strokeWidth={2} />
        </button>
      </div>
    </form>
  );
};