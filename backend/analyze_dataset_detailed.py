"""
Detailed Dataset Analysis Script
Analyzes the current dataset and identifies which intents need expansion
"""

import json
from collections import Counter

def analyze_dataset(filepath):
    """Analyze dataset and return detailed statistics"""
    with open(filepath, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    intents = data['intents']
    
    # Collect statistics
    intent_stats = []
    total_patterns = 0
    
    for intent in intents:
        tag = intent['tag']
        pattern_count = len(intent['patterns'])
        total_patterns += pattern_count
        
        intent_stats.append({
            'tag': tag,
            'patterns': pattern_count,
            'responses': len(intent['responses'])
        })
    
    # Sort by pattern count (ascending)
    intent_stats.sort(key=lambda x: x['patterns'])
    
    # Calculate statistics
    avg_patterns = total_patterns / len(intents)
    
    print("="*80)
    print("AUTISM CARE DATASET - DETAILED ANALYSIS")
    print("="*80)
    print(f"\nTotal Intents: {len(intents)}")
    print(f"Total Patterns: {total_patterns}")
    print(f"Average Patterns per Intent: {avg_patterns:.1f}")
    print(f"\nTarget: 100-130 patterns per intent")
    print(f"Gap: {100 * len(intents) - total_patterns} patterns needed to reach 100/intent")
    print(f"Gap: {130 * len(intents) - total_patterns} patterns needed to reach 130/intent")
    
    print("\n" + "="*80)
    print("INTENTS SORTED BY PATTERN COUNT (Weakest First)")
    print("="*80)
    print(f"{'Rank':<6} {'Intent Tag':<35} {'Patterns':<10} {'Need to Add':<12} {'Priority'}")
    print("-"*80)
    
    for i, stat in enumerate(intent_stats, 1):
        need_to_add = max(0, 100 - stat['patterns'])
        
        if stat['patterns'] < 30:
            priority = "🔴 CRITICAL"
        elif stat['patterns'] < 50:
            priority = "🟡 HIGH"
        elif stat['patterns'] < 70:
            priority = "🟢 MEDIUM"
        else:
            priority = "✅ GOOD"
        
        print(f"{i:<6} {stat['tag']:<35} {stat['patterns']:<10} {need_to_add:<12} {priority}")
    
    print("\n" + "="*80)
    print("SUMMARY BY PRIORITY")
    print("="*80)
    
    critical = [s for s in intent_stats if s['patterns'] < 30]
    high = [s for s in intent_stats if 30 <= s['patterns'] < 50]
    medium = [s for s in intent_stats if 50 <= s['patterns'] < 70]
    good = [s for s in intent_stats if s['patterns'] >= 70]
    
    print(f"\n🔴 CRITICAL (<30 patterns): {len(critical)} intents")
    print(f"   Total patterns needed: {sum(max(0, 100 - s['patterns']) for s in critical)}")
    
    print(f"\n🟡 HIGH (30-49 patterns): {len(high)} intents")
    print(f"   Total patterns needed: {sum(max(0, 100 - s['patterns']) for s in high)}")
    
    print(f"\n🟢 MEDIUM (50-69 patterns): {len(medium)} intents")
    print(f"   Total patterns needed: {sum(max(0, 100 - s['patterns']) for s in medium)}")
    
    print(f"\n✅ GOOD (70+ patterns): {len(good)} intents")
    print(f"   Total patterns needed: {sum(max(0, 100 - s['patterns']) for s in good)}")
    
    print("\n" + "="*80)
    print("EXPANSION PLAN")
    print("="*80)
    
    total_needed = sum(max(0, 100 - s['patterns']) for s in intent_stats)
    print(f"\nTotal patterns to add: {total_needed}")
    print(f"Current: {total_patterns} patterns")
    print(f"Target: {total_patterns + total_needed} patterns (100 per intent)")
    print(f"New average: 100 patterns per intent")
    
    print("\n" + "="*80)
    
    return intent_stats, total_patterns, avg_patterns

if __name__ == "__main__":
    filepath = 'data/try_complete.json'
    analyze_dataset(filepath)
