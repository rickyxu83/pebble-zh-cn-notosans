# 新增两款开源字体测试包说明：未来荧黑 / 资源圆体（均 Medium，含垂直对齐校准）

本批次基于 `langpack-valign-fix` 修正后的全 11 槽位垂直对齐校准参数，采用与 `11-nmed2` 完全相同的规格（v11 全部 955 条译文、完整 10,398 码位覆盖、FreeType 1-bit 单色点阵、缺字自动走同字重 Noto Sans SC fallback、固件基础字体负责拉丁字母/数字），仅替换主字体，本地构建两款 SIL OFL 1.1 开源字体测试包（未提交/推送仓库）。

## 产物总览与字体来源

| 测试包文件 | 体积 | 包内 `Name` / `Project-Id-Version` | 官方来源与版本 | 许可证 | 常规槽位（Slot 2/4/6/8/10/19） | 粗体槽位（Slot 3/5/7/9/11） | SHA-256 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `zh_CN-fonttest-glow-medium.pbl` | 5,904,248 B（5.63 MiB） | `简体中文 (Glow Med)` / `11-glowm` | 未来荧黑 Glow Sans SC **`v0.93`**<br>https://github.com/welai/glow-sans/releases/tag/v0.93<br>（`GlowSansSC-Normal-v0.93.zip`，Normal 常规宽度简体版） | **SIL OFL 1.1** | `GlowSansSC-Normal-Medium.otf` | `GlowSansSC-Normal-Bold.otf` | `77cbea83bd30e1564f1f68dbc4c0c8998097816aad811b85ee59c0e5c3dedbe5` |
| `zh_CN-fonttest-rhr-medium.pbl` | 6,021,292 B（5.74 MiB） | `简体中文 (RHR Med)` / `11-rhrm` | 资源圆体 Resource Han Rounded **`v0.990`**<br>https://github.com/CyanoHao/Resource-Han-Rounded/releases/tag/v0.990<br>（`RHR-CN-0.990.7z`，**CN 简体中文版**，非日/繁版） | **SIL OFL 1.1** | `ResourceHanRoundedCN-Medium.ttf` | `ResourceHanRoundedCN-Bold.ttf` | `e649bdc46a9815026db0f65ba00d433943e3b77b60809c787de949283808a591` |

## 码位覆盖与 Fallback 补字实测计数（零静默少字）

两包均严格对齐 `v11` / `11-nmed2` 的全量 **10,398 码位**（涵盖全部 9,597 个 CJK 统一汉字，严格超集覆盖 GB2312 及 7,565 常用汉字集合）：

| 测试包 | 总码位 | 主字体原生命中 | 主字体缺字数 | 其中 CJK 汉字（`U+4E00..9FFF`）缺字 | Fallback 补字数（Noto Sans SC Medium/Bold） | 通配符 `0x25af` | 未补齐/静默缺字 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `11-glowm`（未来荧黑 Medium） | **10,398** | 10,275 | 123 | **0（100% 原生）** | **122**（仅非汉字装饰/单位/罗马数字等符号，如 `℃`、`℉`、`Ⅰ`–`Ⅻ`、`※` 等） | 1 | **0** |
| `11-rhrm`（资源圆体 CN Medium） | **10,398** | 10,397 | 1 | **0（100% 原生）** | **0**（全部 10,397 个非通配符码位原生覆盖） | 1 | **0** |

## 垂直对齐校准参数与实测结果

两包均使用 `langpack-valign-fix`（详见 `../VALIGN-FIX-NOTES.md`）修正后的逐槽位烘焙基线锚点：

- `Slot 02/03 GOTHIC_14 / BOLD`（13px, `base_h=14`）：`BakeB = 14`
- `Slot 04/05 GOTHIC_18 / BOLD`（16px, `base_h=18`）：`BakeB = 18`
- `Slot 19 ROBOTO_CONDENSED_21`（18px, `base_h=21`）：`BakeB = 20`
- `Slot 06/07 GOTHIC_24 / BOLD`（19px, `base_h=24`）：`BakeB = 24`
- `Slot 08/09 GOTHIC_28 / BOLD`（22px, `base_h=28`）：`BakeB = 27`
- `Slot 10/11 GOTHIC_36 / BOLD`（26px, `base_h=36`）：`BakeB = 35`

直接对比 PebbleOS 官方基础字体 `GOTHIC_*.pbf` 实测结果：
- **未来荧黑（`11-glowm`）**：全 10 个 Gothic 槽位混排视觉中心偏差 `HzCtr - DigCtr` 均为 **`-0.5 px` 至 `0.0 px`**；天气蓝色标签框（`GOTHIC_18_BOLD`, `H=18`, `dy=-3`）墨迹范围 `[1..15]`，中心 `8.0` vs 框中心 `8.5`（偏差 **`-0.5 px`**）。
- **资源圆体（`11-rhrm`）**：全 10 个 Gothic 槽位混排视觉中心偏差 `HzCtr - DigCtr` 均为 **`-0.5 px` 至 `+0.5 px`**；天气蓝色标签框墨迹范围 `[1..15]`，中心 `8.0` vs 框中心 `8.5`（偏差 **`-0.5 px`**）。

## 校验与对照截图

- **全量校验**：两包均通过 `python3 scripts/verify_pbl.py`（`ALL CHECKS PASSED`：pbpack 整包及 19 槽位 STM32 CRC-32 有效、零尾字节、MO 956/956 PJW 哈希命中、0 空译文、0 格式符错误、11 槽 PBF v3 10,398 码位全量校验通过）。
- **模拟器同场景对照截图（2× 无损放大，直接解包 `.pbl` + 官方基础 `.pbf`）**：
  - 未来荧黑通知大字：[../glow-medium-notif-large.png](../glow-medium-notif-large.png)
  - 未来荧黑通知小字：[../glow-medium-notif-small.png](../glow-medium-notif-small.png)
  - 资源圆体通知大字：[../rhr-medium-notif-large.png](../rhr-medium-notif-large.png)
  - 资源圆体通知小字：[../rhr-medium-notif-small.png](../rhr-medium-notif-small.png)
  - 三字体校准后横向对照（`11-nmed2` vs `11-glowm` vs `11-rhrm`，含通知大字 / 通知小字 / 天气标签框）：[../glow-rhr-compare.png](../glow-rhr-compare.png)
