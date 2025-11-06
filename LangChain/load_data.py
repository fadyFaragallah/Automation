import os
from docling.document_converter import DocumentConverter
from docling.datamodel.base_models import ConversionStatus

def read_with_docling(file_path):
    converter = DocumentConverter()
    result = converter.convert(file_path)

    if result.status == ConversionStatus.SUCCESS:
        return result.document.export_to_html()
    else:
        raise RuntimeError(f"Docling failed to convert file: {result.status}")

def read_txt(file_path):
    """Read plain text file"""
    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
        return f.read()

def read_file(file_path):
    """Detect file type and read it accordingly"""
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")

    ext = os.path.splitext(file_path)[1].lower()

    if ext == ".txt":
        return read_txt(file_path)
    elif ext in [".pdf", ".docx", ".pptx", ".xlsx"]:
        return read_with_docling(file_path)
    else:
        raise ValueError(f"Unsupported file type: {ext}")

if __name__ == "__main__":
    while True:
        file_path = input("Enter the path to your file (.pdf, .docx, .txt, etc.): ").strip()

        if not file_path:
            print("Exiting.")
            break
        
        try:
            text = read_file(file_path)
            print("\nExtracted content:\n")
            print(text[:2000])  # Show first 2000 characters
        except Exception as e:
            print(f"Error: {e}")
