"""Trigger the port clearance workflow from the command line."""
# ruff: noqa: E402

import argparse
import asyncio
import os

from dotenv import load_dotenv

load_dotenv(override=True)

from mistralai.client.sdk import Mistral
from mistralai.workflows.client import get_mistral_client


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Trigger the port clearance workflow for a shipping document.",
    )
    parser.add_argument(
        "--document",
        required=True,
        help="Path to the shipping document (PDF, image, or DOCX)",
    )
    return parser.parse_args()


async def upload_and_get_url(api_key: str, path: str) -> str:
    """Upload a file to Mistral and return a signed URL."""
    client = Mistral(api_key=api_key)
    with open(path, "rb") as f:
        upload_resp = await client.files.upload_async(
            file={"file_name": os.path.basename(path), "content": f.read()},
            purpose="ocr",
        )
    signed = await client.files.get_signed_url_async(file_id=upload_resp.id)
    return signed.url


async def main() -> None:
    args = parse_args()

    api_key = os.environ.get("MISTRAL_API_KEY", "")
    if not api_key:
        print("Error: MISTRAL_API_KEY is not set. Check your .env file.")
        raise SystemExit(1)

    if not os.path.exists(args.document):
        print(f"Error: File not found: {args.document}")
        raise SystemExit(1)

    print(f"Uploading document: {args.document}")
    document_url = await upload_and_get_url(api_key, args.document)
    print(f"Uploaded. URL obtained.")

    client = get_mistral_client(
        api_key=api_key,
        server_url=os.environ.get("SERVER_URL", "https://api.mistral.ai"),
    )

    print("Processing document...")
    print("This may take a minute...\n")

    result = await client.workflows.execute_workflow_and_wait_async(
        workflow_identifier="port-clearance",
        input={"message": "Process this document", "attachement_urls": [document_url]},
        deployment_name=os.environ.get("DEPLOYMENT_NAME", "default"),
    )

    print(result)


if __name__ == "__main__":
    asyncio.run(main())
