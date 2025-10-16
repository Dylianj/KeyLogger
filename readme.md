Descripción

Este es un script básico en Python que registra las teclas presionadas por el usuario y las guarda en un archivo de texto (textito.txt) ubicado en el escritorio del usuario. El registro termina cuando el usuario presiona la tecla *.


¿Cómo funciona?

Se usa la librería keyboard para capturar eventos de teclado.

Cada tecla presionada se almacena en una lista.

Al presionar *, el programa:

Finaliza la captura de teclas.

Une todas las teclas registradas en una sola cadena.

Escribe el resultado en un archivo de texto (textito.txt) en el escritorio.

También imprime en consola la lista de teclas capturadas.

Requisitos

Python 3.x

Librería keyboard (puedes instalarla con pip install keyboard)

Sistema operativo que permita el uso del módulo keyboard (requiere permisos de administrador en algunos sistemas)

Cómo ejecutar

Guarda el código en un archivo, por ejemplo keylogger.py.

Ejecuta el script con permisos de administrador:

python keylogger.py


Empieza a escribir. El texto se guardará en una lista.

Presiona * para detener el registro.

Revisa el archivo textito.txt en el escritorio del usuario.

Notas adicionales

El archivo de salida se guarda en:
C:\Users\usuario\Desktop\textito.txt
Asegúrate de cambiar la ruta si tu nombre de usuario es distinto.

Este script no distingue entre mayúsculas/minúsculas ni teclas especiales más allá de enter, space y *.