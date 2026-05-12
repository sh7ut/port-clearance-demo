"""Smart Port Clearance workflow — OCR, classification, and compliance review."""

import json
import re
from typing import List

import mistralai.workflows as workflows
import mistralai.workflows.plugins.mistralai as workflows_mistralai
from mistralai.client.models.filechunk import FileChunk
from mistralai.client.models.ocrrequest import OCRRequest
from pydantic import BaseModel

# Persistent agent IDs (created in Mistral AI Studio)
CLASSIFIER_AGENT_ID = "ag_019e16a16aa8738caf9f3b75c5961a77"
COMPLIANCE_AGENT_ID = "ag_019e16a16c6376be91d9bb6e674ce92c"


class _DownloadAndUploadParams(BaseModel):
    url: str


class _DownloadAndUploadResult(BaseModel):
    file_id: str


@workflows.activity(name="download-and-upload")
async def _download_and_upload(params: _DownloadAndUploadParams) -> _DownloadAndUploadResult:
    """Download a file from a URL and upload it to Mistral Files API."""
    import os
    import httpx
    from mistralai.client.sdk import Mistral

    async with httpx.AsyncClient() as http:
        resp = await http.get(params.url, follow_redirects=True)
        resp.raise_for_status()
        content = resp.content

    content_type = resp.headers.get("content-type", "application/octet-stream")
    ext = {"application/pdf": ".pdf", "image/jpeg": ".jpg", "image/png": ".png"}.get(
        content_type.split(";")[0], ".bin"
    )
    file_name = f"document{ext}"

    client = Mistral(api_key=os.environ["MISTRAL_API_KEY"])
    upload_resp = await client.files.upload_async(
        file={"file_name": file_name, "content": content},
        purpose="ocr",
    )
    return _DownloadAndUploadResult(file_id=upload_resp.id)


def _collect_text(outputs: list) -> str:
    return "\n".join(
        output.text for output in outputs if hasattr(output, "text")
    )


def _strip_markdown_fences(text: str) -> str:
    """Remove wrapping ```markdown ... ``` fences if present."""
    text = text.strip()
    match = re.match(r"^```(?:markdown)?\s*\n(.*?)```\s*$", text, re.DOTALL)
    if match:
        return match.group(1).strip()
    return text


def _extract_json(text: str) -> dict:
    """Extract a JSON object from agent output, stripping markdown fences if present."""
    text = text.strip()
    match = re.search(r"```(?:json)?\s*(\{.*?\})\s*```", text, re.DOTALL)
    if match:
        text = match.group(1)
    else:
        match = re.search(r"\{.*\}", text, re.DOTALL)
        if match:
            text = match.group(0)
    return json.loads(text)


@workflows.workflow.define(
    name="port-clearance",
    workflow_display_name="Smart Port Clearance",
    workflow_description=(
        "Process shipping documents: OCR extraction, classification, "
        "data extraction, and compliance review."
    ),
)
class PortClearanceWorkflow(workflows.InteractiveWorkflow):
    @workflows.workflow.entrypoint
    async def run(
        self, message: str = "", attachement_urls: List[str] | None = None
    ) -> workflows_mistralai.ChatAssistantWorkflowOutput:
        if not attachement_urls:
            return workflows_mistralai.ChatAssistantWorkflowOutput(
                content=[workflows_mistralai.TextOutput(
                    text="Please upload a shipping document (PDF, image, or DOCX) to process."
                )]
            )

        document_url = attachement_urls[0]

        # Step 1 — OCR: extract text from the document
        async with workflows.task_from(
            state=workflows_mistralai.ChatAssistantWorkingTask(
                title="Reading document with OCR", content=""
            )
        ) as task:
            # Download from URL and re-upload to Mistral Files API
            upload_result = await _download_and_upload(
                _DownloadAndUploadParams(url=document_url)
            )
            ocr_response = await workflows_mistralai.mistralai_ocr(
                OCRRequest(
                    model="mistral-ocr-latest",
                    document=FileChunk(file_id=upload_result.file_id),
                    confidence_scores_granularity="page",
                )
            )

            pages_text = []
            confidence_scores = []
            for page in ocr_response.pages:
                pages_text.append(page.markdown)
                if page.confidence_scores:
                    confidence_scores.append(
                        page.confidence_scores.average_page_confidence_score
                    )

            ocr_text = "\n\n---\n\n".join(pages_text)
            page_count = len(ocr_response.pages)
            avg_confidence = (
                sum(confidence_scores) / len(confidence_scores)
                if confidence_scores
                else None
            )
            confidence_str = (
                f"{avg_confidence:.1%}" if avg_confidence else "N/A"
            )
            await task.update_state(
                updates={
                    "title": "OCR complete",
                    "content": f"{page_count} page(s) processed, {confidence_str} confidence",
                }
            )

        # Step 2 — Classification & data extraction
        async with workflows.task_from(
            state=workflows_mistralai.ChatAssistantWorkingTask(
                title="Classifying document and extracting data", content=""
            )
        ) as task:
            classifier_agent = workflows_mistralai.Agent(
                id=CLASSIFIER_AGENT_ID,
                model="mistral-large-latest",
                name="Document Classifier",
            )
            classifier_outputs = await workflows_mistralai.Runner.run(
                agent=classifier_agent,
                inputs=(
                    f"Classify and extract data from this shipping document:\n\n"
                    f"{ocr_text}"
                ),
                session=workflows_mistralai.RemoteSession(),
            )
            classification = _extract_json(_collect_text(classifier_outputs))

            doc_type = classification.get("document_type", "unknown").replace("_", " ").title()
            vessel = classification.get("vessel_name", "Unknown")
            await task.update_state(
                updates={
                    "title": "Classification complete",
                    "content": f"{doc_type} — Vessel: {vessel}",
                }
            )

        # Step 3 — Compliance review
        async with workflows.task_from(
            state=workflows_mistralai.ChatAssistantWorkingTask(
                title="Running compliance review", content=""
            )
        ) as task:
            compliance_agent = workflows_mistralai.Agent(
                id=COMPLIANCE_AGENT_ID,
                model="mistral-large-latest",
                name="Compliance Reviewer",
            )
            compliance_prompt = (
                f"Review this shipping document for compliance.\n\n"
                f"Document type: {classification.get('document_type', 'unknown')}\n"
                f"Extracted data:\n{json.dumps(classification, indent=2)}\n\n"
                f"Original OCR text:\n{ocr_text}"
            )
            compliance_outputs = await workflows_mistralai.Runner.run(
                agent=compliance_agent,
                inputs=compliance_prompt,
                session=workflows_mistralai.RemoteSession(),
            )
            compliance_report = _strip_markdown_fences(_collect_text(compliance_outputs))
            await task.update_state(
                updates={
                    "title": "Compliance review complete",
                    "content": "",
                }
            )

        # Build human-readable output (no JSON)
        doc_type = classification.get("document_type", "unknown").replace("_", " ").title()
        fields = [
            ("Document Type", doc_type),
            ("Vessel", classification.get("vessel_name")),
            ("IMO Number", classification.get("imo_number")),
            ("Port of Origin", classification.get("port_of_origin")),
            ("Port of Destination", classification.get("port_of_destination")),
            ("Cargo", classification.get("cargo_description")),
            ("Shipper", classification.get("shipper")),
            ("Consignee", classification.get("consignee")),
            ("Issue Date", classification.get("issue_date")),
            ("Expiry Date", classification.get("expiry_date")),
            ("Reference Number", classification.get("reference_number")),
            ("Issuing Authority", classification.get("issuing_authority")),
            ("Country of Origin", classification.get("country_of_origin")),
            ("Quantities", classification.get("key_quantities")),
        ]
        extraction_lines = "\n".join(
            f"- **{label}:** {value}" for label, value in fields if value
        )

        result = (
            f"## Document Processing Summary\n"
            f"- **Pages processed:** {page_count}\n"
            f"- **OCR confidence:** {confidence_str}\n\n"
            f"## Extracted Information\n"
            f"{extraction_lines}\n\n"
            f"## Compliance Report\n"
            f"{compliance_report}"
        )

        await workflows_mistralai.send_assistant_message(result)

        return workflows_mistralai.ChatAssistantWorkflowOutput(
            content=[workflows_mistralai.TextOutput(text=result)]
        )
