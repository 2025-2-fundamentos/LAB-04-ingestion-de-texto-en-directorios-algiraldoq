# pylint: disable=import-outside-toplevel
# pylint: disable=line-too-long
# flake8: noqa
"""
Escriba el codigo que ejecute la accion solicitada en cada pregunta.
"""
import os
import zipfile
import glob
import pandas as pd

def pregunta_01():
    """
    La información requerida para este laboratio esta almacenada en el
    archivo "files/input.zip" ubicado en la carpeta raíz.
    Descomprima este archivo.

    Como resultado se creara la carpeta "input" en la raiz del
    repositorio, la cual contiene la siguiente estructura de archivos:


    ```
    train/
        negative/
            0000.txt
            0001.txt
            ...
        positive/
            0000.txt
            0001.txt
            ...
        neutral/
            0000.txt
            0001.txt
            ...
    test/
        negative/
            0000.txt
            0001.txt
            ...
        positive/
            0000.txt
            0001.txt
            ...
        neutral/
            0000.txt
            0001.txt
            ...
    ```

    A partir de esta informacion escriba el código que permita generar
    dos archivos llamados "train_dataset.csv" y "test_dataset.csv". Estos
    archivos deben estar ubicados en la carpeta "output" ubicada en la raiz
    del repositorio.

    Estos archivos deben tener la siguiente estructura:

    * phrase: Texto de la frase. hay una frase por cada archivo de texto.
    * sentiment: Sentimiento de la frase. Puede ser "positive", "negative"
      o "neutral". Este corresponde al nombre del directorio donde se
      encuentra ubicado el archivo.

    Cada archivo tendria una estructura similar a la siguiente:

    ```
    |    | phrase                                                                                                                                                                 | target   |
    |---:|:-----------------------------------------------------------------------------------------------------------------------------------------------------------------------|:---------|
    |  0 | Cardona slowed her vehicle , turned around and returned to the intersection , where she called 911                                                                     | neutral  |
    |  1 | Market data and analytics are derived from primary and secondary research                                                                                              | neutral  |
    |  2 | Exel is headquartered in Mantyharju in Finland                                                                                                                         | neutral  |
    |  3 | Both operating profit and net sales for the three-month period increased , respectively from EUR16 .0 m and EUR139m , as compared to the corresponding quarter in 2006 | positive |
    |  4 | Tampere Science Parks is a Finnish company that owns , leases and builds office properties and it specialises in facilities for technology-oriented businesses         | neutral  |
    ```


    """
    FILES_DIR = os.path.join(os.getcwd(), "files")
    INPUT_ZIP = os.path.join(FILES_DIR, "input.zip")
    INPUT_DIR = os.path.join(FILES_DIR, "input")
    OUTPUT_DIR = os.path.join(FILES_DIR, "output")

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    if not os.path.exists(INPUT_DIR):
        if not os.path.exists(INPUT_ZIP):
             raise FileNotFoundError(f"Error: El archivo ZIP no se encontró en: {INPUT_ZIP}")
        
        try:
            with zipfile.ZipFile(INPUT_ZIP, 'r') as zip_ref:
                zip_ref.extractall(FILES_DIR)
        except Exception as e:
            raise Exception(f"Error al descomprimir el archivo: {e}")
            
    def load_data_from_directory(base_dir):
        """Carga frases y el sentimiento (ahora 'target') desde las subcarpetas."""
        data = []
        sentiment_dirs = ['positive', 'negative', 'neutral']

        for sentiment in sentiment_dirs:
            path_pattern = os.path.join(base_dir, sentiment, "*.txt")
            file_list = glob.glob(path_pattern)
            
            for file_path in file_list:
                try:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        phrase = f.read().strip()
                except UnicodeDecodeError:
                    with open(file_path, 'r', encoding='latin-1') as f:
                        phrase = f.read().strip()
                except Exception:
                    continue
                    
                if phrase:
                    data.append({
                        "phrase": phrase,
                        "target": sentiment  
                    })
                    
        return pd.DataFrame(data)

    train_dir = os.path.join(INPUT_DIR, "train")
    df_train = load_data_from_directory(train_dir)
    
    df_train.to_csv(os.path.join(OUTPUT_DIR, "train_dataset.csv"), index=False)

    test_dir = os.path.join(INPUT_DIR, "test")
    df_test = load_data_from_directory(test_dir)
    
    df_test.to_csv(os.path.join(OUTPUT_DIR, "test_dataset.csv"), index=False)