# Smart Port Clearance — Demo Script (7 Minutes)

Target: 6:30 actual, 30-second buffer.

---

## Pre-Demo Checklist

- [ ] Worker running: `make start-worker` shows "Discovered 1 workflow(s): port-clearance"
- [ ] Workflow published to Le Chat as assistant
- [ ] All 5 sample documents pre-run through the workflow
- [ ] 2 Judges created in Studio (Extraction Accuracy + Compliance Report Quality)
- [ ] Campaign completed against all 5 execution events
- [ ] Le Chat open in browser, logged in
- [ ] Studio console open in separate tab
- [ ] Sample 1 PDF ready for upload (01_certificate_of_origin.pdf)
- [ ] Backup: pre-recorded screen capture of Le Chat execution ready

---

## [0:00 – 0:45] Opening Context

> "Singapore processes over 37 million containers a year. Every shipment arrives with a stack of documents — Bills of Lading, Certificates of Origin, Phytosanitary Certificates, Dangerous Goods Declarations — each issued by a different country, in a different format, sometimes in a different language."

> "Today, port officers manually review each document: what type is it, is it complete, are there any red flags? This takes hours per vessel. Every hour of delay costs money — for the shipping line, for the importer, for the entire supply chain."

> "We built a Smart Port Clearance system using Mistral AI Studio. Upload any shipping document — scanned, photographed, typed — and get it classified, data extracted, and compliance-checked in seconds. All trade data stays within national infrastructure. Let me show you how."

**Transition**: Open Studio console.

---

## [0:45 – 1:45] Tour Pre-Built Components (Studio Console)

**ACTION**: Navigate to Studio console.

### OCR Model
> "This is Mistral's OCR model — mistral-ocr. 95% accuracy, handles scanned documents with stamps and seals, handwritten annotations, and 11+ languages. It can read a Certificate of Origin from Indonesia just as well as a Bill of Lading from Japan."

### Agents
**ACTION**: Click into Agents panel. Show the two agents.

**Document Classifier** (click into it):
> "This agent classifies the document and extracts structured data — vessel name, IMO number, cargo description, ports, dates. All defined here in the console."

**Compliance Reviewer** (briefly show):
> "This one reviews the extracted data for completeness and flags any issues. It gives a clearance recommendation: Clear, Review, or Hold."

> "One agent identifies and extracts. The other reviews for compliance. The workflow ties them together with OCR."

**Transition**: Navigate to Workflows panel.

---

## [1:45 – 2:15] Workflow Overview (Studio Console)

**ACTION**: Show the workflow in the Workflows panel.

> "Three steps: OCR reads the document regardless of format or language. The classifier extracts structured data. The compliance reviewer checks for issues."

> "Published to Le Chat so any port officer can use it — no coding, no special training."

**Transition**: Switch to Le Chat tab.

---

## [2:15 – 4:15] Live Execution via Le Chat ★ THE WOW MOMENT

**ACTION**: Switch to Le Chat. Show the workflow as an assistant.

> "Any port officer sees this in their chat interface. Upload a document, get a result."

**ACTION**: Upload `01_certificate_of_origin.pdf`.

> "I'm uploading a Certificate of Origin from the Indonesian Chamber of Commerce. This is a scanned document — it has official stamps, signatures, and handwritten reference numbers."

**ACTION**: Watch execution. Narrate as steps progress:

> "First, the OCR model is reading through the scanned text, including the stamps and handwritten annotations..."

> "Now the classifier is identifying this as a Certificate of Origin. It's extracting the vessel name — Pacific Fortune — cargo: crude palm oil, 5,000 metric tons — port of origin: Jakarta..."

> "And the compliance reviewer is checking: are all required fields present? Are the dates valid? Is KADIN a recognized issuing authority?"

**ACTION**: Show the output when complete.

> "Classification: Certificate of Origin. All key fields extracted. Compliance recommendation: Clear — all required fields present, dates valid, issuing authority recognized."

> "From a scanned document with stamps and handwriting to a structured compliance report. What used to take a port officer 15–20 minutes now takes seconds."

**Transition**: Switch to Studio console tab.

---

## [4:15 – 5:15] Observability & Audit Trail (Studio Console)

**ACTION**: Navigate to Explorer / Observability.

> "Full audit trail. Here's what happened behind the scenes."

**ACTION**: Show the execution events — timestamps, OCR step, classifier output, compliance output.

> "Every step is logged — what the OCR extracted, how it was classified, what the compliance decision was. All timestamped."

**ACTION**: Highlight confidence scores.

> "The OCR also returns confidence scores. This Indonesian certificate came in at 96% confidence. The handwritten Vietnamese phytosanitary cert was 91%. If confidence drops below your threshold, you can automatically route to manual review."

> "For trade compliance and customs auditing, this level of traceability is essential."

**Transition**: Navigate to Judges panel.

---

## [5:15 – 6:15] Judges & Quality Evaluation (Studio Console)

**ACTION**: Show the Judges panel — two pre-built Judges.

> "Before deploying this system, we need to know how it performs across different document types and languages."

**ACTION**: Show the two Judges briefly.

> "We created two LLM Judges. One evaluates extraction accuracy — did we get the right document type and fields? The other scores the compliance report — is the recommendation well-reasoned and actionable?"

**ACTION**: Show the completed Campaign results.

> "We ran 5 different shipping documents through the pipeline — from Indonesia, Japan, Vietnam, Korea, and Germany. Different formats, different languages. Then the Judges automatically scored every result."

**ACTION**: Point to the results.

> "Extraction accuracy: accurate across all 5 document types. Compliance report quality: 4 to 5 out of 5."

> "Automated quality assurance across every document format and language. Before this system processes a single real shipment, you know exactly how it performs."

**Transition**: Final wrap-up.

---

## [6:15 – 7:00] Sovereign AI Wrap-Up

> "Let me recap what makes this possible with Mistral."

> "**Data sovereignty**: Trade data, cargo manifests, vessel information — it all stays within your national infrastructure. Mistral can be deployed fully on-premise."

> "**Multi-format, multilingual OCR**: Scanned stamps, handwritten forms, typed documents, 11+ languages — one pipeline handles everything."

> "**Full audit trail**: Every extraction, every classification, every compliance decision is logged. Customs and trade compliance built in."

> "**Automated quality assurance**: LLM Judges evaluate system performance before deployment."

> "**And the port officer triggers all of this from a simple chat interface.**"

> "Faster clearance. Fewer bottlenecks. Sovereign AI for critical infrastructure."

---

## Fallback Plans

| Scenario | Action |
|---|---|
| Le Chat upload hangs | Switch to pre-recorded screen capture |
| Worker disconnects | Restart in second terminal: `make start-worker` |
| OCR returns low confidence | "This demonstrates the confidence scoring — the system would flag this for manual review" |
| Wrong classification | "This is exactly why we use Judges to evaluate quality before production deployment" |
| Running over time | Skip detailed Observability walkthrough, jump to Judges at 5:00 |
