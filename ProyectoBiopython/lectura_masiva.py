from Bio import SeqIO

archivo = "ls_orchid.fasta"

try:
    secuencias = list(SeqIO.parse(archivo, "fasta"))
    print("=== LECTURA DE SECUENCIAS DEL ARCHIVO FASTA ===")
    print(f"Archivo: {archivo}")
    print(f"Número total de secuencias encontradas: {len(secuencias)}\n")

    # 2. Guardar longitudes de cada secuencia en una lista 
    longitudes = []

    for record in secuencias:
        id_seq = record.id
        longitud = len(record.seq)
        longitudes.append(longitud)
        print(f"ID: {id_seq}")
        print(f"Longitud: {longitud} bases\n")

    # --- 3. Calcular estadísticas generales ---
    num_total = len(longitudes)
    if num_total > 0:
        longitud_promedio = sum(longitudes) / num_total
        longitud_maxima = max(longitudes)
        indice_max = longitudes.index(longitud_maxima)
        id_mas_larga = secuencias[indice_max].id
    else:
        longitud_promedio = 0
        longitud_maxima = 0
        id_mas_larga = "N/A"

    # --- 4. Mostrar resumen estadístico ---
    print("=== RESUMEN ESTADÍSTICO ===")
    print(f"Número total de secuencias: {num_total}")
    print(f"Longitud promedio: {longitud_promedio:.2f} bases")
    print(f"Secuencia más larga: {id_mas_larga}")
    print(f"Longitud de la secuencia más larga: {longitud_maxima} bases")
    print("=========================================")

except FileNotFoundError:
    print(f"Error: No se encontró el archivo '{archivo}'.")
    print("Asegúrate de haber ejecutado el script anterior que descarga el archivo FASTA.")
except Exception as e:
    print(f"Ocurrió un error: {e}")