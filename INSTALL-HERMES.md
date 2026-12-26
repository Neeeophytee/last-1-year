# Hermes Wrapped

Install [Hermes Wrapped](skills/hermes-wrapped/SKILL.md) with the Hermes CLI. You need Python 3.9+ for the offline report.

```sh
hermes skills install Neeeophytee/last-1-year/hermes-wrapped
```

Review the installation prompt. The package includes both `SKILL.md` and `scripts/render.py`. Run `hermes skills list` to check that `hermes-wrapped` is enabled, then start a fresh interactive session.

## Try it

> Use Hermes Wrapped for 2026. Search my Hermes sessions for writing and gardening. Show me what changed, with dated examples in this chat. Preview the categories before creating a shareable HTML report.

Choose topics you are comfortable sending to your model. Native session search returns a sample and can include surrounding messages. The private reflection stays in chat. The local renderer takes only the year, source type, months and broad categories.

Choose a private output location outside version control. Review the renderer command if prompted. Unattended runs may time out awaiting confirmation. Open the HTML offline or use Print → Save as PDF. Disable browser headers and footers to avoid sharing local paths. Check the counts before sharing.

## Other ways to install

Choose one method to avoid duplicate installations.

**Skills CLI** with a supported Node.js version

```sh
npx skills@latest add Neeeophytee/last-1-year --skill hermes-wrapped -a hermes-agent -g
```

**Local checkout** for contributors or offline use

Copy the entire `skills/hermes-wrapped` folder into the active profile’s skills directory (default `~/.hermes/skills/`). To make all 14 skills available directly from a checkout, add the absolute path of its `skills` folder to [skills.external_dirs](https://hermesagent.com/docs/user-guide/features/skills/) in the Hermes configuration.
