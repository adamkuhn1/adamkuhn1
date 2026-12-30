<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/header-light.svg">
  <img alt="Adam Kuhn" src="assets/header-light.svg" width="100%">
</picture>

I'm a software engineer finishing a B.S. in computer science, with a minor in applied
artificial intelligence, at Central Michigan University (May 2027). I'm looking for a full-time
role from June 2027 in applied AI, forward deployed or product engineering, ideally in New York
or Chicago.

In summer 2026 I was a software engineering intern at Apple on the Media Platform Tools &
Automation team. I owned an internal React platform that scores release risk from pull-request,
code-review and testing data, from requirements to production. Commerce engineering and QA teams
used it to decide where to focus testing.

Most of my own projects start with a question I want a measured answer to. Each repository
below says what was tested, on what data, and where it falls short.

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/issuepilot-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/issuepilot-light.svg">
  <img align="left" width="96" alt="" src="assets/issuepilot-light.svg">
</picture>

**[IssuePilot](https://github.com/adamkuhn1/IssuePilot)**&nbsp;&nbsp;<sub>Python, PyTorch, Transformers, ONNX Runtime, GitHub Actions</sub><br>
A GitHub Action that labels new issues as bug, feature or question with a fine-tuned DistilBERT on the runner's CPU, and leaves an issue alone when its calibrated confidence is too low.
<br clear="left">

Evaluated only on repositories excluded from training: macro-F1 0.72 on 227 issues from 11
repositories it never saw (95% CI 0.66–0.78), against 0.63 for a TF-IDF baseline, and 0.71 on
5,399 issues from 3 repositories held out from this model. About one prediction in four is
wrong on a new repository, so labeling is opt-in. In balanced mode, on two independent sets of
new repositories, it labeled 29–36% of issues and 89–95% of those labels were correct.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brick-it-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/brick-it-light.svg">
  <img align="left" width="96" alt="" src="assets/brick-it-light.svg">
</picture>

**[Brick it](https://github.com/adamkuhn1/brick-it)**&nbsp;&nbsp;<sub>Python, NumPy, SciPy, FastAPI, React, three.js</sub><br>
Turns a photo into a LEGO model made only of real parts, with a 3D viewer and printable instructions. After TripoSR makes the mesh, an algorithmic engine lays bricks in a running bond, finds weak joints with Tarjan's algorithm, and keeps the build in one piece at every step.
<br clear="left">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/showboat-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/showboat-light.svg">
  <img align="left" width="96" alt="" src="assets/showboat-light.svg">
</picture>

**[Showboat](https://github.com/adamkuhn1/showboat)**&nbsp;&nbsp;<sub>TypeScript, React, Canvas, Web Workers&nbsp;·&nbsp;[play it](https://showboat-zeta.vercel.app)</sub><br>
Eight-ball in the browser against an AI that prefers bank shots, but plays one only after it has gone in under simulation. An event-based physics engine finds each next collision, and one simulation drives the decision, the game and the animation. A small network I wrote by hand suggests which shots to simulate. In the latest 30 games it won 16 against the version without it, so I can't yet say it helps.
<br clear="left">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/access-os-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/access-os-light.svg">
  <img align="left" width="96" alt="" src="assets/access-os-light.svg">
</picture>

**[Access OS](https://github.com/adamkuhn1/access-os)**&nbsp;&nbsp;<sub>TypeScript, React, Chrome extension, Claude API</sub><br>
A Chrome side-panel agent that works websites by voice, for people who can't use a mouse or keyboard. It has hard limits on steps, page loads and retries, reads fields back after typing, and only quotes evidence that's really on the page. Built at a hackathon, and not yet measured.
<br clear="left">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/27b-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/27b-light.svg">
  <img align="left" width="96" alt="" src="assets/27b-light.svg">
</picture>

**[27B](https://github.com/adamkuhn1/27b)**&nbsp;&nbsp;<sub>Python, FastAPI, Pydantic, React, TypeScript, CesiumJS</sub><br>
Renders the four views out of the windows on a given floor of five New York buildings, from Google's photogrammetric 3D Tiles. The API corrects a 32 m vertical-datum gap, aims cameras along the building's own facades, and rejects geocoder matches to the wrong building.
<br clear="left">

<br>

At Central Michigan I am a member of CentralAI, an interdisciplinary AI and computer science
organization that connects technical students with business and finance majors.

You can reach me at [adamjkuhn12@gmail.com](mailto:adamjkuhn12@gmail.com), on
[LinkedIn](https://www.linkedin.com/in/adam-kuhncmich/), or through my portfolio at
[adamkuhn.vercel.app](https://adamkuhn.vercel.app).
