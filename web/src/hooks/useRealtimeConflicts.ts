'use client'

import { useEffect, useState, useCallback } from 'react'
import { getSupabaseBrowserClient } from '@/lib/supabase/client'

interface Conflict {
  type: string
  schedule_id: string | null
  crew_member_id: string
  event_id: string
  message: string
  severity: string
}

export function useRealtimeConflicts() {
  const [conflicts, setConflicts] = useState<Conflict[]>([])
  const supabase = getSupabaseBrowserClient()

  const fetchConflicts = useCallback(async () => {
    try {
      const { data: { session } } = await supabase.auth.getSession()
      const res = await fetch(`${process.env.NEXT_PUBLIC_API_URL}/scheduling/conflicts`, {
        headers: {
          Authorization: `Bearer ${session?.access_token}`,
        },
      })
      if (res.ok) {
        const data = await res.json()
        setConflicts(data.conflicts || [])
      }
    } catch (e) {
      console.error('Failed to fetch conflicts:', e)
    }
  }, [supabase.auth])

  useEffect(() => {
    fetchConflicts()

    const channel = supabase
      .channel('schedule-changes')
      .on(
        'postgres_changes',
        { event: '*', schema: 'public', table: 'schedules' },
        () => {
          fetchConflicts()
        }
      )
      .subscribe()

    return () => {
      supabase.removeChannel(channel)
    }
  }, [fetchConflicts, supabase])

  return conflicts
}
