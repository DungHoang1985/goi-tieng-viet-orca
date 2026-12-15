# Bản nháp issue gửi stablyai/orca: chữ tiếng Anh mà gói ngôn ngữ cộng đồng không dịch được (CHƯA ĐĂNG)

Soạn 15/12/2026, đối chiếu mã Orca v1.4.310 (commit 7c936cc5). Chờ Thủy Còi xin anh Dũng duyệt trước khi đăng.
Trước khi đăng: đo lại các con số trên nhánh main mới nhất của Orca (chạy lại các lệnh ở mục "Cách đo"), tìm issue trùng ("protected copy", "language pack", "community translation").

## Ghi chú cho Thủy Còi / anh Dũng (không đưa lên GitHub)

Phiếu giao nêu "chuỗi viết cứng không có khóa i18n: Community translation by … Switch back to English (System), hộp xác nhận, xin quyền, trang Plugin". Đo trên mã thì có hai loại khác nhau:

1. **Viết cứng thật (không có khóa):** chỉ tìm thấy dòng đổi ngôn ngữ "Community translation by … Switch back to …". Orca cố ý để tiếng Anh: chú thích trong mã nói gói đang dùng có thể hỏng, nên lối thoát phải luôn đọc được.
2. **Có khóa nhưng Orca khóa lại (protected copy):** hộp xác nhận xóa, hộp xin quyền, trang Plugin, hộp thoại hệ thống đều đã có khóa i18n. Nhưng Orca không cho gói cộng đồng ghi đè: 2.913/28.414 khóa (10,3%). Người dùng gói cộng đồng luôn thấy tiếng Anh ở đây, còn 10 ngôn ngữ có sẵn của Orca (de, es, fr, ja, ko, pt, ru, tr, zh, zh-Hant) thì được dịch.

Muốn hộp xác nhận/xin quyền hiện tiếng Việt, cách khả thi nhất là xin Orca nhận tiếng Việt làm ngôn ngữ có sẵn (họ duyệt bản dịch các câu bảo mật), không phải đòi mở khóa cho mọi gói. Bản nháp dưới viết theo hướng đó, và nêu lối thoát tiếng Anh như một góp ý nhỏ.

Tiếng Anh để đăng ở dưới.

---

## Title

Community language packs can't translate ~10% of the UI (protected copy) — offer to contribute Vietnamese as a built-in locale

## Body

We maintain the community Vietnamese pack "Tiếng Việt (chuẩn)" (28,414/28,414 keys of v1.4.310, open source on GitHub). Two things stay English for its users, and we'd like to ask which path you prefer.

### 1. Protected copy (has i18n keys, but packs can't override it)

`isProtectedPluginTranslationPath` (`src/shared/plugins/artifacts/plugin-language-pack-artifact.ts:108`) rejects pack strings for every key in `protected-copy-keys.json` plus `auto.components.settings.plugin*` (minus the exempt chrome). In v1.4.310 that is **2,913 of 28,414 English strings (10.3%)**. Built-in locales translate them; community packs never can. The biggest areas:

| Area | Protected keys | Example |
|---|---:|---|
| Plugin settings, install and review (`auto.components.settings.Plugin*`, `…settings.plugin*`) | 468 | "Could not load plugins." |
| Sidebar menus and dialogs (`auto.components.sidebar.*`) | 155 | |
| Bot access and sharing (`bots.access.*`, `bots.share.*`, `bots.teamShare.*`) | 178 | |
| Bot connectors (`bots.slack/google/lark/imessage/github/discord/linear/telegram`) | 557 | |
| Delete confirmations (`worktree.delete.*`, `settings.deleteAccount.*`) | 97 | "Child workspace folders inside this workspace must be moved outside it before they can be…" |
| Browser extension permissions (`browserExtensions.permission.*`) | 22 | "Read and change your browsing history" |
| Plugin action confirmations (`plugins.actionConfirmation.*`) | 18 | "{{plugin}} wants to delete the automation “{{automation}}”" |
| Native message boxes (`runtimeRpc.startupFailure.*`, `rendererRecovery.*`, …) | 28+ | "Orca keeps failing to load" |

We understand why: a malicious pack must not be able to rewrite "Delete" as "Cancel" in a security prompt. But it means a Vietnamese user sees English exactly in the dialogs where understanding matters most (delete, permissions, sign-in).

**Offer:** we'd be glad to contribute `vi` as a built-in locale (a `vi.json` next to the other locales, same key set), so the protected copy goes through your normal review. Our pack already has a reviewed glossary and machine checks (placeholders, tags, shortcuts, banned machine-translation terms). If you'd rather keep the built-in list short, an alternative is a reviewed allow-list of packs whose protected copy you accept.

Questions:
- Would you accept a PR adding Vietnamese as a built-in locale? Any requirements (reviewers, file layout, plural rules, a native-speaker sign-off)?
- If not, is there any planned path for community packs to translate protected copy?

### 2. Hardcoded English in the language switcher (small)

`src/renderer/src/components/languages/LanguagePackDiscoverySummary.tsx:103-108` and `src/renderer/src/components/languages/LanguagePickerView.tsx:188` render "Community translation by {publisher}. Switch back to {previousName}" in English on purpose, so a broken pack can't hide the way back. That reasoning is sound. A suggestion only: when the active pack passed validation, show the pack's translation first and keep the English line as a second line (or as `title`), so the sentence a Vietnamese user sees most often in Settings → Appearance → Language isn't English-only. Happy to drop this if you prefer the current behaviour.

### How we measured

- Protected keys: `isProtectedCopyPath` + `isProtectedPluginTranslationPath` reimplemented over `src/renderer/src/i18n/locales/en.json` (our `cong-cu/bao_ve.py`, reading the generated `protected-copy-keys.json` of v1.4.310).
- Hardcoded strings: scanned `src/renderer/**/*.tsx` (JSX text, `title`/`placeholder`/`aria-label`/`label` literals) and the 26 `showMessageBox` calls in `src/main` (the ones we sampled build their text with `translateMain`). Apart from the language switcher, every hit was already wrapped in `t()`/`<Trans>`; nice work on coverage.

---

## Số liệu kèm (để kiểm lại trước khi đăng)

- 2.913 khóa bảo vệ: `python -X utf8 -c "import sys,json;sys.path.insert(0,'cong-cu');from bao_ve import bi_bao_ve;from chung import lam_phang,doc_json;e=lam_phang(doc_json('reference/en.json'));print(sum(map(bi_bao_ve,e)))"`
- 69 khóa bảo vệ đang giống hệt tiếng Anh trong gói, lý do từng khóa: `ra-soat-giao-dien/KHOA-BAO-VE.md`.
- Hộp thoại hệ thống: 26 lời gọi `showMessageBox` trong `src/main` (không tính test); tất cả nhận nội dung qua biến, kiểm mẫu 5 chỗ (`index.ts:270`, `local-build-switch.ts:79`, `runtime-rpc-startup-failure.ts`, `renderer-recovery-prompt.ts`, `diagnostics.ts:183`) đều lấy chữ từ `translateMain` hoặc lỗi hệ thống; chưa đọc hết 26 chỗ.
- Tìm kiếm cài đặt: `foldSettingsSearchText` không đổi "đ" thành "d", nên gõ không dấu "duong ham" không ra "đường hầm" (có thể nêu thêm trong issue, chưa đưa vào bản tiếng Anh).
- Giới hạn của phép quét: tìm theo mẫu dòng, có thể sót chuỗi ghép từ biến hoặc chuỗi trong tệp `.ts` không phải JSX. Ghi rõ điều này nếu người duyệt Orca hỏi.
