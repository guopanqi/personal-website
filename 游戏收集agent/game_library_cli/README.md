# 游戏判断库 CLI

这个工具维护的是一份**个人游戏判断库**：每行是一款已收录的游戏，包含你的推荐度、理由与备注。Gamer520 是重要的自动发现来源，但不拥有这份库，也不会覆盖手工收录的条目。

所有 CSV 读写都通过 CLI 完成，不直接编辑 `game-library.csv`。

## 核心模型

| 字段 | 含义 |
|---|---|
| `收录日期` | 游戏进入判断库的日期；手工录入时通常为当天。 |
| `收录来源` | `gamer520` 或 `manual`，表示首次收录来源，创建后不可改写。 |
| `Gamer520帖子日期` | 仅 Gamer520 条目有值；只用于来源追溯和扫描。 |
| `来源链接` | Gamer520 条目必填；manual 条目可空，也可保存 Steam/官网链接。 |
| `可玩平台` (`Playable Platforms`) | 已确认可以运行该游戏的平台，使用 `PC`、`Switch`、`Switch 2`，多平台用 `/` 连接。官方版本、官方兼容版本和已确认可运行的非官方移植/重编译/模拟器版本都计入；Gamer520 分类或理论兼容性不足以计入。 |
| `用户备注` | 自由文本；记录用户状态和非标准运行路径。移植、重编译或模拟器运行时，说明来源平台→运行平台、官方/社区属性及运行方式，例如 `Switch→PC 社区静态重编译` 或 `PC：通过社区实现的 Switch 2 模拟器运行（非官方）`。 |

Gamer520 扫描进度保存在独立的 `gamer520-sync-state.json` 中。它与游戏库分离：手工收录 PC 游戏不会移动 Gamer520 的 PC 扫描边界。

## 校验与体检的职责

| 入口 | 检查范围 | 使用时机 |
|---|---|---|
| `validate` | 全库字段、日期、来源约束、规范化标题/链接精确唯一性，O(N) | 日常预检和写入后 |
| `validate --title "最终标题"`（可重复） | 基础校验 + 选中条目与全库及彼此的模糊身份检查，O(K×N) | 本次新增/身份变更的验收 |
| `add` / `update` / `update-batch` | 在事务锁内自动执行基础及本次身份变更校验，dry-run 与正式写入规则一致 | 每次写入，不能绕过 |
| `doctor --json` | 全库精确重复、所有历史标题对的模糊排查，O(N²) | 迁移、查重规则变化、历史问题排查；非每日必跑 |
| `source gamer520 scan` | 发现来源候选，与库对账，不写库 | 发现阶段；不能替代最终入库标题的校验 |
| `doctor-review` | 保存 same/distinct 语义裁决，不自动合并或删除 | 扫描和变更验收发现相似标题时 |

不单设 verify 命令：日常验收统一称为 validate。共享规则位于 `checks.py`；`reconcile.py` 负责来源匹配和标题相似度；CLI 负责参数、事务和结果展示。CSV、复核账本和来源游标的存储职责保持各自独立。

基础校验可以扫描整份 CSV，但不做标题两两比较。增量身份检查只访问涉及本次目标的组合，旧记录之间的历史相似问题不会阻断改备注、评分等无关操作。新增，以及标题、链接、可玩平台变更会触发身份检查；仅改判断、日期、评分、备注不触发模糊比较。精确重复始终拒绝。

身份门槛沿用 Doctor 的 0.82；来源发现保留较宽的 0.62，以提前呈现更多线索。相似度只产生待裁决候选，无法证明翻译完全不同的名称属于同作；同一性仍由 Agent 根据详情和外部证据判定。已记录 same 的标题对即使低于门槛也会阻止并存；distinct 放行。裁决必须匹配最终规范标题，改名后可能需要重新裁决。未提供 `--reviews` 时使用默认账本；测试或隔离库应显式提供自己的账本。

推荐顺序：完成全部候选判断 → 复核裁决 dry-run → 保存裁决 → 全部数据操作 dry-run → 正式写入 → sort → validate → 对本次最终标题定向 validate → 推进完整且已全部处理的来源游标。CLI 的写入事务自动校验，来源处理完整性及游标推进时机仍由工作流保证。

```bash
# 日常检查；无全库模糊排查
游戏收集agent/game_library_cli/game-library validate --json
# 本次变更验收（参数必须是库中最终标题；不存在或歧义时报错）
游戏收集agent/game_library_cli/game-library validate --title "新游戏A" --title "新游戏B" --json
# 单独安排的全库维护
游戏收集agent/game_library_cli/game-library doctor --json
```

定向 validate 的 `valid=false` 或退出码 1 表示字段/精确重复错误、目标不存在或身份仍待裁决。Doctor 为兼容现有输出，`valid` 仅代表精确唯一性，另用 `review_required` 表示历史相似关系是否待处理；调用方须读取两者。

## 初始化迁移

旧 CSV 的全部记录会迁为 `gamer520`；旧“帖子发布日期”同时作为 `Gamer520帖子日期` 和历史近似的 `收录日期`。原有评分、理由、备注不变。旧版当前库的 `平台` 列也可通过此命令改名为 `可玩平台`；已有同步游标会保留。

```bash
游戏收集agent/game_library_cli/game-library migrate --dry-run
游戏收集agent/game_library_cli/game-library migrate --yes
```

## 日常命令

```bash
# 查询、校验、排序（排序按收录日期）
游戏收集agent/game_library_cli/game-library search "wishlist" --field "用户备注" --json --full --limit 5000
游戏收集agent/game_library_cli/game-library export --platform "Switch 2" --format jsonl
游戏收集agent/game_library_cli/game-library validate
游戏收集agent/game_library_cli/game-library sort

# 更新既有条目；不能改写收录来源
游戏收集agent/game_library_cli/game-library update --title "游戏名" --set "用户备注=wishlist；需要 PC" --dry-run
游戏收集agent/game_library_cli/game-library update --title "游戏名" --set "用户备注=wishlist；需要 PC" --yes

# 新增条目：先用 --dry-run 预览，再用 --yes 正式写入
游戏收集agent/game_library_cli/game-library add --stdin --dry-run
游戏收集agent/game_library_cli/game-library add --stdin --yes

# 批量更新；一次锁定、读取、校验和写入
游戏收集agent/game_library_cli/game-library update-batch --stdin --dry-run <<'ENDJSON'
[
  {"title":"游戏 A","set":{"用户备注":"played"}},
  {"title":"游戏 B","set":{"用户备注":"wishlist；需要 PC"}}
]
ENDJSON

# Gamer520 扫描（只读），游标由独立状态文件提供
游戏收集agent/game_library_cli/game-library source gamer520 scan --platform all

# 所有扫描结果已处理并持久化后，推进对应游标
游戏收集agent/game_library_cli/game-library source gamer520 advance-cursor --platform PC --post-date 2026-08-21 --link-id 120238 --dry-run
游戏收集agent/game_library_cli/game-library source gamer520 advance-cursor --platform PC --post-date 2026-08-21 --link-id 120238 --yes
```

`source gamer520 scan` 默认每个平台最多扫描 100 页，遇到游标边界或空页即停止。可用 `--max-pages` 指定每个平台的页数上限。若达到上限仍未扫完，命令返回 `complete: false` 和非零退出码，应提高上限重跑。只有扫描完整、所有新增/复核结果已经写入游戏库并通过校验后，才能用输出的 `next_cursor` 推进游标。

所有会修改 `game-library.csv` 的命令都会使用同一个 sidecar 锁文件
`game-library.csv.lock`，锁覆盖整个读取—修改—校验—写入事务。锁文件是运行时文件，已加入 `.gitignore`。

## 新增条目

统一使用 `source + playable_platforms + assessment` JSON。旧版 Gamer520 输入中的 `date` 仍兼容，等价于 `collected_date` 和 `gamer520_post_date`；旧输入中的 `source.platform` 也暂时兼容，按可玩平台处理。

### Gamer520 自动发现条目

```bash
游戏收集agent/game_library_cli/game-library add --stdin --dry-run <<'ENDJSON'
[
  {
    "source": {
      "type": "gamer520",
      "collected_date": "2026-08-21",
      "gamer520_post_date": "2026-08-21",
      "title": "游戏名",
      "url": "https://www.gamer520.com/123456.html"
    },
    "playable_platforms": ["PC"],
    "assessment": {
      "tags": ["叙事", "探索"],
      "judgment": "游戏判断：先写玩家会进入什么处境，再说明核心循环、有效差异与主要限制。",
      "score": 4,
      "reason": "具体的判断理由。",
      "user_note": ""
    }
  }
]
ENDJSON
```

dry-run 通过后，用相同输入再次执行 `add --stdin --yes` 正式写入。

### 手工收录条目

manual 不需要来源页；`collected_date` 省略时默认当天。

```bash
游戏收集agent/game_library_cli/game-library add --stdin --dry-run <<'ENDJSON'
[
  {
    "source": {
      "type": "manual",
      "title": "游戏名"
    },
    "playable_platforms": ["PC"],
    "assessment": {
      "tags": ["城镇建设"],
      "judgment": "游戏判断：先写玩家会进入什么处境，再说明核心循环、有效差异与主要限制。",
      "score": 4,
      "reason": "为什么值得记住。",
      "user_note": "wishlist；需要 PC"
    }
  }
]
ENDJSON
```

dry-run 通过后，用相同输入再次执行 `add --stdin --yes` 正式写入。

相同规范标题会被拒绝，防止重复。手工条目后来被 Gamer520 扫到时，扫描结果会归入 `existing`，不会新建、合并、改写或改变来源；高相似标题则留给人工复核。

## 关键路径

| 名称 | 路径 |
|---|---|
| 判断库 | `游戏收集agent/game-library.csv` |
| Gamer520 同步游标 | `游戏收集agent/gamer520-sync-state.json` |
| 口味基准 | `游戏收集agent/taste.txt` |
| 相似标题复核账本 | `游戏收集agent/game-library-doctor-reviews.json` |

## 运行方式

从仓库根目录调用项目自带脚本：

```bash
游戏收集agent/game_library_cli/game-library <子命令>
```

它复用项目 `.venv`，避免受限环境中 `uv sync` 的依赖下载问题。开发环境也可在 CLI 目录运行 `uv run game-library <子命令>`。
