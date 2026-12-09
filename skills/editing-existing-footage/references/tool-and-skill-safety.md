# Tool and Skill Safety

A skill is instructions plus, often, scripts. Installing one gives those
instructions influence over an agent and may give its scripts access to
files, the network, and credentials. A star count or a safety grade is a
lead for review, not proof that a tool is safe.

## Review before install

1. **Pin what you reviewed.** Record the repository, commit, release, and
   license. Reviewing one version says nothing about the next download.
2. **Read the entry points.** Start with the skill file, install script,
   package manifest, and any setup command. Look for install hooks,
   downloads at install time, and commands that run without a prompt.
3. **Map the permissions.** Which folders can it read or write? Does it
   need the network? Which credentials does it ask for, and where do they
   go? A local cutting tool should not need unrelated account access.
4. **Check destructive paths.** Search for recursive deletes, overwrites,
   shell command construction, and code downloaded then executed. Make
   sure paths are quoted and outputs cannot replace the source.
5. **Check data flow.** Transcripts, frames, prompts, and media may leave
   the machine through an API. Name that before using private footage.
6. **Install the smallest piece.** Prefer one skill or pack over a whole
   collection. Fewer instructions and scripts mean a smaller review.

## First run

- Try the tool on a copied sample, not the only original.
- Use a dry run or preview when one exists.
- Watch what files it creates, what network calls it makes, and whether
  the result matches its claims.
- Keep credentials out of the agent during first runs. After review,
  expose only the least-privilege secret the tool needs, from an
  operating system or external secret store. Never paste credentials
  into a skill file, edit plan, or project note.

## People in the footage

Rights to a file are not the same as consent from everyone in it. Check
whether identifiable people agreed to the edit, the platform, and any
voice or face processing. Keep private names, locations, and contact
details out of transcripts and captions unless the release covers them.

## Claims need evidence

Counts, style lists, supported platforms, and benchmark claims drift.
Verify the claim against the files you pinned. If the documentation and
the code disagree, trust the code and lower your confidence in the rest
of the documentation.
