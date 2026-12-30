# ctf-base 同学使用手册

这是一个 **CTF 解题知识库**：用 Markdown 写的可复用知识条目（技巧、题解、工具、中间状态），用 Git 管理，用 Obsidian 阅读。

仓库地址（已公开）：**https://github.com/lishangduzui/ctf-base**

---

## 1. 访问仓库（只需要 GitHub 账号）

打开浏览器，直接访问上面的链接即可，不用登录也能看。

- **只想看内容**：直接点进 `knowledge/` 之类的目录浏览，或在仓库首页的 README 看说明。
- **推荐：下载到本地**

**方式 A：下载 ZIP（不用装 Git）**
1. 打开仓库首页
2. 点绿色的 **Code** 按钮 → **Download ZIP**
3. 解压到电脑上，例如 `D:\ctf-base`

**方式 B：git clone（需要安装 Git）**
1. 到 https://git-scm.com/downloads 下载安装 Git
2. 打开终端（PowerShell）执行：
   ```
   git clone https://github.com/lishangduzui/ctf-base.git D:\ctf-base
   ```

---

## 2. 安装 Obsidian

1. 打开官网下载页：**https://obsidian.md/download**
2. 选你的系统（Windows / macOS）下载并安装
3. 第一次打开 Obsidian 时按提示走完即可
4. 想要中文界面：设置（左下角齿轮）→ General → Language → 选 **简体中文**，重启一次

---

## 3. 用 Obsidian 打开这个库

1. 打开 Obsidian。如果看到 **Quick start** 界面，点 **Open folder as vault**；如果已经有库，点左下角库名 → **管理库** → **打开文件夹作为库**
2. 选择第 1 步下载/克隆出来的 `ctf-base` 文件夹
3. 会弹出 **"Do you trust the author of this vault?"（你是否信任此库的作者）**，点 **Trust author and enable plugins（信任作者并启用插件）**
4. 左侧文件栏看到 `knowledge`、`templates`、`00-Dashboard`、`README` 就成功了
5. 点开 **00-Dashboard.md**：如果"全部条目"表格显示了 3 条记录（cleanroom / hint-me-maybe / sql-injection），说明 Dataview 插件正常

**如果表格没出来 / 提示插件未启用**：
- 设置（左下角齿轮）→ 第三方插件 → 关闭 **安全模式 / Restricted mode**
- 点 **浏览** → 搜索 **Dataview** → 安装并启用
- 设置 → 核心插件 → 模板 → 把"模板文件夹位置"设为 `templates`

---

## 4. 让 DSH 一步到位（把下面这段复制发给 DSH）

> 你好 DSH，我是个 CTF 新手，麻烦帮我一步步把下面这个公开仓库跑起来，遇到问题告诉我卡在哪：
>
> 仓库：https://github.com/lishangduzui/ctf-base
>
> 1. 先确认仓库能访问，然后把它克隆到本地（例如 D:\ctf-base；如果系统不是 Windows，放在你的用户目录下即可）。
> 2. 如果本机没有安装 Obsidian，先帮我安装（Windows 可用 `winget install Obsidian.Obsidian`，macOS 可用 `brew install --cask obsidian`；装完打开一次）。
> 3. 在 Obsidian 里打开 ctf-base 文件夹作为库（Open folder as vault）；弹出 "Do you trust the author of this vault" 时选择 "Trust author and enable plugins"（信任作者并启用插件）。
> 4. 确认社区插件 Dataview 已启用；如果没启用：设置 → 第三方插件 → 关闭安全模式 → 浏览 → 搜索 Dataview → 安装并启用。
> 5. 确认模板文件夹是 `templates`（设置 → 核心插件 → 模板）。
> 6. 打开 00-Dashboard.md，确认"全部条目"表格显示了 3 条记录。
> 7. 每完成一步用一句话告诉我结果；全部完成后告诉我仓库地址和本地路径。

---

## 5. 日常怎么用

- **找东西**：`Ctrl+O` 快速跳转条目，`Ctrl+Shift+F` 全局搜索
- **看知识**：`knowledge/<方向>/` 下的 techniques（技巧）、writeups（题解）、tools（工具）
- **加新条目**：套 `templates/` 里的模板，填 frontmatter（`type`、`category`、`tags`、`status` 等），然后跑 `python scripts/build_index.py` 重建索引
- **写题解**：参考 `templates/writeup.md`，至少顺手抽一条可复用的 technique

## 6. 权限说明（只有 GitHub 账号）

- 公开仓库：所有人都可以**看、下载、Fork**
- 想直接向仓库提交：需要仓库作者把你加为 collaborator
- 不想麻烦作者：**Fork** 一份到你的账号 → 改完发起 **Pull Request**，作者审核后合并

---

## 7. 常见问题

| 现象 | 处理 |
|---|---|
| 打开后看到的是"欢迎"库，不是 ctf-base | 左下角库名 → 管理库 → 切换到 ctf-base |
| 一直停在 Quick start | 点 Open folder as vault，重新选择 ctf-base 文件夹 |
| 00-Dashboard 没有表格 | 没启用 Dataview 或安全模式没关，按第 3 节处理 |
| 弹出信任作者提示 | 点 Trust author and enable plugins |
| 下载不了 | 换成 ZIP 下载方式，或者用 `git clone` |
