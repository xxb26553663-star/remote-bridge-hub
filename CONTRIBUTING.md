# 贡献指南

感谢你改进遥控器中心。

## 开始之前

1. 先搜索现有 Issue，避免重复提交。
2. 一个 Pull Request 只解决一个明确问题。
3. 不要提交真实设备编号、客户日志、账号、密钥、付款信息或本机绝对路径。
4. 涉及按键、麦克风或音频会话的修改，需要说明实际测试设备和验证结果。

## 本地检查

```powershell
python -m compileall -q source
python -m unittest discover -s tests -p "test_*.py"
```

## 提交说明

请在 Pull Request 中写清楚问题、改动、影响范围和验证方式。小米、T1、汉王三套桥接相互独立；修改一套设备时不要顺手改动其他设备。
