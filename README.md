# DNA-Sequence-Analyser
# 🧬 GeneScope — DNA Sequence Analyser

An interactive bioinformatics application developed
using Python, Biopython and Streamlit.

## Objective

To analyse biological sequences and visualise
their molecular characteristics using computational
biology tools.

## Features

- DNA sequence validation
- Nucleotide frequency analysis
- GC and AT content calculation
- Interactive bar charts and pie charts
- Complementary DNA and reverse complement
- RNA transcription
- Reading-frame protein translation
- FASTA file upload
- Downloadable analysis reports

## Technologies Used

- Python
- Biopython
- Streamlit
- Pandas
- Matplotlib
- NCBI

## Real Biological Data Analysis

The application was tested using the human
hemoglobin subunit beta (HBB) reference transcript.

- Organism: Homo sapiens
- NCBI Accession: NM_000518.5
- Sequence length: 628 nucleotides

| Parameter | Result |
|---|---:|
| Adenine | 139 |
| Thymine | 167 |
| Guanine | 165 |
| Cytosine | 157 |
| GC Content | 51.27% |
| AT Content | 48.73% |

## Installation

```bash
python3 -m pip install -r requirements.txt
```

## Run the Application

```bash
python3 -m streamlit run app.py
```

## Limitations

- Supports standard DNA bases A, T, G and C.
- Supports single-record FASTA files.
- Reading-frame translation does not automatically
  identify the correct biological coding sequence.
- Intended for educational and exploratory analysis,
  not clinical diagnosis.

## Data Source
 NCBI RefSeq: [Human HBB Gene](https://www.ncbi.nlm.nih.gov/nuccore/NM_000518.5)



## Development

Developed as a beginner biotechnology and
bioinformatics learning project with AI-assisted coding.

## License

MIT License

## Live Application

Try GeneScope online:

[Launch GeneScope](https://genescope-minx.streamlit.app)