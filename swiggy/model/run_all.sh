#!/bin/sh
# Rebuild every CSV in ../data and the Excel workbook. Needs Python 3 with openpyxl. Takes well under a minute.
# Steps 1-2 diagnose the past; 3 runs the forward model; 4 writes swiggy_model.xlsx; 5 recalculates it if Excel is installed.
set -e
cd "$(dirname "$0")"
python -I 01_extract.py ../inputs/filings/KPI-Book_Q2FY27.xlsx ../data
python -I 02_diagnose.py ../data > ../data/diagnose_log.txt; tail -1 ../data/diagnose_log.txt
python -I 03_model.py ../data > ../data/model_log.txt; tail -1 ../data/model_log.txt
python -I 04_workbook.py ../data swiggy_model.xlsx
if command -v powershell.exe >/dev/null 2>&1; then
  powershell.exe -NoProfile -ExecutionPolicy Bypass -File 05_recalc.ps1 "$(cygpath -w "$PWD/swiggy_model.xlsx")" "$(cygpath -w "$PWD/../data/model_excel_checks.csv")"
fi
python 06_charts.py ../data ../charts   # needs matplotlib
