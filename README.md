# XJTLU Student Representatives’ Guide

**English** · [简体中文](README.zh-CN.md)

This guide is for members of the Student Representatives’ Association (SRA) at Xi’an Jiaotong-Liverpool University. It follows a student’s question from the first conversation to the update they receive afterwards. The website opens in English. Use the language switch on any page to read its Chinese counterpart. [Read the guide](https://xjtlu-sra.github.io/XJTLU-SRA-guide/)

If you are taking over as an editor, start with the handbook’s practice edit. You can make the change and preview it in a browser, then close the draft before it goes live. [Open the editor handbook](docs/operations.md)

## Follow one case through three articles

A student follows a corridor notice to a study room and finds a different notice on the door. The three worked examples use this fictional case to show what to ask, what to record and how to report back.

| What do you need to do? | Read a worked example | Start your own |
| --- | --- | --- |
| Find out what happened and what the student wants to know | [Student feedback](book/content/feedback/study-space.qmd) | [Feedback template](templates/feedback.qmd) |
| Record the decisions, who will follow up and when | [Meeting minutes](book/content/meetings/study-space.qmd) | [Minutes template](templates/meeting.qmd) |
| Tell students what you have checked and which questions remain open | [Progress update](book/content/updates/study-space.qmd) | [Update template](templates/update.qmd) |

## Hand the guide over to a new editor

1. If the administrator received a local repository, choose **File → Add Local Repository** in GitHub Desktop and select this folder. Check the destination is `XJTLU-SRA/XJTLU-SRA-guide` and the branch is `main`. If the initial files appear under **Changes**, enter a summary and click **Commit to main**. Click **Push origin** and check that GitHub shows this README and `.github/workflows/guide.yml`.
2. Use the handbook’s first-time setup instructions to enable GitHub Pages and publish the site. Give the next editor the published address, the repository link and the handbook. [Editor handbook](docs/operations.md)
3. For each update, edit the source on GitHub and open a pull request. Once the build passes, download its bilingual preview and try switching languages on the edited article. Merging the pull request into `main` builds and publishes both editions.

## Build and preview the site locally

English pages live in `book/` and Chinese pages in `book/zh/`. Each translation uses the same filename and section. For example, `book/content/meetings/study-space.qmd` pairs with `book/zh/content/meetings/study-space.qmd`. When adding a page, register it in both `book/_quarto.yml` and `book/zh/_quarto.yml` so readers can find it in each edition.

The editions share images and styles in `book/assets/`. The English handbook and templates come from `docs/operations.md` and `templates/`. The Chinese sources are in `docs/zh/operations.md` and `templates/zh/`.

For a local preview, install the Quarto version used by the publishing workflow and uv. Run these commands from the repository root to build both editions, check the links and serve the output. [Quarto 1.10.19](https://github.com/quarto-dev/quarto-cli/releases/tag/v1.10.19) · [Install uv](https://docs.astral.sh/uv/getting-started/installation/)

```sh
quarto render book --to html
uv run --no-project scripts/check_site.py
uv run --no-project python -m http.server 8000 --bind 127.0.0.1 --directory book/_book
```

Open the [English home page](http://127.0.0.1:8000/) or the [Chinese home page](http://127.0.0.1:8000/zh/). Press Ctrl+C to stop the server. After changing a source file, run the commands again and refresh the page.

## Project and association sources

The XJTLU postgraduate researchers’ unofficial guide provided the model for the Quarto book, searchable sections, browser editing and GitHub Pages publishing. The examples and handbook cover SRA’s editorial work in both languages. [Reference project](https://github.com/xp-pgrs-unofficial-guide/xp_pgrs_unofficial_guide/tree/1cfbe34a80271bab2be4d18c8154013b79e9a532)

The association name follows the university’s club directory. See the campus engagement site for information about the organisation and its activities. [XJTLU club directory, page 10](https://club.xjtlu.edu.cn/attachment/20230823/9caa12cf084341888ab84a464d1cae00.pdf#page=10) · [Association profile](https://engage.xjtlu.edu.cn/zh/club/284)

<details>
<summary>Home page illustration and how to replace it</summary>

The study-room illustration was generated with the built-in imagegen tool for the fictional case. To change it, replace the shared image and update the `fig-alt` description in both languages. [Image](book/assets/study-room.jpg) · [English home page source](book/index.qmd) · [Chinese home page source](book/zh/index.qmd)

> Use case: illustration-story. Create a wide landscape editorial illustration for the homepage of a Chinese student representatives' working handbook. A quiet university seminar room after sunset, viewed from a corridor through a partly open cobalt-blue door and broad internal windows. Long communal tables, a few orange-red stackable chairs, loose drawing of a small paper notice pinned next to the door. Expressive architectural screen print, deep ultramarine and pale periwinkle, warm ivory window light, restrained vermilion accents, visible risograph grain and halftone shadows, visually sophisticated indie university journal cover. Strong asymmetrical composition and confident geometric shapes. Full bleed horizontal image, no letters or numbers, no people, no rendered logos, no mockup framing. It is a conceptual illustration, not a particular real campus.

</details>
