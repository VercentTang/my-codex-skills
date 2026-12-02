# My Codex Skills

個人的 Codex Skills 管理倉庫，包含技能清單、專屬技能、Prompt Library，以及安裝與檢查程式。

## 內容

- `inventory/installed-skills.csv`：2026-12-02 本機技能快照，共 252 個。清單不等於技能本體。
- `skills/skill-catalog-guide/`：專屬技能，協助挑選已安裝技能。
- `prompts/README.md`：可複製的工作提示範本。
- `scripts/skills.py`：安裝或更新本倉庫的專屬技能，並檢查本機清單。
- `sources.md`：第三方來源。

## Windows / Codex

```powershell
python scripts/skills.py check
python scripts/skills.py install --platform codex
```

先執行 `check` 查看差異。`install` 只複製此倉庫 `skills/` 中的技能，既有同名技能不會被覆蓋；要更新本倉庫的技能，使用 `--update`。

## Claude Code 等平台

```powershell
python scripts/skills.py install --platform claude
python scripts/skills.py install --platform agents
```

這些選項只安裝此倉庫內的技能。其他平台是否自動載入技能，仍以該平台版本的文件及實際測試為準。

第三方技能的來源與授權各自不同，並不在此倉庫重新發布。API 金鑰、模型權重、個人資料及生成輸出也不應提交。

## 驗證狀態

2026-12-02 已在 Windows 測試：Python 腳本語法檢查通過，Codex、Claude 與 `.agents` 三個目錄的 `install` 後 `check` 都回報 `current`。這確認檔案複製與比對正常；尚未在 Claude Code 或其他 AI 平台實際叫用技能。

## Instagram 內容技能

已安裝 13 個來自 [Jakeschincariol/instagram-agent-skill](https://github.com/Jakeschincariol/instagram-agent-skill) 的第三方技能：`ig-reel`、`ig-caption`、`ig-carousel`、`ig-story`、`ig-plan`、`ig-profile`、`ig-viral`、`ig-comment`、`ig-reply`、`ig-dm`、`ig-repurpose`、`ig-audit`、`ig-human`。可用於腳本、文案、互動草稿與內容規劃；本倉庫記錄來源，不重新發布技能本體。

## 前端設計技能

`impeccable` 已安裝，用於審查與改善網站、產品介面及設計系統。新增 `taste-skill`（其 SKILL.md 名稱為 `design-taste-frontend`），用於網站視覺方向、版型與瀏覽器畫面檢查。兩者來源記錄在 `sources.md`，本倉庫不重新發布第三方內容。
