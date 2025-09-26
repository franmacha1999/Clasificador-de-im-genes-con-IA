# Clasificador de Imágenes con IA

📸 Proyecto web que permite subir una imagen y clasificarla usando un modelo pre-entrenado de TensorFlow (MobileNetV2) con FastAPI y frontend en HTML/CSS.

---

## Tecnologías utilizadas

- **Backend:** FastAPI
- **Frontend:** HTML, CSS (con diseño moderno)
- **Machine Learning:** TensorFlow, Keras (MobileNetV2)
- **Plantillas:** Jinja2
- **Gestión de archivos:** Python standard library (shutil, os)

---

## Estructura del proyecto

clasificador_imagenes/
├── main.py # Servidor FastAPI
├── model.py # Modelo de predicción
├── templates/
│ └── index.html # Frontend
├── static/
│ └── style.css # Estilos CSS
├── requirements.txt # Dependencias
└── README.md

## Cómo correr el proyecto

1. Clonar el repositorio:

```bash
git clone https://github.com/tu_usuario/tu_repo.git
cd tu_repo

2. Crear un entorno virtual (opcional pero recomendado):

python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

3. Instalar dependencias:

pip install -r requirements.txt

4. Ejecutar el servidor : 

uvicorn main:app --reload

Uso

-- Subir cualquier imagen (gato, perro, objeto, etc.).

-- El modelo mostrará las Top-3 predicciones junto con sus probabilidades.

-- La página incluye un spinner que indica que el modelo está procesando la imagen.