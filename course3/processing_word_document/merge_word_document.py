import os
from docx import Document

# --- Use absolute paths for robustness ---
script_dir = os.path.dirname(os.path.abspath(__file__))
docs_dir = os.path.join(script_dir, "docs")

if not os.path.isdir(docs_dir):
    print(f"Error: Directory '{docs_dir}' not found.")
    exit()

# --- Dynamically find all .docx files_for_line_chart and sort them ---
file_paths = sorted([
    os.path.join(docs_dir, fn)
    for fn in os.listdir(docs_dir)
    if fn.endswith(".docx") and not fn.startswith("~")
])

if not file_paths:
    print(f"No .docx files found to merge in '{docs_dir}'.")
    exit()

# --- The Definitive, Format-Stripping Merge Strategy ---

# 1. Create a new, truly empty document.
merged_document = Document()

print("Starting definitive format-stripping merge process...")

# 2. Iterate through ALL documents.
for index, file_path in enumerate(file_paths):
    print(f"  -> Processing '{os.path.basename(file_path)}'")
    source_doc = Document(file_path)

    # 3. For every document except the first, add a page break BEFORE adding content.
    if index > 0:
        merged_document.add_page_break()

    # 4. THE CRITICAL FIX: Iterate through each paragraph in the source, 
    # extract its text, and add it as a NEW paragraph to the merged document.
    # This strips all problematic formatting (like excessive spacing).
    for para in source_doc.paragraphs:
        # We only add non-empty paragraphs to keep the document clean
        if para.text.strip():
            merged_document.add_paragraph(para.text)

# 5. Save the final merged document.
output_path = os.path.join(script_dir, "merged_document.docx")
merged_document.save(output_path)

print(f"\nSuccessfully merged {len(file_paths)} documents with format stripping.")
print(f"Result saved to: {output_path}")