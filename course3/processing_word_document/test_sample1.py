from docx import Document
import os

script_dir = os.path.dirname(os.path.abspath(__file__))

input_path = os.path.join(script_dir, "docs", "sample1.docx")
output_path = os.path.join(script_dir, "test_output.docx")

print(f"Opening '{input_path}' and saving it to '{output_path}'...")

try:
    document = Document(input_path)
    document.save(output_path)
    print("Process complete. Please check the file 'test_output.docx'.")
except Exception as e:
    print(f"An error occurred: {e}")
