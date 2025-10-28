# 温馨提示程序

这是一个温馨的提醒程序，可以在屏幕上随机显示各种暖心的提示信息。

## 功能特点

- 🎨 随机背景颜色
- 💝 温馨的提示文字
- ⏰ 20秒自动关闭
- 🌈 多彩的视觉效果
- 📱 支持Web版本，可在微信中分享

## 运行方式

### 方式1：本地桌面版（原版）
```bash
python main.py
```

### 方式2：Web版本（可分享）
```bash
# 安装依赖
pip install -r requirements.txt

# 运行Web服务器
python app.py
```

然后在浏览器中访问：http://localhost:5000

## 部署到云端

要将程序分享给微信好友，您需要将程序部署到云端服务器。推荐使用以下平台：

### 1. Heroku（免费）
1. 注册Heroku账号
2. 安装Heroku CLI
3. 创建Procfile文件
4. 部署到Heroku

### 2. Vercel（免费）
1. 注册Vercel账号
2. 连接GitHub仓库
3. 一键部署

### 3. Railway（免费）
1. 注册Railway账号
2. 连接GitHub仓库
3. 自动部署

## 文件说明

- `main.py` - 桌面版程序（使用tkinter）
- `app.py` - Web版程序（使用Flask）
- `templates/index.html` - Web版前端页面
- `requirements.txt` - Python依赖包
- `README.md` - 说明文档

## 注意事项

- 桌面版会创建300个窗口，请谨慎使用
- Web版限制最多50个窗口，避免浏览器卡顿
- 建议在部署前测试程序运行效果
