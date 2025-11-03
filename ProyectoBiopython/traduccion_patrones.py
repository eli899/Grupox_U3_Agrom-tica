from Bio.Seq import Seq

#  1. SECUENCIA DE ADN 
secuencia_dna = Seq("""CGTAACAAGGTTTCCGTAGGTGAACCTGCGGAAGGATCATTGTTGAGACAACAGAATATATGATCGAGTG
AATCTGGAGGACCTGTGGTAACTCAGCTCGTCGTGGCACTGCTTTTGTCGTGACCCTGCTTTGTTGTTGG
GCCTCCTCAAGAGCTTTCATGGCAGGTTTGAACTTTAGTACGGTGCAGTTTGCGCCAAGTCATATAAAGC
ATCACTGATGAATGACATTATTGTCAGAAAAAATCAGAGGGGCAGTATGCTACTGAGCATGCCAGTGAAT
TTTTATGACTCTCGCAACGGATATCTTGGCTCTAACATCGATGAAGAACGCAGCTAAATGCGATAAGTGG
TGTGAATTGCAGAATCCCGTGAACCATCGAGTCTTTGAACGCAAGTTGCGCTCGAGGCCATCAGGCTAAG
GGCACGCCTGCCTGGGCGTCGTGTGTTGCGTCTCTCCTACCAATGCTTGCTTGGCATATCGCTAAGCTGG
CATTATACGGATGTGAATGATTGGCCCCTTGTGCCTAGGTGCGGTGGGTCTAAGGATTGTTGCTTTGATG
GGTAGGAATGTGGCACGAGGTGGAGAATGCTAACAGTCATAAGGCTGCTATTTGAATCCCCCATGTTGTT
GTATTTTTTCGAACCTACACAAGAACCTAATTGAACCCCAATGGAGCTAAAATAACCATTGGGCAGTTGA
TTTCCATTCAGATGCGACCCCAGGTCAGGCGGGGCCACCCGCTGAGTTGAGGC""".replace("\n", ""))

# 2. TRADUCCIÓN A PROTEÍNA 
proteina = secuencia_dna.translate(to_stop=False)
print("=== TRADUCCIÓN DE ADN A PROTEÍNA ===")
print(f"Longitud del ADN: {len(secuencia_dna)} bases")
print(f"Secuencia traducida :\n{proteina}")


# 3. BÚSQUEDA DE MOTIVOS 
motivos = ["ATG", "GCGG", "TTG"]
print("=== BÚSQUEDA DE MOTIVOS ===")
for motivo in motivos:
    posiciones = []
    start = 0
    while True:
        pos = secuencia_dna.find(motivo, start)
        if pos == -1:
            break
        posiciones.append(pos)
        start = pos + 1
    if posiciones:
        print(f"Motivo '{motivo}' encontrado en posiciones: {posiciones}")
    else:
        print(f"Motivo '{motivo}' no encontrado")
print()

# 4. GUARDAR RESULTADOS EN .TXT 
with open("resultados_biopython.txt", "w",encoding="utf-8") as archivo:
    archivo.write("=== RESULTADOS DEL ANÁLISIS ===\n")
    archivo.write(f"Longitud de la secuencia: {len(secuencia_dna)} bases\n")
    archivo.write(f"Proteína traducida :\n{proteina}\n\n")

    archivo.write("=== Búsqueda de motivos ===\n")
    for motivo in motivos:
        posiciones = []
        start = 0
        while True:
            pos = secuencia_dna.find(motivo, start)
            if pos == -1:
                break
            posiciones.append(pos)
            start = pos + 1
        if posiciones:
            archivo.write(f"Motivo '{motivo}' encontrado en posiciones: {posiciones}\n")
        else:
            archivo.write(f"Motivo '{motivo}' no encontrado\n")

print("Análisis completado.")
