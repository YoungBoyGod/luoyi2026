# cdemo

本项目是一个本地 macOS 语音输入工具：按住全局 **F8** 热键开始录音，松开后停止录音，使用本地 Whisper 进行转写，并将文本直接输入到当前焦点应用。

## 项目内本地依赖布局

以下内容都应放在项目根目录内部，便于后续封装：

- `.venv/`：Python 依赖环境
- `bin/ffmpeg`：本地 ffmpeg 可执行文件
- `models/whisper/`：本地 Whisper 模型目录
- `logs/`：运行日志目录，包含 `speech.log` 和 `debug.log`
- `temp/`：临时音频文件目录

## 环境准备

### 1. 使用 uv 创建并同步本地环境

```bash
uv venv .venv
uv pip install -e .[dev]
```

### 2. 准备本地 ffmpeg

将 ffmpeg 放到：

```text
bin/ffmpeg
```

并确保它可执行。

### 3. 准备本地 Whisper 模型

将模型文件放到：

```text
models/whisper/
```

## 运行方式

在项目根目录执行：

```bash
.venv/bin/python main.py
```

启动后程序会自动确保以下运行时资产都位于**当前项目目录内部**：

- `bin/ffmpeg`
- `models/whisper/`

`.venv` 需要按上面的环境准备步骤手动创建；运行时不会自动创建 Python 虚拟环境。

如果 `bin/ffmpeg` 或 `models/whisper/` 缺失，程序会自动下载/复制到当前项目目录，然后开始等待全局热键。

## macOS 权限

首次使用前请确认已授予以下权限：

- 麦克风权限
- 辅助功能权限
- 输入监控权限（如果全局热键监听需要）

## 手工冒烟测试

1. 确保 `.venv`、`bin/ffmpeg`、`models/whisper` 已准备好
2. 运行 `pytest -q`
3. 运行 `.venv/bin/python main.py`
4. 打开任意可输入文本的应用
5. 按住配置的热键说话，松开后观察文本是否输入到当前焦点位置
6. 检查 `logs/speech.log` 是否记录识别/输入结果
7. 检查 `logs/debug.log` 是否记录详细调试信息
