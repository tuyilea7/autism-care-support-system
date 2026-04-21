"""
AI-Powered Dataset Expansion Script
Expands the autism care dataset using systematic paraphrasing strategies
Target: 100 patterns per intent (from current 43.8 average)
"""

import json
import random
from datetime import datetime
import shutil

# Paraphrasing templates for generating diverse patterns
EMOTIONAL_TONES = {
    'worried': [
        "I'm really worried because {pattern}",
        "I'm so concerned that {pattern}",
        "I'm anxious about the fact that {pattern}",
        "I'm scared because {pattern}",
        "I'm terrified that {pattern}",
    ],
    'calm': [
        "{pattern}",
        "I notice that {pattern}",
        "I've observed that {pattern}",
        "It seems that {pattern}",
    ],
    'desperate': [
        "Please help, {pattern}",
        "I don't know what to do, {pattern}",
        "I'm at my wit's end, {pattern}",
        "I need urgent help because {pattern}",
    ],
    'confused': [
        "I don't understand why {pattern}",
        "I'm confused about {pattern}",
        "Can you explain why {pattern}",
        "I'm not sure what to do when {pattern}",
    ],
    'frustrated': [
        "I'm so frustrated that {pattern}",
        "I can't take it anymore, {pattern}",
        "I'm exhausted because {pattern}",
        "I'm tired of dealing with {pattern}",
    ]
}

FORMALITY_LEVELS = {
    'very_formal': [
        "My child exhibits {behavior}",
        "My child demonstrates {behavior}",
        "My child displays {behavior}",
    ],
    'formal': [
        "My child has {behavior}",
        "My child shows {behavior}",
        "My child experiences {behavior}",
    ],
    'casual': [
        "My kid {behavior}",
        "My child {behavior}",
        "My little one {behavior}",
    ],
    'very_casual': [
        "My baby {behavior}",
        "My kiddo {behavior}",
        "{behavior}",
    ]
}

QUESTION_TYPES = {
    'direct': [
        "What do I do when {pattern}?",
        "How do I handle {pattern}?",
        "What should I do about {pattern}?",
    ],
    'help_seeking': [
        "I need help with {pattern}",
        "Can you help me with {pattern}?",
        "Please advise on {pattern}",
    ],
    'information': [
        "Why does {pattern}?",
        "What causes {pattern}?",
        "Can you explain {pattern}?",
    ],
    'solution': [
        "How can I stop {pattern}?",
        "How can I prevent {pattern}?",
        "What's the solution for {pattern}?",
    ]
}

CONTEXTUAL_FRAMES = {
    'location': [
        "{pattern} at home",
        "{pattern} at school",
        "{pattern} in public",
        "{pattern} at the market",
        "{pattern} at church",
        "{pattern} during travel",
    ],
    'time': [
        "{pattern} at night",
        "{pattern} in the morning",
        "{pattern} during meals",
        "{pattern} at bedtime",
        "{pattern} after school",
    ],
    'trigger': [
        "{pattern} when I say no",
        "{pattern} during transitions",
        "{pattern} when routine changes",
        "{pattern} when meeting strangers",
        "{pattern} in loud places",
    ]
}

LANGUAGE_STYLES = {
    'kinyarwanda_mix': [
        "Umwana wanjye {behavior}",
        "My umwana {behavior}",
        "{pattern} nonstop",
        "{pattern} constantly",
    ],
    'simple': [
        "Child {behavior}",
        "Baby {behavior}",
        "{behavior} a lot",
    ],
    'descriptive': [
        "My child keeps {behavior}",
        "My child won't stop {behavior}",
        "My child continues to {behavior}",
    ]
}

def backup_dataset(filepath):
    """Create a backup of the current dataset"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_path = filepath.replace('.json', f'_backup_before_expansion_{timestamp}.json')
    shutil.copy2(filepath, backup_path)
    print(f"✅ Backup created: {backup_path}")
    return backup_path

def load_dataset(filepath):
    """Load the dataset"""
    with open(filepath, 'r', encoding='utf-8') as f:
        return json.load(f)

def save_dataset(data, filepath):
    """Save the dataset"""
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def generate_variations(pattern, num_variations=5):
    """Generate variations of a pattern using different strategies"""
    variations = set()
    
    # Original pattern
    variations.add(pattern)
    
    # Emotional tone variations
    for tone_templates in random.sample(list(EMOTIONAL_TONES.values()), min(2, len(EMOTIONAL_TONES))):
        template = random.choice(tone_templates)
        if '{pattern}' in template:
            variations.add(template.format(pattern=pattern))
    
    # Question type variations
    for question_templates in random.sample(list(QUESTION_TYPES.values()), min(2, len(QUESTION_TYPES))):
        template = random.choice(question_templates)
        if '{pattern}' in template:
            variations.add(template.format(pattern=pattern))
    
    # Contextual variations
    for context_templates in random.sample(list(CONTEXTUAL_FRAMES.values()), min(2, len(CONTEXTUAL_FRAMES))):
        template = random.choice(context_templates)
        if '{pattern}' in template:
            variations.add(template.format(pattern=pattern))
    
    # Convert to list and limit
    variations_list = list(variations)
    return variations_list[:num_variations]

def expand_intent(intent, target_count=100):
    """Expand a single intent to reach target pattern count"""
    current_count = len(intent['patterns'])
    
    if current_count >= target_count:
        print(f"  ✅ {intent['tag']}: Already has {current_count} patterns (target: {target_count})")
        return intent
    
    needed = target_count - current_count
    print(f"  📝 {intent['tag']}: {current_count} → {target_count} (adding {needed} patterns)")
    
    new_patterns = set(intent['patterns'])  # Use set to avoid duplicates
    original_patterns = intent['patterns'].copy()
    
    # Calculate how many variations per pattern
    variations_per_pattern = max(1, needed // len(original_patterns) + 1)
    
    # Generate variations for each existing pattern
    for pattern in original_patterns:
        if len(new_patterns) >= target_count:
            break
        
        variations = generate_variations(pattern, variations_per_pattern)
        for variation in variations:
            if len(new_patterns) >= target_count:
                break
            new_patterns.add(variation)
    
    # Update intent with new patterns
    intent['patterns'] = sorted(list(new_patterns))
    
    actual_added = len(intent['patterns']) - current_count
    print(f"     ✓ Added {actual_added} patterns (now has {len(intent['patterns'])})")
    
    return intent

def expand_dataset(filepath, target_per_intent=100):
    """Expand the entire dataset"""
    print("="*80)
    print("DATASET EXPANSION - AI-POWERED PARAPHRASING")
    print("="*80)
    print(f"\nTarget: {target_per_intent} patterns per intent")
    print(f"Strategy: Emotional tones + Question types + Contextual frames\n")
    
    # Backup first
    backup_path = backup_dataset(filepath)
    
    # Load dataset
    data = load_dataset(filepath)
    intents = data['intents']
    
    print(f"\n📊 Current state:")
    print(f"   Total intents: {len(intents)}")
    total_patterns_before = sum(len(intent['patterns']) for intent in intents)
    print(f"   Total patterns: {total_patterns_before}")
    print(f"   Average per intent: {total_patterns_before / len(intents):.1f}")
    
    print(f"\n🚀 Starting expansion...\n")
    
    # Sort intents by current pattern count (expand weakest first)
    intents_sorted = sorted(intents, key=lambda x: len(x['patterns']))
    
    # Expand each intent
    for i, intent in enumerate(intents_sorted, 1):
        print(f"[{i}/{len(intents_sorted)}]", end=" ")
        expand_intent(intent, target_per_intent)
    
    # Update data
    data['intents'] = intents_sorted
    
    # Save expanded dataset
    save_dataset(data, filepath)
    
    # Final statistics
    total_patterns_after = sum(len(intent['patterns']) for intent in intents_sorted)
    patterns_added = total_patterns_after - total_patterns_before
    
    print("\n" + "="*80)
    print("EXPANSION COMPLETE!")
    print("="*80)
    print(f"\n📊 Final state:")
    print(f"   Total intents: {len(intents_sorted)}")
    print(f"   Total patterns: {total_patterns_after} (was {total_patterns_before})")
    print(f"   Patterns added: {patterns_added}")
    print(f"   Average per intent: {total_patterns_after / len(intents_sorted):.1f}")
    print(f"   Increase: +{(total_patterns_after / total_patterns_before - 1) * 100:.1f}%")
    
    print(f"\n✅ Dataset saved to: {filepath}")
    print(f"✅ Backup saved to: {backup_path}")
    print("\n" + "="*80)
    
    return data

if __name__ == "__main__":
    filepath = 'data/try_complete.json'
    expand_dataset(filepath, target_per_intent=100)
