"""bao_ve.bi_bao_ve phải khớp luật Orca: danh sách khóa, tiền tố, Plugin* trong cài đặt trừ chrome."""
import sys, json
from pathlib import Path
G = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(G / 'cong-cu'))
from bao_ve import bi_bao_ve
k0 = json.loads((G / 'reference/protected-copy-keys.json').read_text(encoding='utf-8'))['keys'][0]
CA = [(k0, True), (k0 + '_other', True), ('bots.access.x', True),
      ('auto.components.settings.PluginKhoaThu.add', True),            # Plugin* trong cài đặt (khóa bịa: Orca không mở được)
      ('auto.components.settings.PluginsSettingsSection.title', False),  # chrome được phép dịch
      ('auto.components.status.bar.AccountSwitchList.left', False), ('bots.chats.home', False)]
hong = [(k, mong) for k, mong in CA if bi_bao_ve(k) != mong]
for k, m in hong: print('SAI', k, 'mong', m)
print(f'{len(CA)-len(hong)}/{len(CA)} DAT'); sys.exit(1 if hong else 0)
