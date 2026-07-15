# 遥控器中心 Remote Bridge Hub

把常见蓝牙遥控器和语音笔接入 Windows，统一处理语音输入、空中飞鼠、翻页、快捷键与按键映射。

> ## 2655 AI 服务入口
>
> **AI 会员自助充值：** [2655ai.com](https://2655ai.com)
>
> **遥控器中心与远程 Agent 服务：** [ai.2655ai.com](https://ai.2655ai.com)

## 当前支持

- 小米蓝牙遥控器 2 Pro：ATVV 麦克风、VB-CABLE、快捷键与按键映射。
- T1 谷歌遥控器：设备原生空中飞鼠、语音键、翻页与可配置按键操作。
- 汉王 V60 / PV60：设备原生空中飞鼠、纯 HID 麦克风会话与三个笔键映射。

T1 与汉王 V60 / PV60 的空中飞鼠属于设备原生能力，可直接控制 Windows 光标；遥控器中心保留这项能力，并在此基础上叠加语音输入与快捷操作。

仅支持 64 位 Windows 10 1809 及以上版本。语音链路需要用户自行准备合规的虚拟音频设备；本仓库不分发第三方驱动、会员、硬件或账号。

## 下载与运行

普通用户建议从 [ai.2655ai.com](https://ai.2655ai.com) 获取已经打包的稳定版。下载和使用遥控器中心不需要付款或软件授权。

开发者可以从源码启动：

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python .\source\remote_bridge_hub.py
```

首次使用小米遥控器时，在遥控器中心打开“小米蓝牙遥控器 2 Pro”设置，填写本机已经配对设备的蓝牙地址（格式如 `AA:BB:CC:DD:EE:FF`）。保存后程序会启用对应桥接；仓库不内置任何用户设备地址。

## 从源码构建

```powershell
python -m pip install -r requirements-dev.txt
python -m PyInstaller --noconfirm --clean .\source\RemoteBridgeHub.spec
```

构建产物位于 `dist\RemoteBridgeHub\`。`scripts\install.ps1` 和 `scripts\uninstall.ps1` 是正式发行包使用的安装脚本，不应直接在源码目录中运行。

## 小米遥控器照片资源

开源仓库不分发来源授权不够清晰的商品照片。缺少照片时程序仍可启动，但小米可视化按键页会显示资源缺失提示。详细说明见 `source/bridges/xiaomi/assets/README.md`。

## 仓库边界

本仓库只包含桌面端桥接程序和必要测试，不包含：

- 2655 AI 的服务器、支付、XorPay 或部署配置。
- 历史收费授权模块和设备绑定逻辑。
- 内部抓包、驱动接管、生产构建目录与客户数据。
- 第三方软件、会员、API 额度和虚拟音频驱动。

## 参与贡献

提交问题时请说明 Windows 版本、遥控器型号、复现步骤和脱敏后的日志。贡献代码前请阅读 [CONTRIBUTING.md](CONTRIBUTING.md)。安全问题请按 [SECURITY.md](SECURITY.md) 私下报告。

## 开源协议

代码使用 [GPL-3.0](LICENSE) 发布。修改并分发本项目时，需要同时提供对应源码。`2655 AI` 名称、Logo 和品牌资产不包含在代码授权中。

---

> 由 **2655 AI** 持续维护：AI 会员自助充值访问 [2655ai.com](https://2655ai.com)；遥控器中心与远程 Agent 服务访问 [ai.2655ai.com](https://ai.2655ai.com)。
