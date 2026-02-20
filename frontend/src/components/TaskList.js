import React from 'react';
import { TaskItem } from './TaskItem';

export const TaskList = ({ tasks, onToggle, onDelete }) => {
  if (tasks.length === 0) {
    return (
      <div className="flex flex-col items-center justify-center py-16" data-testid="empty-state">
        <div className="w-16 h-16 mb-4 border-2 border-[#E5E5E5] rounded-sm flex items-center justify-center">
          <svg width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="#E5E5E5" strokeWidth="2">
            <path d="M9 11l3 3L22 4" />
            <path d="M21 12v7a2 2 0 01-2 2H5a2 2 0 01-2-2V5a2 2 0 012-2h11" />
          </svg>
        </div>
        <p className="text-[#737373] text-base" style={{ fontFamily: 'DM Sans, sans-serif' }}>
          All Clear
        </p>
      </div>
    );
  }

  return (
    <div className="space-y-0" data-testid="task-list">
      {tasks.map((task) => (
        <TaskItem
          key={task.id}
          task={task}
          onToggle={onToggle}
          onDelete={onDelete}
        />
      ))}
    </div>
  );
};