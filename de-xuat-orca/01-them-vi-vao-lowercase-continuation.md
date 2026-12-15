# Bản nháp issue + PR gửi stablyai/orca — CHƯA ĐĂNG

Soạn 15/12/2026, đối chiếu mã Orca v1.4.310 (commit 7c936cc5). Chờ Thủy Còi xin anh Dũng duyệt trước khi đăng.
Trước khi đăng: kiểm lại trên nhánh main mới nhất của Orca xem dòng mã còn như dưới không, có ai đã mở issue tương tự chưa (tìm "LOWERCASE_CONTINUATION_LANGUAGES", "Vietnamese").
Đăng bằng tài khoản GitHub của anh Dũng; không ghi email.

---

## Tiêu đề issue

Native chat tool-run summary: lowercase continuation clauses for Vietnamese (`vi`)

## Nội dung issue

**What happens**

The native chat summarises tool runs as one sentence built from clauses, e.g. English "Used 1 tool and ran 4 commands". `continueNativeChatToolRunClause` lowercases the first letter of every clause after the first one, but only for the languages in `LOWERCASE_CONTINUATION_LANGUAGES`:

```ts
// src/shared/native-chat/tools/native-chat-tool-run-sentence.ts:73
const LOWERCASE_CONTINUATION_LANGUAGES = new Set(['en', 'es', 'fr', 'pt', 'ru', 'tr'])
```

Vietnamese is not in the set, so a Vietnamese pack that translates the clauses as sentence-case labels ("Đã dùng 1 công cụ", "Đã chạy 4 lệnh") and `components.native-chat.tool.runPair` as `{{value0}} và {{value1}}` renders:

> Đã dùng 1 công cụ và **Đã** chạy 4 lệnh

A capital letter after "và" (and) is wrong in Vietnamese. Like English, Vietnamese writes common words lowercase mid-sentence; only proper nouns keep their capital (Vietnamese has no German-style noun capitalisation).

**Workaround we use today**

The community pack "Tiếng Việt (chuẩn)" joins clauses with "·" instead of "và" so the stray capital reads as a new label ("Đã dùng 1 công cụ · Đã chạy 4 lệnh"). It works, but it is not natural Vietnamese prose.

**Proposed fix**

Add `'vi'` to the set. For a plugin language pack, `getIntlLocale()` (`src/renderer/src/i18n/i18n.ts:185`) returns the pack's declared locale (`vi-VN`), so community Vietnamese packs benefit too. `toLocaleLowerCase('vi')` handles Vietnamese letters (Đ → đ, Ấ → ấ) correctly.

## Bản vá đề xuất (PR)

Tiêu đề PR: `fix(native-chat): lowercase tool-run continuation clauses in Vietnamese`

```diff
--- a/src/shared/native-chat/tools/native-chat-tool-run-sentence.ts
+++ b/src/shared/native-chat/tools/native-chat-tool-run-sentence.ts
@@
-// Only these languages start a mid-sentence clause lowercase; German nouns and others keep their casing.
-const LOWERCASE_CONTINUATION_LANGUAGES = new Set(['en', 'es', 'fr', 'pt', 'ru', 'tr'])
+// Only these languages start a mid-sentence clause lowercase; German nouns and others keep their casing.
+// Vietnamese capitalises only proper nouns, so "Đã chạy" must become "đã chạy" after "và".
+const LOWERCASE_CONTINUATION_LANGUAGES = new Set(['en', 'es', 'fr', 'pt', 'ru', 'tr', 'vi'])
```

Phép thử đề xuất (thêm vào tệp test cạnh hàm, nếu có; v1.4.310 chưa có tệp `native-chat-tool-run-sentence.test.ts`):

```ts
import { continueNativeChatToolRunClause } from './native-chat-tool-run-sentence'

it('lowercases Vietnamese continuation clauses, including Đ', () => {
  expect(continueNativeChatToolRunClause('Đã chạy 4 lệnh', 'vi')).toBe('đã chạy 4 lệnh')
  expect(continueNativeChatToolRunClause('Đã chạy 4 lệnh', 'vi-VN')).toBe('đã chạy 4 lệnh')
})

it('keeps German casing', () => {
  expect(continueNativeChatToolRunClause('Befehle ausgeführt', 'de')).toBe('Befehle ausgeführt')
})
```

Nội dung PR (tiếng Anh): "Adds `vi` to `LOWERCASE_CONTINUATION_LANGUAGES` so Vietnamese tool-run summaries read 'Đã dùng 1 công cụ và đã chạy 4 lệnh' instead of '… và Đã chạy 4 lệnh'. Vietnamese capitalises only proper nouns. Test covers `vi` and `vi-VN` and the Đ → đ case; German stays unchanged."

## Việc của gói sau khi Orca nhận bản vá

Khi Orca phát hành bản có `'vi'`: đổi `components.native-chat.tool.runPair` / `runList` / `runListSeparator` về "và" / ", " và gỡ luật `KHOA_NOI_MENH_DE` trong `cong-cu/kiem_chuoi.py` (luật đó buộc dùng "·"), kèm phép thử mới.
