# SET-11 | Q2: CNN – Cat or Dog Image Classification

# Install: pip install tensorflow matplotlib
# Dataset folders:
# dataset/train/cats/ and dataset/train/dogs/
# dataset/validation/cats/ and dataset/validation/dogs/
import tensorflow as tf
import matplotlib.pyplot as plt
from tensorflow.keras import layers, models
from tensorflow.keras.preprocessing import image
import numpy as np
train = tf.keras.utils.image_dataset_from_directory(
    "dataset/train", image_size=(128, 128), batch_size=32
)
valid = tf.keras.utils.image_dataset_from_directory(
    "dataset/validation", image_size=(128, 128), batch_size=32
)
model = models.Sequential([
    layers.Rescaling(1./255, input_shape=(128, 128, 3)),
    layers.Conv2D(16, 3, activation="relu"),
    layers.MaxPooling2D(),
    layers.Conv2D(32, 3, activation="relu"),
    layers.MaxPooling2D(),
    layers.Flatten(),
    layers.Dense(64, activation="relu"),
    layers.Dense(1, activation="sigmoid")
])
model.compile(optimizer="adam", loss="binary_crossentropy",
              metrics=["accuracy"])
history = model.fit(train, validation_data=valid, epochs=5)
model.save("cat_dog_model.keras")
# Plot training and validation accuracy
plt.plot(history.history["accuracy"], label="Training")
plt.plot(history.history["val_accuracy"], label="Validation")
plt.xlabel("Epoch")
plt.ylabel("Accuracy")
plt.title("CNN Accuracy")
plt.legend()
plt.grid(True)
plt.show()
# Plot training and validation loss
plt.plot(history.history["loss"], label="Training")
plt.plot(history.history["val_loss"], label="Validation")
plt.xlabel("Epoch")
plt.ylabel("Loss")
plt.title("CNN Loss")
plt.legend()
plt.grid(True)
plt.show()
file = input("Enter image path: ")
img = image.load_img(file, target_size=(128, 128))
arr = image.img_to_array(img)
arr = np.expand_dims(arr, axis=0) / 255.0
result = model.predict(arr)[0][0]
print("Dog" if result >= 0.5 else "Cat")
