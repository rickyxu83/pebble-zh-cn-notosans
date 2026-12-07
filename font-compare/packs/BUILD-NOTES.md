# 字体对比测试语言包构建说明（基于 v11）

本目录包含 4 款候选字体按当前正式版 v11 完全一致的打包流水线构建的 PebbleOS 简体中文测试语言包（仅留存本地供真机试用，未覆盖 `dist/pebble-zh-CN-notosans-v11.pbl`，未提交或发布到 GitHub）。

## 产物总览与字体 / 字重映射

| 测试包文件 | 大小 | 包内 `Name` | 包内 `Project-Id-Version` | 常规槽位（Slot 2/4/6/8/10/19） | 粗体槽位（Slot 3/5/7/9/11） | SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| `zh_CN-fonttest-noto-regular.pbl` | 6,275,552 B（5.98 MiB） | `简体中文 (Noto Reg)` | `11-nreg` | `NotoSansCJK-Regular.ttc` (idx 2, SC) | `NotoSansCJK-Bold.ttc` (idx 2, SC) | `54dc50d52b2ff0156674a0495c2e4417dcf5b636c4ffb90c691206e3adb64651` |
| `zh_CN-fonttest-noto-medium.pbl` | 6,357,308 B（6.06 MiB） | `简体中文 (Noto Med)` | `11-nmed` | `NotoSansCJK-Medium.ttc` (idx 2, SC) | `NotoSansCJK-Bold.ttc` (idx 2, SC) | `10b26b12e96a9200d158a91a47e526f4eaaab8cb04dc0a0b0211ae2cc1b682fa` |
| `zh_CN-fonttest-misans.pbl` | 5,861,960 B（5.59 MiB） | `简体中文 (MiSans)` | `11-mi` | `MiSans-Regular.ttf` (`usWeightClass=330`) | `MiSans-Bold.ttf` (`usWeightClass=630`) | `27e275ee69c7fe669bea15199fe2b5724da8008d83acabf60adab48a1dc63f73` |
| `zh_CN-fonttest-harmonyos.pbl` | 5,955,580 B（5.68 MiB） | `简体中文 (HarmonyOS)` | `11-hmos` | `HarmonyOS_Sans_SC.ttf` (`wght=400` Regular) | `HarmonyOS_Sans_SC.ttf` (`wght=706` Bold) | `5d93cd6399c4c50bfdae1b5529ffba539862041f326eb6bf5da49b3deeea61a4` |

> 对照基准：正式版 `dist/pebble-zh-CN-notosans-v11.pbl` 为 6,275,500 B（5.98 MiB）。全部 4 款字体均使用官方源，且均具备对应的常规与粗体字重，无缺字重替代情况（官方来源 URL 及许可协议详见 `../NOTES.md`）。

## 与 v11 的一致性及差异点

- **完全一致项**：
  - 译文：`po/zh_CN.po`（955 条有效译文 + 1 条 MO 元数据头 = 956 条），使用 `scripts/build_pbl.py` 的 `compile_po_to_mo()` 与 `pack_pbl()`（PJW 哈希表大小 1103，timestamp=0，STM32 CRC-32）。
  - 字体槽位与像素字号（11 个非空槽，12..18 为空槽，与 v11 完全一致）：
    - `Slot 02/03` `GOTHIC_14 / BOLD`：13 px（基线 12）
    - `Slot 04/05` `GOTHIC_18 / BOLD`：16 px（基线 16）
    - `Slot 06/07` `GOTHIC_24 / BOLD`：19 px（基线 22）
    - `Slot 08/09` `GOTHIC_28 / BOLD`：22 px（基线 25）
    - `Slot 10/11` `GOTHIC_36 / BOLD`：26 px（基线 34 / 33）
    - `Slot 19` `ROBOTO_CONDENSED_21`：18 px（基线 19）
  - 码点集与格式：精确复用 v11 的 10,398 个码点（`0x0020`–`0xFFE5`，GB2312 + Big5 常用繁体），PBF v3 非压缩 1-bit 单色点阵（FreeType `FT_LOAD_RENDER | FT_LOAD_TARGET_MONO`，255 桶哈希表，4 字节对齐）。
- **仅有差异项**：
  1. **目标字体**：各包按上表替换为对应字体家族的常规 / 粗体字重。
  2. **包内区分标识**：按 PebbleOS `subsys/i18n/i18n.c` 约束（`Project-Id-Version` 缓冲区 10 字节且需数字开头供 `strtol` 解析；`Name` 缓冲区 `PBL_I18N_NAME_LEN=30` 字节），在 `v11` 基础上分别追加短后缀，便于真机与手机 App 辨识当前安装版本。
  3. **极少数缺失符号回退**：MiSans 缺 15 个非汉字装饰符号（`⑪`–`⑳`、`▶`、`◀`、`♡`、`♥`、`・`），HarmonyOS Sans SC 缺 16 个符号（`⑪`–`⑳`、`▶`、`◀`、`♡`、`♥`、`✓` 及兼容字 `兀` U+FA0C）；构建时仅对这些缺字符号自动回退到同字号同字重的 Noto Sans SC，确保 10,398 码点无豆腐块。所有常用简繁汉字均 100% 由目标字体原生渲染。

## 自检结果

- **流水线对拍**：用同一流水线重出的 `zh_CN-fonttest-noto-regular.pbl` 抽检 Slot 04 与正式版 v11 的 10,398 个字形比对，除通配符 `0x25af` 外 10,397/10,398 逐像素与度量完全一致，总包体积 6,275,552 B（仅比 v11 多 52 B）。
- **`scripts/verify_pbl.py` 全量校验**：4 个 `.pbl` 全部通过 `ALL CHECKS PASSED`：
  - pbpack 整包与全部 19 槽位 STM32 CRC-32 有效，零尾字节（`trailing=0`）；
  - MO 字典序、PJW 哈希表 956/956 全部命中（`max probes=33`）、0 空译文、0 格式符错误；
  - 全部 11 个 PBF v3 槽位结构、表界、码点集完整，MO 非 Emoji 中文与标点 100% 命中。
- **PBF 实图抽检**：使用 `scripts/render_preview.py` 直接解包 4 个 `.pbl` 渲染 11 槽位点阵预览图人工目检，简繁汉字、粗细对比、数字与基线对齐均正常，无裁顶、乱码或花屏。
- **合规提醒**：MiSans 与 HarmonyOS Sans SC 的官方许可协议均限制修改及单独分发字库，本批次测试包仅保留在本地供个人真机测试；若后续决定公开分发行版，建议优先考虑采用 SIL OFL 1.1 开源许可的 **Noto Sans SC Medium**，或另行评估 MiSans / HarmonyOS Sans SC 的分发合规性。
