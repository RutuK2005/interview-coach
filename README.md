# interview-coach

Context files that turn a voice AI (Claude, Gemini or ChatGPT) into a mock interviewer who knows my projects, asks follow-up questions, catches overclaims and scores how I speak, so every session builds on the last one.

## What's here

| File | What it's for |
|---|---|
| `INTERVIEWER.md` | The instructions for the AI: how to interview me, the session modes, the scoring and the end-of-session report |
| `CONTEXT.md` | My background, experience, skills and the facts I must say correctly |
| `projects/*.md` | One file per CV project: the 30-second, 2-minute and 5-minute versions, limitations, and what not to say |
| `PROGRESS.md` | The loop: my focus list, score trend and every session's report |
| `ALL_IN_ONE.md` | Everything above in one file, for apps that take a single upload (rebuild with `python build.py`) |

## Set it up once

**Claude** (claude.ai or the app)
1. Create a Project named *Interview coach*.
2. In the project's instructions, paste the part of `INTERVIEWER.md` below the line.
3. Add `CONTEXT.md`, `PROGRESS.md` and the `projects/` files (or just `ALL_IN_ONE.md`) to the project knowledge.
4. Start a chat inside the project and switch on voice mode.

**Gemini**
1. Create a Gem, paste the instructions, and add the same files as its knowledge.
2. Talk to it with voice. Check once that your Gemini app can use the Gem's files in voice; if it can't, start a text chat with the Gem and use the microphone button instead.

**ChatGPT**
1. Create a Project (or a custom GPT), paste the instructions, upload the files.
2. Use voice mode inside it.

## A session

Say one of these to start:

- "Start a warm-up session."
- "Project deep dive on sanctions-screener."
- "Explain-it-simply round, 10 minutes."
- "HR round, STAR answers."
- "Mock interview for a data engineering intern role at a product company."

At the end, say **"end session"**. The coach gives a scorecard and three things to fix.

## The loop

1. Copy the end-of-session report into `PROGRESS.md` (newest first) and add a row to the score trend.
2. Update **Focus for next session** with the coach's three fixes.
3. Commit, then re-upload `PROGRESS.md` (and `ALL_IN_ONE.md` if you use it) to the project or Gem.
4. Next session, the coach starts from those weak spots.

Two or three 15-minute sessions a week work better than one long one. Before a real interview, edit the "Next interview" line at the bottom of `CONTEXT.md` and run a full mock.

## Keeping it true

The coach only knows what's in these files. When a project, a number or a role changes, update the file first. A wrong fact here means practising the wrong answer.
