from Bio import SeqIO
import matplotlib.pyplot as plt
# --- 1. Leer secuencias del archivo FASTA ---
archivo = "ls_orchid.fasta"
secuencias = list(SeqIO.parse(archivo, "fasta"))
# --- 2. Obtener IDs y longitudes ---
ids = [record.id for record in secuencias]
longitudes = [len(record.seq) for record in secuencias]

# --- 3. Gráfico de barras: longitudes de las primeras 10 secuencias ---
plt.figure(figsize=(10, 6))
plt.bar(ids[:10], longitudes[:10], color='skyblue', edgecolor='black')
plt.xticks(rotation=90)
plt.ylabel("Longitud (bases)")
plt.title("Longitud de las primeras 10 secuencias del archivo ls_orchid.fasta")
plt.tight_layout()
plt.savefig("grafico_longitudes.png", dpi=300)
plt.show()
print(" Gráfico de barras guardado como 'grafico_longitudes.png'")

# --- 4. Gráfico de pastel (bases A, T, C, G) de la primera secuencia ---
primera_seq = str(secuencias[0].seq).upper()
conteo_bases = {
    "A": primera_seq.count("A"),
    "T": primera_seq.count("T"),
    "C": primera_seq.count("C"),
    "G": primera_seq.count("G")
}
plt.figure(figsize=(6, 6))

plt.pie(
    conteo_bases.values(),
    labels=conteo_bases.keys(),
    autopct='%1.1f%%',
    colors=["gold", "lightcoral", "lightskyblue", "yellowgreen"],
    startangle=90
)
plt.title(f"Proporción de bases (A, T, C, G)\nSecuencia: {secuencias[0].id}")
plt.savefig("grafico_bases.png", dpi=300)
plt.show()
print(" Gráfico de pastel guardado como 'grafico_bases.png'")
