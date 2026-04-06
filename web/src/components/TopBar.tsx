export default function TopBar({ monthLabel }: { monthLabel: string }) {
  return (
    <header className="fixed top-0 right-0 w-[calc(100%-16rem)] h-16 bg-neutral-950/80 backdrop-blur-xl border-b border-neutral-800/15 flex justify-between items-center px-8 z-40">
      <div className="flex items-center gap-6">
        <h2 className="text-xl font-bold tracking-tight text-neutral-100">Production Scheduler</h2>
        <div className="flex items-center gap-4 bg-neutral-900 px-4 py-1.5 rounded-lg border border-neutral-800">
          <button className="material-symbols-outlined text-neutral-400 hover:text-white transition-colors">chevron_left</button>
          <span className="text-sm font-semibold tabular-nums uppercase tracking-widest text-neutral-200">{monthLabel}</span>
          <button className="material-symbols-outlined text-neutral-400 hover:text-white transition-colors">chevron_right</button>
        </div>
      </div>
      <div className="flex items-center gap-4">
        <div className="flex items-center gap-2 bg-neutral-900 border border-neutral-800 p-1 rounded-lg">
          <span className="text-[10px] font-bold text-neutral-500 px-2 uppercase">AI Suggestions</span>
          <div className="w-8 h-4 bg-purple-600 rounded-full flex items-center justify-end px-0.5">
            <div className="w-3 h-3 bg-white rounded-full" />
          </div>
        </div>
        <button className="px-4 py-2 text-sm font-semibold border border-neutral-700 text-neutral-300 rounded hover:bg-neutral-800 transition-colors uppercase tracking-tight">
          Export
        </button>
        <button className="px-4 py-2 text-sm font-bold bg-white text-black rounded hover:opacity-90 transition-all uppercase tracking-tight">
          Generate Schedule
        </button>
        <div className="flex items-center gap-2 ml-2">
          <button className="p-2 text-neutral-400 hover:text-white transition-colors">
            <span className="material-symbols-outlined">notifications</span>
          </button>
          <button className="p-2 text-neutral-400 hover:text-white transition-colors">
            <span className="material-symbols-outlined">settings</span>
          </button>
        </div>
      </div>
    </header>
  )
}
