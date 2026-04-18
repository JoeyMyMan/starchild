# StarChild 项目操作手册 (Windows 版本)

## 📋 项目简介

StarChild（星星的孩子）是一款为孤独症儿童设计的聊天机器人游戏，通过形状识别游戏帮助儿童训练认知能力。

**技术架构：**
- **Wechaty 模块 (C#)**：微信聊天机器人，处理用户交互
- **CVModule 模块 (Python)**：计算机视觉识别服务，处理图片识别

---

## 🔧 环境准备

### 系统要求

| 组件 | 要求 |
|------|------|
| 操作系统 | Windows 10/11 (64位) |
| Docker Desktop | 20.0+ |
| .NET SDK | 5.0+ |
| Python | 3.7+ (可选，用于本地调试) |
| 微信账号 | 需要独立的微信账号用于机器人 |

### 安装依赖

#### 1. 安装 Docker Desktop

**方式一：官网下载安装**
1. 访问 https://www.docker.com/products/docker-desktop
2. 下载 Windows 版本安装包
3. 双击安装包，按提示完成安装
4. 重启电脑

**方式二：使用 Chocolatey 安装**
```powershell
# 以管理员身份运行 PowerShell
choco install docker-desktop
```

**验证安装：**
```powershell
docker --version
# 输出类似：Docker version 24.0.0, build e89fa89
```

#### 2. 安装 .NET SDK

**方式一：官网下载安装**
1. 访问 https://dotnet.microsoft.com/download
2. 下载 .NET 5.0 SDK (或更高版本)
3. 运行安装程序，按提示完成安装

**方式二：使用 Winget 安装**
```powershell
winget install Microsoft.DotNet.SDK.5
```

**方式三：使用 Chocolatey 安装**
```powershell
choco install dotnet-sdk
```

**验证安装：**
```powershell
dotnet --version
# 输出类似：5.0.408
```

---

## 🚀 部署步骤

### 第一步：获取预训练模型

**重要**：项目需要预训练的深度学习模型才能运行。

1. **从 Google Drive 下载**：
   - 链接：https://drive.google.com/open?id=1PkGX9R-uTYpWBKX0lZRkE2qvvpz1-IiG
   - 或使用百度网盘：https://pan.baidu.com/s/1Gm-YptzsVnHU0a6YkdjQaQ (提取码: ilhx)

2. **放置模型文件**：
   ```powershell
   # 创建模型目录
   New-Item -ItemType Directory -Path "CVModule\core\model" -Force
   
   # 将下载的模型文件复制到该目录
   # 例如：Copy-Item "Downloads\model.pth" "CVModule\core\model\"
   ```

### 第二步：部署 CVModule（Python 视觉模块）

CVModule 使用 Docker 容器运行，提供 HTTP API 服务。

```powershell
# 1. 进入 CVModule 目录
cd CVModule

# 2. 构建 Docker 镜像
docker build . -t starchild

# 3. 运行容器（将主机的 1337 端口映射到容器的 1337 端口）
docker run -d --name starchild -p 1337:1337 starchild

# 4. 检查容器是否正常运行
docker ps

# 5. 查看日志（可选）
docker logs -f starchild
```

**测试 CVModule 服务：**
```powershell
# 测试服务是否启动
Invoke-RestMethod -Uri "http://localhost:1337/health" -Method Get

# 或使用 curl（如果已安装）
curl http://localhost:1337/health
```

### 第三步：部署 Wechaty（C# 微信机器人）

#### 方式 A：使用 .NET CLI 运行

```powershell
# 1. 进入 Wechaty 项目目录
cd Wechaty\src\Wechaty.Getting.Start

# 2. 还原依赖
dotnet restore

# 3. 构建项目
dotnet build

# 4. 运行项目
dotnet run
```

#### 方式 B：使用 Visual Studio（推荐）

1. 双击打开 `Wechaty\src\Wechaty.sln`
2. 在解决方案资源管理器中，右键点击 `Wechaty.Getting.Start`
3. 选择"设为启动项目"
4. 按 F5 或点击"开始"按钮运行

#### 方式 C：发布为可执行文件

```powershell
cd Wechaty\src\Wechaty.Getting.Start

# 发布
 dotnet publish -c Release -o .\publish

# 运行发布版本
.\publish\Wechaty_Child.exe
```

---

## 📱 微信配置与登录

### 1. 获取 Puppet Token

Wechaty 需要 Puppet 服务来连接微信。你可以选择：

**选项 A：使用 Wechaty 官方 Puppet 服务（付费）**
- 访问 https://wechaty.js.org/docs/puppet-services/
- 注册并获取 Token

**选项 B：使用免费社区 Token（仅限测试）**
- 访问 https://github.com/wechaty/puppet-services
- 查看免费 Token 申请方式

**选项 C：自建 Puppet 服务（高级）**
- 参考 https://github.com/wechaty/wechaty-puppet-padlocal
- 需要 iPad 协议支持

### 2. 配置 Token

编辑 `Wechaty\src\Wechaty.Getting.Start\appsettings.json`：

```json
{
  "Wechaty": {
    "Puppet": {
      "Token": "你的_Puppet_Token_这里"
    }
  }
}
```

### 3. 登录微信

1. 运行 Wechaty 程序后，终端会显示二维码
2. 使用微信扫描该二维码登录
3. 登录成功后，机器人即可开始工作

```
[Bot] 开始启动...
[Bot] 请扫描二维码登录：
█████████████████████████████████
██ ▄▄▄▄▄ █▄▄▄▀▄▀▀▄▄▄█ ▄▄▄▄▄ ██
... 二维码图案 ...
█████████████████████████████████
```

---

## 🎮 使用指南

### 游戏流程

1. **启动游戏**：向机器人发送 "开始游戏" 或 "玩游戏"
2. **接收任务**：机器人会随机发送一种形状（圆、正方形、三角形）
3. **拍照识别**：拍摄生活中与该形状相似的物体，发送给机器人
4. **获得反馈**：机器人会判断是否正确，并给予鼓励
5. **继续游戏**：可以选择 "再来一局" 或 "结束游戏"

### 支持的命令

| 命令 | 说明 |
|------|------|
| 开始游戏 / 玩游戏 | 启动形状识别游戏 |
| 帮助 | 查看使用说明 |
| 结束游戏 | 退出当前游戏 |
| 再来一局 | 开始新一轮 |

---

## 🔍 故障排查

### 问题 1：CVModule 启动失败

**症状**：Docker 容器无法启动或立即退出

**解决方案**：
```powershell
# 查看错误日志
docker logs starchild

# 检查端口是否被占用
netstat -ano | findstr :1337

# 重启容器
docker restart starchild

# 重新构建镜像
docker rm -f starchild
docker build . -t starchild
docker run -d --name starchild -p 1337:1337 starchild
```

### 问题 2：Docker Desktop 无法启动

**症状**：Windows 上 Docker Desktop 启动失败

**解决方案**：
1. 确保已启用 WSL2：
   ```powershell
   wsl --install
   ```
2. 检查 Hyper-V 是否启用（控制面板 → 程序 → 启用或关闭 Windows 功能）
3. 重启 Docker Desktop
4. 如仍有问题，尝试重置 Docker Desktop（设置 → Troubleshoot → Reset to factory defaults）

### 问题 3：模型文件缺失

**症状**：CVModule 提示找不到模型文件

**解决方案**：
```powershell
# 检查模型目录
Get-ChildItem CVModule\core\model\

# 确认模型文件存在且命名正确
# 通常需要以下文件：
# - model.pth 或 model.ckpt
# - 其他配置文件
```

### 问题 4：Wechaty 无法登录

**症状**：二维码扫描后无法登录或频繁掉线

**解决方案**：
1. 检查 Puppet Token 是否正确
2. 确认微信账号没有被限制登录
3. 尝试重新生成二维码：
   ```powershell
   # 停止程序 (按 Ctrl+C)
   
   # 删除登录状态缓存
   Remove-Item -Recurse -Force "Wechaty\src\Wechaty.Getting.Start\puppet-store\"
   
   # 重新运行
   dotnet run
   ```

### 问题 5：.NET 构建失败

**症状**：运行 `dotnet build` 时出现错误

**解决方案**：
```powershell
# 清理并重新构建
dotnet clean
dotnet restore
dotnet build

# 如果仍有问题，尝试删除 bin/obj 目录
Remove-Item -Recurse -Force "bin", "obj"
dotnet restore
dotnet build
```

### 问题 6：图片识别无响应

**症状**：发送图片后机器人没有反应

**排查步骤**：
1. 检查 CVModule 是否正常运行：
   ```powershell
   Invoke-RestMethod -Uri "http://localhost:1337/health" -Method Get
   ```
2. 检查 Wechaty 配置中的 CVModule 地址是否正确
3. 查看 Wechaty 日志中的错误信息

---

## 🛠️ 开发调试

### 本地调试 CVModule

如果不想使用 Docker，可以直接在 Windows 上运行 Python：

```powershell
cd CVModule

# 创建虚拟环境
python -m venv venv
.\venv\Scripts\activate

# 安装依赖
pip install -r requirements.txt

# 直接运行（不通过 Docker）
python server\server.py
```

### 调试 Wechaty

```powershell
cd Wechaty\src\Wechaty.Getting.Start

# 以调试模式运行
dotnet run --configuration Debug

# 或者使用 watch 模式（文件修改自动重启）
dotnet watch run
```

---

## 📁 目录结构说明

```
StarChild\
├── README.md                      # 项目说明文档
├── gitignore                      # Git 忽略配置
├── CVModule\                      # Python 视觉识别模块
│   ├── core\                      # 核心算法
│   │   ├── starchild.py          # 主要识别逻辑
│   │   ├── deepstarchild.py      # 深度学习接口
│   │   ├── model\                # 模型文件目录
│   │   │   ├── ResNet.py
│   │   │   ├── ResNet_models.py
│   │   │   └── [预训练模型文件]   # 需要手动下载
│   │   └── *.png                 # 形状模板
│   ├── server\                    # Flask HTTP 服务
│   │   └── server.py
│   ├── test\                      # 测试图片
│   ├── Dockerfile                 # Docker 配置
│   └── requirements.txt           # Python 依赖
│
└── Wechaty\                       # C# 微信机器人
    └── src\
        ├── Wechaty.sln            # Visual Studio 解决方案
        ├── Wechaty.Getting.Start\  # 启动项目
        │   ├── ConsoleClientHostedService.cs  # 主服务逻辑
        │   ├── Program.cs         # 程序入口
        │   ├── appsettings.json   # 配置文件
        │   └── Wechaty_Child.csproj
        └── Wechaty\               # Wechaty 库
```

---

## 📝 注意事项

1. **微信账号安全**：
   - 建议使用专门的微信小号运行机器人
   - 避免使用个人主要微信账号
   - 遵守微信使用规范，避免频繁发送消息

2. **模型文件**：
   - 预训练模型文件较大（约 100MB+）
   - 模型文件不包含在 Git 仓库中，需要单独下载
   - 将模型文件放在正确的目录中

3. **防火墙设置**：
   - 确保 Windows 防火墙允许 Docker 和 .NET 应用通信
   - 端口 1337 需要开放

4. **性能优化**：
   - 图片识别需要一定的计算资源
   - 建议在配置较好的机器上运行
   - 如需 GPU 加速，需要安装 NVIDIA Docker 支持

5. **路径格式**：
   - Windows 使用反斜杠 `\` 作为路径分隔符
   - 在 PowerShell 中可以使用正斜杠 `/`
   - 避免在路径中使用中文或特殊字符

---

## 🆘 获取帮助

- **项目文档**：查看 `README.md`
- **技术文档**：https://wechaty.js.org/
- **GitHub 仓库**：https://github.com/tipani86/StarChild
- **模型来源**：基于 [SCRN](https://github.com/wuzhe71/SCRN) 算法
- **Docker Windows 指南**：https://docs.docker.com/desktop/windows/
- **.NET Windows 安装**：https://dotnet.microsoft.com/download

---

## ✅ 快速检查清单

在启动项目前，请确认：

- [ ] Docker Desktop 已安装并运行
- [ ] WSL2 已安装（Docker Desktop 需要）
- [ ] .NET SDK 5.0+ 已安装
- [ ] 预训练模型文件已下载并放入 `CVModule\core\model\`
- [ ] Puppet Token 已配置（如使用在线服务）
- [ ] 端口 1337 未被占用
- [ ] Windows 防火墙允许应用通信
- [ ] 微信账号可正常登录

---

## 🚀 快速启动命令（一键复制）

### 1. 启动 CVModule
```powershell
cd CVModule; docker build . -t starchild; docker run -d --name starchild -p 1337:1337 starchild
```

### 2. 启动 Wechaty
```powershell
cd Wechaty\src\Wechaty.Getting.Start; dotnet restore; dotnet run
```

### 3. 检查服务状态
```powershell
docker ps; Invoke-RestMethod -Uri "http://localhost:1337/health" -Method Get
```

---

**祝你使用愉快！** 🌟

如有问题，请参考故障排查章节或查看项目文档。
