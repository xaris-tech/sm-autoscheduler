export default function EventDrawer() {
  return (
    <aside className="w-[360px] h-screen fixed right-0 top-0 bg-neutral-900 border-l border-neutral-800/50 flex flex-col z-50">
      <div className="p-6 overflow-y-auto no-scrollbar">
        <div className="flex justify-between items-start mb-8">
          <div>
            <span className="px-2 py-0.5 bg-error/20 text-error text-[9px] font-black rounded uppercase tracking-widest border border-error/30 mb-2 inline-block">
              Major Event
            </span>
            <h3 className="text-xl font-black text-neutral-100 leading-tight uppercase">
              Summer Series<br />Finale 2024
            </h3>
          </div>
          <button className="material-symbols-outlined text-neutral-500 hover:text-white">close</button>
        </div>

        <div className="space-y-6">
          <div className="flex items-center gap-4 text-neutral-400">
            <span className="material-symbols-outlined text-[20px]">calendar_today</span>
            <div>
              <p className="text-[11px] font-bold uppercase text-neutral-200">October 15, 2025</p>
              <p className="text-[10px] uppercase">08:00 AM - 11:30 PM (15.5h)</p>
            </div>
          </div>
          <div className="flex items-center gap-4 text-neutral-400">
            <span className="material-symbols-outlined text-[20px]">location_on</span>
            <div>
              <p className="text-[11px] font-bold uppercase text-neutral-200">Main Stage - Grand Arena</p>
              <p className="text-[10px] uppercase">Primary Broadcast Hub</p>
            </div>
          </div>

          <div className="pt-6 border-t border-neutral-800">
            <p className="text-[10px] font-black text-neutral-500 uppercase tracking-widest mb-4">Required Roles</p>
            <div className="grid grid-cols-2 gap-2">
              <div className="p-2 bg-neutral-800 rounded border border-neutral-700/50">
                <p className="text-[9px] font-bold text-neutral-400 uppercase mb-1">Camera</p>
                <div className="flex justify-between items-center">
                  <span className="text-lg font-black text-primary">08</span>
                  <span className="text-[9px] text-neutral-600">/ 08 FULL</span>
                </div>
              </div>
              <div className="p-2 bg-neutral-800 rounded border border-neutral-700/50">
                <p className="text-[9px] font-bold text-neutral-400 uppercase mb-1">Audio</p>
                <div className="flex justify-between items-center">
                  <span className="text-lg font-black text-secondary">03</span>
                  <span className="text-[9px] text-neutral-600">/ 05 NEED 2</span>
                </div>
              </div>
            </div>
          </div>

          <div className="pt-6">
            <p className="text-[10px] font-black text-neutral-500 uppercase tracking-widest mb-4">Assigned Crew (14)</p>
            <div className="space-y-3">
              <div className="flex justify-between items-center bg-neutral-800/30 p-2 rounded hover:bg-neutral-800/50 transition-colors cursor-pointer border border-transparent hover:border-neutral-700">
                <div className="flex items-center gap-3">
                  <div className="w-8 h-8 rounded bg-neutral-800 flex items-center justify-center text-[10px] font-bold text-neutral-400">SC</div>
                  <div>
                    <p className="text-[11px] font-bold text-neutral-200 uppercase">Sarah Chen</p>
                    <p className="text-[9px] text-primary uppercase">Lead Camera</p>
                  </div>
                </div>
                <span className="material-symbols-outlined text-[16px] text-neutral-600">drag_indicator</span>
              </div>
              <div className="flex justify-between items-center bg-neutral-800/30 p-2 rounded hover:bg-neutral-800/50 transition-colors cursor-pointer border border-transparent hover:border-neutral-700">
                <div className="flex items-center gap-3">
                  <div className="w-8 h-8 rounded bg-neutral-800 flex items-center justify-center text-[10px] font-bold text-neutral-400">MT</div>
                  <div>
                    <p className="text-[11px] font-bold text-neutral-200 uppercase">Marcus Thorne</p>
                    <p className="text-[9px] text-primary uppercase">Cam 2</p>
                  </div>
                </div>
                <span className="material-symbols-outlined text-[16px] text-neutral-600">drag_indicator</span>
              </div>
            </div>
          </div>

          <div className="p-4 bg-primary-container/10 border-l-4 border-primary rounded-r-lg mt-8 relative overflow-hidden">
            <div className="absolute top-0 right-0 p-2 opacity-10">
              <span className="material-symbols-outlined text-[48px]">auto_awesome</span>
            </div>
            <div className="flex items-center gap-2 mb-3">
              <span className="material-symbols-outlined text-primary text-[18px]">auto_awesome</span>
              <p className="text-[10px] font-black text-primary uppercase tracking-widest">AI Optimizer Suggestion</p>
            </div>
            <p className="text-[11px] text-neutral-300 mb-4 leading-relaxed">
              Replacing Marcus Thorne with Leo Banks for this shift would resolve the resting period conflict on Oct 16.
            </p>
            <button className="w-full py-2 bg-primary text-on-primary-container text-[10px] font-bold uppercase rounded hover:opacity-90 transition-opacity">
              Apply Optimization
            </button>
          </div>
        </div>
      </div>
    </aside>
  )
}
