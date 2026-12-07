# 遥控器中心 Remote Bridge Hub

[![Latest Release](https://img.shields.io/github/v/release/2655ai/remote-bridge-hub?label=%E6%9C%80%E6%96%B0%E5%8F%91%E8%A1%8C%E7%89%88&color=2f80ed)](https://github.com/2655ai/remote-bridge-hub/releases)
[![Windows Checks](https://github.com/2655ai/remote-bridge-hub/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/2655ai/remote-bridge-hub/actions/workflows/ci.yml)
[![Platform](https://img.shields.io/badge/Windows-10%20%2F%2011%20x64-0078D4)](https://github.com/2655ai/remote-bridge-hub/releases)
[![License: GPL v3](https://img.shields.io/badge/License-GPLv3-blue.svg)](LICENSE)

> [!IMPORTANT]
> ### 2655智充 · AI 会员自助充值中心
>
> ChatGPT Plus / Pro、Claude、Gemini、Grok 等 AI 会员自助开通与续费，在线下单，自动发货。
>
> 🌐 **官方网站：[2655ai.com →](https://2655ai.com)** 　｜　 💬 **微信：`EX2655`** 　｜　 🎵 **抖音：`EX2655`**

一个仓库，三套可独立安装的 Windows 硬件桥接程序。源码共享底层能力，发行时互不捆绑。

## 三套独立程序

- **Xiaomi Remote Bridge**：小米蓝牙遥控器 2 Pro / RC003 的按键映射、长按连续动作和 ATVV 蓝牙语音桥接。
- **T1 Remote Bridge**：T1 谷歌遥控器的原生空中飞鼠、语音键、翻页和自定义按键。
- **V60 Pen Bridge**：汉王 V60 / PV60 的原生空中飞鼠、HID 麦克风会话和三个笔键映射。

支持 64 位 Windows 10 1809 及以上版本。T1 和 V60 使用设备接收器自带的麦克风；小米遥控器的蓝牙语音链路需要 VB-CABLE。

## 下载安装（普通用户）

前往 [GitHub Releases](https://github.com/2655ai/remote-bridge-hub/releases) 页面，按手头设备选择**对应的一套安装包**下载即可（无需安装 Python，也无需同时装三套）：

| 适用硬件 | 对应安装包文件名 | 语音链路说明 |
| :--- | :--- | :--- |
| 小米蓝牙遥控器 2 Pro（RC003） | `XiaomiRemoteBridgeSetup-<版本号>.exe` | 安装包自带官方 VB-CABLE 驱动并自动配置 |
| T1 / iPazzPort 谷歌语音遥控器 | `T1RemoteBridgeSetup-<版本号>.exe` | 使用接收器自带麦克风，无需虚拟声卡 |
| 汉王 V60 / PV60 语音笔 | `V60PenBridgeSetup-<版本号>.exe` | 使用接收器自带麦克风，无需虚拟声卡 |

三套程序有各自的配置目录、进程入口、端口和卸载项，不要求安装统一中心。

## 仓库结构

```text
source/standalone/          三套独立程序入口
source/bridges/xiaomi/      小米蓝牙遥控器桥接与设置界面
source/bridges/t1/          T1 遥控器桥接
source/bridges/hanvon/      汉王 V60 / PV60 语音笔桥接
source/bridges/audio/       小米虚拟音频路由
delivery/standalone/setup/  三套 Inno Setup 安装器脚本
scripts/                    第三方资源获取和公开边界检查
tests/                      自动化测试套件
AGENTS.md                   AI 协作开发与仓库边界说明
```

`source/remote_bridge_hub.py` 是可选的统一中心入口；三套 Release 安装包不依赖它。

## 从源码运行

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt

python .\source\standalone\xiaomi_main.py
python .\source\standalone\t1_main.py
python .\source\standalone\v60_main.py
```

首次使用前，先在 Windows 中配对或插入对应设备。小米桥接会自动发现已配对的 2 Pro，也可在设置里填写蓝牙地址，例如 `AA:BB:CC:DD:EE:FF`。仓库不内置任何用户设备地址。

## 构建三套安装包

先安装 Python 依赖和 Inno Setup 6，然后运行：

```powershell
python -m pip install -r requirements-dev.txt
.\delivery\build-standalone-packages.ps1 -Version 1.0.1 -AllowUnsignedCandidate
```

构建脚本会从官方地址获取 Frida Gadget 和 VB-CABLE，并在使用前校验固定 SHA-256。它还会检查源码边界、运行全部测试、逐包检查归档内容，再生成三个安装器。自定义工具位置可使用 `-PythonExecutable` 和 `-InnoCompilerPath`。

小米按键页包含经当前维护者确认可随包分发的 RC003 正面图片，并按图片原始像素标定热点。图片和所示产品相关的版权、商标及其他权利仍归各自权利人；详情见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。

## 第三方组件

小米包使用 Frida Gadget 读取 Windows 普通输入链路拿不到的 RC003 返回键 HID 报告；这不是授权或防破译组件。小米安装器还包含 VB-Audio 官方的 VB-CABLE 驱动包，并保留其 Donationware 来源说明。详情、版本、来源和校验值见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。

## 相关社区项目与致谢

下面两套项目与本仓库独立维护，拥有各自的实现、发布节奏和许可边界。问题与下载请优先回到对应上游：

- [nijez/open-voice-bridge](https://github.com/nijez/open-voice-bridge)：面向 macOS、Windows 与更多语音外设的开放桥接框架；当前小米 RC003 的 macOS 版本已实现并真机验收。项目采用 GPL-3.0-only，也在其来源说明中引用了本仓库的 ATVV、HID 与 ADPCM 工作。
- [mwlt/Voice_VibeCoding](https://github.com/mwlt/Voice_VibeCoding)：mwlt 使用 Rust、Tauri 2 与 Vue 3 实现的独立 Windows 重构，v1.3.6 增加连接修复、冲突处理、状态波形和应用内日志等体验。该仓库当前未附 `LICENSE`，README 明确保留所有权利，因此不能默认按本仓库 GPL 许可复制或再分发；安装包请从作者自己的 Release 获取。

感谢两位维护者把不同平台和技术路线继续往前推进。这里的互相引用用于说明技术脉络，不表示三个仓库合并、互为官方发行版或共同承担支持责任。

## 公开边界

公开仓库只包含硬件桥接、安装器源码、测试和文档，不包含收费授权、设备绑定、防破译构建、客户数据、云端服务或付款系统代码。提交前运行：

```powershell
.\scripts\check-public-boundary.ps1
```

该检查也会阻止真实设备地址、个人绝对路径、凭据和第三方二进制被提交。

## 官网与联系交流

| 渠道 | 账号 / 地址 | 说明 |
| :--- | :--- | :--- |
| **官方网站** | **[2655ai.com](https://2655ai.com)** | 2655 AI 服务中心、会员开通与硬件桥接专区 |
| **微信** | `EX2655` | 服务咨询、遥控器使用答疑与申请进交流群 |
| **抖音** | `EX2655` | 抖音搜索 `EX2655` 查看视频演示与更新动态 |

## 参与贡献

贡献代码前请阅读 [CONTRIBUTING.md](CONTRIBUTING.md)。安全问题请按 [SECURITY.md](SECURITY.md) 私下报告。

## 开源协议

项目代码使用 [GPL-3.0](LICENSE) 发布。第三方组件继续适用各自协议；`2655 AI` 名称、Logo 和品牌资产不包含在 GPL 授权中。
