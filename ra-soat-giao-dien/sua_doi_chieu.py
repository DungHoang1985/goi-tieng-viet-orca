"""Sửa sau đợt đối chiếu vi-VN.json với en.json (15/12/2026, Thủy Còi giao 6 nhóm).
Tính bản mới cho các khóa lỗi, ghi vào tieng-viet/sua-tay.json và ra-soat-giao-dien/BANG-LOI-DOI-CHIEU.md.
Chạy lại an toàn: chỉ ghi khi giá trị khác bản đang dùng (sửa tay cũ > bản lô).
Luật máy chặn tái phát: cong-cu/kiem_chuoi.py (LUAT_NHAT_QUAN, kiem_server, kiem_session, kiem_giu_tieng_anh)."""
import json, re, sys
from pathlib import Path
G = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(G / 'cong-cu'))
from chung import lam_phang, doc_json
from bao_ve import bi_bao_ve
en = lam_phang(doc_json(G / 'reference/en.json')); vi = lam_phang(doc_json(G / 'locales/vi-VN.json'))
p_sua = G / 'tieng-viet/sua-tay.json'; sua = json.loads(p_sua.read_text(encoding='utf-8'))
moi, bang = {}, []

def hien(k):
    return moi.get(k, sua.get(k, vi[k]))

def dat(k, v, nhom, ly_do):
    assert k in en, k
    assert not bi_bao_ve(k), f'khóa bảo vệ, gói không ghi đè được: {k}'
    cu = sua.get(k, vi[k])
    if cu != v:
        moi[k] = v; bang.append((nhom, en[k], cu, v, ly_do, k))

# ---- Nhóm 1: server / máy chủ -------------------------------------------------
# "server" (Orca, MCP, SSH, Discord, language server…) giữ "server"; "máy chủ" cho host và server chung.
SERVER = {
    'browser.sshRoute.forwardingBlockedTitle': 'Server SSH chặn lưu lượng trình duyệt',
    'auto.components.settings.AccountsPane.remoteServerFallback': 'server từ xa',
    'auto.components.settings.AccountsPane.accountScopeRemoteServerUnnamed': 'Server từ xa',
    'auto.components.settings.SshPane.syncedServerSingular': 'Đã đồng bộ {{count}} server',
    'auto.components.settings.SshPane.syncedServerPlural': 'Đã đồng bộ {{count}} server',
    'auto.components.settings.SshTargetForm.bc9854a353': 'Server của tôi',
    'auto.components.repo.repo.icon.d37b4e2641': 'Server',
    'bots.connectors.addAnotherServer': 'Thêm server khác',
}
for k, v in SERVER.items():
    dat(k, v, '1 server', 'server SSH/Orca/Discord giữ "server" (thuat-ngu.md §4)')
for k in ['browser.sshRoute.forwardingBlockedDescription', 'auto.components.settings.AccountsPane.remoteEmptyClaudeAccounts',
          'auto.components.settings.AccountsPane.remoteEmptyCodexAccounts', 'auto.components.settings.sshHostServer.hostNewer']:
    dat(k, hien(k).replace('Máy chủ', 'Server').replace('máy chủ', 'server'), '1 server', 'như trên')
for k in ['auto.components.settings.AccountsPane.remoteEmptyClaudeAccounts', 'auto.components.settings.AccountsPane.remoteEmptyCodexAccounts']:
    dat(k, hien(k).replace('Máy này dùng', 'Server này dùng'), '1 server', 'cùng câu đã gọi là "server" (phản biện)')
dat('auto.lib.rateLimits.errors.antigravityServerError', hien('auto.lib.rateLimits.errors.antigravityServerError').replace('lỗi server', 'lỗi máy chủ'),
    '1 server', '"server error" của dịch vụ ngoài là "lỗi máy chủ"')
# "WSL host" = "máy chủ WSL" (58 chỗ đã đúng, 9 chỗ "máy WSL")
for k, e in en.items():
    if bi_bao_ve(k) or not re.search(r'WSL hosts?\b', e):
        continue
    v = hien(k)
    v2 = re.sub(r'Mở Máy WSL', 'Mở mục Máy chủ WSL', v)
    v2 = re.sub(r'\bMáy WSL', 'Máy chủ WSL', v2); v2 = re.sub(r'\bmáy WSL', 'máy chủ WSL', v2)
    v2 = v2.replace('nhưng máy đang tắt', 'nhưng máy chủ đang tắt')
    if v2 != v:
        dat(k, v2, '1 server', '"WSL host" là "máy chủ WSL" như 58 chỗ khác')

# ---- Nhóm 2: Tasks = "Công việc" --------------------------------------------
VIEC = {
    'worktreeJumpPalette.matchLabel.task': 'Công việc',
    'auto.lib.worktreePaletteEvidence.linkedTask': 'Công việc được liên kết',
    'auto.components.TaskPage.0cbf7e5cf3': 'Chế độ công việc Linear',
    'auto.components.settings.appearance.search.0d5a74b606': 'công việc',
    'auto.components.settings.TaskSourceProviderCard.d2d9e9707b': 'Đã ẩn khỏi Công việc',
}
for k, v in VIEC.items():
    dat(k, v, '2 công việc', 'tên trang/mục Tasks là "Công việc"')
for k in ['auto.components.sidebar.WorkspaceKanbanDrawer.1975a4e480', 'auto.components.sidebar.WorkspaceKanbanDrawer.e02b0d92ff',
          'auto.components.sidebar.WorkspaceKanbanDrawer.b6c7d8e9f0', 'auto.components.TaskPage.609532fae7', 'auto.components.TaskPage.fe380f306c',
          'auto.components.task.project.source.combobox.chooseSource', 'auto.components.taskPageEmptyState.noProjectSourcesDescription',
          'auto.components.sidebar.LinearAgentSkillSetupPrompt.toastInstallSkillDescription',
          'auto.components.feature.wall.feature.wall.setup.checklist.localized.copy.06fe30fdb0',
          'auto.components.contextual.tours.contextual.tour.step.copy.tasks.filter.body',
          'auto.components.contextual.tours.contextual.tour.step.copy.tasks.start.body',
          'auto.components.settings.linear.agent.skill.install.cta.description']:
    v = hien(k)
    v2 = re.sub(r'(?<![Cc]ông )(?<![Ll]àm )\bviệc\b', 'công việc', v)
    v2 = re.sub(r'(?<![Cc]ông )(?<![Ll]àm )\bViệc\b', 'Công việc', v2)
    dat(k, v2, '2 công việc', 'task của Orca/Linear/GitHub là "công việc"')
dat('auto.components.mobile.MobileHero.b4ccce5cb7', hien('auto.components.mobile.MobileHero.b4ccce5cb7').replace('giao việc', 'khởi chạy công việc'),
    '2 công việc', '"kick off tasks" = khởi chạy công việc')
for k, e in en.items():  # "Task sources" còn sót trong câu (mở rộng sửa 16/12)
    if not bi_bao_ve(k) and re.search(r'(?i)task sources?', e) and 'Nguồn việc' in hien(k):
        dat(k, hien(k).replace('Nguồn việc', 'Nguồn công việc'), '2 công việc', 'tên mục cài đặt Task Sources')

# ---- Nhóm 3: session ---------------------------------------------------------
dat('auto.components.settings.DeveloperPermissionsPane.terminalHostRecovery',
    hien('auto.components.settings.DeveloperPermissionsPane.terminalHostRecovery').replace('Terminal → Manage Sessions', 'Terminal → Quản lý phiên'),
    '3 session', 'mục cài đặt "Manage sessions" đã dịch là "Quản lý phiên"')

# ---- Nhóm 4: chuỗi giống hệt tiếng Anh ---------------------------------------
NHAN = {
    'auto.components.right.sidebar.source.control.dropdown.items.commitForcePush': 'Commit và force push',
    'auto.components.right.sidebar.source.control.dropdown.items.commitPush': 'Commit và push',
    'auto.components.right.sidebar.source.control.primary.action.390abeab93': 'Force push',
    'sourceControl.multiRepo.pushPr': 'Push và tạo PR',
    'sourceControl.multiRepo.batchPushPr': 'Push và tạo PR ({{count}})',
    'auto.components.settings.bitbucket.credentials.dialog.modeBasic': 'Email và API token',
    'auto.components.settings.bitbucket.integration.card.authModeBasic': 'Email và API token',
    'auto.components.GitLabItemDialog.3a051b8ade': 'Mục công việc',
    'auto.components.editor.EditorContent.e4b074749d': 'Front matter',
    'auto.components.editor.MarkdownPreview.2b2b31382c': 'Front matter',
    'editor.gitBlame.statusBarItem': 'Git blame',
    'auto.components.settings.CopilotAccountsSection.bucketChat': 'Trò chuyện',
    'auto.components.settings.CopilotAccountsSection.bucketCompletions': 'Gợi ý mã',
    'components.onboarding.agentSurface.chat.shortLabel': 'Trò chuyện',
    'auto.components.settings.GeneralEditorSettingsSection.6690b1ffb9': 'Bản đồ thu nhỏ',
    'auto.components.settings.general.search.6f584fcb48': 'Bản đồ thu nhỏ',
}
for k, v in NHAN.items():
    dat(k, v, '4 giữ tiếng Anh', 'nhãn câu chữ còn tiếng Anh')
# Từ khóa tìm kiếm: phần lớn qua translateSearchKeyword (Orca giữ thêm bản Anh), nhưng vài khóa đưa thẳng t() vào danh sách
# từ khóa (vd devSearchKeywordToast) -> viết "tiếng Việt (tiếng Anh)" để tìm bằng chữ nào cũng ra.
from kiem_chuoi import TU_KHOA_PHAI_DICH
for k, e in en.items():
    if bi_bao_ve(k) or vi.get(k) != e or k in moi:
        continue
    if re.search(r'(?i)search|keyword', k) and e in TU_KHOA_PHAI_DICH:
        dat(k, f'{TU_KHOA_PHAI_DICH[e]} ({e})', '4 giữ tiếng Anh', 'từ khóa tìm kiếm: thêm tiếng Việt, giữ tiếng Anh')

# Phản biện 15/12/2026: trả lại bản trước (chữ "thêm" sai nghĩa fast-forward; "Cloud VM" là tên mục, kết quả tìm phải khớp tên mục)
TRA_LAI = {'auto.components.right.sidebar.source.control.dropdown.items.fastForwardCount_one': 'Fast-forward {{count}} commit',
           'auto.components.right.sidebar.source.control.dropdown.items.fastForwardCount_other': 'Fast-forward {{count}} commit',
           'auto.components.settings.ephemeralVms.search.cloudVmTitle': 'Cloud VM'}
for k, v in TRA_LAI.items():
    dat(k, v, '4 giữ tiếng Anh', 'trả lại bản trước theo phản biện')

# ---- Nhóm 6: menu chuột phải, thanh trạng thái, bảng nổi, chú thích -----------
LE = {
    'auto.components.status.bar.ResourceUsageStatusSegment.e7cf14ec78': ('Không lấy được danh sách phiên terminal. Danh sách có thể đã cũ.', '"unavailable" = không lấy được, không phải "không có"'),
    'auto.components.status.bar.ResourceUsageStatusSegment.f85af9cda6': ('Không lấy được snapshot tài nguyên và phiên terminal.', 'như trên'),
    'auto.components.status.bar.WorkspaceSpaceCompactPanel.6a5dc3c61a': ('Review', 'cùng cột "Review" ở bảng Dung lượng đầy đủ'),
    'auto.components.status.bar.tooltip.7404abbece': ('Credit sử dụng', 'thống nhất "credit" (22 chỗ) thay "tín dụng"'),
    'auto.components.status.bar.tooltip.f21b2ba897': ('Credit', 'như trên'),
    'auto.components.status.bar.tooltip.87b5bda4d3_one': ('Còn {{value0}} credit', 'như trên'),
    'auto.components.status.bar.tooltip.87b5bda4d3_other': ('Còn {{value0}} credit', 'như trên'),
    'auto.components.status.bar.CaffeinateStatusSegment.tooltipAutoIdle': ('Giữ máy không ngủ: Đang rảnh', 'idle = rảnh (thuat-ngu.md)'),
    'auto.components.status.bar.usageChipTitle.apiKey': ('{{provider}} · API key', 'thống nhất "API key" trên thanh trạng thái'),
}
for k, (v, ly) in LE.items():
    dat(k, v, '6 menu/thanh trạng thái', ly)
# "credit" nhất quán ở câu chữ (từ khóa tìm kiếm "tín dụng" giữ để tìm bằng tiếng Việt)
for k, e in en.items():
    if bi_bao_ve(k) or re.search(r'(?i)search|keyword', k) or not re.search(r'(?i)\bcredits?\b', e):
        continue
    v = hien(k); v2 = re.sub(r'Tín dụng AI', 'Credit AI', v); v2 = re.sub(r'mức dùng tín dụng', 'mức dùng credit', v2); v2 = re.sub(r'tín dụng', 'credit', v2)
    if v2 != v:
        dat(k, v2, '6 menu/thanh trạng thái', 'thống nhất "credit" thay "tín dụng"')

sua.update(moi)
p_sua.write_text(json.dumps(sua, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
out = ['# Bảng lỗi đối chiếu vi-VN.json ↔ en.json (15/12/2026)', '',
       'Sinh bởi `ra-soat-giao-dien/sua_doi_chieu.py`. Nhóm theo phiếu của Thủy Còi. Luật máy chặn tái phát: `cong-cu/kiem_chuoi.py`.', '',
       '| Nhóm | Chữ gốc (EN) | Đang là | Sửa thành | Lý do | Khóa |', '|---|---|---|---|---|---|']
cu_bang = []
p_bang = G / 'ra-soat-giao-dien/BANG-LOI-DOI-CHIEU.md'
if p_bang.exists():
    cu_bang = [l for l in p_bang.read_text(encoding='utf-8').splitlines()[6:] if l.startswith('| ')]
f = lambda s: s.replace('|', '/').replace('\n', ' ')[:140]
out += cu_bang + [f'| {n} | {f(e)} | {f(c)} | {f(v)} | {ly} | `{k}` |' for n, e, c, v, ly, k in bang]
p_bang.write_text('\n'.join(out) + '\n', encoding='utf-8')
import collections
print('sua', len(moi), 'khoa', dict(collections.Counter(b[0] for b in bang)))
