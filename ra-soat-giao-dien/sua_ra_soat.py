"""Sửa sau đợt rà giao diện 16/12/2026: tính bản mới cho các khóa lỗi, ghi vào tieng-viet/sua-tay.json và bảng lỗi.
Chạy lại an toàn (tính từ bản dịch lô gốc + sửa tay cũ)."""
import json, re, sys
from pathlib import Path
G = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(G / 'cong-cu'))
from chung import lam_phang, doc_json
from bao_ve import bi_bao_ve
en = lam_phang(doc_json(G / 'reference/en.json')); vi = lam_phang(doc_json(G / 'locales/vi-VN.json'))
p_sua = G / 'tieng-viet/sua-tay.json'; sua = json.loads(p_sua.read_text(encoding='utf-8'))
moi, bang = {}, []

def dat(k, v, cho, ly_do):
    cu = sua.get(k, vi[k])
    if cu != v:
        moi[k] = v; bang.append((cho, en[k], cu, v, ly_do, k))

# 1. Lỗi hệ thống (thay có quy tắc)
for k in en:
    if bi_bao_ve(k): continue
    v0 = sua.get(k, vi[k]); v = v0; e = en[k]
    if re.search(r'\bConnectors?\b', e): v = re.sub(r'mục Connectors|Connectors', 'mục Kết nối', v).replace('mục mục', 'mục')
    v = re.sub(r'(?i)hosted[- ]review', 'PR/MR', v)
    v = v.replace('Staged Changes', 'Thay đổi đã stage').replace('hay Changes', 'hay Thay đổi')
    v = v.replace('Source Control AI', 'AI quản lý mã nguồn').replace('Source Control', 'Quản lý mã nguồn')
    v = v.replace('Chọn base mà', 'Chọn mốc mà')
    if re.search(r'\bplaceholder', e) and '{{' not in e: v = re.sub(r'\bplaceholder\b', 'biến giữ chỗ', v)
    if re.search(r'(?i)\[optional\]', e): v = v.replace('[Tùy chọn]', '[Không bắt buộc]')
    if re.search(r'(?i)\(optional\)', e): v = re.sub(r'\((?:T|t)ùy chọn\)', '(không bắt buộc)', v)
    if re.match(r'Optional\.', e): v = re.sub(r'^Tùy chọn\.', 'Không bắt buộc.', v)
    if re.search(r'\bTasks\b', e):
        v = re.sub(r'Nguồn việc', 'Nguồn công việc', v)
        v = re.sub(r'(?<![Cc]ông )\b(trang |nút |trong |vòng )?Việc\b', lambda m: (m.group(1) or '') + 'Công việc', v)
    if re.fullmatch(r'Assignees?', e): v = 'Giao cho'
    if v != v0:
        loai = 'hệ thống'
        dat(k, v, 'nhiều màn hình', 'thống nhất thuật ngữ / còn tiếng Anh (luật máy: kiem_chuoi.LUAT_NHAT_QUAN)')

# 2. Lỗi lẻ (sửa tay)
LE = {
 'settings.automaticUpdates.modeAuto': ('Tự cài', 'Cài đặt › Chung › Cách cập nhật', '"Install" bị dịch "Cài đặt", trùng tên trang Cài đặt'),
 'auto.components.skills.SkillFreshnessStatusPill.upToDate': ('Đã cập nhật', 'Cài đặt › Điều phối', '"Up to date" là trạng thái, không phải "mới nhất"; thống nhất với chỗ khác'),
 'components.settings.voice.cleanup.title': ('Làm gọn', 'Cài đặt › Giọng nói', 'Cleanup = làm gọn văn bản đọc chính tả, không phải "chỉnh sửa"'),
 'components.settings.voice.cleanup.label': ('Làm gọn bằng AI', 'Cài đặt › Giọng nói', 'như trên'),
 'auto.components.settings.MobilePairingConnectionOptions.relayCell': ('Ô relay', 'Cài đặt › Di động', 'còn tiếng Anh và đảo chữ ("Cell relay")'),
 'auto.components.settings.OrchestrationPane.07641b9768': ('Skill điều phối', 'Cài đặt › Điều phối', 'orchestration = điều phối (bảng thuật ngữ)'),
 'auto.components.settings.OrchestrationSetupCard.2777ff0fdc': ('Skill điều phối', 'Cài đặt › Điều phối', 'như trên'),
 'auto.components.settings.GitPane.074f7aa0d6': ('Mốc so sánh mặc định', 'Cài đặt › Git', '"Base" còn tiếng Anh; thống nhất với mục tìm kiếm'),
 'auto.components.settings.git.search.1ad8060ddc': ('Mốc so sánh mặc định', 'Cài đặt › tìm kiếm', 'như trên'),
 'auto.components.settings.artifacts.09f41ce46c': ('Hiện nút Artifact', 'Cài đặt › Artifact', 'tên mục là "Artifact" (thanh điều hướng)'),
 'auto.components.settings.artifacts.showButtonDescription': ('Hiện lối tắt Artifact trên thanh bên.', 'Cài đặt › Artifact', 'như trên'),
 'auto.components.settings.artifacts.howToTitle': ('Cách dùng Artifact', 'Cài đặt › Artifact', 'như trên'),
 'auto.components.settings.artifacts.manageStepDescription': ('Mở Artifact từ thanh bên để xem trước hoặc xóa liên kết.', 'Cài đặt › Artifact', 'như trên'),
 'auto.components.settings.shareSkills.showButton': ('Hiện nút Skill', 'Cài đặt › Chia sẻ skill', 'thống nhất "Skill"'),
 'auto.components.settings.shareSkills.showButtonDescription': ('Hiện lối tắt Skill trên thanh bên.', 'Cài đặt › Chia sẻ skill', 'như trên'),
 'auto.components.settings.shareSkills.57e360b791': ('Quản lý trong Skill', 'Cài đặt › Chia sẻ skill', 'như trên'),
 'settings.bots.lookAround.title': ('Quan sát', 'Cài đặt bot', '"Xem quanh" gượng'),
 'bots.settingsView.itemsStale.shortTitle': ('Coi là cũ sau', 'Cài đặt bot', '"Cũ sau" cụt nghĩa'),
 'auto.components.TaskPage.1a06219d5c': ('Đóng Công việc', 'Trang Công việc (nút X)', 'thống nhất tên trang Công việc'),
 'auto.components.mobile.slides.HomeSlide.a4c3f7b7aa': ('Công việc', 'Orca Mobile (bản xem trước)', 'thống nhất tên trang Công việc'),
 'settings.appearance.chat.fontPreview': ('Chữ Việt có dấu: Ở đây, những dòng mã đẹp như thơ.', 'Cài đặt › Giao diện trò chuyện', 'câu mẫu xem phông nên có đủ dấu tiếng Việt'),
 'auto.components.settings.CommitMessageAiPane.d5f0de6309': ('Tạo chi tiết khi mở Tạo PR', 'Cài đặt › Git', '"Create PR" còn tiếng Anh; thống nhất với bản ở cài đặt repo'),
 'auto.components.settings.CliSection.cbe55e4d48': ('Hiện trong File Explorer', 'Cài đặt › Chung', 'tên ứng dụng của Windows là "File Explorer"'),
 'keybindings.title.sidebarExplorerToggle': ('Hiện trình duyệt tệp', 'Cài đặt › Phím tắt', 'thống nhất với "Trình duyệt tệp"'),
}
for k, (v, cho, ly_do) in LE.items():
    dat(k, v, cho, ly_do)

sua.update(moi)
p_sua.write_text(json.dumps(sua, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
out = ['# Bảng lỗi rà giao diện (16/12/2026)', '',
       'Rà bằng cây trợ năng + ảnh của 51 màn hình (39 trang Cài đặt, thanh bên, Công việc, Tự động hóa, Orca Mobile, hộp Tạo workspace, bảng Chuyển đến, trang bot và chat, các tab thanh bên phải). Ảnh có nội dung riêng nên chỉ để ở máy (anh/, không đưa lên git).', '',
       '| Chỗ | Chữ gốc (EN) | Đang là | Sửa thành | Lý do | Khóa |', '|---|---|---|---|---|---|']
for cho, e, cu, v, ly, k in bang:
    f = lambda s: s.replace('|', '/').replace('\n', ' ')[:140]
    out.append(f'| {cho} | {f(e)} | {f(cu)} | {f(v)} | {ly} | `{k}` |')
(G / 'ra-soat-giao-dien/BANG-LOI.md').write_text('\n'.join(out) + '\n', encoding='utf-8')
print('sua', len(moi), 'khoa')
