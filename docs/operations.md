# Editor handbook

You can edit, preview and publish the guide in a browser. Sign in to GitHub with your own account and open the SRA repository. The site opens in English. The language link takes you to the same page in the other language. [Open the SRA guide repository](https://github.com/XJTLU-SRA/XJTLU-SRA-guide)

## First edit with an outgoing editor

1. In **Code**, open the branch menu at the top left. It shows `main`, the version used for publication. Type a name for a working copy, such as `edit/first-update`, and select **Create branch**. If that option is missing, ask a repository administrator for write access.
2. Check that the menu shows your new branch. Open `book → content → updates → study-space.qmd`. Click the pencil (**Edit this file**) and add a line at the end saying “I found the progress update.” Keep the note identifying the example as fictional.
3. Click **Commit changes…**, enter a short description and save to your current branch. In the Chinese version at `book/zh/content/updates/study-space.qmd`, add “我已找到进度回访页。” Save it to the same branch. Both edits are now in your working copy.
4. Return to **Code** and select **Compare & pull request**. You can also use **Pull requests → New pull request**. Set **base** to `main` and **compare** to your branch. Enter a title and select **Create pull request**. A pull request (PR) brings the changes together for review.
5. Open **Files changed** and look for both additions in green. Follow “Preview and publish” below to see them on the two pages. To finish this practice run, return to **Conversation** and click **Close pull request**. The exercise stays off the live site.

## Where to edit

English pages live in `book/` and their Chinese counterparts in `book/zh/`. Keep the same filename and path below those folders so the language switch opens the matching article. For a change of fact, update both versions in the same PR. A language-specific spelling correction can be made in that language alone.

| What you want to change | English files |
| --- | --- |
| The introduction or links on the home page | [Home page](https://github.com/XJTLU-SRA/XJTLU-SRA-guide/blob/main/book/index.qmd) |
| A student's account of a problem | [Feedback example](https://github.com/XJTLU-SRA/XJTLU-SRA-guide/blob/main/book/content/feedback/study-space.qmd) · [Blank template](https://github.com/XJTLU-SRA/XJTLU-SRA-guide/blob/main/templates/feedback.qmd) |
| A discussion, decisions and follow-up tasks | [Meeting example](https://github.com/XJTLU-SRA/XJTLU-SRA-guide/blob/main/book/content/meetings/study-space.qmd) · [Blank template](https://github.com/XJTLU-SRA/XJTLU-SRA-guide/blob/main/templates/meeting.qmd) |
| An update for the students who raised a concern | [Progress example](https://github.com/XJTLU-SRA/XJTLU-SRA-guide/blob/main/book/content/updates/study-space.qmd) · [Blank template](https://github.com/XJTLU-SRA/XJTLU-SRA-guide/blob/main/templates/update.qmd) |
| The order of the sidebar or a new entry | [English contents](https://github.com/XJTLU-SRA/XJTLU-SRA-guide/blob/main/book/_quarto.yml) · [Chinese contents](https://github.com/XJTLU-SRA/XJTLU-SRA-guide/blob/main/book/zh/_quarto.yml) |
| These instructions for future editors | [English handbook](https://github.com/XJTLU-SRA/XJTLU-SRA-guide/blob/main/docs/operations.md) · [Chinese handbook](https://github.com/XJTLU-SRA/XJTLU-SRA-guide/blob/main/docs/zh/operations.md) |

The three examples follow the same student's question about a study room. Read them in sequence to see how a first-hand account becomes a meeting record and then a progress update. When revising an existing article, keep its filename and folder so readers' links continue to work. You only need to edit the source files. GitHub generates the finished pages.

## Publish meeting minutes in both languages

1. Start a branch from `main`, for example `edit/meeting-noticeboard`. Open `templates/meeting.qmd`, choose **Code** to see the source, then **Copy raw file** or **Raw** to copy the full text. The Chinese version is under `templates/zh/meeting.qmd`.
2. On your branch, open `book/content/meetings/` and choose **Add file → Create new file**. Name the file `noticeboard.qmd` and paste the English template. Give it a title such as “Noticeboard meeting minutes”. Keep the two lines of `---` around the title settings and replace the prompts with the verified record. Save to your branch. Repeat in `book/zh/content/meetings/` using the Chinese template, the same filename and a Chinese title such as “公告栏讨论纪要”. Short lowercase filenames with hyphens are easy for the next editor to type.
3. On the same branch, edit `book/_quarto.yml`. Find **Meeting minutes** and add the new filename immediately below the existing example. Make the same addition under **会议纪要** in `book/zh/_quarto.yml`. In both files, line up the dashes with the existing entry and use the path starting with `content/`. These are the two article entries you should see in that group after the edit.

   ```yaml
           - content/meetings/study-space.qmd
           - content/meetings/noticeboard.qmd
   ```

4. If the article should also appear on the home page, add `[Noticeboard meeting minutes](content/meetings/noticeboard.qmd)` to `book/index.qmd`. Add the same link with Chinese text to `book/zh/index.qmd`. The entries in step 3 provide the sidebar links in either case.
5. Open a PR. In **Files changed**, check for both articles and both contents files. Edits saved to this branch will appear in the same PR. Check that the dates, decisions, responsibilities and next review match across languages.

Use a blank line for a new paragraph, `## Decisions` for a heading and `- Check the opening hours` for a list item. For a link within the same edition, use a readable label and a path from the current article. For example, a meeting record can link to the original report with `[Read the student’s feedback](../feedback/study-space.qmd)`.

## Preview and publish

1. In **Files changed**, check the date, status and decisions against the meeting record. Ask someone familiar with the issue to read both versions. Keep fictional examples clearly labelled. Handle real cases through the association's agreed private channels and use an approved public summary in the guide. Leave out names, student numbers, chat screenshots and raw forms from drafts, issues and PR descriptions.
2. At the bottom of the PR, find the check named **检查与构建** (check and build). Yellow means queued or running. A green tick means the build succeeded. Sign in and open **Actions → 指南网站** (guide website), select the run for your PR's latest change and download **Artifacts → site-preview**. The download is available for seven days. Extract the whole folder, then open `index.html`. Open your article and use the language switch in both directions to check the copy, layout and links. Test search on the published site. [GitHub’s guide to downloading artifacts](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/download-workflow-artifacts)
3. To publish, return to the PR once the checks have passed. Choose **Merge pull request** (or **Squash and merge**) and confirm. Under **Actions → 指南网站**, open the resulting `main` run. After **发布到 Pages** (deploy to Pages) shows a green tick, open the deployment link or use **Settings → Pages → Visit site**.
4. Start at the live home page, find the article, switch languages and refresh to check the published text. Try the menu on a phone as well. Share the page address with the students following the issue. For a practice PR, close it before merging.

## First-time Pages setup

1. Once the project and its workflow are on the repository's `main` branch, a repository administrator can go to **Settings → Pages → Build and deployment → Source** and select **GitHub Actions**. If the **Actions** tab says workflows are disabled, check the repository and organisation settings. [GitHub Pages publishing settings](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)
2. Select **Actions → 指南网站 → Run workflow**, choose **main** and click **Run workflow**. When **发布到 Pages** succeeds, open **Settings → Pages → Visit site**. Keep both the live URL and the repository URL for the handover. [GitHub’s guide to running a workflow manually](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/manually-run-a-workflow)

## Respond to a reader's correction

Signed-in readers can go to **Issues → New issue → Suggest a guide correction** and enter the page and proposed change. Verify the suggestion, update the relevant pages and write `Closes #12` in the PR description, substituting the actual issue number. GitHub closes the issue when the PR merges into `main`. Once the revised page is live, reply to the issue with its link.

## If something goes wrong

| What you see | What to do |
| --- | --- |
| A red cross on the PR | Open **Details** and expand the first failed step. For a missing file, check the spelling, case, `.qmd` suffix and folder in each language. For a YAML or indentation error, line up the new entry with the existing one. Save to the same branch to rerun the check. If you ask for help, share the PR link and the error line. |
| An article is missing from the sidebar, or readers see old text | In **Files changed**, check that the articles and contents files were saved together. Confirm that the PR is marked **Merged** and the matching `main` deployment succeeded. Open its URL and refresh. |
| The build passes but deployment fails | Ask the administrator to check the Pages **Source** setting and read the failed deployment step. Once the setting is fixed, **Re-run jobs** retries the workflow. |
| A typo is already live | Start from the latest `main`, fix the text on a branch, then preview, merge and check the live page. |
| The whole change needs to be undone | Open the merged PR. Under **Conversation**, choose **Revert**, create the proposed reversal PR and check its changes. Merge it and wait for deployment. If a conflict occurs or the button is missing, restore the affected text on a new branch and publish through a PR. [GitHub’s guide to reverting a PR](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/reverting-a-pull-request) |

If personal information has been committed, privately give the repository administrator the file path and commit details. Avoid forwarding the original material. After correcting the page, the administrator should also check the history, preview downloads and discussions for copies.

## Handover day

- [ ] The incoming editor can create a branch, open a PR and view Actions using their own account. The incoming administrator can open **Settings → Pages**.
- [ ] Complete the practice edit together, inspect both editions and close the practice PR. Pass on the links to the repository, the live site and the most recent successful deployment.
- [ ] For each open concern, record its current status, responsible role, next review date and article link. Keep personal contact details in the association's internal directory.
- [ ] Review example pages, outdated notices, open PRs and reader suggestions. Agree who will check each item next. Once the incoming team can operate the site, the administrator can update access to reflect the new roles.
