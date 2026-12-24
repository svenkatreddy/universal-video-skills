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

## Node packs and MCP control

Two tool shapes deserve their own rules, because both run code you
did not write inside a process you trust.

**Custom node packs and plugins** for node-graph generation tools are
arbitrary code that runs at startup, often installed from a registry
with one click. Treat every pack like an install script: pin the
version, read what it imports, prefer packs with a real maintainer
and a clean history, and never install a pack to render one shot on
a machine holding client work. Malicious packs and hijacked exposed
instances are documented history in this category, not theory.

**MCP servers that drive a desktop app** (a 3D suite, an editor, a
browser) may include a run-code tool by design. That is the
feature and the risk:

1. Turn on any safe mode or confirmation gate the server offers.
   Defaults are often off.
2. Bind to localhost only, and require authentication or OS-level
   socket access controls on top of that. Loopback alone stops
   nothing local: any process or browser context on the machine can
   reach the port, and an unauthenticated run-code endpoint is code
   execution for whoever does. Never expose it to a network to make
   a demo easier, and if the server offers neither authentication
   nor access controls, do not use it on client work.
3. Save the project before the agent runs anything, and work on a
   copy. An agent with a code tool can delete a scene as easily as
   build one.
4. Turn telemetry off unless you have read what it sends. Local-first
   tools that phone home by default are telling you something.
5. Skip curl-pipe-shell installers. Download, read, then run.
