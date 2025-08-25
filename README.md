# PJSK Live2D 模型下载器

[![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey.svg)]()

> 🎭 自动化下载《世界计划 彩色舞台！feat. 初音未来》Live2D模型的专业工具

## 🌟 项目亮点

**PJSK Live2D Model Downloader** 是一个专为《世界计划 彩色舞台！》玩家和开发者设计的自动化工具，可高效下载并整理游戏中的Live2D模型资源。

### 核心优势
- ⚡ **极速下载**：基于`asyncio` + `aiohttp`的并发下载架构
- 🎯 **智能筛选**：支持角色名模糊匹配和批量下载
- 📊 **实时监控**：可视化进度条和详细的统计报告
- 🛡️ **稳定可靠**：完善的错误处理和断点续传机制
- 🗂️ **自动整理**：符合Live2D标准的文件目录结构

## 📦 支持资源类型

| 文件类型 | 扩展名 | 用途说明 |
|---------|--------|----------|
| 模型配置 | `.model3.json` | Live2D模型主配置文件 |
| 核心模型 | `.moc3` | Live2D运行时模型文件 |
| 纹理贴图 | `.png` | 模型纹理和材质 |
| 物理模拟 | `.physics3.json` | 头发、衣服等物理效果 |
| 动作表情 | `.motion3.json` | 预设动作和表情数据 |

## 🚀 快速开始

### 环境要求
- **Python**: 3.7或更高版本
- **系统**: Windows / Linux / macOS
- **网络**: 可访问`https://storage.sekai.best`

### 一键安装

```bash
# 克隆项目
git clone https://github.com/xiaocaoooo/PJSKLive2DModel.git
cd PJSKLive2DModel

# 安装依赖
pip install -r requirements.txt

# 或者直接安装
pip install aiohttp tqdm
```

### 立即使用

```bash
python main.py
```

## 🎮 使用指南

### 交互式操作

程序启动后会引导你完成下载：

1. **选择角色** - 输入角色名（如`mizuki`）或`all`下载全部
2. **预览信息** - 可选查看模型详细信息
3. **确认下载** - 确认下载列表和保存位置
4. **监控进度** - 实时查看下载状态和统计

## 📁 文件结构规范

下载完成后，文件按以下标准结构组织：

```
PJSKLive2DModel/
├── model/                                                  # 模型文件根目录
│   ├── 20mizuki_cloth001/                                  # 角色文件夹
│   │   └── 20mizuki_cloth001_3.0_f_t03                     # 具体模型文件夹
│   │       ├── 20mizuki_cloth001_3.0_f_t03.moc3
│   │       ├── 20mizuki_cloth001_3.0_f_t03.model3.json
│   │       ├── 20mizuki_cloth001_3.0_f_t03.physics3.json
│   │       │
│   │       ├── 20mizuki_cloth001_3.0_f_t03.2048
│   │       │   └── texture_00.png
│   │       │
│   │       └── motions
│   │           ├── face_angry_01.motion3.json
│   │           ├── face_angry_02.motion3.json
│   │           ├── face_angry_02.motion3.json
│   │           └── ...
│   └── ...
├── main.py                                                 # 主程序
├── error.log                                               # 错误日志（如有）
└── README.md                                               # 本文件
```


## 👥 支持角色列表

程序自动同步官方最新模型

## 🔧 故障排除

### 常见问题速查

| 问题症状 | 解决方案 |
|----------|----------|
| **下载超时** | 检查网络连接，确认可访问`storage.sekai.best` |
| **权限错误** | 以管理员身份运行，检查磁盘空间 |
| **依赖错误** | 执行`pip install --upgrade pip`后重试 |

### 日志调试

所有异常信息记录在`error.log`中，包含：
- 完整的错误堆栈

## 👨‍💻 开发者指南

### 开发环境搭建

```bash
# 1. 克隆项目
git clone https://github.com/xiaocaoooo/PJSKLive2DModel.git
cd PJSKLive2DModel

# 2. 创建虚拟环境
python -m venv venv
source venv/bin/activate  # Linux/macOS
# Windows: venv\Scripts\activate

# 3. 安装依赖
pip install -r requirements.txt

# 4. 运行测试
python main.py
```

### 项目结构

```
PJSKLive2DModel/
├── main.py            # 主程序入口
├── requirements.txt   # 依赖列表
├── error.log          # 运行日志
├── model/             # 下载目录
└── README.md          # 本文档
```

## 🤝 贡献指南

我们欢迎所有形式的贡献！

### 如何贡献
1. Fork本项目
2. 创建功能分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启Pull Request

### 报告问题
- 🐛 [提交Bug报告](https://github.com/xiaocaoooo/PJSKLive2DModel/issues/new?template=bug_report.md)
- 💡 [请求新功能](https://github.com/xiaocaoooo/PJSKLive2DModel/issues/new?template=feature_request.md)

## ⚖️ 免责声明

> **重要提示**：本项目仅供学习和研究使用。下载的模型文件版权归原开发商（SEGA/Colorful Palette）所有。请在使用时遵守相关法律法规和服务条款，不得用于商业用途。

## 🙏 致谢

- **SEGA** & **Colorful Palette** - 《世界计划 彩色舞台！》
- **sekai.best** - 提供优质的资源存储服务
- **开源社区** - 持续的技术支持和反馈

## 📞 联系我们

- 📧 **邮箱**: 904228000@qq.com
- 🐙 **GitHub Issues**: [点击提交](https://github.com/xiaocaoooo/PJSKLive2DModel/issues)
- ⭐ **给项目点星**: [GitHub仓库](https://github.com/xiaocaoooo/PJSKLive2DModel)

---

<div align="center">
  <p><i>Made with ❤️ for PJSK Community</i></p>
  <p><a href="https://github.com/xiaocaoooo/PJSKLive2DModel">⭐ Star this project on GitHub</a></p>
</div>
