"""Constantes et chargement de données partagés (entraînement, évaluation, quantification)."""
import tensorflow as tf

IMG = 96                       # le capteur OV2640 fournit nativement du 96x96 en niveaux de gris
CLASSES = ["alert", "drowsy"]  # sous-dossiers de data/train, data/val, data/test


def load_split(path, batch=32, shuffle=True, seed=42):
    return tf.keras.utils.image_dataset_from_directory(
        path, class_names=CLASSES, image_size=(IMG, IMG), color_mode="grayscale",
        batch_size=batch, shuffle=shuffle, seed=seed)


def build_model():
    """CNN compact (~60 k paramètres -> ~60 Ko en INT8). Convolutions à pas 2 : activations petites en RAM."""
    L = tf.keras.layers
    m = tf.keras.Sequential([
        L.Input((IMG, IMG, 1)),
        L.Rescaling(1 / 255.0),
        L.Conv2D(16, 3, strides=2, padding="same", activation="relu"),   # 48x48x16
        L.Conv2D(32, 3, strides=2, padding="same", activation="relu"),   # 24x24x32
        L.Conv2D(64, 3, strides=2, padding="same", activation="relu"),   # 12x12x64
        L.Conv2D(64, 3, padding="same", activation="relu"),              # 12x12x64
        L.GlobalAveragePooling2D(),
        L.Dropout(0.3),
        L.Dense(len(CLASSES), activation="softmax"),
    ], name="fatigue_cnn")
    return m
