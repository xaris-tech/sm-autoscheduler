'use client'

import { useState } from 'react'
import { useRealtimeConflicts } from '@/hooks/useRealtimeConflicts'

export default function ConflictHUD() {
  const [visible, setVisible] = useState(true)
  const conflicts = useRealtimeConflicts()

  if (!visible || conflicts.length === 0) return null

  return (
    <div className="fixed bottom-0 left-64 right-[360px] h-10 bg-surface-container-highest/90 backdrop-blur-xl border-t-2 border-error flex items-center px-4 z-40">
      <span className="material-symbols-outlined text-error text-[16px] mr-2">error</span>
      <span className="text-[10px] font-black text-error uppercase tracking-widest mr-4">
        {conflicts.length} CONFLICT{conflicts.length > 1 ? 'S' : ''}:
      </span>
      <div className="flex-1 overflow-hidden">
        <p className="text-[10px] font-medium text-on-surface whitespace-nowrap">
          {conflicts.map((c, i) => c.message).join(' • ')}
        </p>
      </div>
      <button onClick={() => setVisible(false)} className="ml-2 text-neutral-500 hover:text-white">
        <span className="material-symbols-outlined text-[16px]">close</span>
      </button>
    </div>
  )
}
