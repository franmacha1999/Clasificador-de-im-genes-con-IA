from tensorflow.keras.applications.mobilenet_v2 import MobileNetV2, preprocess_input, decode_predictions
from tensorflow.keras.preprocessing import image
import numpy as np

# Cargar el modelo pre-entrenado
model = MobileNetV2(weights='imagenet')

def predict_image(img_path: str):
    """ Recibe la ruta de una imagen y devuelve las top-3 predicciones """
    img = image.load_img(img_path, target_size=(224, 224))
    x = image.img_to_array(img)
    x = np.expand_dims(x, axis=0)
    x = preprocess_input(x)
    
    preds = model.predict(x)
    
    # 🔹 Obtener las 3 mejores predicciones
    decoded = decode_predictions(preds, top=3)[0]
    
    # Devolver lista de (clase, probabilidad)
    results = [(label, float(prob)) for (_, label, prob) in decoded]
    return results
