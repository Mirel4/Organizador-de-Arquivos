from pathlib import Path
import logging
import shutil

# -----------------------------
# Configuração do logging
# -----------------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

# -----------------------------
# Caminho da pasta Downloads
# -----------------------------
DOWNLOADS_DIR = Path.home() / "Downloads"

# -----------------------------
# Categorias e extensões
# -----------------------------
CATEGORIAS_ARQUIVOS = {
    "Imagens": {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tiff", ".svg", ".avif"},
    "Documentos": {".pdf", ".docx", ".txt", ".pptx", ".xlsx", ".xls", ".xlsm", ".csv", ".json", ".php", ".xml"},
    "Musica": {".mp3", ".wav", ".flac", ".aac", ".ogg", ".m3u8"},
    "Videos": {".mp4", ".mkv", ".avi", ".mov", ".wmv"},
    "Programas": {".exe", ".msi", ".apk", ".dmg", ".deb", ".sh", ".dll", ".iso", ".bin"},
    "Comprimidos": {".zip", ".rar", ".7z", ".tar", ".gz", ".xz"},
    "Outros": set()  # Arquivos sem categoria específica
}

# -----------------------------
# Função principal
# -----------------------------
def organizar_downloads():
    """
    Organiza arquivos na pasta Downloads, movendo-os para subpastas
    de acordo com sua extensão.
    """
    if not DOWNLOADS_DIR.exists() or not DOWNLOADS_DIR.is_dir():
        logging.error(f"A pasta {DOWNLOADS_DIR} não existe ou não é um diretório.")
        return

    logging.info(f"Iniciando organização de arquivos em: {DOWNLOADS_DIR}")

    for arquivo in DOWNLOADS_DIR.iterdir():
        if arquivo.is_dir():
            continue  # Ignorar pastas

        extensao = arquivo.suffix.lower()
        movido = False

        for categoria, extensoes in CATEGORIAS_ARQUIVOS.items():
            if extensao in extensoes:
                pasta_destino = DOWNLOADS_DIR / categoria
                pasta_destino.mkdir(exist_ok=True)
                
                try:
                    shutil.move(str(arquivo), str(pasta_destino / arquivo.name))
                    logging.info(f"Movido: {arquivo.name} → {categoria}/")
                except Exception as e:
                    logging.error(f"Não foi possível mover {arquivo.name}: {e}")
                movido = True
                break

        if not movido:
            pasta_outros = DOWNLOADS_DIR / "Outros"
            pasta_outros.mkdir(exist_ok=True)
            try:
                shutil.move(str(arquivo), str(pasta_outros / arquivo.name))
                logging.info(f"Movido: {arquivo.name} → Outros/")
            except Exception as e:
                logging.error(f"Não foi possível mover {arquivo.name}: {e}")

# -----------------------------
# Executar a função
# -----------------------------
if _name_ == "_main_":
    organizar_downloads()