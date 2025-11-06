import os
from docling.document_converter import DocumentConverter
from docling.datamodel.base_models import ConversionStatus
from bs4 import BeautifulSoup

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
    
def save_file(filename, content):
    """
    Saves the given text content to a Markdown file.
 
    Args:
        filename (str): The name of the Markdown file (e.g., "my_document.md").
        content (str): The text content to write to the file.
    """
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Content successfully saved to {filename}")
    except IOError as e:
        print(f"Error saving file: {e}")

def extract_body_content(html_content):
    soup = BeautifulSoup(html_content, 'html.parser')
    
    # Find the body tag
    body_tag = soup.find('body')
    
    if body_tag:
        return str(body_tag)
    else:
        return "No body tag found in the HTML"

if __name__ == "__main__":
    file_path = input("Enter the path to your file (.pdf, .docx, .txt, etc.): ").strip()
    if not file_path:
        print("Exiting.")
    
    try:
        text = read_file(file_path)
        text = extract_body_content(text)
        save_file("extracted_body.html", text)
        # print("\nExtracted content:\n")
        # print(text[:2000])  # Show first 2000 characters
    except Exception as e:
        print(f"Error: {e}")