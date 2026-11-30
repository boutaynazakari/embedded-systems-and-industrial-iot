"""Entraînement du CNN.   python training/train.py --data data --epochs 40"""
import argparse
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import tensorflow as tf

from common import CLASSES, IMG, build_model, load_split

ap = argparse.ArgumentParser()
ap.add_argument("--data", default="data")
ap.add_argument("--epochs", type=int, default=40)
ap.add_argument("--out", default="models/fatigue_cnn.keras")
a = ap.parse_args()
tf.keras.utils.set_random_seed(42)

train = load_split(os.path.join(a.data, "train"))
val = load_split(os.path.join(a.data, "val"), shuffle=False)

# augmentation légère : luminosité/contraste (conduite de jour/nuit), petite rotation et translation
aug = tf.keras.Sequential([
    tf.keras.layers.RandomBrightness(0.25, value_range=(0, 255)),
    tf.keras.layers.RandomContrast(0.25),
    tf.keras.layers.RandomRotation(0.05),
    tf.keras.layers.RandomTranslation(0.05, 0.05),
])
train = train.map(lambda x, y: (aug(x, training=True), y), num_parallel_calls=tf.data.AUTOTUNE).prefetch(2)

# pondération des classes si le jeu est déséquilibré
labels = np.concatenate([y.numpy() for _, y in load_split(os.path.join(a.data, "train"), shuffle=False)])
counts = np.bincount(labels, minlength=len(CLASSES))
weights = {i: len(labels) / (len(CLASSES) * c) for i, c in enumerate(counts)}
print("Répartition des classes :", dict(zip(CLASSES, counts)), "poids :", weights)

model = build_model()
model.summary()
model.compile(optimizer=tf.keras.optimizers.Adam(1e-3), loss="sparse_categorical_crossentropy", metrics=["accuracy"])
hist = model.fit(train, validation_data=val, epochs=a.epochs, class_weight=weights, callbacks=[
    tf.keras.callbacks.EarlyStopping(patience=8, restore_best_weights=True, monitor="val_accuracy"),
    tf.keras.callbacks.ReduceLROnPlateau(patience=4, factor=0.5)])

os.makedirs(os.path.dirname(a.out), exist_ok=True)
model.save(a.out)

fig, ax = plt.subplots(1, 2, figsize=(10, 3.5))
ax[0].plot(hist.history["loss"], label="train"); ax[0].plot(hist.history["val_loss"], label="val"); ax[0].set_title("Perte"); ax[0].legend()
ax[1].plot(hist.history["accuracy"], label="train"); ax[1].plot(hist.history["val_accuracy"], label="val"); ax[1].set_title("Précision"); ax[1].legend()
fig.tight_layout(); os.makedirs("docs", exist_ok=True); fig.savefig("docs/training_curves.png", dpi=140)
print(f"Modèle enregistré : {a.out}")
