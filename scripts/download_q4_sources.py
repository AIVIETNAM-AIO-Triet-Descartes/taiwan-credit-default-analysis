"""Tải/kiểm tra snapshot FSC theo manifest đã đối chiếu; chỉ dùng thư viện chuẩn."""
import argparse
import hashlib
import json
from pathlib import Path
import sys
import urllib.request

ROOT = Path(__file__).resolve().parents[1]


def verify(blob, entry):
    """Chặn trang HTML giả PDF hoặc dữ liệu khác snapshot nhóm đã kiểm tra."""
    if not blob.startswith(b"%PDF"):
        raise ValueError(f"{entry['period']}: nội dung không phải PDF")
    if len(blob) != entry["bytes"] or hashlib.sha256(blob).hexdigest() != entry["sha256"]:
        raise ValueError(f"{entry['period']}: khác snapshot đã kiểm tra; cần đối chiếu nguồn, không tự đổi hash")


def main():
    # Terminal Windows có thể dùng bảng mã không biểu diễn đủ tiếng Việt.
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify-only", action="store_true", help="Chỉ kiểm tra file local, không dùng mạng")
    parser.add_argument("--output-dir", type=Path, default=ROOT / "data/raw/q4_fsc")
    args = parser.parse_args()
    manifest_path = ROOT / "docs" / "member_docs" / "quynh" / "q4_fsc_manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    entries = manifest["reports"]
    if [entry["period"] for entry in entries] != [f"2005-{m:02d}" for m in range(4, 10)]:
        raise ValueError("Manifest phải chứa đúng sáu tháng, thứ tự 2005-04..2005-09")
    if not args.verify_only:
        args.output_dir.mkdir(parents=True, exist_ok=True)
    for entry in entries:
        path = args.output_dir / entry["filename"]
        if path.is_file():
            verify(path.read_bytes(), entry)
            print(f"OK local: {entry['period']} — {path.name}")
            continue
        if args.verify_only:
            raise FileNotFoundError(f"Thiếu {path}; chạy lại không có --verify-only để tải")
        request = urllib.request.Request(entry["url"], headers={"User-Agent": "TaiwanCreditDefaultStudentProject/1.0"})
        with urllib.request.urlopen(request, timeout=60) as response:
            blob = response.read()
        verify(blob, entry)
        # Không ghi đè file tồn tại, kể cả nếu một tiến trình khác vừa tạo file đó.
        with path.open("xb") as output:
            output.write(blob)
        print(f"Downloaded and verified: {entry['period']} — {path.name}")
    print(f"6/6 PDF đúng snapshot. Thư mục: {args.output_dir.resolve()}")


if __name__ == "__main__":
    main()
