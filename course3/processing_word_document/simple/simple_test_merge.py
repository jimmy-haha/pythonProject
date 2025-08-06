import os.path
from docx import Document

# Get the directory where the script is located
directory = os.path.dirname(os.path.abspath(__file__))

# Create a new, empty document to merge into
merged_document = Document()

# Find all docx files_for_line_chart in the directory that start with 'simple'
file_names = os.listdir(directory)
file_paths = sorted([
    os.path.join(directory, file_name) for file_name in file_names if
    file_name.endswith(".docx") and file_name.startswith("simple") and not file_name.startswith("~")
])

print(f"Found {len(file_paths)} documents to merge.")

# Loop through each file
for index, file_path in enumerate(file_paths):
    print(f"  -> Merging {os.path.basename(file_path)}")
    source_doc = Document(file_path)
    
    # Add a page break before each new document (except the first one)
    # if index > 0:
    #     merged_document.add_page_break()

    # --- This is the key change to preserve formatting ---
    # Instead of adding text, we append the entire paragraph element.
    # This carries over all formatting (runs, styles, colors, etc.).
    for paragraph in source_doc.paragraphs:
        # The correct way to access the underlying XML element is via the `_p` attribute.
        merged_document.element.body.append(paragraph.p)

# Define the output path for the merged document
output_path = os.path.join(directory, "merged_simple_with_formatting.docx")
merged_document.save(output_path)

print(f"Successfully merged documents.")
print(f"Result saved to: {output_path}")






