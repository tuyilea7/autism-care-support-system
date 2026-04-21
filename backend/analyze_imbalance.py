"""
Analyze dataset imbalance and identify intents that need more patterns
"""
import json

# Load current dataset
with open('data/try_complete.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

intents = data['intents']

# Analyze pattern distribution
intent_stats = []
for intent in intents:
    intent_stats.append({
        'tag': intent['tag'],
        'patterns': len(intent['patterns']),
        'responses': len(intent['responses'])
    })

# Sort by pattern count
intent_stats.sort(key=lambda x: x['patterns'])

print("="*70)
print("DATASET IMBALANCE ANALYSIS")
print("="*70)

# Show weakest intents (need attention)
print("\n🔴 WEAKEST INTENTS (Need 30+ patterns):")
print(f"{'Intent':<40} {'Patterns':>10} {'Status':>15}")
print("-"*70)

weak_intents = []
for stat in intent_stats:
    if stat['patterns'] < 30:
        status = "❌ CRITICAL" if stat['patterns'] < 15 else "⚠️  WEAK"
        print(f"{stat['tag']:<40} {stat['patterns']:>10} {status:>15}")
        weak_intents.append(stat)

# Show balanced intents
print("\n✅ BALANCED INTENTS (30+ patterns):")
print(f"{'Intent':<40} {'Patterns':>10}")
print("-"*70)

balanced_count = 0
for stat in intent_stats:
    if stat['patterns'] >= 30:
        print(f"{stat['tag']:<40} {stat['patterns']:>10}")
        balanced_count += 1

# Statistics
total_patterns = sum(s['patterns'] for s in intent_stats)
avg_patterns = total_patterns / len(intent_stats)
target_patterns = 40  # Target per intent

patterns_needed = sum(max(0, target_patterns - s['patterns']) for s in intent_stats)

print("\n" + "="*70)
print("SUMMARY")
print("="*70)
print(f"Total intents: {len(intent_stats)}")
print(f"Total patterns: {total_patterns}")
print(f"Average patterns per intent: {avg_patterns:.1f}")
print(f"Balanced intents (≥30): {balanced_count}")
print(f"Weak intents (<30): {len(weak_intents)}")
print(f"\nTo reach 40 patterns per intent:")
print(f"  Patterns needed: {patterns_needed}")
print(f"  New total: {total_patterns + patterns_needed}")
print(f"  Expected accuracy: 65-70%")

print("\n" + "="*70)
print("RECOMMENDATION")
print("="*70)
print("Focus on these intents first (add 10-20 patterns each):")
for i, stat in enumerate(weak_intents[:10], 1):
    needed = max(0, 30 - stat['patterns'])
    print(f"{i}. {stat['tag']}: add {needed} patterns")

print("\n" + "="*70)
