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
# Bất biến: không khóa chrome nào (Orca cho dịch) bị nhánh nào chặn; ca cố ý sai (trộn khóa bảo vệ vào) phải bị bắt.
chrome = json.loads((G / 'reference/translatable-plugin-chrome.json').read_text(encoding='utf-8'))['chrome']
def bi_chan(ds): return [k for k in ds if bi_bao_ve(k)]
chan = bi_chan(chrome)
for k in chan: print('SAI chrome bị chặn:', k)
bat_bien = [bool(chrome) and not chan, bi_chan(chrome + [k0]) == chan + [k0]]
if not bat_bien[1]: print('CA SAI LOT QUA: khóa bảo vệ trộn vào chrome')
tong, dat = len(CA) + len(bat_bien), len(CA) - len(hong) + sum(bat_bien)
print(f'{dat}/{tong} DAT'); sys.exit(1 if dat != tong else 0)
