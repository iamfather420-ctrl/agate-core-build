import os
import tarfile

print("--- MMTAI NODE COMPILATION & PACKAGING ---")

assets = {
    "Core Entry": "app/main.py",
    "Routing Protocol": "protocols/mmtai_router.py",
    "Shield Payload": "payload/child_shield.py"
}

all_passed = True
for name, path in assets.items():
    if os.path.exists(path):
        size = os.path.getsize(path)
        print(f"VERIFIED ACTIVE: {name} ({size} bytes)")
    else:
        print(f"ALERT: {name} missing at {path}")
        all_passed = False

if all_passed:
    output_filename = "agate_core_build.tar.gz"
    print(f"\n[PACKAGING] Initializing compilation bundle: {output_filename}...")
    
    with tarfile.open(output_filename, "w:gz") as tar:
        for name, path in assets.items():
            tar.add(path, arcname=path)
            print(f"  -> Packed asset layer safely: {path}")
            
    print(f"\nSTATUS: PACKAGING COMPLETE ({output_filename} successfully generated)")
else:
    print("\nSTATUS: BUILD ABORTED - ATTENTION REQUIRED")
