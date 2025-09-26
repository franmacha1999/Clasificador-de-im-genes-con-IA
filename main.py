from fastapi import FastAPI, UploadFile,File, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import shutil
import os 

from model import predict_image

app = FastAPI()

# Configuracion de plantillas (para usar en index.html)
templates = Jinja2Templates(directory='templates')

# Servir archivos estaticos(CSS, imagenes, etc)
app.mount('/static', StaticFiles(directory='static'), name='static')

# Ruta principal: formulario
@app.get('/', response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse('index.html',{'request': request, 'resultado': None})

# Ruta para procesar la imagen 
@app.post('/predict',response_class=HTMLResponse)
async def predict(request: Request, file: UploadFile = File(...)):
    # Guardar temporalmente la imagen
    file_location = f'static/{file.filename}'
    with open(file_location, 'wb') as buffer:
        shutil.copyfileobj(file.file, buffer)
        
    # Predecir con el modelo
    results = predict_image(file_location)
    
    return templates.TemplateResponse('index.html', {
    'request': request,
    'results': results,
    'imagen': file_location
})