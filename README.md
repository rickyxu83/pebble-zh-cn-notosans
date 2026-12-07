# Pebble Simplified Chinese Language Pack (Noto Sans SC)

English · [简体中文](#pebble-简体中文语言包思源黑体)

A Simplified Chinese language pack built for the Pebble Time 2 (and PebbleOS v4.19+ firmware). It fixes the official pack's serif font, whose glyphs are clipped at the top, and the small glyph sizes and missing true bold of earlier community packs.

Current version: **v11** — download `pebble-zh-CN-notosans-v11.pbl` from [Releases](../../releases).

![Preview](preview-zh.png)

> **How this was made:** this is a *Vibe Coding* project — the maintainer does not write code himself. The translations, tooling and packaging were all produced with AI coding agents under his direction, and every release is verified on a real Pebble Time 2.

## Font

- **Noto Sans SC**, **11 non-empty font slots**:
  - `GOTHIC_14 / 18 / 24 / 28 / 36` in Regular + true Bold (10 slots; hanzi heights 13 / 16 / 19 / 22 / 26 px)
  - `ROBOTO_CONDENSED_21` Regular (the 19th slot; hanzi height 18 px)
- **10,398 glyphs per slot**: full coverage of the GB2312 hanzi repertoire plus common Big5 traditional characters, so traditional variants that appear in dictation (e.g. 「氣」「麼」) render instead of tofu boxes
- Glyph baselines aligned precisely with PebbleOS's official Latin fonts — no top clipping, no drift, flush with the Latin baseline
- The system's native LECO numeric summary-card style is preserved (sleep / heart-rate summary cards show `6h 22min`, `93 BPM`; no LECO extension slots are packed)

## Translation

- Covers every `pbl_i18n_*` system string in the latest `coredevices/PebbleOS` `main` branch, and stays compatible with legacy firmware strings — **955 valid translations** (956 MO entries including the metadata header)
- The system addresses the user politely as 「您」 throughout; terminology was polished over multiple proofreading rounds (e.g. `Timeout / TIMEOUT` unified as 「显示时长」 so it works in both the backlight and the notification menus, `Motion Backlight` as 「抬手背光」 to distinguish it from dynamic backlight, heart rate unified to `BPM`, sleep insights unified to `%d小时 %d分`, compact `%dH %dM` kept on narrow stat cards to avoid truncation, consistent wording for workouts and touch) — no empty entries, no format-specifier errors

## Verification

- STM32 CRC-32 of the package (whole package and all 19 slots) all pass, with zero tail bytes
- Offline simulation of the firmware's PJW hash lookup (`subsys/i18n/i18n.c`): 956 / 956 hits
- 100% of the non-emoji Chinese and punctuation characters used in the translations are covered by the 11 font slots
- Verified displaying correctly on a real Pebble Time 2

## Font variant packs (calibrated)

Three SIL OFL 1.1 Heiti-family variant packs — Noto Sans SC Medium, Glow Sans SC Medium, Resource Han Rounded CN Medium — built to the same spec as v11 with calibrated vertical alignment are available from [Releases](../../releases/tag/v11-fonts). Full bilingual details (font introductions, comparison screenshots, differences from the official zh_CN_1 pack, size breakdown, checksums) are in the section「三款开源黑体测试包（v11 校准版）」below.

## Installation & hardware compatibility

- **Compatible models**: models with 32 MB flash are recommended, such as Pebble Time 2 (Obelix) / Pebble Round 2 (Getafix). The pack is about **6.0 MiB (6.28 MB)**; older Pebble models with smaller flash may not be able to install it.
- **Steps**:
  1. Download `pebble-zh-CN-notosans-v11.pbl` from [Releases](../../releases)
  2. Open the file with the Pebble phone app to install it; if another Chinese pack is already installed, delete it in the app first
  3. After installing, select "Simplified Chinese" in the language settings

> Note: text belonging to third-party watchfaces / apps, and the body of notifications pushed from the phone, are outside the scope of any system language pack — no language pack can translate third-party app text (although this pack's Noto Sans SC glyph library renders the Chinese in them correctly).

## Source & building it yourself

This repository open-sources all translation sources and the packing / verification scripts. Issues and PRs to improve the translations are welcome:

- [`po/zh_CN.po`](po/zh_CN.po): the Simplified Chinese translation source (GNU gettext PO)
- [`scripts/build_pbl.py`](scripts/build_pbl.py): compiles the `.po` and packs the `.pbl` (CRC-32 per the PebbleOS `stm32_crc` spec)
- [`scripts/verify_pbl.py`](scripts/verify_pbl.py): offline verification of a `.pbl` — CRC, MO key ordering, the PJW hash table, format specifiers, glyph coverage, and coverage of the PebbleOS source strings
- [`scripts/render_preview.py`](scripts/render_preview.py): renders `preview-zh.png` from the real PBF bitmaps inside the `.pbl`

Example (repack, reusing the 11 Noto Sans SC font slots from any existing `.pbl`):

```bash
python3 scripts/build_pbl.py \
  --po po/zh_CN.po \
  --base-pbl pebble-zh-CN-notosans-v10.pbl \
  --out dist/pebble-zh-CN-notosans-v11.pbl

python3 scripts/verify_pbl.py dist/pebble-zh-CN-notosans-v11.pbl
```

## License

- Font: Noto Sans SC © Google, licensed under SIL Open Font License 1.1
- Translations and scripts: MIT (see [`LICENSE`](LICENSE))

---

# Pebble 简体中文语言包（思源黑体）

专为 Pebble Time 2（及 PebbleOS v4.19+ 固件）打造的简体中文语言包，解决官方语言包宋体字形裁顶、社区包字号偏小且无真粗体的问题。

当前版本：**v11**，请到 [Releases](../../releases) 下载 `pebble-zh-CN-notosans-v11.pbl`。

![预览](preview-zh.png)

> **制作方式**：本项目是一个 *Vibe Coding* 作品——维护者本人不写代码，翻译、脚本与打包均由 AI 编程助手在其指导下完成，每个版本都在 Pebble Time 2 真机上验证。
>
> 预览图已更新为**垂直对齐校准版**（思源黑体 Medium · 11-nmed2）渲染；旧版未校准渲染截图已退役。

## 字体

- **思源黑体（Noto Sans SC）**，共 **11 个非空字体槽**：
  - `GOTHIC_14 / 18 / 24 / 28 / 36` 常规 + 真粗体（10 槽，汉字字高 13 / 16 / 19 / 22 / 26 px）
  - `ROBOTO_CONDENSED_21` 常规（Slot 19，汉字字高 18 px）
- 每槽 **10,398 个字形**：完整覆盖 GB2312 全部汉字 + Big5 常用繁体字，语音听写出现繁体变体字（如「氣」「麼」）也不再显示豆腐块
- 字形基线按 PebbleOS 官方英文字体精确对齐，不裁顶、不漂移，与拉丁字母同基线齐平
- 保留系统原生 LECO 数字摘要卡片风格（睡眠 / 心率摘要卡显示 `6h 22min`、`93 BPM`，不打包 LECO 扩展槽）

## 翻译

- 完整覆盖最新 `coredevices/PebbleOS` `main` 分支全部 `pbl_i18n_*` 系统词条，并兼容旧版固件词条，共 **955 条有效译文**（MO 含元数据头共 956 条）
- 系统提示称呼统一用「您」；术语与细节经多轮校对（如 `Timeout / TIMEOUT` 统一译为「显示时长」以兼顾背光与通知两处菜单、`Motion Backlight` 译为「抬手背光」以区分「动态背光」、心率统一 `BPM`、睡眠洞察统一 `%d小时 %d分`、窄统计卡片时长保留紧凑 `%dH %dM` 避免截断、锻炼 / 触控术语统一），无空条目、无格式符错误

## 验证

- 打包 STM32 CRC-32（整包与全部 19 个槽位）全部通过，零尾字节
- 按固件 `subsys/i18n/i18n.c` 的 PJW 哈希查表算法离线模拟，956 / 956 全部命中
- 全部译文中的非 Emoji 中文与标点字符 100% 命中 11 个字体槽
- 已在 Pebble Time 2 真机验证显示正常

## 三款开源黑体测试包（v11 校准版）/ Three open-source Heiti packs (calibrated)

在 v11 基础上，按同一规格（955 条译文、10,398 字形全覆盖、valign 垂直对齐校准，混排视觉中心偏差 ≤0.5 px）推出三款 SIL OFL 1.1 开源黑体字体包，均为 **Medium 字重**，可从 [Releases](../../releases/tag/v11-fonts) 下载：

| 字体 | 文件 | 大小 | 包内版本号 | SHA-256 |
| --- | --- | ---: | --- | --- |
| 思源黑体 Medium（Noto Sans SC Medium） | [`zh_CN-fonttest-noto-medium-v2.pbl`](../../releases/download/v11-fonts/zh_CN-fonttest-noto-medium-v2.pbl) | 6,357,312 B | `11-nmed2` | `b77c64b8a12b7587843e5b3c9714069eaea78799ea8b9b3d254e100397df96e3` |
| 未来荧黑 Medium（Glow Sans SC Medium） | [`zh_CN-fonttest-glow-medium.pbl`](../../releases/download/v11-fonts/zh_CN-fonttest-glow-medium.pbl) | 5,904,248 B | `11-glowm` | `77cbea83bd30e1564f1f68dbc4c0c8998097816aad811b85ee59c0e5c3dedbe5` |
| 资源圆体简体 Medium（Resource Han Rounded CN Medium） | [`zh_CN-fonttest-rhr-medium.pbl`](../../releases/download/v11-fonts/zh_CN-fonttest-rhr-medium.pbl) | 6,021,292 B | `11-rhrm` | `e649bdc46a9815026db0f65ba00d433943e3b77b60809c787de949283808a591` |

Three SIL OFL 1.1 Heiti-family packs built to the same spec as v11 (955 translations, full 10,398-glyph coverage, valign-calibrated alignment with ≤0.5 px mixed-script center deviation), all in Medium weight. Download from [Releases](../../releases/tag/v11-fonts); checksums above.

### 三款字体介绍 / About the three fonts

- **思源黑体 Medium（Noto Sans SC Medium）**：Google 思源黑体家族，中性端正的经典黑体；Medium 字重比 Regular 笔画更实，小字号（13/16 px 档）可读性更好。The classic neutral gothic; Medium weight gives sturdier strokes than Regular and better legibility at small sizes.
- **未来荧黑 Medium（Glow Sans SC Medium，welai/glow-sans v0.93）**：基于思源黑体改造的现代化黑体，字面略窄、笔画处理利落，观感更现代、更紧凑；在手表屏幕上显得干净清爽。A modernized derivative of Source Han Sans with a slightly narrower set and crisper stroke treatment — cleaner, more contemporary look on the watch screen.
- **资源圆体简体 Medium（Resource Han Rounded CN v0.990）**：思源黑体的圆角化简体版本，笔画端点与转角圆润，观感柔和亲切；通知与列表场景显得更轻松友好。A rounded-corner derivative of Source Han Sans (Simplified Chinese build); rounded stroke ends make notifications and lists feel softer and friendlier.

### 对照截图 / Screenshots

三字体校准后横向对照（通知大字 28 档 / 通知小字 18·14 档 / 天气蓝色标签框 18 Bold 场景，2× 无损像素放大，直接解包 `.pbl` + 官方基础 `.pbf` 渲染）：

![三字体横向对照](font-compare/glow-rhr-compare.png)

Single-font notification scenes: 未来荧黑 [大字](font-compare/glow-medium-notif-large.png) / [小字](font-compare/glow-medium-notif-small.png) · 资源圆体 [大字](font-compare/rhr-medium-notif-large.png) / [小字](font-compare/rhr-medium-notif-small.png)。

### 与官方版本（zh_CN_1）的区别 / Differences from the official zh_CN_1 pack

- 官方包 **1,191,464 B**：只有 **3 份字体**（14 / 17 / 19 px），**无粗体**（粗体槽复用常规体），**无译文表**（字符串槽为空，是纯字体包），**9,172 个字形**（汉字 8,997，无假名、无拉丁）。
- 本包：**11 份字体**（13 / 16 / 19 / 22 / 26 五档 × 粗细两套 + 18 号槽），**10,398 个字形**（汉字 9,597、假名 170、全角 98、标点符号 218、拉丁 95），含 **955 条完整译文**，界面中文由本包提供。
- 官方字体为宋体风衬线体；本包三款均为**黑体家族**（思源 Medium / 未来荧黑 / 资源圆体），且做过**中数混排基线校准**（混排视觉中心偏差 ≤0.5 px，天气蓝色标签框严格垂直居中）。

The official zh_CN_1 pack (1,191,464 B) ships only 3 fonts (14/17/19 px), no true bold (bold slots reuse the regular face), no translation catalog (the strings slot is empty — it is a font-only pack), and 9,172 glyphs (8,997 Hanzi, no kana, no Latin). Our packs ship 11 fonts (five sizes 13/16/19/22/26 px in both regular and true bold, plus the 18 px slot), 10,398 glyphs (9,597 Hanzi, 170 kana, 98 full-width, 218 punctuation, 95 Latin) and the full 955-string translation catalog. The official face is a serif (Song-style) design; ours are Heiti families with mixed-script baseline calibration.

### 为什么比官方大？ / Why are they larger than the official pack?

两边是同一种 `.pbf` 格式、**没有压缩差异**——19 px 档每字形字节成本官方 **52.1 B**、本包 **51.9 B**，基本相同。体积差来自乘法：**字形数 × 档位数 × 字重数**，再加译文表。官方把每一项都减了（字少 13%、只 3 档、无粗体、无译文），本包每一项都拉满，所以大。想要小可以减档去重，但代价是**大字号发软、无真粗体**——我们选择在 32 MB Flash 的新机型上把显示质量拉满。

Both sides use the same uncompressed `.pbf` format — per-glyph cost at the 19 px size is 52.1 B (official) vs 51.9 B (ours), essentially identical. The size difference is multiplication: glyph count × sizes × weights, plus the translation catalog. The official pack trims every dimension (13% fewer glyphs, only 3 sizes, no bold, no translations); ours maxes every dimension. Slimming via size-dedup is possible, but the cost is soft-looking large text and no true bold — a trade-off we explicitly chose not to make for 32 MB Flash hardware.


### 瘦身测试档（中间 / 极致）/ Slim tiers (mid / extreme)

上面说到「想要小可以减档去重」——为验证这条路的实际收益与代价，每款字体另出两档瘦身测试包（同规格 10,398 字形 / 955 译文不减、valign 校准原样继承、去重方式与官方包同为 pbpack 表共享字节段）：

- **中间档（mid）**：原生保留 13/16/19/22 四档常规体 + 19 档真粗体；26 档常规/粗体去重顶替为 22 档；13/16/22 粗体去重顶替为同档常规体。
- **极致档（extreme）**：原生只留 13/16/19 三档常规体；22/26 去重顶替为 19 档；全部粗体槽去重为同档常规体（无真粗体）。
- 两档的 18px 槽（Slot 19）均瘦身为官方同款 12 字小字体（`一二三四六七八九十月` + `…` + 通配符；官方包实测同样不含「五」，「五月」在官方包同样显示通配符）。这是全包风险最高的一处改动：该槽用于系统菜单等 ROBOTO_CONDENSED_21 场景的非拉丁字符回退，瘦身后其余字符均显示为 `▯`，请试用时留意。

| 字体 | 完全版 | 中间档（-mid） | 极致档（-ext） |
| --- | ---: | ---: | ---: |
| 思源黑体 Medium | 6,357,312 B | 2,607,602 B（-59.0%） | 1,370,374 B（-78.4%） |
| 未来荧黑 Medium | 5,904,248 B | 2,434,614 B（-58.8%） | 1,274,774 B（-78.4%） |
| 资源圆体 Medium | 6,021,292 B | 2,466,576 B（-59.0%） | 1,291,296 B（-78.6%） |

取舍如实写明：**中间档**省约 59%，代价是 26 档大字用 22 档顶替（通知详情等最大字号略小）、13/16/22 档无真粗体；**极致档**省约 78%（体积已接近官方包，但字形多 13%、译文完整），代价是大字号统一用 19 档顶替、完全无真粗体。瘦身包均从 [v11-fonts](../../releases/tag/v11-fonts) 同一发布页下载（文件名 `zh_CN-slim-*`，包内版本号 `11-nm/gl/rh-mid/ext`），逐槽映射与 SHA-256 见 [`font-compare/packs/SLIM-NOTES.md`](font-compare/packs/SLIM-NOTES.md)。

To quantify the size-vs-quality trade-off, each font also ships in two slim test tiers (same 10,398-glyph / 955-translation spec, valign calibration inherited byte-for-byte, dedup via pbpack offset sharing exactly like the official pack): **mid** keeps 13/16/19/22 px regular + 19 px true bold (26 px dedups to 22, other bolds to same-size regular) at ~59% smaller; **extreme** keeps only 13/16/19 px regular (22/26 dedup to 19, no true bold at all) at ~78% smaller — nearly official-pack size, but with 13% more glyphs and the full translation catalog. In both tiers the 18 px slot (ROBOTO_CONDENSED_21) becomes the official-style 12-glyph small font, so non-covered characters there render as `▯` boxes — the highest-risk change, please watch for it during testing. Download from the same [v11-fonts release](../../releases/tag/v11-fonts) (`zh_CN-slim-*` files); slot mapping and checksums in [`font-compare/packs/SLIM-NOTES.md`](font-compare/packs/SLIM-NOTES.md).

## 安装与硬件兼容

- **适用机型**：推荐 Pebble Time 2（Obelix）/ Pebble Round 2（Getafix）等配备 32 MB Flash 的新款机型。语言包体积约 **6.0 MiB（6.28 MB）**，Flash 空间较小的老款 Pebble 机型可能无法安装。
- **安装步骤**：
  1. 到 [Releases](../../releases) 下载 `pebble-zh-CN-notosans-v11.pbl`
  2. 用 Pebble 手机 App 打开该文件即可安装；如装过其他中文包，先在 App 里删掉旧包再装
  3. 安装后在语言设置里选择「简体中文」

> 注：第三方表盘 / 应用自身的文字、手机推送的通知正文不在系统语言包范围内，任何语言包都无法翻译第三方应用文案（但本包的思源黑体字库可正常渲染其中的中文）。

> **测试包安装说明**：三款字体测试包与正式版 v11 安装方式相同，但会覆盖彼此——同一时刻手表上只能装一个语言包；测试完请按需装回正式版。

## 源码与自行构建

本仓库开源了全部翻译源文件与打包 / 校验脚本，欢迎提 Issue 或 PR 完善译文：

- [`po/zh_CN.po`](po/zh_CN.po)：简体中文翻译源文件（GNU gettext PO）
- [`scripts/build_pbl.py`](scripts/build_pbl.py)：编译 `.po` 并打包 `.pbl`（按 PebbleOS `stm32_crc` 规范计算 CRC-32）
- [`scripts/verify_pbl.py`](scripts/verify_pbl.py)：离线校验 `.pbl` 的 CRC、MO 字典序、PJW 哈希表、格式符、字形覆盖率及 PebbleOS 源码词条覆盖率
- [`scripts/render_preview.py`](scripts/render_preview.py)：直接用 `.pbl` 内的真实 PBF 点阵渲染 `preview-zh.png`

示例（复用任意已有 `.pbl` 中的 11 个思源黑体字库槽重新打包）：

```bash
python3 scripts/build_pbl.py \
  --po po/zh_CN.po \
  --base-pbl pebble-zh-CN-notosans-v10.pbl \
  --out dist/pebble-zh-CN-notosans-v11.pbl

python3 scripts/verify_pbl.py dist/pebble-zh-CN-notosans-v11.pbl
```

## 许可

- 字体 Noto Sans SC © Google，遵循 SIL Open Font License 1.1
- 翻译与脚本：MIT（详见 [`LICENSE`](LICENSE)）
