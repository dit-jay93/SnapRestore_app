import csv
import os
from datetime import datetime
from fpdf import FPDF

class SnapRestoreLogger:
    def __init__(self, log_dir="logs"):
        self.log_dir = log_dir
        self.csv_path = os.path.join(log_dir, "history.csv")
        if not os.path.exists(log_dir): os.makedirs(log_dir)

    def log_to_csv(self, data):
        file_exists = os.path.isfile(self.csv_path)
        with open(self.csv_path, 'a', newline='') as f:
            w = csv.DictWriter(f, fieldnames=data.keys())
            if not file_exists: w.writeheader()
            w.writerow(data)

    def generate_pdf(self, data):
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Helvetica", 'B', 16)
        pdf.cell(0, 10, "SnapRestore Recovery Report", ln=True, align='C')
        pdf.set_font("Helvetica", size=10)
        for k, v in data.items():
            pdf.cell(0, 8, f"{k}: {v}", ln=True)
        path = os.path.join(self.log_dir, f"Report_{data['job_id']}.pdf")
        pdf.output(path)
        return path
