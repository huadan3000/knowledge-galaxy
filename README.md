# Knowledge Galaxy · 知识宇宙

把自己的 Markdown 知识库变成可探索的 3D 星图。目录和笔记组成多级星球，笔记正文变成可翻转的知识卡。示例内容为虚构的观星笔记。

## 体验

需要支持 WebGL 的浏览器。下载仓库并解压，在仓库目录运行以下命令，然后打开 [本地星图](http://localhost:8000/)。

```bash
python3 -m http.server 8000 --bind 127.0.0.1
```

## 生成自己的星图

用 Python 3.9 或更新版本，在仓库目录运行以下命令。输出的 HTML 可从同一台本地服务器访问。

```bash
python3 build.py "/你的/知识库目录" --title "我的知识宇宙" -o my-galaxy.html
```

打开 [我的星图](http://localhost:8000/my-galaxy.html)。现有文件夹和文件名会自动变成星球标签。标题层级一至三级可分隔知识卡。分支数量较多时，生成器自动增加分组。正文直接来自本地笔记，保留换行，按纯文本展示。把例子写在四级标题 `#### 举个例子` 下面可以获得独立的案例区。

- **Obsidian** 可直接传入 Vault 或其中一个子目录。
- **飞书** 可把已经导出的 Markdown 文件整理进目录。更新资料后重新运行生成命令即可。
- **其他工具** 可把本地资料另存为 UTF‑8 Markdown。生成器读取目录和文档，不调用 AI 服务。跨主星的同名一级分支会自动连线。

## 操作

在首页点击知识点，镜头会飞入对应星球。点击牌背或按 **T** 翻牌。按 **G** 重播召唤动画，按 **H** 进入录课净屏。右上角问号可以预演手势。

摄像头模式需要在 localhost 或 HTTPS 页面开启权限。检测在本机浏览器运行，首次开启需从 Google 下载 Hand Landmarker 模型。同目录的 WASM 文件用于手势识别。生成后的 HTML 包含知识库正文，分享文件前请确认其中的内容适合公开。

## 授权

模板代码采用 MIT 许可证。继承自 [Knowledge Galaxy](https://github.com/Aprillllllw/obsidian-galaxy-dashboard) 的代码和资源保留原许可声明。Three.js 和 MediaPipe 的许可证声明随 HTML 分发。模型由 Google 托管，按需加载。
