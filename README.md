# logsip

Script en Python para practicar análisis de logs de red. Lee un archivo de texto con una IP por línea, cuenta las repeticiones, identifica la entrada más frecuente y genera un reporte con un mínimo configurable.

## Uso

```bash
python logsip.py
```

Indicá el nombre del archivo y el mínimo de conexiones que querés mostrar. Se genera `reporte_ips.txt` en el directorio actual.

Ejemplo de archivo de prueba:

```text
192.168.1.1
192.168.1.2
192.168.1.1
```

Con un mínimo de 2, la primera IP aparece en el reporte con dos registros. El script cuenta líneas de texto; no valida el formato de la IP.
