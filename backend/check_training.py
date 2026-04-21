"""
Quick script to check if fine-tuning has completed
"""
import os
import sys

print("Checking fine-tuning status...")
print("-" * 60)

model_path = "models/finetuned-autism-care"

if os.path.exists(model_path):
    print("✓ Fine-tuning COMPLETED!")
    print(f"✓ Model saved at: {model_path}")
    
    # Check what files were created
    files = []
    for root, dirs, filenames in os.walk(model_path):
        for filename in filenames:
            filepath = os.path.join(root, filename)
            size = os.path.getsize(filepath)
            files.append((filepath, size))
    
    print(f"\nModel files created ({len(files)} files):")
    for filepath, size in files[:10]:  # Show first 10 files
        print(f"  - {os.path.basename(filepath)} ({size:,} bytes)")
    
    if len(files) > 10:
        print(f"  ... and {len(files) - 10} more files")
    
    print("\n" + "=" * 60)
    print("NEXT STEPS:")
    print("=" * 60)
    print("1. Update chatbot.py to use the fine-tuned model")
    print("2. Test the improved accuracy")
    print("3. Compare before/after performance")
    
else:
    print("⏳ Fine-tuning still in progress...")
    print(f"   Model will be saved to: {model_path}")
    print("\n   Run this script again in a few minutes to check status.")

print("-" * 60)
