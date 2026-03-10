import pandas as pd
import sys
import os
from pathlib import Path
# adiciona src ao path
sys.path.append(str(Path(__file__).resolve().parents[1] / "src"))
from gerar_pdf import gerar_pdf_resumo, gerar_pdf_com_e_sem_outliers

BASE_DIR = Path(__file__).resolve().parents[1]
arquivo = BASE_DIR / "data" / "postagens_categorizadas_2025.xlsx"
df_postagens2025 = pd.read_excel(arquivo)

# gerar relatório
gerar_pdf_resumo(df_postagens2025)
gerar_pdf_com_e_sem_outliers(df_postagens2025)