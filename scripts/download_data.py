import kagglehub
import os
import shutil

# Descargar dataset de Kaggle
path = kagglehub.dataset_download("sunil123kumar/social-media-impact-on-mental-health")

print(f"Datos descargados en: {path}")

target_folder = "data"
if not os.path.exists(target_folder):
    os.makedirs(target_folder)

for file in os.listdir(path):
    full_file_name = os.path.join(path, file)
    if os.path.isfile(full_file_name):
        shutil.copy(full_file_name, target_folder)
        print(f"Archivo guardado en: {target_folder}/{file}")