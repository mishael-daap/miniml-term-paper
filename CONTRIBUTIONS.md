# Contributing

Read this once, then start.

## Before you write anything

1. Add your matric number to the group table in `project.md`, and check the spelling of your name
   while you are there.
2. Read your role under **Assignments** in `project.md`.

## Rules for everyone

- Push to `main`. No branches, no pull requests.
- Run `git pull --rebase` before you push. Eight people, one branch.
- Commit messages say what changed: `add token table screenshot for 4.2`, not `update` or `stuff`.
- If it isn't yours, leave it alone.

## Builders

- You own your phase. Do not edit another builder's phase.
- Builders write no documentation. Your part ends with a terminal transcript and a screenshot in
  your writer's hands, plus answering their questions.
- Python 3 and the standard library. No imported parser or compiler library.
- If the report claims something the compiler does not do, either fix the compiler or tell your
  writer to cut the line.

## Writers

- The chapters are in `chapters/`, one Markdown file each, with the headings already in place.
  Write in place, do not create new files.
- Every screenshot goes in `chapters/assets/`, named after its section: `4-2-tokens.png`,
  `3-3-architecture.png`.
- Plain Markdown only: headings, paragraphs, tables, image links. No styling, no colours, no HTML.
  The whole thing gets compiled in Google Docs at the end and exported as the final Word file, so
  anything fancy is lost on the way.
- Never write about behaviour you have not watched run.

## At the end

Markdown and the images in `chapters/assets/` are compiled together in Google Docs into the Word
file we submit.
