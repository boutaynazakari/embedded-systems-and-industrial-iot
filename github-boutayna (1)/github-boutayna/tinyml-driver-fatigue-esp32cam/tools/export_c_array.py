"""Convertit un .tflite en tableau C (équivalent de `xxd -i`, sans dépendre de xxd)."""
import argparse
import os

ap = argparse.ArgumentParser()
ap.add_argument("tflite")
ap.add_argument("--out", default="firmware/src/model_data.cc")
ap.add_argument("--name", default="g_model_data")
a = ap.parse_args()

data = open(a.tflite, "rb").read()
os.makedirs(os.path.dirname(a.out), exist_ok=True)
with open(a.out, "w") as f:
    f.write('#include "model_data.h"\n\nalignas(16) const unsigned char %s[] = {\n' % a.name)
    for i in range(0, len(data), 12):
        f.write("  " + ", ".join("0x%02x" % b for b in data[i:i + 12]) + ",\n")
    f.write("};\nconst unsigned int %s_len = %d;\n" % (a.name, len(data)))
print(f"{len(data)} octets -> {a.out}")
