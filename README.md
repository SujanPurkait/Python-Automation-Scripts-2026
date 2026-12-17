# Python Automation Scripts 2026 🐍

A collection of **27 practical, beginner-friendly Python automation scripts** for everyday tasks — organizing files, working with PDFs, images, Excel/CSV, text, backups, websites and your system.

Every script is **original, safe by design** (dry-run options where files change, nothing is deleted silently), uses `argparse` with a clear `--help`, and prefers the Python standard library. Extra libraries are only needed for PDF, image, Excel and QR scripts, and are listed in `requirements.txt`.

## ✨ Features

- 📁 **File organizer** — sort downloads, batch-rename, find duplicates, clean empty folders
- 📄 **PDF tools** — merge, split / extract pages, extract text
- 🖼️ **Image tools** — resize, convert format, compress with space-saved report
- 📊 **Excel & CSV tools** — CSV ⇄ Excel conversion, merge CSV files
- 🌐 **Web tools** — website status check, file download with progress, link extraction from local HTML
- ✉️ **Email tools** — validate address format, extract addresses from your own text files (no sending, no spam)
- 💾 **Backup tools** — timestamped ZIP backups, one-way folder sync that never deletes
- 📝 **Text tools** — word counter, find & replace across files, remove duplicate lines
- 🖥️ **System tools** — system info, disk usage report, strong password generator, QR code generator

## 📜 All scripts

| Folder | Script | What it does | Extra library |
|---|---|---|---|
| file-organizer | `organize_by_extension.py` | Sort files into Images/Documents/etc. sub-folders | — |
| file-organizer | `rename_files_sequentially.py` | Batch rename to `prefix_001`, `prefix_002`, … | — |
| file-organizer | `find_duplicate_files.py` | Find duplicate files by SHA-256 hash (report only) | — |
| file-organizer | `clean_empty_folders.py` | List or remove empty folders | — |
| pdf-tools | `merge_pdfs.py` | Merge several PDFs into one | pypdf |
| pdf-tools | `split_pdf.py` | Split into pages or extract a page range | pypdf |
| pdf-tools | `extract_pdf_text.py` | Extract PDF text to a `.txt` file | pypdf |
| image-tools | `resize_images.py` | Resize images to a max width, keep aspect ratio | Pillow |
| image-tools | `convert_images.py` | Convert between JPG / PNG / WebP | Pillow |
| image-tools | `compress_images.py` | Compress images, report space saved | Pillow |
| excel-tools | `csv_to_excel.py` | CSV → formatted Excel workbook | openpyxl |
| excel-tools | `excel_to_csv.py` | Excel sheet → CSV | openpyxl |
| excel-tools | `merge_csv_files.py` | Merge CSVs with the same header | — |
| web-tools | `website_status_checker.py` | Check status code + response time of your sites | — |
| web-tools | `download_file.py` | Download a file with progress display | — |
| web-tools | `extract_links_from_html.py` | List links from a local HTML file | — |
| email-tools | `validate_email_list.py` | Check email address format in a list | — |
| email-tools | `extract_emails_from_text.py` | Extract unique emails from your text files | — |
| backup-tools | `backup_folder_zip.py` | Timestamped ZIP backup of a folder | — |
| backup-tools | `sync_folders.py` | Copy new/changed files, never deletes | — |
| text-tools | `word_counter.py` | Words, characters, reading time, top words | — |
| text-tools | `find_replace_in_files.py` | Find & replace across files in a folder | — |
| text-tools | `remove_duplicate_lines.py` | Remove duplicate lines, keep order | — |
| system-tools | `system_info.py` | OS, Python, CPU, disk (memory with psutil) | psutil (optional) |
| system-tools | `disk_usage_report.py` | Largest files under a folder | — |
| system-tools | `password_generator.py` | Strong random passwords (`secrets` module) | — |
| system-tools | `qr_code_generator.py` | QR code PNG for text or a URL | qrcode |

## 🚀 Installation

```bash
git clone https://github.com/SujanPurkait/Python-Automation-Scripts-2026.git
cd Python-Automation-Scripts-2026
pip install -r requirements.txt   # only needed for PDF / image / Excel / QR scripts
```

Requires **Python 3.8+**. Standard-library scripts run with no installation at all.

## 💡 Usage examples

```bash
# See what would happen first (dry-run), then do it
python file-organizer/organize_by_extension.py ~/Downloads --dry-run
python file-organizer/organize_by_extension.py ~/Downloads

# Find duplicate files (report only, deletes nothing)
python file-organizer/find_duplicate_files.py ~/Documents

# Merge PDFs / extract pages 2-5
python pdf-tools/merge_pdfs.py a.pdf b.pdf -o merged.pdf
python pdf-tools/split_pdf.py report.pdf --pages 2-5 -o excerpt.pdf

# Resize and compress photos
python image-tools/resize_images.py ./photos --width 1200 --out-dir resized
python image-tools/compress_images.py ./photos --quality 75

# CSV <-> Excel
python excel-tools/csv_to_excel.py data.csv -o data.xlsx
python excel-tools/excel_to_csv.py data.xlsx -o data.csv

# Check your websites are up
python web-tools/website_status_checker.py https://example.com

# Back up a folder, generate a password, make a QR code
python backup-tools/backup_folder_zip.py ~/Documents --out-dir ~/Backups
python system-tools/password_generator.py --length 20 --count 5
python system-tools/qr_code_generator.py "https://example.com" -o qr.png
```

Every script documents itself — run any of them with `--help`:

```bash
python text-tools/word_counter.py --help
```

## 🛡️ Safety notes

- Scripts that move, rename or change files support `--dry-run` — preview first, then run.
- Nothing here deletes files silently: duplicate finder only reports, folder sync never deletes, empty-folder cleaner needs an explicit `--delete`.
- No script contains hardcoded passwords, API keys or personal data.
- No spam, no mass-mailing, no scraping against a site's terms — web tools only check/download URLs you provide, and email tools only validate/extract from your own files.
- Always keep a backup before running file-changing scripts on important data.

## 🤝 Contributing

Issues and pull requests are welcome. If you add a script, please keep the same style: clear docstring, `argparse`, `--help`, `--dry-run` where files change, and standard library first.

## 👨‍💻 Author

**Sujan Purkait** — IT Engineer building websites, mobile apps, custom software and digital marketing solutions.

🌐 Portfolio: https://sujanpurkait.github.io/

If these scripts save you time, please consider giving the repo a ⭐ **star** — it really helps!

## 📄 License

[MIT](LICENSE) — free to use, modify and share.
