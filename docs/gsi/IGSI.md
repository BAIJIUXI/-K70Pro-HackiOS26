# iGSI — Redmi K70 Pro GSI 启动方案

## 项目来源

- 上游项目：erfanoabdi/iGSI
- Release 版本：20261225-4
- 官方发布页：https://github.com/erfanoabdi/iGSI/releases/tag/20261225-4
- 设备：Redmi K70 Pro（manet）

## 方案介绍

iGSI 是另一种 HackiOS GSI 启动方案。

与原有 HackiOS GSI 方案分开记录，方便对比系统启动、硬件驱动和功能适配情况。

该方案需要预留 50GB 以上的可用空间。

## Redmi K70 Pro 功能实测记录

根据设备测试反馈，以下功能可以正常使用：

- Wi-Fi
- 声音
- 蓝牙
- 震动
- GPS
- 屏幕旋转
- 屏幕亮度
- GPU
- 读卡
- 快充

## 暂不可用功能

目前反馈存在以下问题：

- USB 调试
- App Store（应用商店）
- Apple ID 相关服务
- Face ID
- 指纹识别

## 后续调试方向

1. 分析 USB 调试不可用的原因。
2. 检查 Apple ID 和应用商店相关服务。
3. 研究 Face ID 与指纹硬件适配。
4. 继续验证 GPU 和其他硬件功能。
5. 记录冷启动、重启和长时间运行稳定性。

## 测试说明

以上功能状态属于 Redmi K70 Pro 设备测试反馈，不代表所有设备均具有相同表现。

后续测试结果将持续更新。

