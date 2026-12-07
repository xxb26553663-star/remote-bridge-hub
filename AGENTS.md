# AI Agent Collaboration Guide (AGENTS.md)

本仓库主要由维护者通过 AI 编程助手（如 Antigravity、Claude Code、Codex、Cursor 等）协作维护。任何连接本仓库执行修改、审查、打包或整理的 AI Agent，请先阅读并严格遵守以下约束。

## 1. 项目定位与三包隔离原则

这是一个 **单仓库、三套独立 Windows 安装包** 的硬件语音/按键桥接开源项目（GPL-3.0）：

| 独立产品 | 入口文件 | PyInstaller 配置 | Inno Setup 脚本 |
| :--- | :--- | :--- | :--- |
| **Xiaomi Remote Bridge**（小米遥控器 2 Pro / RC003） | `source/standalone/xiaomi_main.py` | `source/XiaomiRemoteBridge.spec` | `delivery/standalone/setup/XiaomiRemoteBridgeSetup.iss` |
| **T1 Remote Bridge**（T1 / iPazzPort 遥控器） | `source/standalone/t1_main.py` | `source/T1RemoteBridge.spec` | `delivery/standalone/setup/T1RemoteBridgeSetup.iss` |
| **V60 Pen Bridge**（汉王 V60 / PV60 语音笔） | `source/standalone/v60_main.py` | `source/V60PenBridge.spec` | `delivery/standalone/setup/V60PenBridgeSetup.iss` |

- **严格隔离**：修改任一设备桥接时，严禁将另外两套硬件桥接模块带入该产品的入口或 `.spec` 打包依赖中；`T1` 和 `V60` 使用设备原生麦克风，严禁打入 `VB-CABLE`、`sounddevice`、`numpy`、`frida` 或 `winrt` 依赖（`delivery/build-standalone-packages.ps1` 会反查归档并在发现跨包污染时直接报错）。
- `source/remote_bridge_hub.py` 是可选的源码统一托盘入口，三套正式安装包不依赖它。
- 本仓库**只负责硬件按键与麦克风音频桥接**，不包含任何输入法或语音识别服务。

## 2. 公开仓库红线（CI 必检）

每次推送和 PR 都会运行 `scripts/check-public-boundary.ps1`，违反任一条都会导致 CI 失败：

1. **禁止提交二进制与未授权图片**：`.exe`、`.dll`、`.pyd`、`.zip`、`.xz`、`.jpg`、`.jpeg`、`.png` 默认全部拦截（第三方组件由 `scripts/fetch-third-party.ps1` 按固定 SHA-256 拉取）。若维护者明确要求新增界面图片资源，必须**同时**在 `.gitignore` 与 `scripts/check-public-boundary.ps1` 的 `$allowedBinaryPaths` 中显式放行，并在 `THIRD_PARTY_NOTICES.md` 说明来源。
2. **禁止提交隐私与本机痕迹**：严禁出现真实蓝牙 MAC 地址（文档与测试示例统一只能写 `AA:BB:CC:DD:EE:FF`）、Windows 个人用户目录绝对路径、客户日志或任何密钥凭据。
3. **禁止引入商业闭源边界外代码**：不得添加收费授权、设备绑定、防逆向构建、云端服务或支付相关模块。

## 3. 版本号同步规则

`delivery/build-standalone-packages.ps1` 要求三套独立入口的 `APP_VERSION` 完全一致。升级版本时，必须同步更新：

- `source/standalone/xiaomi_main.py`（`APP_VERSION`）
- `source/standalone/t1_main.py`（`APP_VERSION`）
- `source/standalone/v60_main.py`（`APP_VERSION`）
- `delivery/standalone/setup/readme-xiaomi.txt`、`readme-t1.txt`、`readme-v60.txt` 首行版本号

注意：在正式创建对应版本的 GitHub Release 之前，不要在 `README.md` 中写死尚未发布的特定安装包文件名，保持用户按 `Releases` 页面实际安装包下载即可。

## 4. 验证与云端构建方法（适配 Linux 云端 AI 环境）

许多云端 AI Agent 运行在 Linux 容器中，而本项目面向 Windows（依赖 `winrt-*` 等仅限 Windows 的包）：

- **在 Linux 环境中可执行的本地检查**：
  ```bash
  python3 -m compileall -q source tests
  python3 -m unittest tests/test_standalone_packages.py tests/test_xiaomi_config.py
  ```
  *（不要在 Linux 下直接 `pip install -r requirements.txt`，`winrt-*` 没有 Linux wheel。）*
- **在 Windows 环境或 GitHub Actions 中的完整验证**：
  - 提交分支并创建 Pull Request 后，`.github/workflows/ci.yml`（`Windows checks`）会在 `windows-latest` 上自动执行公开边界检查、依赖安装、源码编译和全量单元测试。
  - 如需在云端真实验证 PyInstaller + Inno Setup 安装包构建，可触发手动工作流 `.github/workflows/build-installers.yml`：
    ```bash
    gh workflow run build-installers.yml -f version=1.0.1
    ```

## 5. 仓库整洁与协作习惯

维护者希望 GitHub 页面对访客始终保持清爽整洁：

- 改动通过功能分支提交 PR，确认 `Windows checks` 全绿后再合并进 `main`（仓库已开启合并后自动删除临时分支）。
- 不要遗留长期未处理的草稿 PR 或废弃分支。
- 面向普通用户的文档（`README.md`、安装说明、Release 说明）请使用通俗直白的中文，避免堆砌晦涩术语。
