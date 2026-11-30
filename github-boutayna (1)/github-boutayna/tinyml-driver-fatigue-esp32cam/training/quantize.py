"""Quantification INT8 complète (entrées/sorties int8) pour TensorFlow Lite Micro."""
import argparse
import os

import numpy as np
import tensorflow as tf

from common import load_split

ap = argparse.ArgumentParser()
ap.add_argument("--model", default="models/fatigue_cnn.keras")
ap.add_argument("--data", default="data")
ap.add_argument("--out", default="models/fatigue_cnn_int8.tflite")
ap.add_argument("--max-kb", type=float, default=100, help="budget de taille ; échec si dépassé")
a = ap.parse_args()

model = tf.keras.models.load_model(a.model)
calib = load_split(os.path.join(a.data, "train"), batch=1)


def representative():
    for x, _ in calib.take(300):          # images brutes 0..255, comme à l'inférence
        yield [x.numpy().astype(np.float32)]


conv = tf.lite.TFLiteConverter.from_keras_model(model)
conv.optimizations = [tf.lite.Optimize.DEFAULT]
conv.representative_dataset = representative
conv.target_spec.supported_ops = [tf.lite.OpsSet.TFLITE_BUILTINS_INT8]
conv.inference_input_type = tf.int8
conv.inference_output_type = tf.int8
tfl = conv.convert()
open(a.out, "wb").write(tfl)
kb = len(tfl) / 1024
print(f"Modèle INT8 : {kb:.1f} Ko -> {a.out}")
if kb > a.max_kb:
    raise SystemExit(f"Budget de taille dépassé ({kb:.1f} > {a.max_kb} Ko)")
