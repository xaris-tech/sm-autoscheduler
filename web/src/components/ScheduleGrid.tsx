'use client'

import { useState } from 'react'
import { format, startOfMonth, endOfMonth, eachDayOfInterval, getDay } from 'date-fns'

const DAYS = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat']

export default function ScheduleGrid() {
  const [currentMonth, setCurrentMonth] = useState(new Date())
  const monthStart = startOfMonth(currentMonth)
  const monthEnd = endOfMonth(currentMonth)
  const days = eachDayOfInterval({ start: monthStart, end: monthEnd })

  const prevMonth = () => setCurrentMonth(new Date(currentMonth.getFullYear(), currentMonth.getMonth() - 1))
  const nextMonth = () => setCurrentMonth(new Date(currentMonth.getFullYear(), currentMonth.getMonth() + 1))

  return (
    <div className="mt-16 flex-1 overflow-auto no-scrollbar pb-24 pr-[360px]">
      <table className="w-full border-collapse table-fixed min-w-[1200px]">
        <thead className="sticky top-0 z-20 bg-neutral-950">
          <tr>
            <th className="sticky left-0 z-30 w-48 min-w-[192px] bg-neutral-950 border-r border-neutral-800 p-4 text-left">
              <span className="text-[10px] font-black text-neutral-600 uppercase tracking-widest">Crew Member</span>
            </th>
            {days.map((day) => {
              const isWeekend = getDay(day) === 0 || getDay(day) === 6
              return (
                <th key={day.toISOString()} className={`w-12 border-b border-neutral-800 py-3 text-center ${isWeekend ? 'bg-neutral-900/40' : ''}`}>
                  <span className={`text-[10px] font-bold ${isWeekend ? 'text-neutral-400' : 'text-neutral-500'}`}>
                    {format(day, 'dd')}
                  </span>
                  <br />
                  <span className={`text-[8px] uppercase ${isWeekend ? 'text-neutral-500' : 'text-neutral-600'}`}>
                    {DAYS[getDay(day)]}
                  </span>
                </th>
              )
            })}
          </tr>
        </thead>
        <tbody className="divide-y divide-neutral-900">
          {/* Placeholder rows - will be populated from API */}
          <tr className="bg-neutral-900/20">
            <td className="px-4 py-2" colSpan={days.length + 1}>
              <span className="text-[10px] font-black text-primary uppercase tracking-[0.2em]">Group: Camera Ops</span>
            </td>
          </tr>
          <tr>
            <td className="sticky left-0 z-10 bg-neutral-950 border-r border-neutral-800 p-4">
              <div className="flex items-center gap-3">
                <div className="w-6 h-6 rounded bg-neutral-800 flex items-center justify-center text-[10px] font-bold text-neutral-400">SC</div>
                <div>
                  <p className="text-[11px] font-bold text-neutral-200 uppercase leading-none">Sarah Chen</p>
                  <p className="text-[9px] text-neutral-500 uppercase mt-0.5">Cam 1 / Lead</p>
                </div>
              </div>
            </td>
            {days.map((day, i) => (
              <td key={i} className="p-1">
                {i % 3 === 0 && (
                  <div className="h-10 bg-primary-container/30 border-l-4 border-primary rounded-md flex items-center justify-center cursor-pointer hover:bg-primary-container/40" />
                )}
              </td>
            ))}
          </tr>
        </tbody>
      </table>
    </div>
  )
}
