// Providers for state management
import 'package:flutter_riverpod/flutter_riverpod.dart';

// User state
final userProvider = StateProvider<Map<String, dynamic>?>((ref) => null);

// Currency state
final waterProvider = StateProvider<int>((ref) => 100);
final sunProvider = StateProvider<int>((ref) => 50);
final gemsProvider = StateProvider<int>((ref) => 10);

// Game state
final currentLevelProvider = StateProvider<int>((ref) => 1);
final xpProvider = StateProvider<int>((ref) => 0);
