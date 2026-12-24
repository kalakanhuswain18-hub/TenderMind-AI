
import pymupdf
from pathlib import Path


# Project directory
BASE_DIR = Path(__file__).resolve().parents[2]

# Input and output directories
INPUT_DIR = BASE_DIR / "data" / "raw"
OUTPUT_DIR = BASE_DIR / "data" / "processed"


def extract_pdf_text(pdf_filename: str):

    pdf_path = INPUT_DIR / pdf_filename

    # Check whether PDF exists
    if not pdf_path.exists():
        raise FileNotFoundError(
            f"PDF not found: {pdf_path}"
        )

    if pdf_path.suffix.lower() != ".pdf":
        raise ValueError("Only PDF files are supported.")

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    extracted_pages = []

    # Open PDF
    with pymupdf.open(pdf_path) as document:

        total_pages = len(document)

        print(f"Total Pages: {total_pages}")

        # Extract text page by page
        for page_number, page in enumerate(
            document, start=1
        ):

            page_text = page.get_text("text")

            extracted_pages.append(
                f"\n--- PAGE {page_number} ---\n"
                f"{page_text}"
            )

            print(f"Processed Page: {page_number}")

    # Combine extracted text
    full_text = "\n".join(extracted_pages)

    # Save extracted text
    output_path = (
        OUTPUT_DIR /
        f"{pdf_path.stem}_extracted.txt"
    )

    output_path.write_text(
        full_text,
        encoding="utf-8"
    )

    if not full_text.strip():
        print("Warning: No selectable text found.")
        print("This PDF may require OCR.")

    print("\nExtraction Completed!")
    print(f"Output saved at: {output_path}")

    return full_text


if __name__ == "__main__":

    text = extract_pdf_text("tender.pdf")

    print("\nExtracted Text Preview:")
    print(text[:1000])
