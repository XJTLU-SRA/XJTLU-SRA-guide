# 西浦学生代表工作指南

这份指南供西交利物浦大学学生代表联合会（SRA）的同学使用。第一次接手编辑，可以从一次不会上线的改字练习开始。手册按 GitHub 网页上的按钮写了完整步骤。[打开运营手册](docs/operations.md)

## 跟着一件事读三篇示例

一位同学晚上按公告去自习，却在教室门口看到了另一份通知。三篇文章演示学生代表怎样接下这个问题，一直跟进到给同学回复。情境、时间和分工均为演示设定。

| 场景 | 已填好的例子 | 写自己的版本 |
| --- | --- | --- |
| 收到一条意见，先问清哪些细节？ | [学生意见](book/content/feedback/study-space.qmd) | [复制意见模板](templates/feedback.qmd) |
| 讨论结束，怎样让每个人知道下一步做什么？ | [会议纪要](book/content/meetings/study-space.qmd) | [复制纪要模板](templates/meeting.qmd) |
| 还有问题在等答复，可以怎样回报进展？ | [进度回访](book/content/updates/study-space.qmd) | [复制回访模板](templates/update.qmd) |

## 第一次把项目交给编辑

1. 如果管理员收到的是本地项目，可在 GitHub Desktop 用 **File → Add Local Repository** 选中本目录。核对目标仓库为 `XJTLU-SRA/XJTLU-SRA-guide`，分支为 `main`。若 **Changes** 中有初始文件，填写提交说明并点 **Commit to main**。点 **Push origin** 将版本送入组织仓库，随后在 GitHub 网页确认能看见本 README 和 `.github/workflows/guide.yml`。
2. 管理员按运营手册的「第一次开站」启用 GitHub Pages 并运行发布。把实际站点网址、仓库入口和运营手册一起交给编辑。[第一次开站](docs/operations.md#第一次开站仓库管理员)
3. 新编辑在网页上复制模板、填写内容、发起修改。构建成功后可以下载这次修改的网页预览，合并到 `main` 后会重新构建和发布。[日常操作和交接清单](docs/operations.md)

## 给负责网站配置的同学

正文放在 `book/content/`，首页是 `book/index.qmd`。站名、组织名、导航、仓库与反馈链接集中在 `book/_quarto.yml`，图片与样式放在 `book/assets/`。网站会从 `docs/operations.md` 和 `templates/` 读取手册与三份模板，更新原稿后重新生成即可。

需要在自己电脑上预览时，安装与 CI 相同的 Quarto 版本和 uv，然后在仓库根目录运行以下命令。预览期间编辑正文，浏览器会随之刷新。按 Ctrl+C 可结束预览。[Quarto 1.10.19](https://github.com/quarto-dev/quarto-cli/releases/tag/v1.10.19) · [uv 安装说明](https://docs.astral.sh/uv/getting-started/installation/)

```sh
quarto preview book
```

要复现发布前的检查，运行以下两行。网站生成在 `book/_book/`，检查程序会指出缺文件的文章和无法打开的站内文件链接。

```sh
quarto render book --to html
uv run --no-project scripts/check_site.py
```

## 模板与组织资料

项目沿用了西浦博士生非官方攻略的 Quarto 书籍结构、可搜索的分类目录、GitHub 网页编辑和 Pages 发布方式。首版按 SRA 的交接需求制作中文网页与示例。[参考项目](https://github.com/xp-pgrs-unofficial-guide/xp_pgrs_unofficial_guide/tree/1cfbe34a80271bab2be4d18c8154013b79e9a532)

组织名称采用西浦社团资料中的「学生代表联合会 / Student Representatives’ Association」。成员与活动信息可查阅学校的校园生活平台。[西浦社团名录，第 10 页](https://club.xjtlu.edu.cn/attachment/20230823/9caa12cf084341888ab84a464d1cae00.pdf#page=10) · [组织介绍](https://engage.xjtlu.edu.cn/zh/club/284)

<details>
<summary>首页插画的来源与更换方式</summary>

自习室场景由内置 imagegen 生成，配合虚构案例使用。换图时可以替换 [study-room.jpg](book/assets/study-room.jpg)，并在首页原稿中更新 `fig-alt` 后的图片说明。原始提示词如下。

> Use case: illustration-story. Create a wide landscape editorial illustration for the homepage of a Chinese student representatives' working handbook. A quiet university seminar room after sunset, viewed from a corridor through a partly open cobalt-blue door and broad internal windows. Long communal tables, a few orange-red stackable chairs, loose drawing of a small paper notice pinned next to the door. Expressive architectural screen print, deep ultramarine and pale periwinkle, warm ivory window light, restrained vermilion accents, visible risograph grain and halftone shadows, visually sophisticated indie university journal cover. Strong asymmetrical composition and confident geometric shapes. Full bleed horizontal image, no letters or numbers, no people, no rendered logos, no mockup framing. It is a conceptual illustration, not a particular real campus.

</details>
