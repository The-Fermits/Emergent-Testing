import React, { useState } from 'react';
import { Trash2 } from 'lucide-react';
import { motion } from 'framer-motion';

export const TaskItem = ({ task, onToggle, onDelete }) => {
  const [isHovered, setIsHovered] = useState(false);

  return (
    <motion.div
      initial={{ opacity: 0, y: -10 }}
      animate={{ opacity: 1, y: 0 }}
      exit={{ opacity: 0, x: -20 }}
      transition={{ type: 'spring', stiffness: 400, damping: 30 }}
      className="flex items-center gap-4 py-4 border-b border-[#E5E5E5]"
      onMouseEnter={() => setIsHovered(true)}
      onMouseLeave={() => setIsHovered(false)}
      data-testid="task-item"
    >
      <button
        onClick={() => onToggle(task.id)}
        data-testid={`task-checkbox-${task.id}`}
        className="flex-shrink-0 w-5 h-5 border-2 border-[#0A0A0A] rounded-sm flex items-center justify-center hover:bg-[#F4F4F5]"
        style={{
          backgroundColor: task.completed ? '#0047AB' : 'transparent',
          borderColor: task.completed ? '#0047AB' : '#0A0A0A',
          transition: 'all 0.2s ease'
        }}
      >
        {task.completed && (
          <svg width="12" height="12" viewBox="0 0 12 12" fill="none">
            <path d="M2 6L5 9L10 3" stroke="white" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" />
          </svg>
        )}
      </button>
      
      <span
        data-testid={`task-text-${task.id}`}
        className="flex-1 text-base md:text-lg leading-relaxed"
        style={{
          fontFamily: 'DM Sans, sans-serif',
          color: task.completed ? '#737373' : '#0A0A0A',
          textDecoration: task.completed ? 'line-through' : 'none',
          opacity: task.completed ? 0.5 : 1,
          transition: 'all 0.2s ease'
        }}
      >
        {task.text}
      </span>
      
      <motion.button
        onClick={() => onDelete(task.id)}
        data-testid={`delete-task-${task.id}`}
        className="flex-shrink-0 p-2 text-[#FF3B30] hover:bg-[#FFF5F5] rounded-sm"
        initial={{ opacity: 0 }}
        animate={{ opacity: isHovered ? 1 : 0 }}
        transition={{ duration: 0.2 }}
        style={{ transition: 'background-color 0.2s ease' }}
      >
        <Trash2 size={18} strokeWidth={2} />
      </motion.button>
    </motion.div>
  );
};