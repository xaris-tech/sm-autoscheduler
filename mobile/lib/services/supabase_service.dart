import 'package:supabase_flutter/supabase_flutter.dart';
import '../models/crew_member.dart';
import '../models/schedule.dart';

class SupabaseService {
  static final SupabaseClient _client = Supabase.instance.client;

  static Future<AuthResponse> signIn(String email, String password) async {
    return await _client.auth.signInWithPassword(email: email, password: password);
  }

  static Future<void> signOut() async {
    await _client.auth.signOut();
  }

  static User? get currentUser => _client.auth.currentUser;

  static Stream<User?> get authStateChanges => _client.auth.authStateChanges();

  static Future<List<Schedule>> getMySchedule() async {
    final user = currentUser;
    if (user == null) return [];

    final crewResult = await _client
        .from('crew_members')
        .select('id')
        .eq('email', user.email)
        .maybeSingle();

    if (crewResult == null) return [];

    final crewId = crewResult['id'];

    final schedulesResult = await _client
        .from('schedules')
        .select('*, events!inner(*)')
        .eq('crew_member_id', crewId)
        .eq('status', 'published')
        .order('events.date', ascending: true);

    return (schedulesResult as List).map((json) => Schedule.fromJson(json)).toList();
  }

  static Future<List<Schedule>> getUpcomingSchedule({int limit = 10}) async {
    final user = currentUser;
    if (user == null) return [];

    final crewResult = await _client
        .from('crew_members')
        .select('id')
        .eq('email', user.email)
        .maybeSingle();

    if (crewResult == null) return [];

    final crewId = crewResult['id'];
    final today = DateTime.now().toIso8601String().split('T')[0];

    final schedulesResult = await _client
        .from('schedules')
        .select('*, events!inner(*)')
        .eq('crew_member_id', crewId)
        .eq('status', 'published')
        .gte('events.date', today)
        .order('events.date')
        .limit(limit);

    return (schedulesResult as List).map((json) => Schedule.fromJson(json)).toList();
  }
}
