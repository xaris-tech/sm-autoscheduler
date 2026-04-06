import 'package:equatable/equatable.dart';

class Schedule extends Equatable {
  final String id;
  final String eventId;
  final String crewMemberId;
  final String role;
  final String status;
  final String? notes;
  final DateTime createdAt;
  final DateTime updatedAt;
  final Event? event;

  const Schedule({
    required this.id,
    required this.eventId,
    required this.crewMemberId,
    required this.role,
    required this.status,
    this.notes,
    required this.createdAt,
    required this.updatedAt,
    this.event,
  });

  factory Schedule.fromJson(Map<String, dynamic> json) {
    return Schedule(
      id: json['id'] as String,
      eventId: json['event_id'] as String,
      crewMemberId: json['crew_member_id'] as String,
      role: json['role'] as String,
      status: json['status'] as String,
      notes: json['notes'] as String?,
      createdAt: DateTime.parse(json['created_at'] as String),
      updatedAt: DateTime.parse(json['updated_at'] as String),
      event: json['events'] != null ? Event.fromJson(json['events'] as Map<String, dynamic>) : null,
    );
  }

  @override
  List<Object?> get props => [id, eventId, crewMemberId, role, status];
}

class Event extends Equatable {
  final String id;
  final String name;
  final DateTime date;
  final String startTime;
  final String endTime;
  final String location;
  final String type;
  final Map<String, int> requiredRoles;
  final String? notes;

  const Event({
    required this.id,
    required this.name,
    required this.date,
    required this.startTime,
    required this.endTime,
    required this.location,
    required this.type,
    required this.requiredRoles,
    this.notes,
  });

  factory Event.fromJson(Map<String, dynamic> json) {
    return Event(
      id: json['id'] as String,
      name: json['name'] as String,
      date: DateTime.parse(json['date'] as String),
      startTime: json['start_time'] as String,
      endTime: json['end_time'] as String,
      location: json['location'] as String,
      type: json['type'] as String,
      requiredRoles: Map<String, int>.from(json['required_roles'] ?? {}),
      notes: json['notes'] as String?,
    );
  }

  @override
  List<Object?> get props => [id, name, date, location];
}
