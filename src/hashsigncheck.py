from __future__ import annotations

import base64
import hashlib
import hmac
import json
import os
import queue
import shutil
import subprocess
import sys
import threading
import time
from datetime import datetime
from pathlib import Path
from typing import Callable, Iterable
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

APP_NAME = "HashSignCheck"
APP_VERSION = "1.0.0"
APP_YEAR = "2026"
CHUNK_SIZE = 1024 * 1024

HASH_ALGORITHMS: dict[str, str] = {
    "MD5": "md5",
    "SHA-1": "sha1",
    "SHA-224": "sha224",
    "SHA-256": "sha256",
    "SHA-384": "sha384",
    "SHA-512": "sha512",
    "SHA3-256": "sha3_256",
    "SHA3-512": "sha3_512",
    "BLAKE2b": "blake2b",
    "BLAKE2s": "blake2s",
}

# English is the source language. Missing entries intentionally fall back to English.
LANGUAGES = {
    "English": "en",
    "Tiếng Việt": "vi",
    "Español": "es",
    "Français": "fr",
    "Deutsch": "de",
    "日本語": "ja",
    "简体中文": "zh",
}

TEXT: dict[str, dict[str, str]] = {
    "en": {
        "tagline": "FILE INTEGRITY  •  DIGITAL SIGNATURE INTELLIGENCE",
        "language": "🌐 Language",
        "choose_file": "📂  Choose file",
        "open_folder": "📁  Open folder",
        "no_file": "No file selected — choose a file to begin",
        "file_ready": "FILE READY",
        "file_name": "File name",
        "file_size": "File size",
        "modified": "Modified",
        "hash_tab": "🔐  HASH STUDIO",
        "signature_tab": "🛡️  SIGNATURE INSPECTOR",
        "hash_title": "Cryptographic fingerprints",
        "hash_subtitle": "Calculate, compare, copy and export file digests — entirely on your device.",
        "algorithms": "⚙️  ALGORITHMS",
        "select_all": "Select all",
        "select_none": "Select none",
        "calculate": "⚡  Calculate hashes",
        "algorithm": "ALGORITHM",
        "digest": "DIGEST / FINGERPRINT",
        "copy_selected": "📋  Copy selected",
        "copy_all": "📑  Copy all",
        "export": "💾  Export report",
        "compare_title": "🧪  VERIFY AGAINST A KNOWN HASH",
        "expected_hash": "Paste expected hash…",
        "verify": "✓  Verify",
        "ready": "Ready. Select a file to calculate its fingerprints.",
        "working": "Calculating fingerprints…",
        "calculated": "Successfully calculated {count} fingerprints.",
        "empty_algorithms": "Select at least one hash algorithm.",
        "no_hashes": "No fingerprints available yet.",
        "select_row": "Select a fingerprint row first.",
        "copied": "Copied {name} to clipboard.",
        "copied_all": "All fingerprints copied to clipboard.",
        "exported": "Report exported successfully.",
        "compare_prompt": "Enter a known hash, then click Verify.",
        "compare_match": "✅ MATCH — The fingerprints are identical.",
        "compare_mismatch": "❌ MISMATCH — The fingerprints are different.",
        "compare_invalid": "⚠️ Invalid hash or incorrect length for the selected algorithm.",
        "compare_missing": "Enter the expected hash before verifying.",
        "signature_title": "Windows Authenticode certificate check",
        "signature_subtitle": "Inspect the embedded code signature and signer certificate using Windows security APIs.",
        "signature_status": "SIGNATURE STATUS",
        "not_checked": "NOT CHECKED",
        "check_signature": "🛡️  Check signature",
        "signature_prompt": "Choose a file, then run the signature check.",
        "checking": "Checking the Authenticode signature…",
        "valid": "✅ VALID · TRUSTED BY WINDOWS",
        "not_signed": "⚠️ NOT SIGNED",
        "hash_mismatch": "⛔ HASH MISMATCH",
        "not_trusted": "⛔ NOT TRUSTED",
        "unknown": "❔ UNKNOWN STATUS",
        "signer": "Signer / subject",
        "issuer": "Certificate issuer",
        "thumbprint": "Certificate thumbprint",
        "serial": "Serial number",
        "valid_from": "Valid from",
        "valid_until": "Valid until",
        "timestamp_signer": "Timestamp signer",
        "timestamp_present": "Timestamp present",
        "yes": "Yes",
        "no": "No",
        "no_value": "—",
        "windows_only": "Authenticode inspection is available on Windows only.",
        "signature_done": "Windows completed the signature inspection.",
        "footer": "🔒  Local file handling  •  No file uploads  •  Your files stay yours",
        "about": "About",
        "about_text": "HashSignCheck {version}\n\nA local-first file integrity and Windows Authenticode inspection tool.\n\nHashes are computed on your device. Signature trust is evaluated by Windows and may vary by system policy. A valid signature does not guarantee that a file is harmless.",
        "select_file_title": "Select a file to inspect",
        "all_files": "All files",
        "file_missing": "The selected file does not exist or cannot be read.",
        "choose_first": "Choose a file first.",
        "error": "Error",
        "notice": "Notice",
        "hash_error": "Hash calculation failed: {error}",
        "signature_error": "Signature inspection unavailable: {error}",
        "folder_error": "Could not open the containing folder.",
        "report_title": "Save HashSignCheck report",
        "json_files": "JSON report",
        "report_empty": "Calculate at least one fingerprint before exporting a report.",
        "report_saved": "Report saved to {path}",
        "signature_result": "Signature inspection",
        "hash_result": "File fingerprints",
        "file_details": "File details",
        "security_note": "ℹ️ A matching hash proves content equality only. MD5 and SHA-1 are legacy algorithms; prefer SHA-256 or stronger for security-sensitive verification.",
        "signature_note": "ℹ️ A valid signature means Windows trusts the signature under the current certificate configuration. It is not a malware scan.",
        "drag_hint": "Choose a file to inspect its hash and signature.",
        "status_done": "Done",
    },
    "vi": {
        "tagline": "TOÀN VẸN TỆP  •  KIỂM TRA CHỮ KÝ SỐ",
        "language": "🌐 Ngôn ngữ",
        "choose_file": "📂  Chọn tệp",
        "open_folder": "📁  Mở thư mục",
        "no_file": "Chưa chọn tệp — hãy chọn một tệp để bắt đầu",
        "file_ready": "TỆP ĐÃ SẴN SÀNG",
        "file_name": "Tên tệp",
        "file_size": "Dung lượng",
        "modified": "Sửa đổi lúc",
        "hash_tab": "🔐  PHÒNG HASH",
        "signature_tab": "🛡️  KIỂM TRA CHỮ KÝ",
        "hash_title": "Dấu vân tay mật mã",
        "hash_subtitle": "Tính toán, so sánh, sao chép và xuất mã hash — hoàn toàn trên thiết bị của bạn.",
        "algorithms": "⚙️  THUẬT TOÁN",
        "select_all": "Chọn tất cả",
        "select_none": "Bỏ chọn tất cả",
        "calculate": "⚡  Tính mã hash",
        "algorithm": "THUẬT TOÁN",
        "digest": "MÃ HASH / DẤU VÂN TAY",
        "copy_selected": "📋  Sao chép dòng chọn",
        "copy_all": "📑  Sao chép tất cả",
        "export": "💾  Xuất báo cáo",
        "compare_title": "🧪  SO SÁNH VỚI MÃ HASH ĐÃ BIẾT",
        "expected_hash": "Dán mã hash cần đối chiếu…",
        "verify": "✓  Xác minh",
        "ready": "Sẵn sàng. Hãy chọn tệp để tính mã hash.",
        "working": "Đang tính mã hash…",
        "calculated": "Đã tính thành công {count} mã hash.",
        "empty_algorithms": "Hãy chọn ít nhất một thuật toán hash.",
        "no_hashes": "Chưa có mã hash nào.",
        "select_row": "Hãy chọn một dòng hash trước.",
        "copied": "Đã sao chép {name} vào bộ nhớ tạm.",
        "copied_all": "Đã sao chép tất cả mã hash.",
        "exported": "Đã xuất báo cáo thành công.",
        "compare_prompt": "Nhập mã hash chuẩn rồi nhấn Xác minh.",
        "compare_match": "✅ KHỚP — Hai mã hash giống hệt nhau.",
        "compare_mismatch": "❌ KHÔNG KHỚP — Hai mã hash khác nhau.",
        "compare_invalid": "⚠️ Mã hash không hợp lệ hoặc sai độ dài.",
        "compare_missing": "Hãy nhập mã hash chuẩn trước khi xác minh.",
        "signature_title": "Kiểm tra chứng chỉ Windows Authenticode",
        "signature_subtitle": "Kiểm tra chữ ký mã và chứng chỉ nhà phát hành bằng công cụ bảo mật của Windows.",
        "signature_status": "TRẠNG THÁI CHỮ KÝ",
        "not_checked": "CHƯA KIỂM TRA",
        "check_signature": "🛡️  Kiểm tra chữ ký",
        "signature_prompt": "Chọn tệp, sau đó chạy kiểm tra chữ ký.",
        "checking": "Đang kiểm tra chữ ký Authenticode…",
        "valid": "✅ HỢP LỆ · WINDOWS TIN CẬY",
        "not_signed": "⚠️ CHƯA KÝ SỐ",
        "hash_mismatch": "⛔ HASH KHÔNG KHỚP",
        "not_trusted": "⛔ KHÔNG ĐƯỢC TIN CẬY",
        "unknown": "❔ TRẠNG THÁI KHÔNG XÁC ĐỊNH",
        "signer": "Người ký / chủ thể",
        "issuer": "Đơn vị cấp chứng chỉ",
        "thumbprint": "Dấu vân tay chứng chỉ",
        "serial": "Số sê-ri",
        "valid_from": "Có hiệu lực từ",
        "valid_until": "Có hiệu lực đến",
        "timestamp_signer": "Người ký dấu thời gian",
        "timestamp_present": "Có dấu thời gian",
        "yes": "Có",
        "no": "Không",
        "no_value": "—",
        "windows_only": "Chỉ có thể kiểm tra Authenticode trên Windows.",
        "signature_done": "Windows đã hoàn tất kiểm tra chữ ký.",
        "footer": "🔒  Xử lý tệp cục bộ  •  Không tải nội dung tệp lên mạng  •  Tệp luôn thuộc về bạn",
        "about": "Giới thiệu",
        "about_text": "HashSignCheck {version}\n\nCông cụ kiểm tra tính toàn vẹn tệp và chữ ký Windows Authenticode, ưu tiên xử lý cục bộ.\n\nMã hash được tính trên thiết bị. Độ tin cậy chữ ký do Windows đánh giá và có thể khác nhau theo cấu hình hệ thống. Chữ ký hợp lệ không đảm bảo tệp an toàn.",
        "select_file_title": "Chọn tệp cần kiểm tra",
        "all_files": "Tất cả tệp",
        "file_missing": "Tệp đã chọn không tồn tại hoặc không thể đọc.",
        "choose_first": "Hãy chọn tệp trước.",
        "error": "Lỗi",
        "notice": "Thông báo",
        "hash_error": "Không thể tính hash: {error}",
        "signature_error": "Không thể kiểm tra chữ ký: {error}",
        "folder_error": "Không thể mở thư mục chứa tệp.",
        "report_title": "Lưu báo cáo HashSignCheck",
        "json_files": "Báo cáo JSON",
        "report_empty": "Hãy tính ít nhất một mã hash trước khi xuất báo cáo.",
        "report_saved": "Đã lưu báo cáo tại {path}",
        "signature_result": "Kết quả kiểm tra chữ ký",
        "hash_result": "Mã hash của tệp",
        "file_details": "Thông tin tệp",
        "security_note": "ℹ️ Hash khớp chỉ chứng minh nội dung giống nhau. MD5 và SHA-1 là thuật toán cũ; nên dùng SHA-256 trở lên cho xác minh bảo mật.",
        "signature_note": "ℹ️ Chữ ký hợp lệ nghĩa là Windows tin cậy chữ ký theo cấu hình chứng chỉ hiện tại. Đây không phải công cụ quét mã độc.",
        "drag_hint": "Chọn tệp để kiểm tra mã hash và chữ ký.",
        "status_done": "Hoàn tất",
    },
    "es": {
        "tagline": "INTEGRIDAD DE ARCHIVOS  •  FIRMAS DIGITALES",
        "language": "🌐 Idioma", "choose_file": "📂  Elegir archivo", "open_folder": "📁  Abrir carpeta",
        "no_file": "Ningún archivo seleccionado — elige uno para comenzar", "file_ready": "ARCHIVO LISTO",
        "file_name": "Nombre", "file_size": "Tamaño", "modified": "Modificado",
        "hash_tab": "🔐  HASH STUDIO", "signature_tab": "🛡️  FIRMAS",
        "hash_title": "Huella criptográfica", "hash_subtitle": "Calcula, compara, copia y exporta hashes localmente.",
        "algorithms": "⚙️  ALGORITMOS", "select_all": "Todos", "select_none": "Ninguno",
        "calculate": "⚡  Calcular hashes", "algorithm": "ALGORITMO", "digest": "HASH / HUELLA",
        "copy_selected": "📋  Copiar selección", "copy_all": "📑  Copiar todos", "export": "💾  Exportar informe",
        "compare_title": "🧪  COMPARAR CON UN HASH CONOCIDO", "expected_hash": "Pega el hash esperado…", "verify": "✓  Verificar",
        "ready": "Listo. Selecciona un archivo.", "working": "Calculando hashes…", "calculated": "Se calcularon {count} hashes.",
        "compare_match": "✅ COINCIDE — Las huellas son idénticas.", "compare_mismatch": "❌ NO COINCIDE — Las huellas son diferentes.",
        "signature_title": "Comprobación de firma Authenticode", "signature_subtitle": "Inspecciona la firma y el certificado con Windows.",
        "signature_status": "ESTADO DE FIRMA", "not_checked": "SIN COMPROBAR", "check_signature": "🛡️  Comprobar firma",
        "signature_prompt": "Selecciona un archivo y comprueba su firma.", "checking": "Comprobando firma…", "valid": "✅ VÁLIDA · CONFIABLE",
        "not_signed": "⚠️ SIN FIRMA", "hash_mismatch": "⛔ HASH NO COINCIDE", "not_trusted": "⛔ NO CONFIABLE",
        "footer": "🔒  Archivos procesados localmente  •  Sin subir archivos  •  Tus archivos siguen siendo tuyos",
    },
    "fr": {
        "tagline": "INTÉGRITÉ DES FICHIERS  •  SIGNATURES NUMÉRIQUES",
        "language": "🌐 Langue", "choose_file": "📂  Choisir un fichier", "open_folder": "📁  Ouvrir le dossier",
        "no_file": "Aucun fichier sélectionné — choisissez un fichier", "file_ready": "FICHIER PRÊT",
        "file_name": "Nom", "file_size": "Taille", "modified": "Modifié",
        "hash_tab": "🔐  HASH STUDIO", "signature_tab": "🛡️  SIGNATURE",
        "hash_title": "Empreintes cryptographiques", "hash_subtitle": "Calculez, comparez, copiez et exportez les empreintes localement.",
        "algorithms": "⚙️  ALGORITHMES", "select_all": "Tout", "select_none": "Aucun",
        "calculate": "⚡  Calculer", "algorithm": "ALGORITHME", "digest": "EMPREINTE",
        "copy_selected": "📋  Copier la sélection", "copy_all": "📑  Tout copier", "export": "💾  Exporter le rapport",
        "compare_title": "🧪  COMPARER À UNE EMPREINTE CONNUE", "expected_hash": "Collez l'empreinte attendue…", "verify": "✓  Vérifier",
        "ready": "Prêt. Sélectionnez un fichier.", "working": "Calcul des empreintes…", "calculated": "{count} empreintes calculées.",
        "compare_match": "✅ IDENTIQUE — Les empreintes correspondent.", "compare_mismatch": "❌ DIFFÉRENT — Les empreintes ne correspondent pas.",
        "signature_title": "Vérification de signature Authenticode", "signature_subtitle": "Inspectez la signature et le certificat avec Windows.",
        "signature_status": "ÉTAT DE LA SIGNATURE", "not_checked": "NON VÉRIFIÉ", "check_signature": "🛡️  Vérifier la signature",
        "signature_prompt": "Sélectionnez un fichier puis vérifiez sa signature.", "checking": "Vérification de la signature…", "valid": "✅ VALIDE · DE CONFIANCE",
        "not_signed": "⚠️ NON SIGNÉ", "hash_mismatch": "⛔ EMPREINTE DIFFÉRENTE", "not_trusted": "⛔ NON FIABLE",
        "footer": "🔒  Fichiers traités localement  •  Aucun envoi de fichier  •  Vos fichiers restent les vôtres",
    },
    "de": {
        "tagline": "DATEI-INTEGRITÄT  •  DIGITALE SIGNATUREN",
        "language": "🌐 Sprache", "choose_file": "📂  Datei auswählen", "open_folder": "📁  Ordner öffnen",
        "no_file": "Keine Datei ausgewählt — bitte eine Datei wählen", "file_ready": "DATEI BEREIT",
        "file_name": "Dateiname", "file_size": "Dateigröße", "modified": "Geändert",
        "hash_tab": "🔐  HASH STUDIO", "signature_tab": "🛡️  SIGNATURPRÜFUNG",
        "hash_title": "Kryptografische Fingerabdrücke", "hash_subtitle": "Hashes lokal berechnen, vergleichen, kopieren und exportieren.",
        "algorithms": "⚙️  ALGORITHMEN", "select_all": "Alle", "select_none": "Keine",
        "calculate": "⚡  Hashes berechnen", "algorithm": "ALGORITHMUS", "digest": "HASH / FINGERABDRUCK",
        "copy_selected": "📋  Auswahl kopieren", "copy_all": "📑  Alle kopieren", "export": "💾  Bericht exportieren",
        "compare_title": "🧪  MIT BEKANNTEM HASH VERGLEICHEN", "expected_hash": "Erwarteten Hash einfügen…", "verify": "✓  Prüfen",
        "ready": "Bereit. Wählen Sie eine Datei.", "working": "Hashes werden berechnet…", "calculated": "{count} Hashes erfolgreich berechnet.",
        "compare_match": "✅ ÜBEREINSTIMMUNG — Die Fingerabdrücke sind identisch.", "compare_mismatch": "❌ ABWEICHUNG — Die Fingerabdrücke unterscheiden sich.",
        "signature_title": "Windows Authenticode-Signaturprüfung", "signature_subtitle": "Signatur und Zertifikat mit Windows überprüfen.",
        "signature_status": "SIGNATURSTATUS", "not_checked": "NICHT GEPRÜFT", "check_signature": "🛡️  Signatur prüfen",
        "signature_prompt": "Datei auswählen und Signaturprüfung starten.", "checking": "Authenticode-Signatur wird geprüft…", "valid": "✅ GÜLTIG · VERTRAUENSWÜRDIG",
        "not_signed": "⚠️ NICHT SIGNIERT", "hash_mismatch": "⛔ HASH-ABWEICHUNG", "not_trusted": "⛔ NICHT VERTRAUENSWÜRDIG",
        "footer": "🔒  Lokale Dateiverarbeitung  •  Keine Datei-Uploads  •  Ihre Dateien bleiben Ihre Dateien",
    },
    "ja": {
        "tagline": "ファイル整合性  •  デジタル署名チェック",
        "language": "🌐 言語", "choose_file": "📂  ファイルを選択", "open_folder": "📁  フォルダーを開く",
        "no_file": "ファイルが選択されていません", "file_ready": "ファイル準備完了", "file_name": "ファイル名", "file_size": "サイズ", "modified": "更新日時",
        "hash_tab": "🔐  ハッシュ", "signature_tab": "🛡️  署名検査", "hash_title": "暗号学的フィンガープリント",
        "hash_subtitle": "ハッシュの計算、比較、コピー、レポート出力をローカルで実行します。", "algorithms": "⚙️  アルゴリズム",
        "select_all": "すべて選択", "select_none": "すべて解除", "calculate": "⚡  ハッシュを計算", "algorithm": "アルゴリズム", "digest": "ハッシュ値",
        "copy_selected": "📋  選択をコピー", "copy_all": "📑  すべてコピー", "export": "💾  レポート出力", "compare_title": "🧪  既知のハッシュと比較",
        "expected_hash": "期待するハッシュを貼り付け…", "verify": "✓  検証", "ready": "ファイルを選択してください。", "working": "計算中…",
        "calculated": "{count} 個のハッシュを計算しました。", "compare_match": "✅ 一致 — ハッシュは同一です。", "compare_mismatch": "❌ 不一致 — ハッシュが異なります。",
        "signature_title": "Windows Authenticode 署名検査", "signature_subtitle": "Windows を使用して署名と証明書を確認します。", "signature_status": "署名ステータス",
        "not_checked": "未確認", "check_signature": "🛡️  署名を確認", "signature_prompt": "ファイルを選択して署名を確認します。", "checking": "署名を確認中…",
        "valid": "✅ 有効・信頼済み", "not_signed": "⚠️ 未署名", "hash_mismatch": "⛔ ハッシュ不一致", "not_trusted": "⛔ 信頼されていません",
        "footer": "🔒  ローカルでファイル処理  •  ファイルのアップロードなし  •  ファイルは端末内に保持",
    },
    "zh": {
        "tagline": "文件完整性  •  数字签名检测", "language": "🌐 语言", "choose_file": "📂  选择文件", "open_folder": "📁  打开文件夹",
        "no_file": "尚未选择文件 — 请选择一个文件", "file_ready": "文件已就绪", "file_name": "文件名", "file_size": "文件大小", "modified": "修改时间",
        "hash_tab": "🔐  哈希工作室", "signature_tab": "🛡️  签名检查", "hash_title": "加密指纹", "hash_subtitle": "在本地计算、比较、复制和导出文件哈希。",
        "algorithms": "⚙️  算法", "select_all": "全选", "select_none": "全不选", "calculate": "⚡  计算哈希", "algorithm": "算法", "digest": "哈希 / 指纹",
        "copy_selected": "📋  复制所选", "copy_all": "📑  复制全部", "export": "💾  导出报告", "compare_title": "🧪  与已知哈希比较",
        "expected_hash": "粘贴预期哈希…", "verify": "✓  验证", "ready": "请选择一个文件。", "working": "正在计算哈希…", "calculated": "已成功计算 {count} 个哈希。",
        "compare_match": "✅ 匹配 — 两个哈希完全相同。", "compare_mismatch": "❌ 不匹配 — 两个哈希不同。", "signature_title": "Windows Authenticode 签名检查",
        "signature_subtitle": "使用 Windows 安全接口检查代码签名和签名者证书。", "signature_status": "签名状态", "not_checked": "未检查",
        "check_signature": "🛡️  检查签名", "signature_prompt": "选择文件，然后检查签名。", "checking": "正在检查 Authenticode 签名…",
        "valid": "✅ 有效 · Windows 信任", "not_signed": "⚠️ 未签名", "hash_mismatch": "⛔ 哈希不匹配", "not_trusted": "⛔ 不受信任",
        "footer": "🔒  本地处理文件  •  不上传文件内容  •  文件始终属于你",
    },
}


class HashSignCheckError(RuntimeError):
    """A user-facing application error."""


def calculate_hashes(
    file_path: str | os.PathLike[str],
    algorithms: Iterable[str] | None = None,
    progress_callback: Callable[[int, int], None] | None = None,
) -> dict[str, str]:
    """Calculate selected digests in a single streaming pass.

    ``progress_callback`` receives (bytes_read, total_bytes). It is called from
    the worker thread, so GUI callers should marshal updates through a queue.
    """
    path = Path(file_path)
    selected = list(algorithms if algorithms is not None else HASH_ALGORITHMS.keys())
    if not selected:
        raise HashSignCheckError("Select at least one algorithm.")
    unknown = [name for name in selected if name not in HASH_ALGORITHMS]
    if unknown:
        raise HashSignCheckError(f"Unsupported hash algorithm: {unknown[0]}")

    hashers = {label: hashlib.new(HASH_ALGORITHMS[label]) for label in selected}
    total = path.stat().st_size
    bytes_read = 0
    if progress_callback:
        progress_callback(0, total)
    with path.open("rb") as stream:
        while True:
            chunk = stream.read(CHUNK_SIZE)
            if not chunk:
                break
            for hasher in hashers.values():
                hasher.update(chunk)
            bytes_read += len(chunk)
            if progress_callback:
                progress_callback(bytes_read, total)
    if total == 0 and progress_callback:
        progress_callback(0, 0)
    return {label: hasher.hexdigest() for label, hasher in hashers.items()}


def check_authenticode(file_path: str | os.PathLike[str]) -> dict[str, str | bool]:
    """Inspect the Windows Authenticode signature using built-in PowerShell."""
    if os.name != "nt":
        raise HashSignCheckError("Authenticode inspection is available on Windows only.")
    powershell = shutil.which("powershell.exe") or shutil.which("powershell")
    if not powershell:
        raise HashSignCheckError("Windows PowerShell could not be found.")

    absolute_path = str(Path(file_path).resolve())
    path_b64 = base64.b64encode(absolute_path.encode("utf-8")).decode("ascii")
    script = rf"""
$ErrorActionPreference = 'Stop'
$p = [Text.Encoding]::UTF8.GetString([Convert]::FromBase64String('{path_b64}'))
$s = Get-AuthenticodeSignature -LiteralPath $p
$c = $s.SignerCertificate
$t = $s.TimeStamperCertificate
[pscustomobject]@{{
  Status = [string]$s.Status
  StatusMessage = [string]$s.StatusMessage
  SignerSubject = if ($c) {{ [string]$c.Subject }} else {{ '' }}
  SignerIssuer = if ($c) {{ [string]$c.Issuer }} else {{ '' }}
  Thumbprint = if ($c) {{ [string]$c.Thumbprint }} else {{ '' }}
  SerialNumber = if ($c) {{ [string]$c.SerialNumber }} else {{ '' }}
  NotBefore = if ($c) {{ $c.NotBefore.ToString('yyyy-MM-dd HH:mm:ss zzz') }} else {{ '' }}
  NotAfter = if ($c) {{ $c.NotAfter.ToString('yyyy-MM-dd HH:mm:ss zzz') }} else {{ '' }}
  HasTimestamp = [bool]$t
  TimestampSigner = if ($t) {{ [string]$t.Subject }} else {{ '' }}
}} | ConvertTo-Json -Compress
"""
    completed = subprocess.run(
        [powershell, "-NoLogo", "-NoProfile", "-NonInteractive", "-ExecutionPolicy", "Bypass", "-Command", script],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=45,
        check=False,
        creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
    )
    if completed.returncode != 0:
        detail = completed.stderr.strip() or completed.stdout.strip() or "PowerShell could not inspect the signature."
        raise HashSignCheckError(detail)
    output = completed.stdout.strip()
    if not output:
        raise HashSignCheckError("PowerShell returned no signature data.")
    try:
        data = json.loads(output)
    except json.JSONDecodeError as exc:
        raise HashSignCheckError("Could not parse the Windows signature result.") from exc
    if not isinstance(data, dict):
        raise HashSignCheckError("Windows returned an invalid signature result.")
    return data


def format_bytes(value: int) -> str:
    units = ("B", "KB", "MB", "GB", "TB", "PB")
    amount = float(max(0, value))
    for unit in units:
        if amount < 1024 or unit == units[-1]:
            return f"{amount:.0f} {unit}" if unit == "B" else f"{amount:.2f} {unit}"
        amount /= 1024
    return f"{amount:.2f} PB"


class HashSignCheckApp:
    BG = "#0b1020"
    BG_GLOW = "#111b33"
    PANEL = "#121c30"
    PANEL_2 = "#192741"
    PANEL_3 = "#20314d"
    FG = "#eef4ff"
    MUTED = "#91a2bd"
    ACCENT = "#7c9cff"
    ACCENT_BRIGHT = "#a6baff"
    CYAN = "#58d7e8"
    GREEN = "#52d69b"
    RED = "#ff7185"
    YELLOW = "#ffd166"

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.language_code = "en"
        self.language_name = tk.StringVar(value="English")
        self.current_file: Path | None = None
        self.hash_results: dict[str, str] = {}
        self.selected_algorithms = {name: tk.BooleanVar(value=True) for name in HASH_ALGORITHMS}
        self.compare_algorithm = tk.StringVar(value="SHA-256")
        self.expected_hash = tk.StringVar()
        self.hash_status = tk.StringVar()
        self.compare_status = tk.StringVar()
        self.signature_status = tk.StringVar()
        self.signature_message = tk.StringVar()
        self.signature_fields: dict[str, tk.StringVar] = {}
        self.jobs: queue.Queue[tuple[str, object, int]] = queue.Queue()
        self.job_id = 0
        self.signature_data: dict[str, object] | None = None
        self.last_progress = 0.0
        self._configure_window()
        self._setup_style()
        self._build_ui()
        self.apply_language("en")
        self.root.after(90, self._poll_jobs)

    def t(self, key: str, **kwargs: object) -> str:
        template = TEXT.get(self.language_code, {}).get(key, TEXT["en"].get(key, key))
        try:
            return template.format(**kwargs)
        except (KeyError, ValueError):
            return template

    def _configure_window(self) -> None:
        self.root.title(f"{APP_NAME}  •  File Integrity & Signature Intelligence")
        self.root.geometry("1160x820")
        self.root.minsize(980, 700)
        self.root.configure(bg=self.BG)
        try:
            if sys.platform == "win32":
                import ctypes
                try:
                    ctypes.windll.shcore.SetProcessDpiAwareness(1)
                except Exception:
                    pass
        except Exception:
            pass

    def _setup_style(self) -> None:
        style = ttk.Style(self.root)
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass
        style.configure("TFrame", background=self.BG)
        style.configure("Card.TFrame", background=self.PANEL)
        style.configure("Inset.TFrame", background=self.PANEL_2)
        style.configure("TLabel", background=self.BG, foreground=self.FG, font=("Segoe UI", 10))
        style.configure("Muted.TLabel", background=self.BG, foreground=self.MUTED, font=("Segoe UI", 9))
        style.configure("Card.TLabel", background=self.PANEL, foreground=self.FG, font=("Segoe UI", 10))
        style.configure("CardMuted.TLabel", background=self.PANEL, foreground=self.MUTED, font=("Segoe UI", 9))
        style.configure("Eyebrow.TLabel", background=self.BG, foreground=self.CYAN, font=("Segoe UI", 8, "bold"))
        style.configure("Title.TLabel", background=self.BG, foreground=self.FG, font=("Segoe UI", 27, "bold"))
        style.configure("Subtitle.TLabel", background=self.BG, foreground=self.MUTED, font=("Segoe UI", 9))
        style.configure("Section.TLabel", background=self.BG, foreground=self.FG, font=("Segoe UI", 17, "bold"))
        style.configure("CardTitle.TLabel", background=self.PANEL, foreground=self.FG, font=("Segoe UI", 10, "bold"))
        style.configure("TButton", font=("Segoe UI", 9, "bold"), padding=(12, 9), background=self.PANEL_3, foreground=self.FG, borderwidth=0)
        style.map("TButton", background=[("active", "#30476c"), ("disabled", "#172338")], foreground=[("disabled", "#61718b")])
        style.configure("Accent.TButton", background=self.ACCENT, foreground="#071127", padding=(15, 10))
        style.map("Accent.TButton", background=[("active", self.ACCENT_BRIGHT), ("disabled", "#394866")])
        style.configure("TEntry", fieldbackground=self.PANEL_2, foreground=self.FG, insertcolor=self.FG, padding=9, bordercolor=self.PANEL_3)
        style.configure("TCombobox", fieldbackground=self.PANEL_2, background=self.PANEL_2, foreground=self.FG, arrowcolor=self.FG, padding=7)
        style.map("TCombobox", fieldbackground=[("readonly", self.PANEL_2)], foreground=[("readonly", self.FG)])
        style.configure("TNotebook", background=self.BG, borderwidth=0, tabmargins=(0, 0, 0, 0))
        style.configure("TNotebook.Tab", background=self.PANEL, foreground=self.MUTED, padding=(20, 12), font=("Segoe UI", 9, "bold"), borderwidth=0)
        style.map("TNotebook.Tab", background=[("selected", self.PANEL_2)], foreground=[("selected", self.CYAN)])
        style.configure("Treeview", background=self.PANEL, fieldbackground=self.PANEL, foreground=self.FG, rowheight=34, borderwidth=0, font=("Cascadia Code", 9))
        style.configure("Treeview.Heading", background=self.PANEL_2, foreground=self.MUTED, font=("Segoe UI", 8, "bold"), relief="flat", padding=(9, 9))
        style.map("Treeview", background=[("selected", "#304b78")], foreground=[("selected", "#ffffff")])
        style.configure("Horizontal.TProgressbar", troughcolor=self.PANEL_2, background=self.CYAN, bordercolor=self.PANEL_2, lightcolor=self.CYAN, darkcolor=self.CYAN)
        style.configure("TCheckbutton", background=self.PANEL_2, foreground=self.FG, font=("Segoe UI", 9))
        style.map("TCheckbutton", background=[("active", self.PANEL_2)], foreground=[("active", self.FG)])
        style.configure("TSeparator", background=self.PANEL_3)

    def _build_ui(self) -> None:
        outer = ttk.Frame(self.root, padding=(28, 22, 28, 18))
        outer.pack(fill="both", expand=True)

        header = ttk.Frame(outer)
        header.pack(fill="x", pady=(0, 17))
        brand = ttk.Frame(header)
        brand.pack(side="left", fill="x", expand=True)
        title_row = ttk.Frame(brand)
        title_row.pack(anchor="w")
        ttk.Label(title_row, text="◈", foreground=self.CYAN, font=("Segoe UI Symbol", 28, "bold"), background=self.BG).pack(side="left", padx=(0, 10))
        ttk.Label(title_row, text=APP_NAME, style="Title.TLabel").pack(side="left")
        self.tagline_label = ttk.Label(brand, text="", style="Eyebrow.TLabel")
        self.tagline_label.pack(anchor="w", padx=(47, 0), pady=(2, 0))

        controls = ttk.Frame(header)
        controls.pack(side="right", anchor="n", pady=(5, 0))
        self.language_label = ttk.Label(controls, text="🌐 Language", style="Muted.TLabel")
        self.language_label.pack(anchor="e", pady=(0, 4))
        self.language_combo = ttk.Combobox(controls, textvariable=self.language_name, values=list(LANGUAGES), state="readonly", width=16)
        self.language_combo.pack(anchor="e")
        self.language_combo.bind("<<ComboboxSelected>>", self._on_language_change)
        self.version_label = ttk.Label(controls, text=f"✦  v{APP_VERSION}", style="Muted.TLabel")
        self.version_label.pack(anchor="e", pady=(7, 0))

        # File overview card
        file_card = ttk.Frame(outer, style="Card.TFrame", padding=(17, 14))
        file_card.pack(fill="x", pady=(0, 16))
        file_top = ttk.Frame(file_card, style="Card.TFrame")
        file_top.pack(fill="x")
        self.file_icon = ttk.Label(file_top, text="📦", background=self.PANEL, foreground=self.CYAN, font=("Segoe UI Emoji", 22))
        self.file_icon.pack(side="left", padx=(0, 12))
        file_info = ttk.Frame(file_top, style="Card.TFrame")
        file_info.pack(side="left", fill="x", expand=True)
        self.file_name_label = ttk.Label(file_info, text="", style="CardTitle.TLabel")
        self.file_name_label.pack(anchor="w")
        self.file_path_label = ttk.Label(file_info, text="", style="CardMuted.TLabel")
        self.file_path_label.pack(anchor="w", pady=(3, 0))
        actions = ttk.Frame(file_top, style="Card.TFrame")
        actions.pack(side="right")
        self.open_folder_button = ttk.Button(actions, text="📁  Open folder", command=self.open_folder)
        self.open_folder_button.pack(side="left", padx=(0, 8))
        self.choose_button = ttk.Button(actions, text="📂  Choose file", style="Accent.TButton", command=self.choose_file)
        self.choose_button.pack(side="left")

        meta = ttk.Frame(file_card, style="Card.TFrame")
        meta.pack(fill="x", pady=(12, 0))
        self.meta_name = ttk.Label(meta, text="", style="CardMuted.TLabel")
        self.meta_name.pack(side="left", padx=(0, 26))
        self.meta_size = ttk.Label(meta, text="", style="CardMuted.TLabel")
        self.meta_size.pack(side="left", padx=(0, 26))
        self.meta_modified = ttk.Label(meta, text="", style="CardMuted.TLabel")
        self.meta_modified.pack(side="left")

        self.notebook = ttk.Notebook(outer)
        self.notebook.pack(fill="both", expand=True)
        self.hash_tab = ttk.Frame(self.notebook, padding=(2, 18, 2, 2))
        self.signature_tab = ttk.Frame(self.notebook, padding=(2, 18, 2, 2))
        self.notebook.add(self.hash_tab, text="  🔐  HASH STUDIO  ")
        self.notebook.add(self.signature_tab, text="  🛡️  SIGNATURE INSPECTOR  ")
        self._build_hash_tab()
        self._build_signature_tab()

        footer = ttk.Frame(outer)
        footer.pack(fill="x", pady=(14, 0))
        self.footer_label = ttk.Label(footer, text="", style="Muted.TLabel")
        self.footer_label.pack(side="left")
        self.about_button = ttk.Button(footer, text="✨  About", command=self.show_about)
        self.about_button.pack(side="right")
        self._set_file_placeholder()

    def _build_hash_tab(self) -> None:
        self.hash_title_label = ttk.Label(self.hash_tab, text="", style="Section.TLabel")
        self.hash_title_label.pack(anchor="w")
        self.hash_subtitle_label = ttk.Label(self.hash_tab, text="", style="Muted.TLabel")
        self.hash_subtitle_label.pack(anchor="w", pady=(4, 13))

        algo_card = ttk.Frame(self.hash_tab, style="Inset.TFrame", padding=(14, 11))
        algo_card.pack(fill="x", pady=(0, 12))
        algo_header = ttk.Frame(algo_card, style="Inset.TFrame")
        algo_header.pack(fill="x", pady=(0, 7))
        self.algorithm_title = ttk.Label(algo_header, text="", background=self.PANEL_2, foreground=self.CYAN, font=("Segoe UI", 8, "bold"))
        self.algorithm_title.pack(side="left")
        self.select_none_button = ttk.Button(algo_header, text="Select none", command=lambda: self.set_algorithms(False))
        self.select_none_button.pack(side="right", padx=(7, 0))
        self.select_all_button = ttk.Button(algo_header, text="Select all", command=lambda: self.set_algorithms(True))
        self.select_all_button.pack(side="right")
        algo_grid = ttk.Frame(algo_card, style="Inset.TFrame")
        algo_grid.pack(fill="x")
        for index, name in enumerate(HASH_ALGORITHMS):
            cb = ttk.Checkbutton(algo_grid, text=name, variable=self.selected_algorithms[name])
            cb.grid(row=index // 5, column=index % 5, sticky="w", padx=(0, 22), pady=3)

        table_card = ttk.Frame(self.hash_tab, style="Card.TFrame", padding=(12, 12))
        table_card.pack(fill="both", expand=True)
        table_header = ttk.Frame(table_card, style="Card.TFrame")
        table_header.pack(fill="x", pady=(0, 9))
        self.table_heading = ttk.Label(table_header, text="🔐  FINGERPRINT RESULTS", background=self.PANEL, foreground=self.FG, font=("Segoe UI", 9, "bold"))
        self.table_heading.pack(side="left")
        self.calculate_button = ttk.Button(table_header, text="⚡  Calculate hashes", style="Accent.TButton", command=self.start_hash_calculation)
        self.calculate_button.pack(side="right")
        tree_frame = ttk.Frame(table_card, style="Card.TFrame")
        tree_frame.pack(fill="both", expand=True)
        self.hash_tree = ttk.Treeview(tree_frame, columns=("algorithm", "digest"), show="headings", selectmode="browse")
        self.hash_tree.heading("algorithm", text="ALGORITHM")
        self.hash_tree.heading("digest", text="DIGEST / FINGERPRINT")
        self.hash_tree.column("algorithm", width=145, stretch=False, anchor="w")
        self.hash_tree.column("digest", width=720, stretch=True, anchor="w")
        scroll = ttk.Scrollbar(tree_frame, orient="vertical", command=self.hash_tree.yview)
        self.hash_tree.configure(yscrollcommand=scroll.set)
        self.hash_tree.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")
        self.hash_tree.bind("<Double-1>", lambda _event: self.copy_selected_hash())

        progress_row = ttk.Frame(table_card, style="Card.TFrame")
        progress_row.pack(fill="x", pady=(10, 0))
        self.progress = ttk.Progressbar(progress_row, mode="determinate", maximum=100, style="Horizontal.TProgressbar")
        self.progress.pack(fill="x", expand=True, side="left")
        self.progress_text = ttk.Label(progress_row, text="0%", style="CardMuted.TLabel")
        self.progress_text.pack(side="right", padx=(10, 0))

        action_row = ttk.Frame(self.hash_tab)
        action_row.pack(fill="x", pady=(10, 11))
        self.hash_status_label = ttk.Label(action_row, textvariable=self.hash_status, style="Muted.TLabel")
        self.hash_status_label.pack(side="left", fill="x", expand=True)
        self.export_button = ttk.Button(action_row, text="💾  Export report", command=self.export_report)
        self.export_button.pack(side="right", padx=(8, 0))
        self.copy_all_button = ttk.Button(action_row, text="📑  Copy all", command=self.copy_all_hashes)
        self.copy_all_button.pack(side="right", padx=(8, 0))
        self.copy_selected_button = ttk.Button(action_row, text="📋  Copy selected", command=self.copy_selected_hash)
        self.copy_selected_button.pack(side="right")

        compare_card = ttk.Frame(self.hash_tab, style="Inset.TFrame", padding=(14, 11))
        compare_card.pack(fill="x")
        self.compare_title_label = ttk.Label(compare_card, text="", background=self.PANEL_2, foreground=self.CYAN, font=("Segoe UI", 8, "bold"))
        self.compare_title_label.pack(anchor="w", pady=(0, 8))
        compare_row = ttk.Frame(compare_card, style="Inset.TFrame")
        compare_row.pack(fill="x")
        self.compare_combo = ttk.Combobox(compare_row, textvariable=self.compare_algorithm, values=list(HASH_ALGORITHMS), state="readonly", width=14)
        self.compare_combo.pack(side="left", padx=(0, 9))
        self.expected_entry = ttk.Entry(compare_row, textvariable=self.expected_hash)
        self.expected_entry.pack(side="left", fill="x", expand=True, padx=(0, 9))
        self.verify_button = ttk.Button(compare_row, text="✓  Verify", style="Accent.TButton", command=self.compare_hash)
        self.verify_button.pack(side="right")
        self.compare_label = ttk.Label(compare_card, textvariable=self.compare_status, background=self.PANEL_2, foreground=self.MUTED, font=("Segoe UI", 9))
        self.compare_label.pack(anchor="w", pady=(8, 0))
        self.security_note = ttk.Label(self.hash_tab, text="", style="Muted.TLabel", wraplength=1050)
        self.security_note.pack(anchor="w", pady=(9, 0))

    def _build_signature_tab(self) -> None:
        self.signature_title_label = ttk.Label(self.signature_tab, text="", style="Section.TLabel")
        self.signature_title_label.pack(anchor="w")
        self.signature_subtitle_label = ttk.Label(self.signature_tab, text="", style="Muted.TLabel")
        self.signature_subtitle_label.pack(anchor="w", pady=(4, 13))

        status_card = ttk.Frame(self.signature_tab, style="Card.TFrame", padding=(17, 15))
        status_card.pack(fill="x", pady=(0, 13))
        status_header = ttk.Frame(status_card, style="Card.TFrame")
        status_header.pack(fill="x")
        self.signature_status_heading = ttk.Label(status_header, text="", style="CardMuted.TLabel")
        self.signature_status_heading.pack(side="left")
        self.signature_status_label = tk.Label(status_header, textvariable=self.signature_status, bg=self.PANEL, fg=self.YELLOW, font=("Segoe UI", 11, "bold"))
        self.signature_status_label.pack(side="right")
        self.signature_message_label = tk.Label(status_card, textvariable=self.signature_message, bg=self.PANEL, fg=self.MUTED, font=("Segoe UI", 9), anchor="w", justify="left", wraplength=1020)
        self.signature_message_label.pack(fill="x", pady=(11, 0))

        cert_card = ttk.Frame(self.signature_tab, style="Card.TFrame", padding=(17, 12))
        cert_card.pack(fill="both", expand=True)
        self.certificate_heading = ttk.Label(cert_card, text="📜  CERTIFICATE DETAILS", style="CardTitle.TLabel")
        self.certificate_heading.pack(anchor="w", pady=(0, 8))
        fields = [
            ("signer", "SignerSubject"), ("issuer", "SignerIssuer"), ("thumbprint", "Thumbprint"),
            ("serial", "SerialNumber"), ("valid_from", "NotBefore"), ("valid_until", "NotAfter"),
            ("timestamp_signer", "TimestampSigner"), ("timestamp_present", "HasTimestamp"),
        ]
        for index, (label_key, data_key) in enumerate(fields):
            row = ttk.Frame(cert_card, style="Card.TFrame")
            row.pack(fill="x", pady=6)
            label = ttk.Label(row, text="", style="CardMuted.TLabel", width=23)
            label.pack(side="left", anchor="w")
            value = tk.StringVar(value="—")
            self.signature_fields[data_key] = value
            val_label = tk.Label(row, textvariable=value, bg=self.PANEL, fg=self.FG, font=("Cascadia Code", 9), anchor="w", justify="left", wraplength=790)
            val_label.pack(side="left", fill="x", expand=True)
            setattr(self, f"signature_label_{data_key}", label)
            if index != len(fields) - 1:
                ttk.Separator(cert_card, orient="horizontal").pack(fill="x", pady=(4, 0))
        self.signature_check_button = ttk.Button(self.signature_tab, text="🛡️  Check signature", style="Accent.TButton", command=self.start_signature_check)
        self.signature_check_button.pack(anchor="e", pady=(13, 0))
        self.signature_note = ttk.Label(self.signature_tab, text="", style="Muted.TLabel", wraplength=1050)
        self.signature_note.pack(anchor="w", pady=(9, 0))

    def apply_language(self, code: str) -> None:
        self.language_code = code if code in TEXT else "en"
        self.root.title(f"{APP_NAME}  •  File Integrity & Signature Intelligence")
        self.tagline_label.configure(text=self.t("tagline"))
        self.language_label.configure(text=self.t("language"))
        self.choose_button.configure(text=self.t("choose_file"))
        self.open_folder_button.configure(text=self.t("open_folder"))
        self.notebook.tab(self.hash_tab, text=f"  {self.t('hash_tab')}  ")
        self.notebook.tab(self.signature_tab, text=f"  {self.t('signature_tab')}  ")
        self.hash_title_label.configure(text=self.t("hash_title"))
        self.hash_subtitle_label.configure(text=self.t("hash_subtitle"))
        self.algorithm_title.configure(text=self.t("algorithms"))
        self.select_all_button.configure(text=self.t("select_all"))
        self.select_none_button.configure(text=self.t("select_none"))
        self.calculate_button.configure(text=self.t("calculate"))
        self.hash_tree.heading("algorithm", text=self.t("algorithm"))
        self.hash_tree.heading("digest", text=self.t("digest"))
        self.copy_selected_button.configure(text=self.t("copy_selected"))
        self.copy_all_button.configure(text=self.t("copy_all"))
        self.export_button.configure(text=self.t("export"))
        self.compare_title_label.configure(text=self.t("compare_title"))
        self.verify_button.configure(text=self.t("verify"))
        self.signature_title_label.configure(text=self.t("signature_title"))
        self.signature_subtitle_label.configure(text=self.t("signature_subtitle"))
        self.signature_status_heading.configure(text=self.t("signature_status"))
        self.signature_check_button.configure(text=self.t("check_signature"))
        self.certificate_heading.configure(text="📜  " + self.t("signature_result"))
        self.footer_label.configure(text=self.t("footer"))
        self.about_button.configure(text=f"✨  {self.t('about')}")
        self.security_note.configure(text=self.t("security_note"))
        self.signature_note.configure(text=self.t("signature_note"))
        labels = {
            "SignerSubject": "signer", "SignerIssuer": "issuer", "Thumbprint": "thumbprint", "SerialNumber": "serial",
            "NotBefore": "valid_from", "NotAfter": "valid_until", "TimestampSigner": "timestamp_signer", "HasTimestamp": "timestamp_present",
        }
        for data_key, label_key in labels.items():
            getattr(self, f"signature_label_{data_key}").configure(text=self.t(label_key))
        if self.current_file:
            self._display_file_metadata(self.current_file)
        else:
            self._set_file_placeholder()
        if self.hash_results:
            self.hash_status.set(self.t("calculated", count=len(self.hash_results)))
        else:
            self.hash_status.set(self.t("ready"))
        if self.signature_data:
            self._show_signature(self.signature_data)
        else:
            self.signature_status.set(self.t("not_checked"))
            self.signature_message.set(self.t("signature_prompt"))
        if not self.compare_status.get():
            self.compare_status.set(self.t("compare_prompt"))

    def _on_language_change(self, _event: tk.Event | None = None) -> None:
        self.apply_language(LANGUAGES.get(self.language_name.get(), "en"))

    def _set_file_placeholder(self) -> None:
        self.file_name_label.configure(text=self.t("no_file"))
        self.file_path_label.configure(text=self.t("drag_hint"))
        self.meta_name.configure(text=f"✦  {self.t('file_name')}: —")
        self.meta_size.configure(text=f"◉  {self.t('file_size')}: —")
        self.meta_modified.configure(text=f"◷  {self.t('modified')}: —")

    def _display_file_metadata(self, path: Path) -> None:
        try:
            stat = path.stat()
            modified = datetime.fromtimestamp(stat.st_mtime).astimezone().strftime("%Y-%m-%d %H:%M:%S %Z")
            self.file_name_label.configure(text=f"📄  {path.name}")
            self.file_path_label.configure(text=str(path))
            self.meta_name.configure(text=f"✦  {self.t('file_name')}: {path.name}")
            self.meta_size.configure(text=f"◉  {self.t('file_size')}: {format_bytes(stat.st_size)}")
            self.meta_modified.configure(text=f"◷  {self.t('modified')}: {modified}")
        except OSError:
            self._set_file_placeholder()

    def choose_file(self) -> None:
        selected = filedialog.askopenfilename(
            title=self.t("select_file_title"),
            filetypes=[(self.t("all_files"), "*.*")],
        )
        if selected:
            self.set_file(Path(selected))

    def set_file(self, path: Path) -> None:
        try:
            if not path.is_file() or not os.access(path, os.R_OK):
                raise OSError
        except OSError:
            messagebox.showerror(APP_NAME, self.t("file_missing"))
            return
        self.job_id += 1  # Invalidate any work for the previously selected file.
        self.current_file = path
        self.hash_results.clear()
        self.signature_data = None
        self.signature_check_button.configure(state="normal")
        for item in self.hash_tree.get_children():
            self.hash_tree.delete(item)
        self._display_file_metadata(path)
        self.progress.configure(value=0)
        self.progress_text.configure(text="0%")
        self.hash_status.set(self.t("ready"))
        self.compare_status.set(self.t("compare_prompt"))
        self.compare_label.configure(foreground=self.MUTED)
        self.signature_status.set(self.t("not_checked"))
        self.signature_status_label.configure(fg=self.YELLOW)
        self.signature_message.set(self.t("signature_prompt"))
        for value in self.signature_fields.values():
            value.set(self.t("no_value"))
        self.start_hash_calculation()

    def set_algorithms(self, enabled: bool) -> None:
        for variable in self.selected_algorithms.values():
            variable.set(enabled)

    def start_hash_calculation(self) -> None:
        if not self.current_file:
            messagebox.showinfo(APP_NAME, self.t("choose_first"))
            return
        algorithms = [name for name, variable in self.selected_algorithms.items() if variable.get()]
        if not algorithms:
            messagebox.showwarning(APP_NAME, self.t("empty_algorithms"))
            return
        self.job_id += 1
        job = self.job_id
        path = self.current_file
        self.hash_results = {}
        for item in self.hash_tree.get_children():
            self.hash_tree.delete(item)
        self.hash_status.set(self.t("working"))
        self.progress.configure(value=0)
        self.progress_text.configure(text="0%")
        self.calculate_button.configure(state="disabled")

        def worker() -> None:
            try:
                def progress(bytes_read: int, total: int) -> None:
                    self.jobs.put(("progress", (bytes_read, total), job))
                result = calculate_hashes(path, algorithms, progress)
                self.jobs.put(("hash", result, job))
            except Exception as exc:
                self.jobs.put(("hash_error", str(exc), job))
        threading.Thread(target=worker, name="HashSignCheck-HashWorker", daemon=True).start()

    def start_signature_check(self) -> None:
        if not self.current_file:
            messagebox.showinfo(APP_NAME, self.t("choose_first"))
            return
        self.signature_status.set(self.t("checking"))
        self.signature_status_label.configure(fg=self.YELLOW)
        self.signature_message.set(self.t("checking"))
        self.signature_check_button.configure(state="disabled")
        job = self.job_id
        path = self.current_file

        def worker() -> None:
            try:
                result = check_authenticode(path)
                self.jobs.put(("signature", result, job))
            except Exception as exc:
                self.jobs.put(("signature_error", str(exc), job))
        threading.Thread(target=worker, name="HashSignCheck-SignatureWorker", daemon=True).start()

    def _poll_jobs(self) -> None:
        try:
            while True:
                kind, result, job = self.jobs.get_nowait()
                if job != self.job_id:
                    continue
                if kind == "progress":
                    read, total = result  # type: ignore[misc]
                    percent = 100 if total == 0 else min(100, int(read * 100 / total))
                    self.progress.configure(value=percent)
                    self.progress_text.configure(text=f"{percent}%")
                elif kind == "hash":
                    self.hash_results = result  # type: ignore[assignment]
                    for item in self.hash_tree.get_children():
                        self.hash_tree.delete(item)
                    for algorithm in HASH_ALGORITHMS:
                        if algorithm in self.hash_results:
                            self.hash_tree.insert("", "end", values=(algorithm, self.hash_results[algorithm]))
                    self.progress.configure(value=100)
                    self.progress_text.configure(text="100%")
                    self.hash_status.set(self.t("calculated", count=len(self.hash_results)))
                    self.calculate_button.configure(state="normal")
                elif kind == "hash_error":
                    self.hash_status.set(self.t("hash_error", error=result))
                    self.calculate_button.configure(state="normal")
                elif kind == "signature":
                    self.signature_data = result  # type: ignore[assignment]
                    self._show_signature(self.signature_data)
                    self.signature_check_button.configure(state="normal")
                elif kind == "signature_error":
                    self.signature_status.set(self.t("unknown"))
                    self.signature_status_label.configure(fg=self.YELLOW)
                    self.signature_message.set(self.t("signature_error", error=result))
                    self.signature_check_button.configure(state="normal")
        except queue.Empty:
            pass
        self.root.after(90, self._poll_jobs)

    def _show_signature(self, data: dict[str, object]) -> None:
        status = str(data.get("Status", "Unknown"))
        status_map = {
            "Valid": ("valid", self.GREEN),
            "NotSigned": ("not_signed", self.YELLOW),
            "HashMismatch": ("hash_mismatch", self.RED),
            "NotTrusted": ("not_trusted", self.RED),
        }
        key, color = status_map.get(status, ("unknown", self.YELLOW))
        self.signature_status.set(self.t(key))
        self.signature_status_label.configure(fg=color)
        self.signature_message.set(str(data.get("StatusMessage") or self.t("signature_done")))
        for field, variable in self.signature_fields.items():
            value: object = data.get(field, self.t("no_value"))
            if field == "HasTimestamp":
                value = self.t("yes") if value else self.t("no")
            variable.set(str(value) if value not in (None, "") else self.t("no_value"))

    def copy_selected_hash(self) -> None:
        selected = self.hash_tree.selection()
        if not selected:
            messagebox.showinfo(APP_NAME, self.t("select_row"))
            return
        values = self.hash_tree.item(selected[0], "values")
        self.root.clipboard_clear()
        self.root.clipboard_append(values[1])
        self.hash_status.set(self.t("copied", name=values[0]))

    def copy_all_hashes(self) -> None:
        if not self.hash_results:
            messagebox.showinfo(APP_NAME, self.t("no_hashes"))
            return
        content = "\n".join(f"{name}: {self.hash_results[name]}" for name in HASH_ALGORITHMS if name in self.hash_results)
        self.root.clipboard_clear()
        self.root.clipboard_append(content)
        self.hash_status.set(self.t("copied_all"))

    def compare_hash(self) -> None:
        if not self.hash_results:
            messagebox.showinfo(APP_NAME, self.t("no_hashes"))
            return
        algorithm = self.compare_algorithm.get()
        expected = "".join(self.expected_hash.get().split()).lower()
        actual = self.hash_results.get(algorithm, "")
        if not expected:
            self.compare_status.set(self.t("compare_missing"))
            self.compare_label.configure(foreground=self.YELLOW)
            return
        if not actual or any(ch not in "0123456789abcdef" for ch in expected) or len(expected) != len(actual):
            self.compare_status.set(self.t("compare_invalid"))
            self.compare_label.configure(foreground=self.YELLOW)
            return
        if hmac.compare_digest(expected, actual):
            self.compare_status.set(self.t("compare_match"))
            self.compare_label.configure(foreground=self.GREEN)
        else:
            self.compare_status.set(self.t("compare_mismatch"))
            self.compare_label.configure(foreground=self.RED)

    def export_report(self) -> None:
        if not self.hash_results or not self.current_file:
            messagebox.showinfo(APP_NAME, self.t("report_empty"))
            return
        default_name = f"{self.current_file.name}.hashsigncheck.json"
        destination = filedialog.asksaveasfilename(
            title=self.t("report_title"),
            defaultextension=".json",
            initialfile=default_name,
            filetypes=[(self.t("json_files"), "*.json")],
        )
        if not destination:
            return
        stat = self.current_file.stat()
        report = {
            "application": APP_NAME,
            "version": APP_VERSION,
            "generated_at_utc": datetime.now().astimezone().isoformat(),
            "file": {
                "name": self.current_file.name,
                "path": str(self.current_file.resolve()),
                "size_bytes": stat.st_size,
                "modified_at": datetime.fromtimestamp(stat.st_mtime).astimezone().isoformat(),
            },
            "hashes": self.hash_results,
            "signature": self.signature_data,
            "disclaimer": "A matching hash proves content equality only. A valid Authenticode signature does not guarantee that a file is harmless.",
        }
        try:
            Path(destination).write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
        except OSError as exc:
            messagebox.showerror(APP_NAME, str(exc))
            return
        self.hash_status.set(self.t("report_saved", path=destination))

    def open_folder(self) -> None:
        if not self.current_file:
            messagebox.showinfo(APP_NAME, self.t("choose_first"))
            return
        try:
            if os.name == "nt":
                os.startfile(self.current_file.parent)  # type: ignore[attr-defined]
            elif sys.platform == "darwin":
                subprocess.Popen(["open", str(self.current_file.parent)])
            else:
                subprocess.Popen(["xdg-open", str(self.current_file.parent)])
        except Exception:
            messagebox.showerror(APP_NAME, self.t("folder_error"))

    def show_about(self) -> None:
        messagebox.showinfo(APP_NAME, self.t("about_text", version=APP_VERSION))


def main() -> None:
    root = tk.Tk()
    app = HashSignCheckApp(root)
    root.bind("<Control-o>", lambda _event: app.choose_file())
    root.bind("<Control-O>", lambda _event: app.choose_file())
    root.bind("<Control-Shift-c>", lambda _event: app.copy_all_hashes())
    root.mainloop()


if __name__ == "__main__":
    main()
