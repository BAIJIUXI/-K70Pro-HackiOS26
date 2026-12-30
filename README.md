![Redmi K70 Pro HackiOS 27](assets/banner.png)

# HackiOS GSI iOS 27.2 — Redmi K70 Pro

**设备：** Redmi K70 Pro（manet）  
**SoC：** Snapdragon 8 Gen 3（SM8650）  
**架构：** ARM64  
**镜像版本：** iOS 27.2

## 实机兼容性

| 组件 | 状态 |
|---|---|
| GSI 启动与运行 | 正常 |
| Wi-Fi | 正常 |
| 蓝牙 | 正常 |
| GPU | 尚未正常工作 |
| 亮度调节 | 正常 |
| 其他功能 | 尚未测试 |

GSI 已在 Redmi K70 Pro 上成功启动运行，GPU 兼容性仍在调查。

## 原始项目与作者来源

本 GSI 基于上游 HackiOS 项目，并非本仓库原创实现。

- 上游仓库：https://github.com/oosexgang/hakios-xnu-kernel
- 上游 GSI 分支：https://github.com/oosexgang/hakios-xnu-kernel/tree/gsi
- GSI 原始项目：https://github.com/oosexgang/hakios-gsi
- 上游 NOTICE.md 标注的 GSI 作者：vcvkk
- 参考上游提交：39b2010b
- 上游 NOTICE：https://github.com/oosexgang/hakios-xnu-kernel/blob/gsi/NOTICE.md

第三方组件保留各自作者署名及适用许可证。

## 原始 GSI 镜像

文件：`HackiOS-GSI-iOS27.2-arm64.img.xz`

下载：
https://drive.google.com/file/d/1FKeFIig5hh92RVkNp7Mi3KDN7nO36Bj5/view

SHA-256：

`1e0526052f11eb77bb7e532b631625b4518a0ae8a1a997cbc290d659fa3ee5b5`

## 本项目独立研究

- Redmi K70 Pro 实机测试
- GSI 兼容性研究
- Wi-Fi 与蓝牙测试
- GPU 故障排查
- 设备专项适配

本项目不宣称拥有原始 GSI 或上游源码的所有权。

## 详细资料

- [GSI 来源与技术说明](docs/gsi/README.md)
- [GSI 持久化启动研究](docs/gsi/PERSISTENT_BOOT.md)
- [自主构建项目：HackiOS 27](https://github.com/BAIJIUXI/-K70Pro-HackiOS27/tree/main)

---

## GSI 永久固化启动研究

针对 Redmi K70 Pro（manet）的 DSU Sticky Mode、数据保留及后续持久化启动研究。

**[进入 GSI 永久固化启动研究](docs/gsi/PERSISTENT_BOOT.md)**

当前状态：研究中，尚未完成永久启动验证。DSU Sticky Mode 不等于原生 UEFI 永久启动。
