# Smart Port Clearance

Automated maritime document processing powered by [Mistral AI Studio](https://console.mistral.ai). Upload any shipping document — scanned PDFs, photographs, typed forms — and get it classified, data extracted, and compliance-checked in seconds.

## Overview

Major ports process tens of millions of containers a year. Every shipment arrives with a stack of documents — Bills of Lading, Certificates of Origin, Phytosanitary Certificates, Dangerous Goods Declarations — each issued by a different country, in a different format, sometimes in a different language.

This project automates the document intake pipeline using a three-step multi-agent workflow:

1. **OCR Processing** — Mistral OCR (`mistral-ocr-latest`) extracts text from any format and language with confidence scores
2. **Document Classification** — An AI agent identifies the document type and extracts structured fields (vessel name, IMO number, cargo, ports, dates, etc.)
3. **Compliance Review** — A second AI agent checks completeness, validates dates and authorities, flags risks, and issues a clearance recommendation (CLEAR / REVIEW / HOLD)

## Architecture

```
Upload document (PDF, image, DOCX)
        |
        v
  [OCR Processing]  ──>  Text + confidence scores
        |
        v
  [Document Classifier Agent]  ──>  Document type + extracted fields
        |
        v
  [Compliance Reviewer Agent]  ──>  Compliance report + recommendation
        |
        v
  Human-readable report in Le Chat
```

## Setup

### Prerequisites

- Python 3.12+
- [uv](https://docs.astral.sh/uv/) package manager
- Mistral AI API key (Enterprise tier)

### Installation

```bash
# Install dependencies
make installdeps

# Configure environment
cp .env.example .env
# Edit .env with your MISTRAL_API_KEY
```

### Running

```bash
# Start the workflow worker
make start-worker

# In another terminal, process a document
make execute document="data/samples/01_certificate_of_origin.pdf"
```

## Sample Documents

Five sample shipping documents are included for testing and demo purposes:

| # | File | Format | Origin | Document Type |
|---|------|--------|--------|---------------|
| 1 | `01_certificate_of_origin.pdf` | PDF (scanned, stamps) | Indonesia | Certificate of Origin |
| 2 | `02_bill_of_lading.pdf` | PDF | Japan | Bill of Lading |
| 3 | `03_phytosanitary_cert.jpg` | Image (scan) | Vietnam | Phytosanitary Certificate |
| 4 | `04_dangerous_goods_decl.pdf` | PDF (form) | South Korea | Dangerous Goods Declaration |
| 5 | `05_commercial_invoice.docx` | DOCX | Germany | Commercial Invoice |

## Project Structure

```
.
├── Makefile                          # installdeps, start-worker, execute
├── pyproject.toml                    # Dependencies
├── data/
│   ├── samples/                     # 5 sample shipping documents
│   └── generate_samples.py          # Script to regenerate samples
├── docs/
│   └── DEMO_SCRIPT.md               # 7-minute demo narration script
└── src/
    ├── dev_worker.py                 # Worker with file-watch auto-reload
    ├── discover.py                   # Auto-discovers workflow classes
    └── workflows/
        ├── port_clearance.py         # Core workflow (OCR + 2 agents)
        └── start.py                  # CLI trigger script
```

## Mistral AI Studio Components

This project uses the following Studio features:

- **OCR Model** (`mistral-ocr-latest`) — Multi-format, multilingual document reading
- **Agents** — Document Classifier and Compliance Reviewer, created and visible in the Studio console
- **Workflows** — Durable multi-step orchestration, published to Le Chat as an assistant
- **Judges** — Extraction Accuracy (classification) and Compliance Report Quality (regression 1-5)
- **Campaigns** — Automated quality evaluation across all sample documents
- **Explorer** — Full observability with timestamped execution events and confidence scores

## Le Chat Integration

The workflow is published to Le Chat as an assistant. Port officers can upload documents directly in the chat interface — no coding or special training required. The workflow shows live progress steps and returns a formatted compliance report.

## License

Internal demo project.

---

Shun Utsui