# Analizador de registros de red para identificar IPs más activas, este script lee un archivo de registros,
# cuenta las conexiones por IP, filtra según un minimo y genera un reporte. by : c4feina en 2/100daysofcode

import os

def leer_logs(nombre_archivo):
    """Lee un archivo de registros y devuelve una lista de IPs."""
    if not os.path.exists(nombre_archivo):
        print(f"[!] El archivo '{nombre_archivo}' no existe.")
        return []
    with open(nombre_archivo, 'r') as archivo:
        entradas = archivo.readlines()
    ips = [linea.strip() for linea in entradas if linea.strip()]
    return ips


def contar_ips(ips):
    """Cuenta cuántas veces aparece cada dirección IP."""
    conteo_ips = {}
    for ip in ips:
        conteo_ips[ip] = conteo_ips.get(ip, 0) + 1
    return conteo_ips


def ip_mas_activa(conteo_ips):
    """Devuelve la IP más activa (la que aparece más veces)."""
    if not conteo_ips:
        return None
    return max(conteo_ips, key=conteo_ips.get)


def filtrar_por_conexiones(conteo_ips, minimo):
    """Devuelve las IPs que superan o igualan el mínimo de conexiones."""
    return {ip: conteo for ip, conteo in conteo_ips.items() if conteo >= minimo}


def generar_el_reporte(conteo_ips, filtradas, ip_top, nombre_reporte):
    """Genera un reporte con los resultados del análisis."""
    with open(nombre_reporte, 'w') as salida:
        salida.write("= Reporte de Conexiones =\n\n")
        salida.write(f"Total de IPs únicas: {len(conteo_ips)}\n\n")
        salida.write("IPs filtradas (>= mínimo):\n")
        if filtradas:
            for ip, conteo in filtradas.items():
                salida.write(f"{ip}: {conteo}\n")
        else:
            salida.write("No se encontraron IPs que cumplan el criterio.\n")
        salida.write("\n")
        if ip_top:
            salida.write(f"IP más activa: {ip_top} ({conteo_ips[ip_top]} conexiones)\n")
        else:
            salida.write("No se pudo determinar la IP más activa.\n")


if __name__ == "__main__":
    print("=== Analizador de registros de red ===")
    nombre_archivo = input("Ingrese el nombre del archivo de registros (por ejemplo, registros_red.txt): ").strip()
    minimo = int(input("Ingrese el mínimo de conexiones para filtrar (ej: 5): ").strip())

    logs = leer_logs(nombre_archivo)
    if not logs:
        print("No se encontraron registros. Finalizando.")
        exit()

    conteo = contar_ips(logs)
    ip_top = ip_mas_activa(conteo)
    filtradas = filtrar_por_conexiones(conteo, minimo)

    print("\n--- Resumen ---")
    print(f"Total de IPs únicas: {len(conteo)}")
    print(f"IP más activa: {ip_top} ({conteo[ip_top]} conexiones)")
    print(f"IPs que superan el mínimo: {len(filtradas)}")

    generar_el_reporte(conteo, filtradas, ip_top, "reporte_ips.txt")

    print("\nAnálisis completado. Reporte generado en 'reporte_ips.txt'.")
