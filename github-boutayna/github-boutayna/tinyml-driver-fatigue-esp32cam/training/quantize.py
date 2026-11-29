"""Quantification INT8 complète pour TensorFlow Lite Micro."""
import argparse
import numpy as np
import tensorflow as tf

IMG = 96

ap = argparse.ArgumentParser()
ap.add_argument("--model", default="models/fatigue_cnn.keras")
ap.add_argument("--data", default="data")
a = ap.parse_args()

model = tf.keras.models.load_model(a.model)
ds = tf.keras.utils.image_dataset_from_directory(
    a.data, image_size=(IMG, IMG), color_mode="grayscale", batch_size=1, shuffle=True)


def representative():
    for x, _ in ds.take(200):
        yield [x.numpy().astype(np.float32)]


conv = tf.lite.TFLiteConverter.from_keras_model(model)
conv.optimizations = [tf.lite.Optimize.DEFAULT]
conv.representative_dataset = representative
conv.target_spec.supported_ops = [tf.lite.OpsSet.TFLITE_BUILTINS_INT8]
conv.inference_input_type = tf.int8
conv.inference_output_type = tf.int8
tflite = conv.convert()
open("models/fatigue_cnn_int8.tflite", "wb").write(tflite)
print(f"Taille du modèle : {len(tflite)/1024:.1f} Ko")
