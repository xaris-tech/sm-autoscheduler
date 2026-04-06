import { format } from 'date-fns'
import Sidebar from '@/components/Sidebar'
import TopBar from '@/components/TopBar'
import ScheduleGrid from '@/components/ScheduleGrid'
import ConflictHUD from '@/components/ConflictHUD'
import EventDrawer from '@/components/EventDrawer'

export default function SchedulePage() {
  const monthLabel = format(new Date(), 'MMMM yyyy')

  return (
    <div className="flex overflow-hidden h-screen w-full select-none bg-neutral-950">
      <Sidebar />
      <main className="ml-64 flex-1 flex flex-col h-screen relative bg-neutral-950">
        <TopBar monthLabel={monthLabel} />
        <ScheduleGrid />
        <ConflictHUD />
        <EventDrawer />
      </main>
    </div>
  )
}
