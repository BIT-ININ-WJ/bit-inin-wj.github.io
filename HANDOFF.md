# 个人主页更新交接

交接日期：2026-12-11。目标分支：`handoff/homepage-2026-12-11`。

本分支包含此前 `content/site-assets`、`design/homepage-preview` 中的素材和首页提交，以及本次论文配图、近期成果更新。交接基线为 `origin/master` 的 `406ccde3fd73c292bf3f2500a4bc5d5c43741514`。只交付分支，尚未合并主分支或发布线上网站。

## 已完成内容

- 首页采用中文教师主页布局：个人简介、研究方向、肖像、近期成果、论文列表。
- 论文按现有 BibTeX 的 `year` 倒序分组，共 36 篇，显示完整作者；论文、代码、视频链接按条目中已有字段输出。
- 接入 2025 文件夹的 4 个素材、2026 文件夹的 6 个素材；首页同时支持 PNG 和 GIF。GIF 原样保留动画；原有较早年份的静态预览图也会显示。
- 近期成果新增研究生机器人创新设计大赛一等奖、团队合影和奖牌；ICRA BARN 增加现场及颁奖合影拼图，并保留实体赛道演示图。成果图片可点击打开原图。
- 比赛原始资料、论文汇总表已保存在仓库 `assets/` 中，接手时无需依赖上一台电脑的素材文件夹。

## 接手与本地预览

首次下载：

```sh
git clone --branch handoff/homepage-2026-12-11 https://github.com/BIT-ININ-WJ/bit-inin-wj.github.io.git
cd bit-inin-wj.github.io
```

已有本地仓库时，先确认工作区改动已保存，再执行：

```sh
git fetch origin
git switch --track origin/handoff/homepage-2026-12-11
```

只预览首页，无需安装 Ruby 或 Node 依赖，Python 3 标准库即可：

```sh
python bin/preview_home.py
python -m http.server 8765 --bind 127.0.0.1 --directory _site
```

访问 `http://127.0.0.1:8765/`；成果定位为 `/#news`，论文定位为 `/#papers`。命令行按 Ctrl+C 停止服务。端口占用时换用其他端口。

`_site/` 是生成目录，已被 Git 忽略，修改源文件后需要重新运行预览脚本。不要直接修改或提交 `_site/`。本地预览地址只在运行服务的电脑上有效，不能用它向其他人交付。

该脚本仅模拟首页和静态论文列表，不是完整 Jekyll 构建。预览的 `publications.html` 使用首页样式；正式 `/publications/` 页面仍使用原有 Jekyll 页面与 `bib.liquid` 模板。正式构建还会处理插件、其他页面、图片衍生版本等。

## 主要文件

| 文件 | 用途 |
| --- | --- |
| `_pages/about.md` | 首页入口，指定 `faculty-home` 布局 |
| `_layouts/faculty-home.html` | 首页简介、近期成果、论文区结构与文案 |
| `assets/css/faculty-home.css` | 首页桌面和窄屏样式 |
| `_layouts/home-paper.html` | 首页单篇论文卡片 |
| `_bibliography/papers.bib` | 论文题目、作者、年份、链接与预览图文件名 |
| `assets/img/publication_preview/` | 论文 PNG、GIF 素材 |
| `assets/img/projects/graduate-robotics/` | 创新大赛团队照片和一等奖奖牌 |
| `assets/img/projects/icra-barn/` | BARN 合影拼图及赛道演示图 |
| `assets/img/wenjie-song-portrait.png` | 首页肖像 |
| `assets/documents/`、`assets/pdf/icra-barn/` | 论文汇总及比赛参考资料 |
| `bin/preview_home.py` | 无需 Jekyll 的本地预览脚本 |
| `.github/workflows/deploy.yml` | 正式构建与发布流程 |

## 本次论文素材对应关系

下表“来源”仅用于溯源；网页实际读取“仓库预览图”，目录均为 `assets/img/publication_preview/`。

| 来源文件 | BibTeX key | 仓库预览图 |
| --- | --- | --- |
| `2025/Motoin-Control.png` | `ieee11246212` | `ieee11246212.png` |
| `2025/Multi-UAV.gif` | `mao2024multi` | `mao2024multi.gif`（替换已有动图） |
| `2025/TASeg.png` | `ieee11246766` | `ieee11246766.png` |
| `2025/Unified Planning.png` | `ieee10993315` | `ieee10993315.png` |
| `研究生机器人创新大赛/2026/HGLoc.gif` | `ieee11776667` | `ieee11776667.gif` |
| `研究生机器人创新大赛/2026/Collaborative_Planning.png` | `ieee11765061` | `ieee11765061.png` |
| `研究生机器人创新大赛/2026/LLM.png` | `ieee11765286` | `ieee11765286.png` |
| `研究生机器人创新大赛/2026/毛哥Ral.gif` | `ieee11743886` | `ieee11743886.gif` |
| `研究生机器人创新大赛/2026/SSR-ZSON.png` | `ieee11697341` | `ieee11697341.png` |
| `研究生机器人创新大赛/2026/Terrain.png` | `ieee11474696` | `ieee11474696.png` |

## 验证情况与待核对事项

已完成：

- 运行 `python bin/preview_home.py` 成功生成首页和论文列表，各包含 36 篇论文卡片。
- 检查两份预览 HTML 中的本地资源及链接目标全部存在，没有残留 Liquid 模板标签；26 个 BibTeX 预览图引用均对应实际文件。
- 浏览器中检查了本次 10 个论文素材，以及近期成果的 4 张图片，均加载成功；已查看成果桌面排版，无横向溢出。
- 本次新增引用的 3 张比赛照片与用户提供的原文件逐字节一致。
- `git diff --check` 通过。

接手时注意：

1. **年份差异**：`2025/Multi-UAV.gif` 对应论文的原始记录是 `year={2024}`、`inventoryyear={2025}`，因此仍显示在 2024 年。此次只更新配图，没有改动年份；调整前需确认采用在线发表年还是卷期年。
2. **仍无配图的近年论文**：`ieee11090537`（2025，Supervised Learning-Based…）和 `ieee11668479`（2026，Terrain-Aware Heuristic…）未收到对应素材，保留空预览位置。`Terrain.png` 内容是颠簸预测，对应 `ieee11474696`，不要误配给 Terrain-Aware Heuristic。
3. **图片体积**：SSR-ZSON 原图为 7680×4320、约 8.7 MB；部分 GIF 也较大。当前保留原件并使用懒加载。如需优化加载，可另做网页尺寸版本，保留原文件并确保动图仍能播放。
4. **比赛文案来源**：创新大赛名称、一等奖、日期和地点依据用户提供的奖牌及合影背景；BARN 冠军及 17 支资格赛队伍沿用此前已整理的页面文案，参考资料位于 `assets/documents/icra-barn/` 和 `assets/pdf/icra-barn/`。
5. **验证边界**：本机未提供 Ruby/Bundler，未运行完整 `bundle exec jekyll build`；本次未运行全仓库 Prettier 或远程 CI，也未逐一重新访问外部论文链接。窄屏图片尺寸沿用响应式规则，最终发布前应复核手机布局。
6. **模板与预览脚本同步**：预览脚本通过正则处理当前模板；如重排 Liquid 条件或添加新语法，需同步调整脚本，不能把预览结果视为正式 Jekyll 的完整验证。

## 后续合并与发布

1. 在 GitHub 比较 `master...handoff/homepage-2026-12-11`，审阅全部首页、素材和论文变更。
2. 准备发布时创建目标为 `master` 的 PR。该仓库已有 Jekyll 构建、格式检查等工作流，应检查并处理实际失败项。
3. 如需本机完整构建，按 `INSTALL.md` 安装环境，使用与 CI 一致的 Ruby 3.2.2 和项目 Gemfile，执行 `bundle install`、`bundle exec jekyll build`。
4. PR 构建不会执行部署步骤；合并到 `master` 后，现有工作流才会构建并部署 GitHub Pages。仅推送本交接分支不会自动更新线上网站。不要提前手动触发部署工作流。
5. 部署完成后复核线上首页的肖像、两项比赛成果、2025/2026 论文图片及移动端布局。

仓库外的旧文件 `素材PR说明.md` 只描述早期素材上传阶段，不代表当前交接范围；本文件为本次交接入口。
