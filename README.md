# Pebble 简体中文语言包

为 Pebble Time 2（及 PebbleOS v4.19+ 固件）打造的简体中文语言包：**967 条完整译文**、**10,398 个字形全覆盖**、**中西文混排垂直对齐校准**（混排视觉中心偏差 ≤0.5 px，数字不再下沉、天气标签严格居中）。

现提供 **三款开源黑体 × 三种规格** 共九个包，均为 Medium 字重、SIL OFL 1.1 开源字体，按手表空间和显示偏好任选一款装机即可（PebbleOS 4.42+ 最多可同时装 4 个语言包，界面翻译取当前选中那个）。

> **v12（2026-12-22）重要修复**：上一版起，官方手机 App 的语言包自动更新会把本包当作"旧版 zh_CN"自动替换回官方包（装上一两个小时后字体变回官方）。v12 将包内上报版本号对齐官方 manifest 的 zh_CN 版本（当前 v9），App 判定"已是最新"后不再替换。同时补齐 PebbleOS 4.42+ 新增的 12 条词条翻译，并把各包的界面显示名按字体区分（简体中文 Noto / 荧黑 / 圆体），方便在手表语言列表里辨认。字体槽位与 v11 逐字节一致。

![预览](preview-zh.png)

> **制作方式**：本项目是一个 *Vibe Coding* 作品——维护者本人不写代码，翻译、脚本与打包均由 AI 编程助手在其指导下完成，每个版本都在 Pebble Time 2 真机上验证。

## 下载（3 款字体 × 3 种规格）

| 字体 | 完整版 | 均衡版 | 轻量版 |
| --- | --- | --- | --- |
| **思源黑体 Medium** | [zh_CN-noto-full.pbl](../../releases/download/v12/zh_CN-noto-full.pbl)（6,357,768 B） | [zh_CN-noto-balanced.pbl](../../releases/download/v12/zh_CN-noto-balanced.pbl)（2,608,058 B） | [zh_CN-noto-lite.pbl](../../releases/download/v12/zh_CN-noto-lite.pbl)（1,370,830 B） |
| **未来荧黑 Medium** | [zh_CN-glow-full.pbl](../../releases/download/v12/zh_CN-glow-full.pbl)（5,904,704 B） | [zh_CN-glow-balanced.pbl](../../releases/download/v12/zh_CN-glow-balanced.pbl)（2,435,070 B） | [zh_CN-glow-lite.pbl](../../releases/download/v12/zh_CN-glow-lite.pbl)（1,275,230 B） |
| **资源圆体 Medium** | [zh_CN-rhr-full.pbl](../../releases/download/v12/zh_CN-rhr-full.pbl)（6,021,752 B） | [zh_CN-rhr-balanced.pbl](../../releases/download/v12/zh_CN-rhr-balanced.pbl)（2,467,032 B） | [zh_CN-rhr-lite.pbl](../../releases/download/v12/zh_CN-rhr-lite.pbl)（1,291,752 B） |

九个包集中在同一个发布页：[v12](../../releases/tag/v12)。每个文件的 SHA-256 在发布页中列明，下载后可校验。

## 三款字体

- **思源黑体 Medium（Noto Sans SC Medium）**：Google 思源黑体家族，中性端正的经典黑体；Medium 字重比 Regular 笔画更实，小字号（13/16 px 档）可读性更好。稳妥之选。
- **未来荧黑 Medium（Glow Sans SC Medium，welai/glow-sans v0.93）**：基于思源黑体改造的现代化黑体，字面略窄、笔画利落，观感更现代紧凑，在手表屏幕上干净清爽。
- **资源圆体 Medium（Resource Han Rounded CN Medium，v0.990）**：思源黑体的圆角化简体版本，笔画端点与转角圆润，观感柔和亲切，通知与列表场景更轻松友好。

![三字体横向对照](font-compare/glow-rhr-compare.png)

单字体通知场景：未来荧黑 [大字](font-compare/glow-medium-notif-large.png) / [小字](font-compare/glow-medium-notif-small.png) · 资源圆体 [大字](font-compare/rhr-medium-notif-large.png) / [小字](font-compare/rhr-medium-notif-small.png) · 三款全槽位预览见 [font-compare](font-compare/)。

## 三种规格

三种规格的译文（967 条）与字形覆盖（10,398 个）完全相同，差别只在保留多少个原生字号槽位；均衡版与轻量版的留存字形与完整版**逐字节一致**（垂直对齐校准原样继承，未重新烘焙），去重通过 pbpack 表共享字节段实现。

| 规格 | 原生保留 | 取舍 |
| --- | --- | --- |
| **完整版** | 13/16/19/22/26 五档 × 常规 + 真粗体（10 槽）+ 18 号槽全字库 | 显示质量拉满；约 5.6–6.1 MiB，需 32 MB Flash 机型 |
| **均衡版（-59%）** | 13/16/19/22 四档常规 + 19 档真粗体 | 26 档大字用 22 档顶替（最大字号略小）；13/16/22 档无真粗体；约 2.3–2.5 MiB |
| **轻量版（-78%）** | 13/16/19 三档常规 | 22/26 大字用 19 档顶替；完全无真粗体；约 1.2–1.3 MiB |

均衡版效果预览（左起：思源黑体 / 未来荧黑 / 资源圆体）：

<p>
  <img src="font-compare/slim-noto-mid-preview.png" alt="思源黑体均衡版预览" width="270">
  <img src="font-compare/slim-glow-mid-preview.png" alt="未来荧黑均衡版预览" width="270">
  <img src="font-compare/slim-rhr-mid-preview.png" alt="资源圆体均衡版预览" width="270">
</p>

**共同取舍（均衡版与轻量版）**：18 号槽（Slot 19，系统菜单等 ROBOTO_CONDENSED_21 场景的中文回退）瘦身为 **12 字小字体**（`一二三四六七八九十月` + `…` + 通配符；不含「五」，「五月」将显示通配符）。该槽其余字符将显示为 `▯`，这是轻量规格风险最高的一处改动，试用时请留意实际出现频次。逐槽映射与校验记录见 [`font-compare/packs/SLIM-NOTES.md`](font-compare/packs/SLIM-NOTES.md)。


## 翻译

- 完整覆盖最新 `coredevices/PebbleOS` `main` 分支全部 `pbl_i18n_*` 系统词条，并兼容旧版固件词条，共 **967 条有效译文**（MO 含元数据头共 968 条）
- 系统提示称呼统一用「您」；术语与细节经多轮校对（如 `Timeout / TIMEOUT` 统一译为「显示时长」以兼顾背光与通知两处菜单、`Motion Backlight` 译为「抬手背光」、心率统一 `BPM`、睡眠洞察统一 `%d小时 %d分`、窄统计卡片时长保留紧凑 `%dH %dM` 避免截断），无空条目、无格式符错误
- 每槽 10,398 个字形完整覆盖 GB2312 全部汉字 + Big5 常用繁体字，语音听写出现繁体变体字（如「氣」「麼」）也不显示豆腐块；保留系统原生 LECO 数字摘要卡片风格

## 验证

- 打包 STM32 CRC-32（整包与全部槽位）全部通过，零尾字节
- 按固件 `subsys/i18n/i18n.c` 的 PJW 哈希查表算法离线模拟，968/968 全部命中
- 全部译文中的非 Emoji 中文与标点字符 100% 命中字体槽；九个包均通过 `scripts/verify_pbl.py`
- 已在 Pebble Time 2 真机验证显示正常

## 安装与硬件兼容

- **适用机型**：推荐 Pebble Time 2（Obelix）/ Pebble Round 2（Getafix）等配备 32 MB Flash 的新款机型；Flash 较小的老款机型请选轻量版，或可能无法安装。
- **安装步骤**：
  1. 在上方下载表里选一款字体、一种规格，下载 `.pbl`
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
- **v11-fonts（合并发布页）**：三款校准版完整版与轻量规格的初版合并发布，见 [v11-fonts](../../releases/tag/v11-fonts)，内容与本页三个分字体发布相同，仅作存档。

## 许可

- 思源黑体 Noto Sans SC © Google、未来荧黑 Glow Sans SC、资源圆体 Resource Han Rounded CN：均遵循 SIL Open Font License 1.1
- 翻译与脚本：MIT（详见 [`LICENSE`](LICENSE)）
