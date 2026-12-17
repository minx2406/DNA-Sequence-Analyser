import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from Bio.Seq import Seq
from Bio import SeqIO
from io import StringIO

# Page configuration
st.set_page_config(
    page_title="GeneScope",
    page_icon="🧬",
    layout="wide"
)

# Website heading
st.title("🧬 GeneScope")
st.subheader("DNA Sequence Analysis Platform")

st.write(
    "Analyse DNA composition, GC content, "
    "RNA transcription and protein translation."
)

# Input method
method = st.radio(
    "Select input method",
    ["Enter DNA manually", "Upload FASTA file"]
)

dna = ""

if method == "Enter DNA manually":
    dna = st.text_area(
        "Enter DNA sequence",
        height=150
    )

else:
    uploaded_file = st.file_uploader(
        "Upload FASTA file",
        type=["fasta", "fa", "fna"]
    )

    if uploaded_file is not None:
        content = uploaded_file.getvalue().decode("utf-8")

        try:
            record = SeqIO.read(StringIO(content), "fasta")
            dna = str(record.seq)
            st.write("Sequence ID:", record.id)
        except ValueError:
            st.error("Upload a FASTA file with exactly one sequence.")

# Clean DNA sequence
dna = "".join(dna.upper().split())

if dna:

    # Sequence validation
    if any(base not in "ATGC" for base in dna):
        st.error("Invalid sequence. Use A, T, G and C only.")

    else:
        st.success("Valid DNA sequence")

        # Nucleotide analysis
        length = len(dna)

        counts = {
            "A": dna.count("A"),
            "T": dna.count("T"),
            "G": dna.count("G"),
            "C": dna.count("C")
        }

        gc = (counts["G"] + counts["C"]) / length * 100
        at = (counts["A"] + counts["T"]) / length * 100

        # Dashboard metrics
        st.header("Sequence Overview")

        col1, col2, col3 = st.columns(3)

        col1.metric("Sequence Length", f"{length} bp")
        col2.metric("GC Content", f"{gc:.2f}%")
        col3.metric("AT Content", f"{at:.2f}%")

        # Nucleotide table
        st.header("Nucleotide Composition")

        df = pd.DataFrame({
            "Nucleotide": list(counts.keys()),
            "Count": list(counts.values())
        })

        col4, col5 = st.columns(2)

        with col4:
            st.dataframe(df)

            st.bar_chart(
                df.set_index("Nucleotide")
            )

        with col5:
            fig, ax = plt.subplots()

            ax.pie(
                counts.values(),
                labels=counts.keys(),
                autopct="%1.1f%%",
                colors=[
                    "#2ecc71",
                    "#3498db",
                    "#f1c40f",
                    "#9b59b6"
                ]
            )

            ax.set_title("DNA Composition")
            st.pyplot(fig)
            plt.close(fig)

        # Biopython sequence analysis
        sequence = Seq(dna)

        complement = str(sequence.complement())
        reverse = str(sequence.reverse_complement())
        rna = str(sequence.transcribe())

        st.header("Molecular Sequence Analysis")

        st.write("Complementary DNA (3' to 5')")
        st.code(complement)

        st.write("Reverse Complement (5' to 3')")
        st.code(reverse)

        st.write("RNA Transcription (coding strand)")
        st.code(rna)

        # Protein translation
        st.header("Protein Translation")

        frame = st.selectbox(
            "Select forward reading frame",
            [1, 2, 3]
        )

        coding = sequence[frame - 1:]
        coding = coding[:len(coding) // 3 * 3]

        protein = str(coding.translate())

        st.code(protein)
        st.caption("* represents a stop codon.")

        # Downloadable report
        report = f"""
GeneScope DNA Analysis Report

DNA Sequence: {dna}
Sequence Length: {length} bp

Adenine: {counts['A']}
Thymine: {counts['T']}
Guanine: {counts['G']}
Cytosine: {counts['C']}

GC Content: {gc:.2f}%
AT Content: {at:.2f}%

Complementary DNA: {complement}
Reverse Complement: {reverse}
RNA Sequence: {rna}
Reading Frame: {frame}
Protein Sequence: {protein}
"""

        st.download_button(
            "Download Analysis Report",
            data=report,
            file_name="GeneScope_Report.txt",
            mime="text/plain"
        )

st.divider()
st.caption(
    "GeneScope | Educational Bioinformatics Tool | Version 1.0"
)