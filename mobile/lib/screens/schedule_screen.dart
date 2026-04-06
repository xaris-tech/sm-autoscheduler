import 'package:flutter/material.dart';
import 'package:supabase_flutter/supabase_flutter.dart';
import 'package:intl/intl.dart';
import '../theme/app_theme.dart';
import '../services/supabase_service.dart';
import '../models/schedule.dart';

class ScheduleScreen extends StatefulWidget {
  const ScheduleScreen({super.key});

  @override
  State<ScheduleScreen> createState() => _ScheduleScreenState();
}

class _ScheduleScreenState extends State<ScheduleScreen> {
  List<Schedule> _schedules = [];
  bool _isLoading = true;

  @override
  void initState() {
    super.initState();
    _loadSchedule();
  }

  Future<void> _loadSchedule() async {
    setState(() => _isLoading = true);
    try {
      final schedules = await SupabaseService.getUpcomingSchedule(limit: 20);
      setState(() {
        _schedules = schedules;
        _isLoading = false;
      });
    } catch (e) {
      setState(() => _isLoading = false);
    }
  }

  @override
  Widget build(BuildContext context) {
    final user = Supabase.instance.client.auth.currentUser;

    return Scaffold(
      body: SafeArea(
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Padding(
              padding: const EdgeInsets.all(16.0),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Row(
                    mainAxisAlignment: MainAxisAlignment.spaceBetween,
                    children: [
                      Row(
                        children: [
                          Icon(Icons.grid_view, color: AppTheme.primaryContainer, size: 24),
                          const SizedBox(width: 8),
                          Text(
                            'MISSION CONTROL',
                            style: Theme.of(context).textTheme.titleMedium?.copyWith(
                                  fontWeight: FontWeight.w900,
                                  letterSpacing: 1,
                                ),
                          ),
                        ],
                      ),
                      IconButton(
                        icon: const Icon(Icons.logout, color: AppTheme.onSurfaceVariant),
                        onPressed: () async {
                          await SupabaseService.signOut();
                          if (context.mounted) {
                            Navigator.of(context).pushReplacementNamed('/login');
                          }
                        },
                      ),
                    ],
                  ),
                  const SizedBox(height: 16),
                  Text(
                    'YOUR SCHEDULE',
                    style: Theme.of(context).textTheme.headlineMedium,
                  ),
                  const SizedBox(height: 4),
                  Text(
                    'OPERATOR: ${user?.email ?? 'N/A'}',
                    style: Theme.of(context).textTheme.labelSmall,
                  ),
                ],
              ),
            ),
            Container(
              padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 8),
              color: AppTheme.primaryContainer.withValues(alpha: 0.1),
              child: Row(
                children: [
                  Icon(Icons.check_circle, color: AppTheme.primaryContainer, size: 16),
                  const SizedBox(width: 8),
                  Text(
                    'Your schedule has been published',
                    style: Theme.of(context).textTheme.labelSmall?.copyWith(
                          color: AppTheme.primaryContainer,
                        ),
                  ),
                ],
              ),
            ),
            Expanded(
              child: _isLoading
                  ? const Center(child: CircularProgressIndicator())
                  : _schedules.isEmpty
                      ? Center(
                          child: Text(
                            'No upcoming assignments',
                            style: Theme.of(context).textTheme.bodyLarge?.copyWith(
                                  color: AppTheme.onSurfaceVariant,
                                ),
                          ),
                        )
                      : ListView.builder(
                          padding: const EdgeInsets.all(16),
                          itemCount: _schedules.length,
                          itemBuilder: (context, index) {
                            final schedule = _schedules[index];
                            final event = schedule.event;
                            if (event == null) return const SizedBox.shrink();

                            final dateFormat = DateFormat('EEEE, MMM d');
                            final timeFormat = DateFormat('HH:mm');

                            Color roleColor;
                            if (schedule.role.toLowerCase().contains('camera')) {
                              roleColor = AppTheme.primaryContainer;
                            } else if (schedule.role.toLowerCase().contains('audio')) {
                              roleColor = AppTheme.secondaryContainer;
                            } else if (schedule.role.toLowerCase().contains('light')) {
                              roleColor = AppTheme.tertiaryContainer;
                            } else {
                              roleColor = AppTheme.customYellow;
                            }

                            return Container(
                              margin: const EdgeInsets.only(bottom: 12),
                              decoration: BoxDecoration(
                                color: AppTheme.surfaceContainerLow,
                                borderRadius: BorderRadius.circular(6),
                                border: Border(
                                  left: BorderSide(color: roleColor, width: 3),
                                ),
                              ),
                              child: InkWell(
                                onTap: () {
                                  // Navigate to event detail
                                },
                                borderRadius: BorderRadius.circular(6),
                                child: Padding(
                                  padding: const EdgeInsets.all(16),
                                  child: Column(
                                    crossAxisAlignment: CrossAxisAlignment.start,
                                    children: [
                                      Row(
                                        children: [
                                          Container(
                                            padding: const EdgeInsets.all(8),
                                            decoration: BoxDecoration(
                                              color: roleColor.withValues(alpha: 0.2),
                                              borderRadius: BorderRadius.circular(4),
                                            ),
                                            child: Icon(
                                              _getRoleIcon(schedule.role),
                                              color: roleColor,
                                              size: 20,
                                            ),
                                          ),
                                          const SizedBox(width: 12),
                                          Expanded(
                                            child: Column(
                                              crossAxisAlignment: CrossAxisAlignment.start,
                                              children: [
                                                Text(
                                                  event.name,
                                                  style: Theme.of(context).textTheme.titleMedium?.copyWith(
                                                        fontWeight: FontWeight.w700,
                                                      ),
                                                ),
                                                const SizedBox(height: 4),
                                                Row(
                                                  children: [
                                                    Container(
                                                      padding: const EdgeInsets.symmetric(
                                                        horizontal: 6,
                                                        vertical: 2,
                                                      ),
                                                      decoration: BoxDecoration(
                                                        color: roleColor.withValues(alpha: 0.2),
                                                        borderRadius: BorderRadius.circular(2),
                                                      ),
                                                      child: Text(
                                                        schedule.role.toUpperCase(),
                                                        style: TextStyle(
                                                          fontSize: 9,
                                                          fontWeight: FontWeight.w700,
                                                          color: roleColor,
                                                          letterSpacing: 0.5,
                                                        ),
                                                      ),
                                                    ),
                                                    const SizedBox(width: 8),
                                                    Text(
                                                      event.location,
                                                      style: Theme.of(context).textTheme.labelSmall,
                                                    ),
                                                  ],
                                                ),
                                              ],
                                            ),
                                          ),
                                        ],
                                      ),
                                      const SizedBox(height: 12),
                                      Row(
                                        children: [
                                          Icon(
                                            Icons.schedule,
                                            size: 14,
                                            color: AppTheme.onSurfaceVariant,
                                          ),
                                          const SizedBox(width: 4),
                                          Text(
                                            '${event.startTime} - ${event.endTime}',
                                            style: Theme.of(context).textTheme.labelSmall?.copyWith(
                                                  fontFeatures: [const FontFeature.tabularFigures()],
                                                ),
                                          ),
                                          const SizedBox(width: 16),
                                          Icon(
                                            Icons.location_on,
                                            size: 14,
                                            color: AppTheme.onSurfaceVariant,
                                          ),
                                          const SizedBox(width: 4),
                                          Expanded(
                                            child: Text(
                                              event.location,
                                              style: Theme.of(context).textTheme.labelSmall,
                                              overflow: TextOverflow.ellipsis,
                                            ),
                                          ),
                                        ],
                                      ),
                                    ],
                                  ),
                                ),
                              ),
                            );
                          },
                        ),
            ),
          ],
        ),
      ),
      bottomNavigationBar: BottomNavigationBar(
        currentIndex: 0,
        onTap: (index) {
          if (index == 1) {
            // Events
          } else if (index == 2) {
            // Alerts
          } else if (index == 3) {
            // Crew
          }
        },
        items: const [
          BottomNavigationBarItem(
            icon: Icon(Icons.calendar_today),
            label: 'SCHEDULE',
          ),
          BottomNavigationBarItem(
            icon: Icon(Icons.layers),
            label: 'EVENTS',
          ),
          BottomNavigationBarItem(
            icon: Icon(Icons.notifications),
            label: 'ALERTS',
          ),
          BottomNavigationBarItem(
            icon: Icon(Icons.groups),
            label: 'CREW',
          ),
        ],
      ),
    );
  }

  IconData _getRoleIcon(String role) {
    final roleLower = role.toLowerCase();
    if (roleLower.contains('camera')) return Icons.videocam;
    if (roleLower.contains('audio') || roleLower.contains('sound')) return Icons.mic;
    if (roleLower.contains('light')) return Icons.lightbulb;
    if (roleLower.contains('prod')) return Icons.fact_check;
    return Icons.person;
  }
}
