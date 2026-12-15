"""Ghép lời dặn + bảng thuật ngữ thành he-thong.md của một thư mục việc."""
import sys
from pathlib import Path
G = Path(__file__).resolve().parent.parent
thu = Path(sys.argv[1])
s = (G / 'tieng-viet/loi-dan.md').read_text(encoding='utf-8') + (G / 'tieng-viet/thuat-ngu.md').read_text(encoding='utf-8')
(thu / 'he-thong.md').write_text(s, encoding='utf-8')
print('he-thong.md', len(s), 'ky tu')
