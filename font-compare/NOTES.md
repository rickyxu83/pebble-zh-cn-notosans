# 中文字体对比预览说明（Pebble Time 2 / emery）

本目录包含 4 款候选字体在 Pebble Time 2（`emery`，`200×228`）真实界面的 1-bit 点阵对比预览图，仅用于选型对比，未修改语言包本身。

## 产物清单

- `comparison-all.png`：4 款字体横向并排总对比图（`1708×1080`，每块 `200×228` 面板按 2× 无损最近邻放大至 `400×456`，每块面板上方均标注字体名）
- `noto-sans-sc-regular.png`：Noto Sans SC Regular 原尺寸单图（1×，`200×228` × 2 面板）
- `noto-sans-sc-medium.png`：Noto Sans SC Medium 原尺寸单图（1×，`200×228` × 2 面板）
- `misans.png`：MiSans 原尺寸单图（1×，`200×228` × 2 面板）
- `harmonyos-sans-sc.png`：HarmonyOS Sans SC 原尺寸单图（1×，`200×228` × 2 面板）

## 候选字体来源与下载情况

4 款候选字体均从官方渠道获取，**无下载失败或跳过**。

| 候选字体 | 使用字重 / 文件 | 官方来源 URL | 许可证备注 |
| --- | --- | --- | --- |
| **Noto Sans SC Regular**（当前 v11 基准） | Regular（`NotoSansCJK-Regular.ttc`, index 2 SC，已验证与 `dist/pebble-zh-CN-notosans-v11.pbl` 逐像素一致） | 本机 Arch 官方包 `noto-fonts-cjk` `20240730-1`（上游：https://www.google.com/get/noto/ / https://github.com/notofonts/noto-cjk） | **SIL OFL 1.1**（允许子集化、转点阵及开源再分发） |
| **Noto Sans SC Medium** | Medium（`NotoSansCJK-Medium.ttc`, index 2 SC） | 同上 `noto-fonts-cjk` `20240730-1`（上游：https://www.google.com/get/noto/ / https://github.com/notofonts/noto-cjk） | **SIL OFL 1.1**（允许子集化、转点阵及开源再分发） |
| **MiSans** | Regular（`MiSans/ttf/MiSans-Regular.ttf`，`usWeightClass=330`） | 小米澎湃 OS 官方字体页：https://hyperos.mi.com/font<br>官方直链：https://hyperos.mi.com/font-download/MiSans.zip | 免费商用，但《MiSans 字体知识产权许可协议》禁止对字体文件本身进行修改/二次开发及单独分发字库（若打包为公开 `.pbl` 需留意合规） |
| **HarmonyOS Sans SC** | Regular（可变字体 `HarmonyOS_Sans_SC.ttf`，`wght=400`） | 华为开发者联盟设计资源页：https://developer.huawei.com/consumer/cn/design/resource/<br>华为官方 CDN：https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyManage/011/111/111/0000000000011111111.20260611171743.77886644144213121813005934094365:50001231000000:2800:0CCF575ADA0FCAD85EE25909C15C402A40FA94ABCCFEFC5BD37061A6B94239FF.zip | 免费商用，但《HarmonyOS Sans Fonts License Agreement》要求显著声明并禁止修改字体及单独分发字库（若打包为公开 `.pbl` 需留意合规） |

## 实际渲染字号与光栅化方式

经实测 `dist/pebble-zh-CN-notosans-v11.pbl` 内 PBF 字体槽位（并核对 `scripts/render_preview.py` 与 `coredevices/PebbleOS` `pebble/shell/system_theme_style.c` 中 `emery` 默认 `PreferredContentSizeLarge` 映射）：

- 全部槽位实际像素字号：`GOTHIC_14=13px`、`GOTHIC_18=16px`、`ROBOTO_CONDENSED_21=18px`、`GOTHIC_24=19px`、`GOTHIC_28=22px`、`GOTHIC_36=26px`。
- 光栅化方式：FreeType 1-bit 单色点阵（`FT_LOAD_RENDER | FT_LOAD_TARGET_MONO`），已用全部 11 个槽位的 16 个样例汉字交叉验证，与 `dist/pebble-zh-CN-notosans-v11.pbl` 实际 PBF 点阵 **16/16 逐像素完全一致**。
- **面板 A（设置列表，`200×228`）**：
  - 顶部蓝色标题栏「设置」及列表项「音乐」「通知」「闹钟」「苏州市」：**19px**（`GOTHIC_24` 槽位）
  - 副行「可爱的明明」：**16px**（`GOTHIC_18` 槽位）
- **面板 B（通知卡片，`200×228`）**：
  - 顶部蓝色横幅「微信」与一行标题「陈思琪」：**19px**（`GOTHIC_24` 槽位）
  - 两行正文「明早九点半开会，」「记得带方案过来。」：**22px**（`GOTHIC_28` 槽位）
  - 底部时间「今天 14:35」：**16px**（`GOTHIC_18` 槽位）
- 配色：严格采用 Pebble 64 色系统原生扁平配色（纯白底 `#FFFFFF`、Pebble 蓝标题栏 `GColorCobaltBlue` `#0055AA`、纯黑字 `#000000`、灰分隔线 `#AAAAAA`、深灰时间 `#555555`）。
