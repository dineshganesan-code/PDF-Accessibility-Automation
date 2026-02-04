from pathlib import Path
import subprocess

# specifying main folder path
main_folder = Path("D:/Dinesh_Ganesan/2024/Accessibility_Regression/LWW/OTAI")

# Search only pdf format files in the folders
pdf_files = list(main_folder.rglob("*.pdf"))

# Loop through each PDF file
for pdf in pdf_files:

# Convert Path to a clean string with forward slashes
    pdf_path = pdf.as_posix()  # ✅ Converts backslash (\) to forward slash (/)
# Print to check the path format
    print(pdf)
    command = ["D:/Dinesh_Ganesan/2024/PDFIX-Template/Tools/Server-Tool/UAT-Server/uat_v9/PDFTrin.exe", "-customer", "LWW", "-jid", "OTAI", "-input", str(pdf_path)]
    subprocess.run(command, shell=False)