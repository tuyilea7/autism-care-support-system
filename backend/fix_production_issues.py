"""
Quick fixes for production dataset issues found in testing.
"""

import json
import os
from datetime import datetime

def fix_production_dataset():
    """Apply quick fixes to production dataset."""
    print("="*80)
    print("FIXING PRODUCTION DATASET ISSUES")
    print("="*80)
    
    # Load production dataset
    data_dir = "data"
    prod_files = [f for f in os.listdir(data_dir) if f.startswith("try_complete_production_ready_")]
    
    if not prod_files:
        print("❌ No production dataset found.")
        return
    
    latest_file = sorted(prod_files)[-1]
    filepath = os.path.join(data_dir, latest_file)
    
    print(f"\nLoading: {latest_file}")
    
    with open(filepath, "r", encoding="utf-8") as f:
        data = json.load(f)
    
    intents = data["intents"]
    fixes_applied = []
    
    # Fix 1: Add "emergency" to emergency_situations
    print("\n1. Adding 'emergency' to emergency_situations...")
    for intent in intents:
        if intent["tag"] == "emergency_situations":
            if "emergency" not in intent["patterns"]:
                intent["patterns"].append("emergency")
                intent["patterns"].append("emergency help")
                intent["patterns"].append("emergency now")
                fixes_applied.append("Added 'emergency' patterns")
    
    # Fix 2: Remove out-of-distribution from fallback
    print("2. Removing out-of-distribution patterns from fallback...")
    out_of_dist_keywords = ["weather", "joke", "money", "cook", "time is it"]
    for intent in intents:
        if intent["tag"] == "fallback":
            original_count = len(intent["patterns"])
            intent["patterns"] = [
                p for p in intent["patterns"]
                if not any(kw in p.lower() for kw in out_of_dist_keywords)
            ]
            removed = original_count - len(intent["patterns"])
            if removed > 0:
                fixes_applied.append(f"Removed {removed} out-of-dist patterns from fallback")
    
    # Fix 3: Add more caregiver stress patterns to parent_support
    print("3. Adding more caregiver stress patterns...")
    stress_patterns = [
        "I'm so tired of this",
        "I'm so tired",
        "so tired",
        "I'm failing",
        "I'm failing as a parent",
        "failing parent",
        "I'm exhausted from this",
        "exhausted everyday",
        "can't do this",
        "too hard for me",
        "I give up",
    ]
    
    for intent in intents:
        if intent["tag"] == "parent_support":
            original_count = len(intent["patterns"])
            for pattern in stress_patterns:
                if pattern not in intent["patterns"]:
                    intent["patterns"].append(pattern)
            added = len(intent["patterns"]) - original_count
            if added > 0:
                fixes_applied.append(f"Added {added} stress patterns to parent_support")
    
    # Fix 4: Add more typo variations
    print("4. Adding common typo variations...")
    typo_additions = {
        "meltdown_crying_overwhelmed": [
            "he is screeming",
            "she is screeming",
            "child screeming",
            "scraming",
            "cryng",
            "criying",
        ],
        "diagnosis_questions": [
            "autisim help",
            "autisim signs",
            "does child have autisim",
            "autizm",
        ],
        "aggression_all_types": [
            "agressive child",
            "agressive behavior",
            "child is agressive",
        ],
    }
    
    for intent in intents:
        if intent["tag"] in typo_additions:
            original_count = len(intent["patterns"])
            for pattern in typo_additions[intent["tag"]]:
                if pattern not in intent["patterns"]:
                    intent["patterns"].append(pattern)
            added = len(intent["patterns"]) - original_count
            if added > 0:
                fixes_applied.append(f"Added {added} typos to {intent['tag']}")
    
    # Clean up all intents
    print("5. Cleaning up patterns...")
    for intent in intents:
        # Remove duplicates
        intent["patterns"] = list(set(intent["patterns"]))
        # Remove empty
        intent["patterns"] = [p.strip() for p in intent["patterns"] if p.strip()]
        # Sort
        intent["patterns"] = sorted(intent["patterns"])
    
    # Save fixed dataset
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_file = os.path.join(data_dir, f"try_complete_production_fixed_{timestamp}.json")
    
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    
    print("\n" + "="*80)
    print("✅ FIXES APPLIED")
    print("="*80)
    
    for fix in fixes_applied:
        print(f"  ✓ {fix}")
    
    print(f"\n📁 Output: {output_file}")
    print(f"\n💡 Next steps:")
    print(f"  1. Test the fixed dataset: python test_production_dataset.py")
    print(f"  2. If tests pass, use this dataset for production")
    print(f"  3. Update app.py to use the new dataset")

if __name__ == "__main__":
    fix_production_dataset()
