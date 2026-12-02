# Install the skills

Pick the tool you use. Each skill is a folder under `skills/` with a
`SKILL.md` file, a `references/` or `assets/` folder, and (for the
explainer) a small read-only Python script in `scripts/`.

<!-- REVIEW: Nurlin to walk through each method once and update the screen names if they've moved. -->

- [Claude Code](#claude-code) (works best)
- [Claude on the web or desktop app](#claude-on-the-web-or-desktop-app)
- [Microsoft Copilot Studio](#microsoft-copilot-studio)
- [Other AI assistants](#other-ai-assistants)

The explainer needs to read many files, so it works best where the
assistant can open a cloned repository: Claude Code. The design document
writer works anywhere you can paste code or notes.

---

## Claude Code

### As a plugin (recommended)

In Claude Code, run:

```text
/plugin marketplace add DynAax-AB/dynaax-d365fo-repo-explainer
/plugin install d365fo-repo-explainer@d365fo-repo-explainer
```

Restart Claude Code if the skills don't show straight away.

Then open your cloned F&O repository in Claude Code and ask, for example:

- *"Explain this F&O repository to me: models, dependencies, entry points
  and the main flows."*
- *"Write a technical design document for the order confirmation
  service."*

Claude reads the files and answers in the chat. It doesn't change any
files. If you ask for the overview as a file, it writes it under
`docs/architecture/` (or where you say). Claude Code may ask before it runs
the inventory script; it needs Python 3.

### By copying the folders

Copy the folders under `skills/` to one of these places:

- `~/.claude/skills/` to use them in every project, or
- `.claude/skills/` inside your F&O repository, so the whole team gets
  them.

On Windows, `~` is your user folder, for example `C:\Users\you\.claude\skills\`.

---

## Claude on the web or desktop app

Skills work in claude.ai and the Claude desktop app on plans where Skills
are available. Code execution and file creation must be turned on under
**Settings > Capabilities**. On Team and Enterprise plans, an owner
controls this.

1. Download the skill zip files from the repository's **Releases** page,
   one per skill. Or build them yourself (see
   [Build the zip files](#build-the-zip-files)).
2. In Claude, open **Customize > Skills**.
3. Select **+**, then **+ Create skill**, then **Upload a skill**. Upload
   one zip at a time.
4. Turn each skill on from its row in the list.
5. Start a new chat. For the explainer, upload a zip of your repository's
   `Metadata` folder (or the descriptor files and the elements you care
   about) and ask *"Explain this F&O repository to me."* For a design
   document, paste the code and ask for a TDD.

<!-- REVIEW: check how large a repository zip claude.ai accepts and whether the explainer's script runs there with code execution on. -->

Team and Enterprise admins can also add the skills for everyone in the
organization.

### Build the zip files

Each zip must contain the skill folder at the top level (for example
`xpp-repo-explainer/SKILL.md`).

With Python 3 installed, from the repository folder:

```bash
python3 scripts/build_zips.py
```

The zips are written to `dist/`.

Without Python, on Windows PowerShell:

```powershell
Get-ChildItem skills -Directory | ForEach-Object {
  Compress-Archive -Path $_.FullName -DestinationPath "dist\$($_.Name).zip" -Force
}
```

(Create the `dist` folder first.)

---

## Microsoft Copilot Studio

Copilot Studio can [upload skill files](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/skills-add-existing) directly on agents built with
the Microsoft Copilot harness. Using these agents can consume Copilot
Credits. A Copilot Studio agent can't open your repository, so use it for
design documents from pasted code and for explaining descriptors or
element files that people paste in.

The zips on the Releases page are built for Claude, with the skill inside a
folder. For Copilot Studio, make zips with `SKILL.md` at the top level.
From the repository folder on macOS or Linux:

```bash
mkdir -p dist && for s in skills/*/; do n=$(basename "$s"); (cd "$s" && zip -r "../../dist/$n-copilot.zip" . -x test-questions.md); done
```

On Windows PowerShell:

```powershell
New-Item -ItemType Directory -Force dist | Out-Null
Get-ChildItem skills -Directory | ForEach-Object {
  $files = Get-ChildItem $_.FullName -Exclude test-questions.md
  Compress-Archive -Path $files.FullName -DestinationPath "dist\$($_.Name)-copilot.zip" -Force
}
```

Then add each skill to your agent:

1. Open your agent in Copilot Studio and select the **Build** tab.
2. In the components panel, select **Skills**.
3. In **Add skill**, select **Upload a skill**, then upload one zip.
4. Repeat for each skill, then test in the **Preview** tab with the
   questions in each skill's `test-questions.md`.

### If your agent doesn't show Skills

Older agents can use the same files as knowledge:

1. In Copilot Studio, open the agent.
2. Under **Knowledge**, choose **Add knowledge > Files** and upload:
   - each `SKILL.md` (rename them so you can tell them apart, for example
     `xpp-repo-explainer.md`), and
   - every file in each skill's `references/` and `assets/` folders.
   If your tenant doesn't accept `.md` files, rename them to `.txt`.
3. Paste the text below into the agent's **Instructions**.
4. Test with the questions in each skill's `test-questions.md`.

Instructions to paste:

```text
You help Dynamics 365 Finance and Supply Chain Management developers and
architects understand X++ code and write design documents from it.

Your knowledge files contain two guides: xpp-repo-explainer for explaining
a repository, model descriptors or element files, and design-doc-writer
for technical and functional design documents. Pick the guide that fits
and follow it: ask its "Ask these first" questions when the answer is
missing, follow "How to work through it", and answer in the format under
"How to answer".

Only read the code. Never say it compiles or works. Name the file behind
every statement. Mark guesses as "inferred from name" or "Assumption -
verify with <role>", and leave missing facts as "To be completed by
<role>". Don't document configuration values or batch job schedules.
Never repeat secrets you find in the code.
```

---

## Other AI assistants

Any assistant that accepts custom instructions or uploaded documents can
use the skills as knowledge: upload the `SKILL.md`, `references/` and
`assets/` files as documents, and paste the instructions above.

---

## Updating

When a new version is released, upload the new zip (Claude), pull the
plugin update (Claude Code: `/plugin marketplace update`), or use
**Replace** on the uploaded skill (Copilot Studio).
