import sys
from docx import Document
from lxml import etree

def inspect_document_xml(file_path):
    try:
        document = Document(file_path)
        print(f"--- Inspecting XML of: {file_path} ---")
        
        # Get the body of the document from the underlying XML
        body = document.element.body
        
        # Print the first few child elements of the body for analysis
        print("First 5 elements in the document body:")
        for i, child in enumerate(body[:5]):
            # pretty_print=True makes the XML readable
            xml_string = etree.tostring(child, pretty_print=True, encoding='unicode')
            print(f"--- Element {i} ---")
            print(xml_string)
            print("-----------------")

    except Exception as e:
        print(f"Error inspecting document XML: {e}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        inspect_document_xml(sys.argv[1])
    else:
        print("Please provide a file path to inspect.")