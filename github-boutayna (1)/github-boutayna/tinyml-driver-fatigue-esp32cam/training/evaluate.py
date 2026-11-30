"""Évalue le modèle Keras ET le modèle TFLite INT8 (vérifie la perte due à la quantification)."""
import argparse
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import tensorflow as tf
from sklearn.metrics import ConfusionMatrixDisplay, classification_report, confusion_matrix

from common import CLASSES, load_split

ap = argparse.ArgumentParser()
ap.add_argument("--data", default="data")
ap.add_argument("--keras", default="models/fatigue_cnn.keras")
ap.add_argument("--tflite", default="models/fatigue_cnn_int8.tflite")
a = ap.parse_args()

test = load_split(os.path.join(a.data, "test"), batch=1, shuffle=False)
X = np.concatenate([x.numpy() for x, _ in test]); y = np.concatenate([l.numpy() for _, l in test])

p_keras = tf.keras.models.load_model(a.keras).predict(X, verbose=0).argmax(1)

itp = tf.lite.Interpreter(model_path=a.tflite); itp.allocate_tensors()
inp, out = itp.get_input_details()[0], itp.get_output_details()[0]
s, zp = inp["quantization"]
p_tfl = []
for img in X:
    q = np.clip(np.round(img[None] / s + zp), -128, 127).astype(np.int8)
    itp.set_tensor(inp["index"], q); itp.invoke()
    p_tfl.append(itp.get_tensor(out["index"])[0].argmax())
p_tfl = np.array(p_tfl)

for name, p in (("Keras float32", p_keras), ("TFLite INT8", p_tfl)):
    print(f"\n=== {name} : précision {np.mean(p == y) * 100:.1f} % ===")
    print(classification_report(y, p, target_names=CLASSES, digits=3))

ConfusionMatrixDisplay(confusion_matrix(y, p_tfl), display_labels=CLASSES).plot(cmap="Blues")
plt.title("Matrice de confusion — INT8"); plt.savefig("docs/confusion_matrix.png", dpi=140, bbox_inches="tight")
