## **LOGSIP**

Script en **Python** para analizar archivos de texto con direcciones IP.  
Cuenta las apariciones de cada IP, muestra la más activa y genera un reporte en `.txt`.  
Pensado para practicar análisis de logs, manejo de archivos y lógica aplicada a redes.

---

## **Uso**

1. Verificá que tengas **Python 3** instalado.  
2. Colocá tu archivo con registros (por ejemplo `registros_red.txt`) en la misma carpeta que el script.  
3. Ejecutá el programa desde la terminal:

```bash
python logsip.py
```

El script te pedirá:
- el nombre del archivo a analizar,  
- y un número mínimo de conexiones para filtrar (por ejemplo, 2).

---

## **Ejemplo**

Archivo de entrada (`registros_red.txt`):

```
192.168.1.1
192.168.1.2
192.168.1.1
8.8.8.8
192.168.1.1
```

Salida por consola:

```
=== Analizador de registros de red ===
Ingrese el nombre del archivo de registros: registros_red.txt
Ingrese el mínimo de conexiones para filtrar: 2
```

Archivo generado (`reporte_ips.txt`):

```
= Reporte de Conexiones =

Total de IPs únicas: 3

IPs filtradas (>= mínimo):
192.168.1.1: 3

IP más activa: 192.168.1.1 (3 conexiones)
```

---

## **Qué hace**

- Lee archivos `.txt` con direcciones IP (una por línea).  
- Cuenta las repeticiones de cada IP.  
- Identifica la IP más activa.  
- Filtra por cantidad mínima de conexiones.  
- Genera un reporte con los resultados.
