# 银小泰角色技能 · 0.4.0

一个仓库包含拟人版 V2、白金卡通版、角色手册和安装工具。安装时直接读取仓库中的 49 个原始文件，无需另取素材。

## 换电脑安装

在有权访问本私有仓库的电脑上，把下面这句话发给 Codex。

> 请从 https://github.com/784697524-ux/yinxiaotai-character 拉取最新版，检查并运行仓库根目录的 install.py，把银小泰安装到本机 Codex。核对 49 个文件，打开拟人版三视图和卡通版白金正面图，告诉我是否安装成功。

也可以直接在终端执行。需要 Git、Python 3 和本仓库的读取权限。

```sh
git clone https://github.com/784697524-ux/yinxiaotai-character.git
cd yinxiaotai-character
python3 install.py
```

以后进入原仓库目录，执行 `git pull --ff-only` 和 `python3 install.py` 即可更新。Windows 若使用 Python 启动器，安装命令为 `py -3 install.py`。

安装器使用 `$CODEX_HOME/skills/yinxiaotai-character`。未设置 `CODEX_HOME` 时使用 `~/.codex/skills/yinxiaotai-character`。已有不同版本时，先在 Codex 用户目录的 `skill-backups` 下备份，再替换整个技能目录。内容一致时跳过。只想核对仓库文件可运行 `python3 install.py --verify-only`。

## 选择形象

在新会话里输入 `$yinxiaotai-character` 并说明要用的形象。新片只说“银小泰”时默认白金卡通版。

| 用哪一版 | 参考图 |
| --- | --- |
| 银小泰拟人版 · 银泰夜色 | [三视图](skills/yinxiaotai-character/assets/human-night-v2/01_银小泰拟人版_银泰夜色_三视图.png)定造型，[夜舞单人图](skills/yinxiaotai-character/assets/human-night-v2/02_银小泰拟人版_银泰夜舞.png)定妆面，[甩发回眸三连帧](skills/yinxiaotai-character/assets/human-night-v2/03_银小泰拟人版_甩发回眸三连帧.png)参考动作和光线。 |
| 银小泰卡通版 · 白金 P6 | [正面](skills/yinxiaotai-character/assets/white-gold-p6-front.png)和[多方向](skills/yinxiaotai-character/assets/white-gold-p6-multiview.png)定义原型。其他造型见[手册图鉴](skills/yinxiaotai-character/references/variants.md)。 |

![银小泰拟人版 V2 三视图](skills/yinxiaotai-character/assets/human-night-v2/01_银小泰拟人版_银泰夜色_三视图.png)

![银小泰白金卡通原型](skills/yinxiaotai-character/assets/white-gold-p6-multiview.png)

[技能正文](skills/yinxiaotai-character/SKILL.md) · [原始手册](skills/yinxiaotai-character/assets/yinxiaotai-source.pdf) · [素材来源与使用范围](skills/yinxiaotai-character/references/source.md) · [文件校验清单](SHA256SUMS)

本仓库按内部使用范围保存。安装只更新本机角色技能，不会生成视频、发布作品或修改个人云端插件。
