# GeneScope - DNA Sequence Analyser

# 1. Accept DNA sequence
dna = input("Enter DNA sequence: ")
dna = "".join(dna.upper().split())

# 2. Validate DNA sequence
if not dna or any(base not in "ATGC" for base in dna):
    print("Invalid DNA sequence!")
    exit()

# 3. Calculate sequence length
length = len(dna)

# 4. Count nucleotides
a = dna.count("A")
t = dna.count("T")
g = dna.count("G")
c = dna.count("C")

# 5. Calculate GC and AT content
gc = (g + c) / length * 100
at = (a + t) / length * 100

# 6. Generate complementary DNA
base_pair = {
    "A": "T",
    "T": "A",
    "G": "C",
    "C": "G"
}

complement = "".join(base_pair[base] for base in dna)

# 7. Generate reverse complement
reverse_complement = complement[::-1]

# 8. RNA transcription (coding strand)
rna = dna.replace("T", "U")

# 9. Display results
print("\n===== GENESCOPE ANALYSIS =====")

print("DNA sequence:", dna)
print("Sequence length:", length, "bp")

print("\nNucleotide Composition")
print("Adenine:", a)
print("Thymine:", t)
print("Guanine:", g)
print("Cytosine:", c)

print("\nGC content:", round(gc, 2), "%")
print("AT content:", round(at, 2), "%")

print("\nComplementary DNA:", complement)
print("Reverse complement:", reverse_complement)
print("RNA sequence:", rna)

print("\n===== ANALYSIS COMPLETE =====")