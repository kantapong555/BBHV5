import tensorflow as tf
from tensorflow.keras import layers, models
import os

# ขนาดรูป
IMG_SIZE = (128, 128)
BATCH_SIZE = 32

# 📂 โฟลเดอร์ dataset ของคุณ (ต้องมี subfolder ตาม class)
DATASET_DIR = "dataset"

train_ds = tf.keras.utils.image_dataset_from_directory(
    DATASET_DIR + "/train",
    image_size=IMG_SIZE,
    batch_size=BATCH_SIZE
)

val_ds = tf.keras.utils.image_dataset_from_directory(
    DATASET_DIR + "/val",
    image_size=IMG_SIZE,
    batch_size=BATCH_SIZE
)

# Normalization
normalization_layer = layers.Rescaling(1./255)

train_ds = train_ds.map(lambda x, y: (normalization_layer(x), y))
val_ds = val_ds.map(lambda x, y: (normalization_layer(x), y))

# 📌 โมเดล CNN
model = models.Sequential([
    layers.Conv2D(32, (3,3), activation='relu', input_shape=(128,128,3)),
    layers.MaxPooling2D(),
    layers.Conv2D(64, (3,3), activation='relu'),
    layers.MaxPooling2D(),
    layers.Conv2D(128, (3,3), activation='relu'),
    layers.MaxPooling2D(),
    layers.Flatten(),
    layers.Dense(128, activation='relu'),
    layers.Dense(len(train_ds.class_names), activation='softmax')
])

model.compile(optimizer='adam',
              loss='sparse_categorical_crossentropy',
              metrics=['accuracy'])

# เทรน
history = model.fit(train_ds, validation_data=val_ds, epochs=10)

# สร้างโฟลเดอร์ model ถ้ายังไม่มี
os.makedirs("model", exist_ok=True)

# บันทึกโมเดล
model.save("model/waste_classifier.h5")
print("✅ Training เสร็จแล้ว บันทึกโมเดลที่ model/waste_classifier.h5")
