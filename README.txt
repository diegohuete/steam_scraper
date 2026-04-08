PROYECTO: Web Scraping Videojuegos Steam
AUTOR: Diego García Huete y Louis Cascales Mateo
ASIGNATURA: Tipología y ciclo de vida de los datos
MÁSTER: Ciencias de Datos (UOC)

1. DESCRIPCIÓN DEL PROYECTO
Este proyecto consta de la obtención de un dataset de videojuegos mediante técnicas de web scraping sobre la plataforma Steam.

Se ha realizado la extracción de aproximadamente 100 videojuegos, incluyendo ciertos atributos relevantes como título, precio, fecha de lanzmaiento, desarrollador, editor, número de reseñas, valoración, géneros, etiquetas y plataformas compatibles.

El dataset generado se utiliza posteriormente para análisis de datos estrictamente académico.

2. ESTRUCTURA DEL PROYECTO
steam_scraper/
│
├── source/
│   ├── main.py
│   ├── get_links.py
│   ├── all_links.py
│   ├── scraping.py
│
├── steam_100_games.csv
├── robots.txt
├── requirements.txt
├── PRACT1_TipoDatos_HueteDiegoCascalesLouis.pdf
├── README.txt

3. TECNOLOGÍAS Y LIBRERÍAS
Este proyecto ha sido desarrollado en Python utilizando las siguientes librerías:
    - requests: para realizar peticiones HTTP.
    - beautifulSoup: para convertir el HTML.
    - pandas: para la manipulación y almacenamiento de los datos.
    - time: para controlar la frecuencia de peticiones.

4. FUNCIONAMIENTO DEL CÓDIGO
El proceso de scraping se divide en dos fases:
    1. Obtención de enlaces: donde se recorren las páginas de búsqueda de Steam para obtener las URLs de videojuegos.
    2. Extracción de datos: ya que se accede a cada URLs individual y se extraen los atributos relevantes del videojuego mediante el análisis del HTML.

5. CONSIDERACIONES ÉTICAS Y LEGALES
Se ha consultado el archivo robots.txt de Steam y se ha verificado que todas las rutas utilizadas no están restringidas.

Además, se han aplicado buenas prácticas de scraping:
    - Limitación del número de videojuegos a 100.
    - Introducción de retardos entre peticiones.
    - Uso de encabezados User-Agent.
    - Implementación de control de errores.
    - Uso exclusivo con fines académicos.

6. INSTRUCCIONES DE USO
Para ejecutar el proyecto...
    1. Instalar las dependencias: pip install -r requirements.txt
    2. Ejecutar el script.
    3. Se genera el dataset.