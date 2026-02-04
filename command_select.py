import os
import subprocess

#-----------------------------------------------
# 1. DEFINE CUSTOMER -> COMMAND TEMPLATE MAPPING
#-----------------------------------------------
COMMAND_MAP = {
    "Els_Journls" : r'PDFTrin.exe "Elsevier" "{JID}" "{pdf_path}"',
    "Els_Books" : r'PDFTrin.exe "Elsevier_Book" "{JID}" "{pdf_path}"'
}