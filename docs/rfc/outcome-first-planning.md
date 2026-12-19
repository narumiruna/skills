# RFC 001 — Outcome-First Planning

**先確認預期成果，再規劃實作。**

RFC 初稿 0.1 · 供 skills 維護者討論

## Problem

使用者提出「改善 CLI 搜尋」時，可能要看過幾種操作方式，才知道自己想保留原本的文字輸出，偶爾才需要互動選取。若 Agent 直接規劃如何建置互動介面，雙方可能直到審閱任務清單時，才發現對預設行為的理解不同。

目前 [write-plans](https://github.com/narumiruna/skills/blob/main/skills/write-plans/SKILL.md) 在呈現計畫時要求說明行為差異，但沒有要求在拆解任務前先確認成果。[計畫模板](https://github.com/narumiruna/skills/blob/main/skills/write-plans/assets/PLAN.md) 的 Goal 能描述目的，卻沒有要求保留使用者據以選擇的具體範例。重開文件時，讀者仍可能需要從技術步驟推回預期行為。

## Goals and non-goals

- 讓使用者在規劃實作前看見具體成果，能選擇、組合、修正或否決提案。
- 讓只讀計畫開頭的人也能說出哪些行為會變、哪些維持原樣，以及如何判斷成功。
- 沿用已確認且仍適用的選擇。確認成果只授權繼續規劃，實作與發佈沿用既有授權規則。
- 不新增 research-codebase，不要求每次都評分、製作 HTML 或新增獨立文件。

## Proposal

### 第一次回覆應該長什麼樣子

以下為假想 CLI 的成果預覽。使用者要求「改善搜尋，讓我更快選到套件」。目前搜尋只會列出結果。

| 同一個操作 | A 自動進入互動模式 | B 主動開啟互動模式 |
| --- | --- | --- |
| 在終端執行 `app search py` | 直接用方向鍵選取 | 維持文字清單 |
| 想用鍵盤選取 | 無須加參數 | 加上 `--interactive` |
| 將一般搜尋結果傳給其他程式 | 維持文字輸出 | 維持文字輸出 |

> 若最常用的動作是選取，建議 A。若你常複製列表，B 能保留熟悉的操作。你希望直接搜尋時看到哪一種結果？

此時暫停。若使用者說「選 B，但要能多選」，先更新預覽，讓使用者檢查新增的行為。

```text
$ app search py --interactive
[x] python
[ ] python-dev
[x] python-pip
空白鍵切換選取，Enter 確認

python
python-pip
```

> 一般搜尋維持原樣。互動模式按 Enter 後，每行輸出一個選取的套件名稱，不會安裝套件。這符合你的預期嗎？

「選 B」只涵蓋表中呈現的差異。多選後的輸出格式仍是提議。待使用者確認更新後的結果，才開始規劃實作。

### 互動與責任分工

```mermaid
flowchart TD
    R["write-plans 讀取需求與現況"] --> K{"已有仍適用的確認結果？"}
    K -->|有| P["保留成果範例與成功條件，再拆解任務"]
    K -->|無| V["呈現具體成果與重要差異"]
    O["使用者主動呼叫 propose-ranked-options"] --> V
    V --> D{"使用者回饋"}
    D -->|修正或組合| V
    D -->|確認成果| P
    D -->|擱置| S["停止，不建立實作計畫"]
    P -->|發現限制會改變成果| V
    P -->|另獲執行授權| E["execute-plans 逐項驗證成果"]
```

**預覽。** 先查明現況與限制。方向明確時給一個例子。若不同選擇會改變操作、輸出或範圍，用同一情境和資料展示差異。流程或依賴關係用 Mermaid，必須實際操作才能分辨的差異可用本機 HTML 模擬。清楚標示模擬內容。

**比較。** 初版建議由 write-plans 負責簡短比較。[propose-ranked-options](https://github.com/narumiruna/skills/blob/main/skills/propose-ranked-options/SKILL.md) 目前限定使用者明確呼叫，保留其完整評分與排名功能。若使用者已選定完整方案，直接帶入。排名最高、沒有回覆或只表達偏好，都不能代替確認。

**交接。** 在 PLAN.md 的 Goal 後加入 Expected Outcome，保存最後確認的例子與範圍。即使暫存 HTML 失效，文字仍須足以重建預期行為。沿用 Completion Checklist，讓每個成功條件都有對應檢查。若使用者透過 resolve-github-issues 已核准相同成果，沿用該核准，保留其原有的交付限制。

### Skill 架構

```mermaid
flowchart LR
    U["使用者"] --> W["write-plans"]
    U -->|明確呼叫| O["propose-ranked-options"]
    W -.->|待討論的自動呼叫| O
    O -->|使用者選定的成果| W
    W -->|確認後寫入| P["PLAN.md"]
    P -->|另獲執行授權| E["execute-plans"]
```

### 互動順序

```mermaid
sequenceDiagram
    actor U as 使用者
    participant W as write-plans
    participant O as propose-ranked-options
    U->>W: 提出需求
    W->>W: 查明現況與限制
    opt 使用者要求完整比較
        U->>O: 探索可行方向
        O-->>U: 排名與預覽
        U->>W: 帶入選擇與調整
    end
    loop 成果尚未確認
        W-->>U: 展示預期行為
        U->>W: 修改、組合或確認
    end
    W->>W: 規劃實作與驗證
    W-->>U: 呈現計畫
```

### 選擇 B 並確認多選後，計畫開頭的樣子

> **Goal**　讓使用者一次選取多個套件，並保留原本的搜尋方式。
>
> **Expected Outcome**　`app search py` 的文字輸出不變。加上 `--interactive` 後可多選。選取 python 和 python-pip 再確認，輸出只有這兩個名稱，每行一個。搜尋不會安裝套件。

驗證時，使用同一份測試資料比較一般搜尋前後的輸出，再重播預覽中的多選操作，檢查輸出、未選項目及安裝狀態。若技術限制使結果必須改變，先回到預覽。僅調整內部實作時，沿用已確認的成果。

### 計畫的閱讀順序

| 區段 | 內容 |
| --- | --- |
| 成果摘要 | Goal、Expected Outcome、Success Criteria，必要時列出 Key Decisions 與 Non-Goals |
| 實作與驗證 | Context、Architecture、Plan、Completion Checklist，按需要保留 Rollback / Recovery 和 External Handoff |

成功條件描述可觀察的行為。完成清單記錄如何檢查這些行為與實際證據。

## Alternatives and trade-offs

| 方案 | 使用者得到什麼 | 代價 |
| --- | --- | --- |
| 僅調整 PLAN.md | 重讀時更容易找到成果 | 仍可能在方向確認前完成整份規劃 |
| write-plans 先預覽，完整排名由使用者觸發（建議） | 一個入口即可確認成果，也保留獨立比較工具 | 兩個 skill 的預覽指引可能逐漸分歧 |
| write-plans 按需自動呼叫排名 | 不必手動切換即可取得完整比較 | 需要重新決定明確呼叫限制與觸發條件，簡單決策也可能增加評分成本 |
| 完全手動串接兩個 skill | 使用者能自由安排探索順序 | 單獨呼叫 write-plans 時仍可能漏掉成果確認 |
| 合併兩個 skill | 只有一個入口 | 單獨比較命名或設計方案時也需載入規劃規則 |

## Questions for reviewers

1. 有多個實質不同的方向時，簡短比較是否足夠？什麼情況值得自動進入完整排名？
2. 使用者明確選擇已完整展示的方案，是否就視為確認？建議只有在新增行為或仍有影響結果的假設時才再次詢問。
3. 哪些決策需要數字評分？是否只在分數能幫助取捨時才要求完整排名？
4. 哪些互動預覽值得長期保存？若 HTML 過期，計畫中的文字和範例是否足以重現選定的結果？
