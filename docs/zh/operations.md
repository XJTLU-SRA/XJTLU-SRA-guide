# SRA 指南运营手册

接手后，可以先和上一届同学用浏览器一起改一句话。登录自己的 GitHub 账号，打开协会仓库，就能从原稿开始编辑、校对、发布。网站首页默认英文，每一页都可以切换到另一种语言的同一篇文章。[打开 SRA 指南仓库](https://github.com/XJTLU-SRA/XJTLU-SRA-guide)

## 第一次练习，一起改一句话

1. 在仓库点 **Code**，打开左上显示 `main` 的分支菜单。`main` 保存发布用的原稿。输入一个新的草稿名，如 `edit/first-update`，点 **Create branch**。此后的编辑都在这份草稿（分支）上进行。看不到创建选项时，请仓库管理员给你的账号开通写入权限。
2. 确认分支菜单显示草稿名，依次打开 `book → zh → content → updates → study-space.qmd`。点文件右上角的铅笔 **Edit this file**，在文末另起一段写「我已找到进度回访页。」保留原有示例标记。
3. 点 **Commit changes…**，在说明栏写「练习修改进度回访页」，选择保存到当前草稿分支，再点 **Commit changes**。接着在同一条分支打开英文版 `book/content/updates/study-space.qmd`，在文末写上“I found the progress update.”，同样保存到草稿分支。
4. 返回 **Code** 点 **Compare & pull request**。如果没看到提示，点 **Pull requests → New pull request**。确认左侧 **base** 是 `main`，右侧 **compare** 是你的草稿，填入标题并点 **Create pull request**。这张修改单（简称 PR）会把草稿里的所有修改放在一起。
5. 在 **Files changed** 查看两种语言新增的绿色文字，再按下方「预览和发布」看网页效果。练习到这里就完成了，回到 PR 的 **Conversation** 点 **Close pull request**，正式网站会保留原文。

## 日常改哪里

| 想做什么 | 中文版文件 |
| --- | --- |
| 改首页介绍或首页上的入口 | [首页原稿](https://github.com/XJTLU-SRA/XJTLU-SRA-guide/blob/main/book/zh/index.qmd) |
| 写清同学遇到的具体问题 | [收集意见示例](https://github.com/XJTLU-SRA/XJTLU-SRA-guide/blob/main/book/zh/content/feedback/study-space.qmd) · [空白模板](https://github.com/XJTLU-SRA/XJTLU-SRA-guide/blob/main/templates/zh/feedback.qmd) |
| 记录议题、讨论结果和待办 | [会议纪要示例](https://github.com/XJTLU-SRA/XJTLU-SRA-guide/blob/main/book/zh/content/meetings/study-space.qmd) · [空白模板](https://github.com/XJTLU-SRA/XJTLU-SRA-guide/blob/main/templates/zh/meeting.qmd) |
| 告诉同学事情进展到哪一步 | [进度回访示例](https://github.com/XJTLU-SRA/XJTLU-SRA-guide/blob/main/book/zh/content/updates/study-space.qmd) · [空白模板](https://github.com/XJTLU-SRA/XJTLU-SRA-guide/blob/main/templates/zh/update.qmd) |
| 新增目录条目或调整顺序 | [网站目录配置](https://github.com/XJTLU-SRA/XJTLU-SRA-guide/blob/main/book/zh/_quarto.yml) |
| 修订这份手册 | [运营手册原稿](https://github.com/XJTLU-SRA/XJTLU-SRA-guide/blob/main/docs/zh/operations.md) |

英文网页原稿在 `book/`，同一篇的中文原稿在 `book/zh/`。保留两个目录下相同的文章路径和文件名，语言开关才能找到对应版本。日期、分工或结论有变化时，把两种语言的修改放在同一个 PR。某一版本的错字只需改该版本。

同学想知道今晚能去哪里自习。对照三篇示例，可以看见同一件事在收集意见、开会和回访时分别怎么写。编辑已有文章时沿用原文件名和目录，这样其他页面保存的链接还能继续使用。日常只需改原稿，GitHub 会生成网页。

## 新发一篇会议纪要

1. 按上面的练习从 `main` 建一条草稿分支，例如 `edit/meeting-noticeboard`。在中文模板 `templates/zh/meeting.qmd` 点 **Code** 看原文，点文件右上方的复制按钮（**Copy raw file**），或点 **Raw** 后复制全文。
2. 回到草稿分支的 `book/zh/content/meetings/`，点 **Add file → Create new file**。在文件名栏输入 `noticeboard.qmd`，粘贴模板。把 `title` 后引号内的提示换成标题，如「公告栏信息更新讨论纪要」，保留上下两行 `---`，把正文中的【提示】换成这次会议经核实的内容。文件名用简短英文、小写和连字符，方便其他同学输入。点 **Commit changes** 保存到当前草稿分支。再复制英文模板 `templates/meeting.qmd` 到 `book/content/meetings/`，也命名为 `noticeboard.qmd`，填入与中文稿一致的英文记录。
3. 仍在这条分支，打开 `book/zh/_quarto.yml` 点铅笔，找到「会议纪要」。在已有文章下面复制它的一行，只把文件名改成 `noticeboard.qmd`。改完后的这一小段应类似下面的例子。每个 `-` 前的空格与上一条对齐。路径从 `content/` 写起，保留其余栏目和条目。

   ```yaml
       - part: 会议纪要
         chapters:
           - content/meetings/study-space.qmd
           - content/meetings/noticeboard.qmd
   ```

4. 保存中文目录，再编辑英文目录 `book/_quarto.yml`，在 `content/meetings/study-space.qmd` 下面加入相同的新文件路径。如果首页也需要推荐这篇文章，在 `book/zh/index.qmd` 加上 `[公告栏讨论纪要](content/meetings/noticeboard.qmd)`，在 `book/index.qmd` 加上对应的英文链接。首页推荐按需要添加，侧栏目录由两份目录文件生成。
5. 为这条分支开一个 PR，在 **Files changed** 中核对两种语言的新文章和两份目录文件都在里面。确认两个版本的日期、结论、负责角色和下次回看时间一致。已经开过 PR 的分支可以接着改，保存后修改会自动出现在原 PR。

用空行给正文分段，`## 讨论结果` 是小标题，`- 场地组核对开放时间` 是列表项。站内链接写成 `[可读的标题](相对路径.qmd)`，例如从一篇纪要链接回对应的意见页可写 `[最初的意见](../feedback/study-space.qmd)`。从首页和从纪要出发时，链接路径会不同。

## 预览和发布

1. 打开 PR，点 **Files changed** 逐页读改动。作者核对会议结论、日期和状态，最好让了解该议题的同学再看一遍。标题和正文中的「示例」应当与内容性质一致。真实个案先在协会认可的私下渠道处理，进入仓库的只用获准公开的摘要。姓名、学号、聊天截图和原始表单也应从草稿、Issue 及 PR 说明中去除。
2. 在 PR 底部查看 **检查与构建**。黄点表示等待或正在运行，绿勾表示生成成功。要看网页效果，在仓库的 **Actions → 指南网站** 点开与该 PR 和最新修改对应的运行，找到页面底部的 **Artifacts → site-preview** 下载预览压缩包（保留 7 天）。解压整个文件夹，再打开其中的 `index.html`。从英文目录进入刚改的文章，切换到中文并切回英文，核对两版的标题、正文和站内链接。离线预览用来看排版，搜索请到发布后的网站测试。下载附件需要登录 GitHub。[GitHub 附件下载说明](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/download-workflow-artifacts)
3. 要发布时回到 PR，等检查通过，点 **Merge pull request**（也可能显示 **Squash and merge**），再点确认。合并后打开 **Actions → 指南网站**，找到这次 **main** 的运行。等 **发布到 Pages** 出现绿勾，点发布结果里的网址，或去 **Settings → Pages → Visit site**。
4. 在正式站从首页点进对应栏目，切换语言并刷新，确认两版都能看到最新文字，再从手机菜单试一次。把文章网址发给需要跟进的同学。若只是练习，在合并前关闭 PR 即可。

## 第一次开站（仓库管理员）

1. 项目和工作流文件进入组织仓库的 `main` 后，在仓库的 **Settings → Pages → Build and deployment → Source** 选择 **GitHub Actions**。如果 **Actions** 页提示工作流未启用，请管理员检查仓库和组织的 Actions 设置。[GitHub Pages 发布来源说明](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)
2. 点 **Actions → 指南网站 → Run workflow**，在分支菜单选 **main**，再点 **Run workflow**。等 **发布到 Pages** 成功，在 **Settings → Pages → Visit site** 找到实际网址。交接时把这个网址和仓库地址分别记下。[GitHub 手动运行说明](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/manually-run-a-workflow)

## 收到读者纠错

读者登录后，可以在仓库打开 **Issues → New issue → 指南纠错或补充**，填写页面和建议。编辑核实信息后按上面的步骤修订原稿，在 PR 说明中写上 `Closes #12`（把 12 换成实际的 Issue 编号）。PR 合并到 `main` 后，GitHub 会关闭这条建议。核对正式站后，可在原 Issue 回复修订后的文章链接，让读者查到结果。

## 出错时从这里找

| 看到什么 | 接下来怎么做 |
| --- | --- |
| PR 检查出现红叉 | 点失败检查的 **Details**，展开第一个红色步骤。提示找不到文件时，逐字核对链接、`.qmd` 后缀及大小写。提示 YAML 或 indentation 时，核对新目录行的空格。改同一条分支并保存，检查会重新运行。求助时附 PR 链接和报错行。 |
| 新页面不在侧栏，或网页仍是旧版 | 在 **Files changed** 核对两种语言的目录和文章是否一起提交，确认 PR 显示 **Merged**。再看与本次合并对应的 `main` 运行是否发布成功，从其网址打开并刷新。 |
| 构建成功，发布报错 | 请管理员核对 Pages 的 **Source**，点击失败的发布步骤查看原因。修复设置后可在该次运行右上角点 **Re-run jobs** 重试。 |
| 一个错字已经上线 | 从最新的 `main` 新建分支改正，走同一套预览、合并、上线核对流程。 |
| 整次改动都需要撤回 | 打开已合并的原 PR，在 **Conversation** 底部点 **Revert**，创建并检查 GitHub 生成的撤回 PR，合并后等发布成功。遇到冲突或缺少按钮时，用新的分支手动改回相关内容，再通过 PR 发布。[GitHub 撤回说明](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/reverting-a-pull-request) |

如果发现个人资料已提交，尽快私下通知仓库管理员，告诉对方文件路径和相关提交，避免转发原文。撤回网页后，管理员还需检查提交历史、预览附件和讨论中的副本。

## 换届当天一起做

- [ ] 新同学用自己的账号进入组织仓库，能创建草稿分支、打开 PR 和查看 Actions。接任管理员能打开 **Settings → Pages**。
- [ ] 一起完成开头的练习，核对两种语言并关闭练习 PR。索取仓库、正式网站及最近一次成功发布的链接。
- [ ] 对照现有条目交接待跟进议题，逐项记下「当前状态、负责角色、下一次核对日期、对应页面」。实际对接人的联系方式保存在协会内部通讯录。
- [ ] 清点演示页、过期通知、待审 PR 和读者纠错，明确下一次由谁回看。确认新同学可独立操作后，管理员按本届分工更新成员权限。
