import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator

img_size = 224
batch_size = 32

train = ImageDataGenerator(rescale=1./255, validation_split=0.2)

train_data = train.flow_from_directory(
    "dataset/",
    target_size=(img_size, img_size),
    batch_size=batch_size,
    subset="training"
)

val_data = train.flow_from_directory(
    "dataset/",
    target_size=(img_size, img_size),
    batch_size=batch_size,
    subset="validation"
)

model = tf.keras.applications.MobileNetV2(
    input_shape=(224,224,3),
    include_top=False,
    weights='imagenet'
)

x = tf.keras.layers.GlobalAveragePooling2D()(model.output)
x = tf.keras.layers.Dense(128, activation='relu')(x)
output = tf.keras.layers.Dense(train_data.num_classes, activation='softmax')(x)

model = tf.keras.Model(model.input, output)

model.compile(
    optimizer='adam',
    loss='categorical_crossentropy',
    metrics=['accuracy']
)

model.fit(train_data, validation_data=val_data, epochs=3)

model.save("model.h5")