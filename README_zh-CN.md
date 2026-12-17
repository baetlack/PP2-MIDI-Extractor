# PP2 MIDI 提取器

![AI Generated](https://img.shields.io/badge/AI-Generated-blue)

[English](README_en.md) · [项目主页](README.md)

> **AI 生成声明：** 本项目由 baetlack 提出需求并验证原始提取方案，项目代码及文档主要由 OpenAI ChatGPT 生成。AI 生成内容可能存在缺陷，欢迎提交 Issue 或 PR。

用于从 Roland Piano Partner 2 安卓备份中提取标准 MIDI 的非官方离线工具。

## 使用方法

在 GitHub Releases 下载 Windows EXE（首次发布构建完成后可用），双击启动，选择小米本地备份 ZIP 或 PP2 BAK，选择输出目录，点击「提取 MIDI」。默认输出至备份同级 PP2_MIDI_Output 文件夹，不覆盖已有文件。

## 兼容性与原理

用户已验证小米 15 / Android 16 本地备份的提取路线。其他设备尚未验证。程序扫描 MThd 和 MTrk 数据块，检查块长度并保存原始字节，不逐一校验 MIDI 事件，不支持内部压缩或加密数据。编号按扫描顺序而非录音日期。BAK 整体读入内存。无需 Root、ADB 或联网，不修改原备份。

## 开发与构建

需要 Python 3.10+ 和 Tkinter。运行 `python src/main.py` 启动；`python -m unittest discover -s tests -v` 测试；Windows 双击 `build.bat` 构建。GitHub Actions 支持手动构建，推送 v 开头的标签自动发布 EXE。

## 许可

MIT。非 Roland 或小米官方项目。
