import os

print("--- MMTAI NODE VERIFICATION ---")

assets = {
    "Core Entry": "app/main.py",
    "Routing Protocol": "protocols/mmtai_router.py",
    "Shield Payload": "payload/child_shield.py"
}

all_passed = True

for name, path in assets.items():
    if os.path.exists(path):
        size = os.path.getsize(path)
        print(f"ACTIVE: {name} ({size} bytes)")
    else:
        print(f"ALERT: {name} missing at {path}")
        all_passed = False

if all_passed:
    print("STATUS: OPERATIONAL")
else:
    print("STATUS: ATTENTION REQUIRED")
