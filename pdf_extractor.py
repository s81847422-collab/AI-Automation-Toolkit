from pypdf import PdfReader

pdf_path = input("Enter PDF file path: ")
reader = PdfReader(pdf_path)

text = "\n".join(
    page.extract_text() or ""
    for page in reader.pages
)

with open("extracted_text.txt", "w", encoding="utf-8") as file:
    file.write(text)

print("Text extracted successfully!")
