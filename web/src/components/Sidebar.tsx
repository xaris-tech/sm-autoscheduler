'use client'

import Link from 'next/link'
import { usePathname } from 'next/navigation'

const navItems = [
  { label: 'Dashboard', icon: 'dashboard', href: '/' },
  { label: 'Schedule', icon: 'calendar_month', href: '/schedule' },
  { label: 'Crew Roster', icon: 'group', href: '/crew' },
  { label: 'Events', icon: 'event_note', href: '/events' },
  { label: 'Rules', icon: 'rule', href: '/rules' },
  { label: 'Export', icon: 'file_download', href: '/export' },
]

export default function Sidebar() {
  const pathname = usePathname()

  return (
    <aside className="h-screen w-64 fixed left-0 top-0 bg-neutral-900 flex flex-col z-50">
      <div className="px-6 py-8">
        <h1 className="text-lg font-black tracking-tighter text-neutral-100 uppercase mb-1">Tactical Command</h1>
        <p className="text-[0.75rem] font-medium text-neutral-500 uppercase tracking-tight">Production Control</p>
      </div>

      <nav className="flex flex-col gap-1 px-2">
        {navItems.map((item) => {
          const isActive = pathname === item.href
          return (
            <Link
              key={item.href}
              href={item.href}
              className={`flex items-center gap-3 px-4 py-3 text-sm font-medium uppercase tracking-tight transition-all rounded
                ${isActive
                  ? 'text-purple-400 bg-neutral-800/50 border-l-2 border-purple-500'
                  : 'text-neutral-400 hover:text-neutral-200 hover:bg-neutral-800/30'
                }`}
            >
              <span className="material-symbols-outlined text-[20px]">{item.icon}</span>
              <span className="text-[0.75rem] font-medium">{item.label}</span>
            </Link>
          )
        })}
      </nav>

      <div className="mt-auto px-6 py-6 border-t border-neutral-800/50 space-y-6">
        <div>
          <span className="text-[10px] font-bold text-neutral-500 uppercase tracking-widest block mb-4">Roles Filter</span>
          <div className="flex flex-wrap gap-2">
            <span className="px-2 py-1 bg-primary-container/20 text-on-primary-container text-[10px] font-bold rounded border border-primary-container/30">
              Camera
            </span>
            <span className="px-2 py-1 bg-secondary-container/20 text-on-secondary-container text-[10px] font-bold rounded border border-secondary-container/30">
              Audio
            </span>
            <span className="px-2 py-1 bg-tertiary-container/20 text-on-tertiary-container text-[10px] font-bold rounded border border-tertiary-container/30">
              Lighting
            </span>
            <span className="px-2 py-1 bg-custom-yellow/20 text-custom-yellow text-[10px] font-bold rounded border border-custom-yellow/30">
              Production
            </span>
          </div>
        </div>

        <div>
          <span className="text-[10px] font-bold text-neutral-500 uppercase tracking-widest block mb-3">Location Priority</span>
          <div className="flex flex-col gap-2">
            <label className="flex items-center gap-2 cursor-pointer group">
              <div className="w-3 h-3 rounded-sm border border-neutral-600 bg-neutral-800 group-hover:border-purple-500 flex items-center justify-center">
                <div className="w-1.5 h-1.5 bg-purple-500" />
              </div>
              <span className="text-[11px] text-neutral-300 font-medium uppercase">Main Stage</span>
            </label>
            <label className="flex items-center gap-2 cursor-pointer group">
              <div className="w-3 h-3 rounded-sm border border-neutral-600 bg-neutral-800 group-hover:border-purple-500" />
              <span className="text-[11px] text-neutral-400 font-medium uppercase">Secondary Venue</span>
            </label>
          </div>
        </div>
      </div>
    </aside>
  )
}
