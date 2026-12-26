
import os
import hashlib

folder = "data"

print("CROMA SHA-256 CHECK")
print("-------------------------")

for file in sorted(os.listdir(folder)):
    if file.endswith(".csv"):
        path = os.path.join(folder, file)

        sha = hashlib.sha256()

        with open(path, "rb") as f:
            for chunk in iter(lambda: f.read(8192), b""):
                sha.update(chunk)

        print(file, ":", sha.hexdigest())

print("-------------------------")
print("SHA-256 verification completed!")
