import urllib.request

# --- 1. Descargar el archivo FASTA  ---
url = "https://github.com/biopython/biopython/raw/master/Doc/examples/ls_orchid.fasta"

urllib.request.urlretrieve(url, "ls_orchid.fasta")
print(" Archivo descargado correctamente como ls_orchid.fasta")

# --- 2. Leer el contenido del archivo ---
with open("ls_orchid.fasta", "r") as archivo:
    contenido = archivo.read()

print("\nPrimeros 500 caracteres del archivo:")
print(contenido[:500])  

# --- 3. Escoger una secuencia manualmente ---

secuencias = """CGTAACAAGGTTTCCGTAGGTGAACCTGCGGAAGGATCATTGTTGAGACAACAGAATATATGATCGAGTG
AATCTGGAGGACCTGTGGTAACTCAGCTCGTCGTGGCACTGCTTTTGTCGTGACCCTGCTTTGTTGTTGG
GCCTCCTCAAGAGCTTTCATGGCAGGTTTGAACTTTAGTACGGTGCAGTTTGCGCCAAGTCATATAAAGC
ATCACTGATGAATGACATTATTGTCAGAAAAAATCAGAGGGGCAGTATGCTACTGAGCATGCCAGTGAAT
TTTTATGACTCTCGCAACGGATATCTTGGCTCTAACATCGATGAAGAACGCAGCTAAATGCGATAAGTGG
TGTGAATTGCAGAATCCCGTGAACCATCGAGTCTTTGAACGCAAGTTGCGCTCGAGGCCATCAGGCTAAG
GGCACGCCTGCCTGGGCGTCGTGTGTTGCGTCTCTCCTACCAATGCTTGCTTGGCATATCGCTAAGCTGG
CATTATACGGATGTGAATGATTGGCCCCTTGTGCCTAGGTGCGGTGGGTCTAAGGATTGTTGCTTTGATG
GGTAGGAATGTGGCACGAGGTGGAGAATGCTAACAGTCATAAGGCTGCTATTTGAATCCCCCATGTTGTT
GTATTTTTTCGAACCTACACAAGAACCTAATTGAACCCCAATGGAGCTAAAATAACCATTGGGCAGTTGA
TTTCCATTCAGATGCGACCCCAGGTCAGGCGGGGCCACCCGCTGAGTTGAGGC"""

secuencia = secuencias.replace("\n", "").replace(" ", "")


# --- 4. funciones para analizar la secuencia ---
def longitud(secuencia):
    return len(secuencia)

def contar_bases(secuencia):
    bases = {
        "A": secuencia.count("A"),
        "T": secuencia.count("T"),
        "C": secuencia.count("C"),
        "G": secuencia.count("G")
    }
    return bases

def porcentaje_gc(secuencia):
    g = secuencia.count("G")
    c = secuencia.count("C")
    total = len(secuencia)
    return (g + c) / total * 100

# --- 5. Mostrar resultados ---

print(f" Longitud total de la secuencia: {longitud(secuencia)} bases")
bases = contar_bases(secuencia)
print(" Conteo de bases:")
print(f"   A: {bases['A']}   T: {bases['T']}   C: {bases['C']}   G: {bases['G']}")
print(f" Porcentaje GC: {porcentaje_gc(secuencia):.2f}%")


