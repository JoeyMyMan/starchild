# 🌟 StarChild 星星的孩子

[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.7+-blue.svg)](https://python.org)
[![.NET](https://img.shields.io/badge/.NET-10.0-purple.svg)](https://dotnet.microsoft.com)

> 一款为自闭症儿童设计的形状识别认知训练游戏，通过互动游戏帮助儿童提高感知能力和思维运用能力。

![StarChild Banner](https://user-images.githubusercontent.com/60060750/129930858-432c30df-c284-4dc2-96cf-33e6e98a3614.gif)

## 📖 项目背景

自闭症儿童（星星的孩子）是一类需要特别关注的群体，他们在社交交流、认知能力、兴趣范围等方面存在障碍。本项目基于 **ABA 应用行为分析** 教学法，通过游戏化的方式进行以下能力训练：

- ✅ 物品归类
- ✅ 指令动作
- ✅ 寻找丢失物
- ✅ 记事能力
- ✅ 请求帮助
- ✅ 利用所学

## 🎮 游戏玩法

1. 系统随机显示一种基本形状（圆 🔴 / 正方 ⬜ / 三角 🔺）
2. 儿童在生活中找到相似的物体
3. 拍照上传，AI 进行图像识别
4. 获得即时反馈和奖励

## 🏗️ 技术架构

```
┌─────────────────────────────────────────────────────────┐
│                      用户界面层                           │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  │
│  │   Web 网页    │  │ 微信小程序   │  │  微信机器人   │  │
│  │   (推荐)     │  │   (计划)     │  │  (已停用)    │  │
│  └──────────────┘  └──────────────┘  └──────────────┘  │
└────────────────────────┬────────────────────────────────┘
                         │ HTTP API
┌────────────────────────▼────────────────────────────────┐
│                   CVModule 图像识别服务                   │
│              Python + Flask + PyTorch                   │
│              端口: 1337                                  │
└─────────────────────────────────────────────────────────┘
```

## ✨ 功能特点

| 功能 | 描述 |
|------|------|
| 🤖 AI 图像识别 | 基于 SCRN 深度学习模型的形状识别 |
| 🌐 Web 界面 | 响应式设计，支持手机/平板/电脑 |
| 📷 相机支持 | 一键拍照，即时识别 |
| 🎯 互动反馈 | 游戏化反馈，鼓励儿童 |
| 🔀 随机形状 | 三种基本形状随机抽取 |
| 📱 跨平台 | 无需安装，浏览器即开即用 |

## 🚀 快速开始

### 环境要求

- Python 3.7+
- .NET 10.0 SDK (仅 Wechaty 模块需要)
- Docker (可选)

### 1. 下载预训练模型

**重要**: 项目需要预训练模型才能运行。

- **Google Drive**: [下载 model.pth](https://drive.google.com/open?id=1PkGX9R-uTYpWBKX0lZRkE2qvvpz1-IiG)
- **百度网盘**: [下载 model.pth](https://pan.baidu.com/s/1Gm-YptzsVnHU0a6YkdjQaQ) (提取码: ilhx)

将下载的模型文件放入 `StarChild/CVModule/core/model/` 目录。

### 2. 启动 CVModule 服务

```bash
cd StarChild/CVModule/server
pip install -r ../requirements.txt
pip install flask-cors  # 新增依赖
python server.py
```

服务将在 http://localhost:1337 启动。

### 3. 启动 Web 界面

```bash
cd StarChild/WebApp
python server.py
```

打开浏览器访问 http://localhost:8080

### 4. 测试

```bash
cd StarChild
python test_api.py
```

## 📁 项目结构

```
StarChild/
├── CVModule/                      # Python 视觉识别模块
│   ├── core/                      # 核心算法
│   │   ├── starchild.py          # 主要识别逻辑
│   │   ├── deepstarchild.py      # 深度学习接口
│   │   ├── model/                # 模型文件目录
│   │   │   ├── model.pth         # 预训练模型 (需单独下载)
│   │   │   ├── ResNet.py
│   │   │   └── ResNet_models.py
│   │   └── *.png                 # 形状模板
│   ├── server/                    # Flask HTTP 服务
│   │   └── server.py             # 主服务入口
│   ├── test/                      # 测试图片
│   │   ├── round/                # 圆形测试图
│   │   ├── square/               # 正方形测试图
│   │   └── triangle/             # 三角形测试图
│   ├── Dockerfile
│   └── requirements.txt
│
├── WebApp/                        # Web 界面 (新增)
│   ├── index.html                # 游戏主页面
│   └── server.py                 # Web 服务器
│
├── Wechaty/                       # C# 微信机器人 (已停用)
│   └── src/                       # 源代码
│
├── test_api.py                    # API 测试脚本
└── README.md                      # 本文件
```

## 🛠️ 技术栈

### CVModule (后端)
- **Python** 3.9+
- **Flask** - Web 框架
- **PyTorch** 1.9.0 - 深度学习
- **OpenCV** - 图像处理
- **PIL/Pillow** - 图像转换
- **Flask-CORS** - 跨域支持

### WebApp (前端)
- **HTML5** + **CSS3** + **JavaScript**
- 响应式设计，支持移动端
- 拖拽上传
- 相机 API

### Wechaty (已停用)
- **C#** / **.NET 10.0**
- **Wechaty** 微信机器人框架

## 📱 使用说明

### Web 版

1. 打开浏览器访问 `http://localhost:8080`
2. 查看当前目标形状
3. 点击「📷 拍照」或「📁 上传」
4. 选择包含该形状的图片
5. 点击「🚀 开始识别」
6. 查看识别结果

### 手机访问

在同一 WiFi 环境下：
1. 查找电脑 IP: `ifconfig | grep inet`
2. 手机浏览器访问: `http://<电脑IP>:8080`

## 🔧 故障排查

### CVModule 启动失败
```bash
# 检查端口占用
lsof -i :1337

# 重新启动
pkill -f "python3 server.py"
cd StarChild/CVModule/server && python3 server.py
```

### NumPy 版本冲突
```bash
pip install "numpy<2"
```

### WebApp 无法连接 CVModule
- 确保 CVModule 服务已启动
- 检查浏览器控制台是否有 CORS 错误
- 确认 `flask-cors` 已安装

## 📚 相关文档

- [操作手册](StarChild/操作手册.md) - 详细部署指南
- [SCRN 论文](https://github.com/wuzhe71/SCRN) - 图像识别算法来源
- [Wechaty 文档](https://wechaty.js.org/) - 微信机器人框架

## 🤝 贡献指南

欢迎提交 Issue 和 Pull Request！

1. Fork 本仓库
2. 创建你的特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 打开 Pull Request

## 📄 许可证

本项目采用 MIT 许可证 - 详见 [LICENSE](LICENSE) 文件

## 🙏 致谢

- 图像识别算法和深度学习模型基于 [SCRN](https://github.com/wuzhe71/SCRN) 实现
- 原项目作者: [tipani86](https://github.com/tipani86/StarChild)
- Wechaty 社区提供的微信机器人框架

## 📞 联系我们

如有问题或建议，欢迎通过以下方式联系：

- 提交 [GitHub Issue](https://github.com/JoeyMyMan/starchild/issues)

---

**用科技点亮星星的孩子的世界** ⭐

*本项目仅供教育和研究目的使用*
