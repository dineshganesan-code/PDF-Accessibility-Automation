from pathlib import Path
import subprocess
from collections import defaultdict
import os
import shutil
import logging

# -------------------------------
# MAIN ROOT FOLDER
# -------------------------------
main_folder = Path("D:/Dinesh_Ganesan/2024/Accessibility_Regression/Master_Files/")

# -----------
# CMD CONFIG
# -----------
CMD_MAP = {
    "LWW": {
        "needs_jid": True,
        "template": 'D:/Dinesh_Ganesan/2024/PDFIX-Template/Tools/Server-Tool/UAT-Server/uat_v9/PDFTrin.exe "lww" "{jid}" "{file}"'
    },
    "AIP": {
        "needs_jid": False,
        "template": 'D:/Dinesh_Ganesan/2024/PDFIX-Template/Tools/Server-Tool/UAT-Server/uat_v9/PDFTrin.exe "aip_journals" "common" "{file}"'
    }
}

# -------------------------------
# STEP 1: COLLECT ALL PDFs
# -------------------------------

pdf_files = list(main_folder.rglob("*.pdf"))

# -------------------------------
# STEP 2: GROUP PDFs BY CUSTOMER
# -------------------------------

customer_map = defaultdict(list)

for pdf in pdf_files:
# Print to check the path format
    print("---Processing---", pdf)

    relative_parts = pdf.relative_to(main_folder).parts

    if len(relative_parts) == 3:
        customer = relative_parts[0]  #Customer/JID/file.pdf
        jid = relative_parts[1]
        file_name = relative_parts[2]

    elif len(relative_parts) == 2:
        customer = relative_parts[0]  #Customer/file.pdf
        jid = None
        file_name = relative_parts[1]

    else:
        print("❌ Skipped: Unexpected folder structure")
        continue  # unexpected structure

    print("Customer :", customer)
    print("JID      :", jid)
    print("File     :", file_name)
    print("Full Path:", pdf)
    # -----------------------------------
    # STEP 3: MATCH CUSTOMER WITH CMD_MAP
    # -----------------------------------
    if customer not in CMD_MAP:
        print(f"❌ No CMD defined for customer: {customer}")
        continue
    
    cmd_config = CMD_MAP[customer]
    template = cmd_config["template"]

    #----------------------------------
    # STEP 4: RENAME ORIGINAL → _Source
    #----------------------------------
    source_pdf = pdf.with_name(pdf.stem + "_Source.pdf")

    if not source_pdf.exists():
        shutil.copy2(pdf, source_pdf)

        print("✅ Source copy created: ", source_pdf)
    else:
        print("ℹ Source copy already exists:", source_pdf)
    
    
    #----------------------
    # STEP 4: BUILD COMMAND
    #----------------------

    if cmd_config["needs_jid"]:
        if not jid:
            print(f"❌ JID not need for this customer {customer}")
            continue

        cmd = template.format(
            jid = jid,
            file = str(source_pdf)
        )
    else:
        cmd = template.format(
            file = str(source_pdf)
        )
    print("✅ Command to run:")
    print(cmd)

    #--------------------
    # STEP 5: RUN COMMAND
    #--------------------

    try:
        subprocess.run(cmd, shell=True, check=True)
        print("✅ Command executed successfully")

    except subprocess.CalledProcessError as e:

        print("❌ Command failed:", e)
    
    #-------------------------
    # RENAME TAGGED FILE (NEW)
    #-------------------------

    tagged_pdf = source_pdf.with_name(
        pdf.stem + "_Tagged.pdf"
    )

    source_pdf.rename(tagged_pdf)

    print("✅ Tagged:", tagged_pdf)

    #------------------------------
    # STEP 4: RESTORE ORIGINAL NAME
    #------------------------------

    #original_pdf = tagged_pdf.with_name(pdf.name)

    #tagged_pdf.rename(original_pdf)

    #print("✅ Tagged PDF:", original_pdf)

print("Program ends")