# PP2 MIDI Extractor

PP2 MIDI Extractor 是面向 Windows x64 的桌面工具，用于从 Roland Piano Partner 2 的安卓本地备份中提取标准 MIDI 录音。

本项目的代码、界面和文档由 OpenAI ChatGPT 根据开发者的需求和反馈生成并迭代。

## 核心思路

读取小米本地备份 ZIP 中的 Piano Partner 2 BAK 文件，或直接读取 BAK 文件。扫描 MThd 和 MTrk 数据块，校验文件头及音轨长度，将原始 MIDI 字节保存为 .mid 文件。

程序离线运行，无需 Root 或 ADB，不修改原始备份，不覆盖已有 MIDI 文件。编号按数据扫描顺序排列，并非录音日期。

## 环境与依赖

| 项目 | 说明 |
| --- | --- |
| 适用系统 | Windows x64（待实际运行验证） |
| 开发环境 | Python 3.10+ |
| 界面与打包 | Tkinter、PyInstaller |
| 输入格式 | 小米本地备份 ZIP、PP2 BAK |
| 输出格式 | 标准 MIDI（.mid） |
| 外部依赖 | 无第三方运行库 |

## 使用便携版

1. 在 [Releases](../../releases) 下载 PP2-MIDI-Extractor.exe（首次构建发布后可用），双击启动。
2. 选择备份 ZIP 或 BAK 文件，按需修改输出目录。
3. 点击「提取 MIDI」，完成后点击「打开目录」查看文件。

默认输出目录为备份文件同级的 PP2_MIDI_Output。

## 从源码运行与构建

安装 Python 3.12（含 Tkinter），在项目目录运行：

```powershell
python src/main.py
python -m unittest discover -s tests -v
python -m pip install -r requirements-dev.txt
python -m PyInstaller --onefile --windowed --name PP2-MIDI-Extractor src/main.py
```

也可以双击 build.bat 构建，产物位于 dist/。GitHub Actions 支持手动构建和版本标签自动发布。

## 兼容性说明

原始提取方案已在小米 15 / Android 16 本地备份上验证。新版 GUI 和其他厂商备份尚未实际验证。不支持内部压缩或加密的 MIDI 数据，不逐一校验 MIDI 事件。BAK 整体读入内存。

## 开源许可

MIT License。非 Roland 或小米官方项目。

[English](README_en.md)
