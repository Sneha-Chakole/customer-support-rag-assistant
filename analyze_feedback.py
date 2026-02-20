import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FEEDBACK_PATH = os.path.join(BASE_DIR, "feedback_log.txt")

if not os.path.exists(FEEDBACK_PATH):
    print("No feedback file found yet.")
    exit()

bad_entries = []

with open(FEEDBACK_PATH, "r", encoding="utf-8") as f:
    content = f.read()

entries = content.split("-" * 50)

for entry in entries:
    if "Feedback: n" in entry:
        bad_entries.append(entry.strip())

print("\n==============================")
print("❌ QUERIES NEEDING IMPROVEMENT")
print("==============================\n")

if not bad_entries:
    print("✅ No bad feedback yet — system performing well!")
else:
    for i, entry in enumerate(bad_entries, 1):
        print(f"\n🔹 Issue {i}:")
        print(entry)
        print("-" * 60)
