# Pebble 简体中文语言包

为 Pebble Time 2（及 PebbleOS v4.19+ 固件）打造的简体中文语言包：**955 条完整译文**、**10,398 个字形全覆盖**、**中西文混排垂直对齐校准**（混排视觉中心偏差 ≤0.5 px，数字不再下沉、天气标签严格居中）。

现提供 **三款开源黑体 × 三个档位** 共九个包，均为 Medium 字重、SIL OFL 1.1 开源字体，按手表空间和显示偏好任选一款装机即可（同一时刻只能装一个语言包）。

![预览](preview-zh.png)

> **制作方式**：本项目是一个 *Vibe Coding* 作品——维护者本人不写代码，翻译、脚本与打包均由 AI 编程助手在其指导下完成，每个版本都在 Pebble Time 2 真机上验证。

## 下载（3 款字体 × 3 个档位）

| 字体 | 完全版 | 中间档 | 极致档 |
| --- | --- | --- | --- |
| **思源黑体 Medium** | [zh_CN-fonttest-noto-medium-v2.pbl](../../releases/download/v11-noto-medium/zh_CN-fonttest-noto-medium-v2.pbl)（6,357,312 B） | [zh_CN-slim-noto-mid.pbl](../../releases/download/v11-noto-medium/zh_CN-slim-noto-mid.pbl)（2,607,602 B） | [zh_CN-slim-noto-extreme.pbl](../../releases/download/v11-noto-medium/zh_CN-slim-noto-extreme.pbl)（1,370,374 B） |
| **未来荧黑 Medium** | [zh_CN-fonttest-glow-medium.pbl](../../releases/download/v11-glow-medium/zh_CN-fonttest-glow-medium.pbl)（5,904,248 B） | [zh_CN-slim-glow-mid.pbl](../../releases/download/v11-glow-medium/zh_CN-slim-glow-mid.pbl)（2,434,614 B） | [zh_CN-slim-glow-extreme.pbl](../../releases/download/v11-glow-medium/zh_CN-slim-glow-extreme.pbl)（1,274,774 B） |
| **资源圆体 Medium** | [zh_CN-fonttest-rhr-medium.pbl](../../releases/download/v11-rhr-medium/zh_CN-fonttest-rhr-medium.pbl)（6,021,292 B） | [zh_CN-slim-rhr-mid.pbl](../../releases/download/v11-rhr-medium/zh_CN-slim-rhr-mid.pbl)（2,466,576 B） | [zh_CN-slim-rhr-extreme.pbl](../../releases/download/v11-rhr-medium/zh_CN-slim-rhr-extreme.pbl)（1,291,296 B） |

每款字体的三个档位也可以在其发布页打包查看：[思源黑体](../../releases/tag/v11-noto-medium) · [未来荧黑](../../releases/tag/v11-glow-medium) · [资源圆体](../../releases/tag/v11-rhr-medium)。每个文件的 SHA-256 在对应发布页中列明，下载后可校验。

## 三款字体

- **思源黑体 Medium（Noto Sans SC Medium）**：Google 思源黑体家族，中性端正的经典黑体；Medium 字重比 Regular 笔画更实，小字号（13/16 px 档）可读性更好。稳妥之选。
- **未来荧黑 Medium（Glow Sans SC Medium，welai/glow-sans v0.93）**：基于思源黑体改造的现代化黑体，字面略窄、笔画利落，观感更现代紧凑，在手表屏幕上干净清爽。
- **资源圆体 Medium（Resource Han Rounded CN Medium，v0.990）**：思源黑体的圆角化简体版本，笔画端点与转角圆润，观感柔和亲切，通知与列表场景更轻松友好。

![三字体横向对照](font-compare/glow-rhr-compare.png)

单字体通知场景：未来荧黑 [大字](font-compare/glow-medium-notif-large.png) / [小字](font-compare/glow-medium-notif-small.png) · 资源圆体 [大字](font-compare/rhr-medium-notif-large.png) / [小字](font-compare/rhr-medium-notif-small.png) · 三款全槽位预览见 [font-compare](font-compare/)。

## 三个档位

三档的译文（955 条）与字形覆盖（10,398 个）完全相同，差别只在保留多少个原生字号槽位；瘦身档的留存字形与完全版**逐字节一致**（垂直对齐校准原样继承，未重新烘焙），去重方式与官方包相同（pbpack 表共享字节段）。

| 档位 | 原生保留 | 取舍 |
| --- | --- | --- |
| **完全版** | 13/16/19/22/26 五档 × 常规 + 真粗体（10 槽）+ 18 号槽全字库 | 显示质量拉满；约 5.6–6.1 MiB，需 32 MB Flash 机型 |
| **中间档（-59%）** | 13/16/19/22 四档常规 + 19 档真粗体 | 26 档大字用 22 档顶替（最大字号略小）；13/16/22 档无真粗体；约 2.3–2.5 MiB |
| **极致档（-78%）** | 13/16/19 三档常规 | 22/26 大字用 19 档顶替；完全无真粗体；约 1.2–1.3 MiB，已接近官方包体积 |

**共同取舍（中间档与极致档）**：18 号槽（Slot 19，系统菜单等 ROBOTO_CONDENSED_21 场景的中文回退）瘦身为官方同款 **12 字小字体**（`一二三四六七八九十月` + `…` + 通配符；与官方包逐字节核对一致，官方同样不含「五」，「五月」在官方包也显示通配符）。该槽其余字符将显示为 `▯`，这是瘦身档风险最高的一处改动，试用时请留意实际出现频次。逐槽映射与校验记录见 [`font-compare/packs/SLIM-NOTES.md`](font-compare/packs/SLIM-NOTES.md)。

## 与官方版本（zh_CN_1）的区别

- 官方包 **1,191,464 B**：只有 **3 份字体**（14/17/19 px）、**无真粗体**（粗体槽复用常规体）、**无译文表**（纯字体包）、**9,172 个字形**，且为宋体风衬线体。
- 本包完全版：**11 份字体**（13/16/19/22/26 五档 × 粗细两套 + 18 号槽）、**10,398 个字形**（汉字 9,597、假名 170、全角 98、标点符号 218、拉丁 95）、含 **955 条完整译文**，三款均为黑体家族并做过中西混排基线校准。

**为什么比官方大？** 两边是同一种 `.pbf` 格式、没有压缩差异——19 px 档每字形字节成本官方 52.1 B、本包 51.9 B，基本相同。体积差来自乘法：字形数 × 档位数 × 字重数，再加译文表。官方把每一项都减了，本包完全版把每一项都拉满；瘦身档就是这条取舍线的中间点：极致档体积已与官方相当，但字形多 13%、译文完整。

## 翻译

- 完整覆盖最新 `coredevices/PebbleOS` `main` 分支全部 `pbl_i18n_*` 系统词条，并兼容旧版固件词条，共 **955 条有效译文**（MO 含元数据头共 956 条）
- 系统提示称呼统一用「您」；术语与细节经多轮校对（如 `Timeout / TIMEOUT` 统一译为「显示时长」以兼顾背光与通知两处菜单、`Motion Backlight` 译为「抬手背光」、心率统一 `BPM`、睡眠洞察统一 `%d小时 %d分`、窄统计卡片时长保留紧凑 `%dH %dM` 避免截断），无空条目、无格式符错误
- 每槽 10,398 个字形完整覆盖 GB2312 全部汉字 + Big5 常用繁体字，语音听写出现繁体变体字（如「氣」「麼」）也不显示豆腐块；保留系统原生 LECO 数字摘要卡片风格

## 验证

- 打包 STM32 CRC-32（整包与全部槽位）全部通过，零尾字节
- 按固件 `subsys/i18n/i18n.c` 的 PJW 哈希查表算法离线模拟，956/956 全部命中
- 全部译文中的非 Emoji 中文与标点字符 100% 命中字体槽；九个包均通过 `scripts/verify_pbl.py`
- 已在 Pebble Time 2 真机验证显示正常

## 安装与硬件兼容

- **适用机型**：推荐 Pebble Time 2（Obelix）/ Pebble Round 2（Getafix）等配备 32 MB Flash 的新款机型；Flash 较小的老款机型请选极致档，或可能无法安装。
- **安装步骤**：
  1. 在上方下载表里选一款字体、一个档位，下载 `.pbl`
  2. 用 Pebble 手机 App 打开该文件即可安装；如装过其他中文包，先在 App 里删掉旧包再装
  3. 安装后在语言设置里选择「简体中文」

> 注：第三方表盘/应用自身的文字、手机推送的通知正文不在系统语言包范围内，任何语言包都无法翻译第三方应用文案（但本包字库可正常渲染其中的中文）。

## 源码与自行构建

本仓库开源了全部翻译源文件与打包/校验脚本，欢迎提 Issue 或 PR 完善译文：

- [`po/zh_CN.po`](po/zh_CN.po)：简体中文翻译源文件（GNU gettext PO）
- [`scripts/build_pbl.py`](scripts/build_pbl.py)：编译 `.po` 并打包 `.pbl`（按 PebbleOS `stm32_crc` 规范计算 CRC-32）
- [`scripts/build_slim_pbl.py`](scripts/build_slim_pbl.py)：瘦身档构建流水线（去重顶替 + 12 字小字体）
- [`scripts/verify_pbl.py`](scripts/verify_pbl.py)：离线校验 `.pbl` 的 CRC、MO 字典序、PJW 哈希表、格式符、字形覆盖率及 PebbleOS 源码词条覆盖率
- [`scripts/render_preview.py`](scripts/render_preview.py)：直接用 `.pbl` 内的真实 PBF 点阵渲染预览图

## 历史版本

- **v11（思源黑体 Regular）**：上一代正式包，见 [v11 发布页](../../releases/tag/v11)；更早版本见 [Releases 列表](../../releases)。
- **v11-fonts（合并发布页）**：三款校准版完全版与瘦身档的初版合并发布，见 [v11-fonts](../../releases/tag/v11-fonts)，内容与本页三个分字体发布相同，仅作存档。

## 许可

- 思源黑体 Noto Sans SC © Google、未来荧黑 Glow Sans SC、资源圆体 Resource Han Rounded CN：均遵循 SIL Open Font License 1.1
- 翻译与脚本：MIT（详见 [`LICENSE`](LICENSE)）
