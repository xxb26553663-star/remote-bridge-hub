# 第三方组件说明

本文件记录官方构建会下载或打包的第三方组件。它们不受本项目 GPL-3.0 重新授权，仍适用各自条款。

## Frida Gadget 17.15.3

- 用途：读取 RC003 返回键对应的 HID 报告；Windows 的普通键盘和 Raw Input 路径会丢弃该报告。
- 官方文件：[frida-gadget-17.15.3-windows-x86_64.dll.xz](https://github.com/frida/frida/releases/download/17.15.3/frida-gadget-17.15.3-windows-x86_64.dll.xz)
- SHA-256：`B566D70189B6D551AD8F4E0BEA24DE08A3D4C0F559BB35B2BDB67D45182240C2`
- 协议：Frida core 的 [wxWindows Library Licence 3.1 / LGPL exception](https://github.com/frida/frida-core/blob/main/COPYING)。构建脚本同时获取该协议文本，并放入小米安装目录。

Frida Gadget 在这里是硬件输入兼容层，不参与软件授权、加密或防破译。

## VB-CABLE Driver Pack 4.5

- 用途：把小米遥控器的 ATVV 蓝牙音频输出为 Windows 可用的虚拟麦克风。
- 官方页面：[VB-CABLE Virtual Audio Device](https://vb-audio.com/Cable/)
- 官方文件：[VBCABLE_Driver_Pack45.zip](https://download.vb-audio.com/Download_CABLE/VBCABLE_Driver_Pack45.zip)
- SHA-256：`B950E39F01AF1D04EA623C8F6D8EB9B6EA5C477C637295FABF20631C85116BFB`
- 模式：Donationware。安装说明会明确标注 VB-Audio 来源，并告知最终用户可以自愿捐赠或付费支持作者。

VB-Audio 的[授权说明](https://vb-audio.com/Services/licensing.htm)允许应用随包分发 VB-CABLE，但要求保留其来源和 Donationware 说明；专业分发或改变该模式前，应重新向 VB-Audio 确认许可。

VB-CABLE 只进入小米安装包，T1 和 V60 安装包不会携带虚拟音频驱动。

## Python 依赖

运行和构建依赖包括 hidapi、NumPy、python-sounddevice、Pillow、psutil、pystray、WinRT Python projections 与 PyInstaller。准确版本见 `requirements.txt` 和 `requirements-dev.txt`；再分发时应保留这些软件各自要求的许可证与通知。

## RC003 产品图片

小米设置页随包分发 `source/bridges/xiaomi/assets/xiaomi-bluetooth-remote-2-pro-front.png`。该图片按当前维护者于 2026 年 7 月 21 日的明确指示，从本机 `open-voice-bridge/Resources/RC003-remote-photo.png` 引入，用于 RC003 图形化按键映射。图片保持原始 508×1030 比例，热点坐标按该图片标定。

图片和所示产品相关的版权、商标及其他权利仍归各自权利人；本项目 GPL-3.0 代码许可证不额外授予这些权利。再次分发、替换图片或将其用于本项目之外前，应确认具备相应授权。
