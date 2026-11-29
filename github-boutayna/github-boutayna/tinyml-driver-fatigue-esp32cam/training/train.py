"""Entraînement d'un petit CNN pour la détection de fatigue (2 classes : alerte / fatigué).
Structure attendue : data/<classe>/*.jpg
"""
import argparse
import tensorflow as tf
from tensorflow.keras import layers, models

IMG = 96  # taille d'entrée, à adapter à votre projet


def build_model(n_classes=2):
    return models.Sequential([
        layers.Input((IMG, IMG, 1)),
        layers.Rescaling(1 / 255),
        layers.Conv2D(8, 3, activation="relu"), layers.MaxPooling2D(),
        layers.Conv2D(16, 3, activation="relu"), layers.MaxPooling2D(),
        layers.Conv2D(32, 3, activation="relu"), layers.MaxPooling2D(),
        layers.GlobalAveragePooling2D(),
        layers.Dropout(0.3),
        layers.Dense(n_classes, activation="softmax"),
    ])


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default="data")
    ap.add_argument("--epochs", type=int, default=30)
    a = ap.parse_args()

    kw = dict(image_size=(IMG, IMG), color_mode="grayscale", batch_size=32,
              validation_split=0.2, seed=42)
    train = tf.keras.utils.image_dataset_from_directory(a.data, subset="training", **kw)
    val = tf.keras.utils.image_dataset_from_directory(a.data, subset="validation", **kw)

    model = build_model(len(train.class_names))
    model.compile("adam", "sparse_categorical_crossentropy", metrics=["accuracy"])
    model.fit(train, validation_data=val, epochs=a.epochs)
    model.save("models/fatigue_cnn.keras")
