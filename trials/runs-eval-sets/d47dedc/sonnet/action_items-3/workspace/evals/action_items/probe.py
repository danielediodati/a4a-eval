import sys, json
sys.path.insert(0, r"C:\a4a-trials\eval-set-sessions\d47dedc\sonnet\action_items-3\evals\action_items")
import system
print(json.dumps(system.run({
    "notes": "Ana will send the revised quote to Halden by Friday. We decided to drop the Q2 discount. Tom thinks the logo is ugly. Tom already booked the room.",
    "attendees": ["Ana Ruiz", "Tom Becker"], "meeting_date": "2026-03-03"}), indent=1))
