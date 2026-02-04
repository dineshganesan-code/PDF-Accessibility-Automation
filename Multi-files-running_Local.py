from pathlib import Path
import subprocess
import os

# specifying main folder path
main_folder = Path("D:/Dinesh_Ganesan/2024/PDFIX-Template/AIP/Server/29-01/B02/Sample")

# Search only pdf format files in the folders
pdf_files = list(main_folder.rglob("*.pdf"))

# Loop through each PDF file
for pdf in pdf_files:
# Print to check the path format
    print(pdf)
#command line creation....
    command = [r"D:/Dinesh_Ganesan/2024/PDFIX-Template/Tools/Server-Tool/UAT-Server/uat_v9/PDFTrin.exe", "aip_journals", "common", str(pdf)]
    subprocess.run(command, shell=False)
print("----------Program Ends---------")