import 'package:equatable/equatable.dart';

class CrewMember extends Equatable {
  final String id;
  final String name;
  final String email;
  final String? phone;
  final List<String> roles;
  final String locationPriority;
  final String status;
  final DateTime createdAt;
  final DateTime updatedAt;

  const CrewMember({
    required this.id,
    required this.name,
    required this.email,
    this.phone,
    required this.roles,
    required this.locationPriority,
    required this.status,
    required this.createdAt,
    required this.updatedAt,
  });

  factory CrewMember.fromJson(Map<String, dynamic> json) {
    return CrewMember(
      id: json['id'] as String,
      name: json['name'] as String,
      email: json['email'] as String,
      phone: json['phone'] as String?,
      roles: List<String>.from(json['roles'] ?? []),
      locationPriority: json['location_priority'] as String,
      status: json['status'] as String,
      createdAt: DateTime.parse(json['created_at'] as String),
      updatedAt: DateTime.parse(json['updated_at'] as String),
    );
  }

  @override
  List<Object?> get props => [id, name, email, roles, status];
}
