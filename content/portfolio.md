# Kaif Brown
**Builder of verified systems: simulation, self-hosted infrastructure, and software with its limits written down.**

Contact: kaifb003@proton.me · GitHub: [Kman876](https://github.com/Kman876) · LinkedIn: [kaif-brown-324871227](https://jm.linkedin.com/in/kaif-brown-324871227) · Résumé: [resume.pdf](assets/resume.pdf)

## Who this is for
Hiring managers and recruiters for junior software, systems and simulation engineering roles and internships. A second, smaller audience is small businesses looking for a website.

## Bio
I am a student in the School of Computing and Information Technology at the University of Technology, Jamaica (Faculty of Engineering and Computing). My Major Project studies sensing for a low-speed autonomous campus cart, and I built the simulation test bed for it myself: a CARLA campus, a custom cart model, and real ArduPilot Rover firmware driving it through obstacle scenarios.

Outside coursework I run a self-hosted stack, ship small apps for Android, web and TV, and write tooling that lets AI assistants work with real accounts safely. I work with AI coding agents and treat their output the way I would a teammate's: every build gets written acceptance gates, tests, and a plain statement of what was not checked. Most of my projects keep a GATES file that records exactly that.

## Skills
- **Languages:** Python, SWI-Prolog, Kotlin, TypeScript, Bash, C (kernel modules), HTML/CSS/JavaScript, PHP, MATLAB/Octave
- **Simulation & autonomy:** CARLA, ArduPilot Rover SITL, MAVLink, sensor rigs (camera, LiDAR, radar, ultrasonic), small neural policies, scenario-based evaluation
- **Systems & infrastructure:** Linux, Docker and Compose, KVM/QEMU, systemd, SSH, Tailscale, Wine, cron, Jellyfin, kernel module bring-up
- **Backend & data:** FastAPI, SQLite, PostgreSQL, Redis, REST design, pandas, NumPy, backtesting, recommender design, rule engines in Prolog
- **Apps:** Android (Kotlin), Tkinter, Node 22, responsive web, TV-remote (d-pad) interfaces
- **Quality & method:** pytest, unittest, plunit, system integration testing, mutation checks, pre-registered pass/fail criteria, acceptance-gate ledgers, honest limits sections
- **Tooling & AI:** MCP servers, Claude Code plugins and skills, Playwright, ffmpeg, yt-dlp, rclone, git and GitHub CLI
- **Research & writing:** Literature review with verified citations, APA 7, ethics applications, technical documentation

## Projects (29)
Status words are literal: _working_ means it runs, _prototype_ means partly tested, _research_ means not finished. Private repos are listed so you know they exist; access is on request.

### Autonomous systems & simulation

#### Driving AI evaluation (ArduPilot Rover in CARLA)
Real ArduPilot Rover firmware drives a simulated campus golf cart through obstacle scenarios, comparing four sensor rigs and a learned braking policy.

- **Role:** Sole author
- **Stack:** Python, ArduPilot Rover 4.6.3 (SITL), MAVLink, CARLA 0.9.16, NumPy, MLP (146-64-32-2)
- **Status:** working prototype · **When:** Dec 2026
- **Results:** Phase 2 evaluation: camera-only rig and LiDAR+radar rig each completed 6 of 6 runs (single obstacle and chicane, 3 seeds). Camera-only clearance was tight (0.10-0.13 m past the single obstacle); LiDAR+radar kept about 1.1-1.4 m. A reinforcement-learning pass could not beat the hand-tuned margin. A LIMITS.md states what the simulation does not show (kinematic cart body, three seeds per cell, no traffic or weather).
- **Code:** https://github.com/Kman876/ardu-sim (public)
- **Link:** [github.com/Kman876/ardu-sim](https://github.com/Kman876/ardu-sim)
- **Note:** Harness is not allowed to read simulator ground truth for obstacles; results from before a mesh-following bug fix were discarded and re-run.

![Driving AI evaluation (ArduPilot Rover in CARLA)](../assets/screenshots/kart-in-carla-campus.png)

#### UTech campus digital twin in CARLA
A KVM-isolated CARLA simulator with a campus scene generated from OpenStreetMap data and a custom-modelled golf-cart mesh, used as the test bed for the cart research.

- **Role:** Sole author
- **Stack:** CARLA, Python, KVM/QEMU, OpenStreetMap, systemd, Tailscale
- **Status:** working · **When:** Oct-Nov 2026
- **Results:** Campus scene widened to about 250 m with 42 buildings; custom two-seat cart mesh with solar canopy; simulator runs CPU-only (software Vulkan) in a VM on its own network node so it cannot disturb other services.
- **Code:** local only

![UTech campus digital twin in CARLA](../assets/screenshots/cart-model-front34.png)

#### Self-driving golf cart: Major Project research
Final-year research on sensing configurations for a low-speed autonomous campus cart: camera only, camera plus ultrasonic, camera plus LiDAR.

- **Role:** Researcher (individual Major Project)
- **Stack:** Research methods, APA 7, Literature review, Ethics application, Python (analysis)
- **Status:** in progress · **When:** Sep 2026 - ongoing
- **Results:** Concept note, ethics application and Chapters 1-3 drafted. A findings document of 82 numbered findings is backed by 51 references checked against arXiv, Crossref and OpenAlex. An internal review rated Chapters 1-3 not yet ready, and that gap list is driving the next revision.
- **Code:** documents local
- **Note:** Parts lists and prices deliberately left out of the public summary.

### Trading & data

#### Demo trading executor
A safety-first, demo-account-only execution engine for one frozen FX strategy, built to measure real fills, spreads and latency against a backtest's cost model.

- **Role:** Sole author
- **Stack:** Python, MetaTrader 5 (Wine), rpyc bridge, systemd, cron, pytest
- **Status:** running on demo only · **When:** Oct-Dec 2026
- **Results:** About 10,500 lines and 44 commits. Refuses any non-demo account, trades at most once a day, applies server-side stops, a kill switch and a durable daily ledger, and gates every change against written acceptance criteria. Pre-registered pass/fail reports are produced from logs; they have so far not shown a trading edge, and that finding is documented, not hidden.
- **Code:** [https://github.com/Kman876/trading-executor-plugin](https://github.com/Kman876/trading-executor-plugin) (private)
- **Note:** System description only. No account details, balances or credentials appear in this portfolio.

#### FX strategy research harness
A backtesting and robustness harness for day-trading ideas, with long-run gates that reject strategies that only look good in-sample.

- **Role:** Sole author
- **Stack:** Python, pandas, NumPy, Dukascopy tick data, cron
- **Status:** search frozen by design · **When:** Oct 2026
- **Results:** Several candidate strategies were tested with parameter sweeps, significance tests and a long-run gate; all six leading candidates failed the gate, so the search was stopped instead of tuned further.
- **Code:** local only

### Logic, languages & theory

#### Rural Road Network route finder
A Prolog-reasoned road network for rural Jamaica: Prolog holds the rules and route search, Python handles admin input and a Tkinter GUI.

- **Role:** Group assignment: integrated parts P1-P3 into main and wrote the system integration tests
- **Stack:** SWI-Prolog, Python, Tkinter, unittest, xvfb
- **Status:** complete · **When:** Oct-Nov 2026
- **Results:** 15 commits. Dijkstra route search over directed roads with avoid-filters (unpaved, cisterns, deep potholes, falling rocks), seasonal closures and an explanation rule. 17 unit tests plus 46 system integration tests found and fixed 7 defects at the seams between the three parts.
- **Code:** [https://github.com/Kman876/RuralRoadNetwork](https://github.com/Kman876/RuralRoadNetwork) (private)
- **Note:** Check the 'role' line: the three-part split was a group arrangement.

![Rural Road Network route finder](../assets/screenshots/rrn-gui-fastest-route.png)

![Rural Road Network route finder](../assets/screenshots/rrn-gui-avoid-unpaved.png)

#### DNA sequence pattern analyzer (NFA to DFA)
Recognises the language ATG(AT)^n followed by a stop codon, building an epsilon-NFA and converting it to a DFA by subset construction.

- **Role:** Group project, Member C (subset construction)
- **Stack:** Python, Automata theory, JFLAP
- **Status:** complete · **When:** Nov 2026
- **Results:** 11 commits. 19-state epsilon-NFA reduced to a 13-state DFA with a written walk-through (PDF) and JFLAP diagrams; whole-string matching enforced, not substring search.
- **Code:** [https://github.com/Kman876/dna-analyzer-c](https://github.com/Kman876/dna-analyzer-c) (private)

#### human-writing: Prolog rule engine for prose
A Claude Code plugin that scores prose with a deterministic Prolog rule engine fitted on a labelled corpus, so revisions are verified rather than guessed.

- **Role:** Sole author
- **Stack:** SWI-Prolog, Python, Claude Code plugin
- **Status:** working · **When:** Nov 2026
- **Results:** Python measures a text and writes a facts file; Prolog rules decide and print the evidence for each violation. Same text in, same verdict out.
- **Code:** local only

#### Prompter: voice-following teleprompter
A macOS overlay that follows your voice through a script and answers interruptions from your own documents, with every decision made by Prolog rules.

- **Role:** Sole author
- **Stack:** Swift, SWI-Prolog, macOS Speech (on-device), local LLM (optional)
- **Status:** prototype · **When:** Nov 2026
- **Results:** Prolog tests cover script tracking and question answering with file-and-page citations. The Mac overlay has not been exercised on this Linux machine.
- **Code:** local only

#### Theory of Computation tutor and Prolog lab work
A single-page study tutor for automata and Turing machines, plus plunit-tested Prolog lab solutions.

- **Role:** Sole author
- **Stack:** HTML/JS, SWI-Prolog, plunit
- **Status:** complete (coursework) · **When:** Oct-Nov 2026
- **Results:** Lab test solution backed by 15 plunit tests and a mutation check.
- **Code:** local only

### Web & mobile apps

#### Language App
A Discord-shaped chat app that removes the language barrier: write in your language, everyone reads in theirs.

- **Role:** Sole author
- **Stack:** TypeScript, Node 22, PostgreSQL, Redis, Docker
- **Status:** early: server foundation and auth only · **When:** Aug 2026
- **Results:** Server, authentication, architecture docs and decision records, a no-services 'npm run check' gate, and a Docker integration-test stack. Chat itself is not built.
- **Code:** [https://github.com/Kman876/language-app](https://github.com/Kman876/language-app) (private)

#### Pixel Island
A Dynamic Island for Android that is invisible when idle and grows out of the camera cutout for notifications, timers and music.

- **Role:** Sole author
- **Stack:** Kotlin, Android foreground service, NotificationListener, adb QA rig
- **Status:** working, sideloaded · **When:** Aug 2026
- **Results:** Mirrors the Clock app's timer, including reverse-engineering the Android 16 metric-style timer notification, with a notification-cannon QA app that posts every notification shape.
- **Code:** [https://github.com/Kman876/pixel-island](https://github.com/Kman876/pixel-island) (public)

#### Isla Lumina store with PHP checkout
A jewellery storefront with a mock card gateway that follows real card-safety rules.

- **Role:** Sole author
- **Stack:** HTML/CSS/JS, PHP 8.3, Docker
- **Status:** demo · **When:** Jul 2026
- **Results:** Server-side pricing (client prices ignored), Luhn, expiry and CVC validation, order log that never stores card numbers, Stripe-style test cards.
- **Code:** [https://github.com/Kman876/isla-lumina](https://github.com/Kman876/isla-lumina) (public)
- **Note:** Mock gateway only; no real payments.

#### Reels: Shorts-style feed with its own recommender
A personal vertical short-video feed with a TikTok-style recommender, a web client and an Android app.

- **Role:** Sole author (with a written shared contract between modules)
- **Stack:** Python, FastAPI, SQLite, yt-dlp, Kotlin (Android)
- **Status:** working · **When:** Oct-Dec 2026
- **Results:** About 1,800 lines of Python plus an Android client; the recommender learns from watch time, loops, likes and 'not interested', and each item returns a 'why' explanation.
- **Code:** local only
- **Note:** Personal use only.

#### ytok: earlier feed prototype
The design doc and first prototype for the Reels feed: teardown of TikTok's UX and watch-time ranking, ingestion service and Android app.

- **Role:** Sole author
- **Stack:** Python, FastAPI, yt-dlp, Kotlin
- **Status:** superseded by Reels · **When:** Oct 2026
- **Results:** Design document, ingestion service and Android client; backed up to cloud storage.
- **Code:** local only

#### TubeTV: d-pad-first TV front end
A YouTube front end for a living-room TV, driven by arrow keys and Enter on a remote.

- **Role:** Sole author
- **Stack:** Python, HTML/JS, yt-dlp, systemd
- **Status:** working · **When:** Oct 2026
- **Results:** Channels row, up-next countdown and related-videos autoplay; has its own test file.
- **Code:** local only

#### ytmusic: YouTube to Jellyfin music app
A small web app that turns YouTube audio into a private, per-user Jellyfin music library.

- **Role:** Sole author
- **Stack:** Python, Docker, Jellyfin API
- **Status:** working · **When:** Oct 2026
- **Results:** Runs on two nodes with private per-user playlists.
- **Code:** local only

#### iMessage relay (hub and Pixel app)
An experiment to read and send iMessage from an Android phone through a relay device.

- **Role:** Sole author
- **Stack:** Python, SQLite, Kotlin
- **Status:** experimental, not green end to end · **When:** Dec 2026
- **Results:** Hub with a message store and protocol spec plus an Android client; the system integration test did not pass.
- **Code:** local only

#### satnav-state
Cross-day state tracking for a Valhalla satellite-navigation build pipeline.

- **Role:** Sole author
- **Stack:** Shell, Valhalla
- **Status:** small utility · **When:** Jun 2026
- **Results:** State and run-log scripts for a long-running build.
- **Code:** [https://github.com/Kman876/satnav-state](https://github.com/Kman876/satnav-state) (private)
- **Note:** On GitHub only; not on this machine.

### Systems & homelab

#### PS4 as a Linux game-streaming console (Wolf)
A jailbroken PS4 running CachyOS Linux, turned into a living-room console UI with GPU scaling, controller support and a phone remote.

- **Role:** Sole author
- **Stack:** Linux (CachyOS), Docker, Wolf, Moonlight, Bash, Python, Android (Kotlin), DXVK
- **Status:** working · **When:** Oct 2026
- **Results:** Wolf-up and wolf-down plugin with verified checks, a LAN-only phone remote with UDP discovery, a Jellyfin tile, and a game-performance fix that took one title to 59-60 fps by moving from wined3d to DXVK. The ledger of gates is kept in the repo.
- **Code:** local only

#### PS4 video-encoder driver research
Research and a loadable kernel module attempt to enable hardware video encode on the PS4's GPU.

- **Role:** Sole author
- **Stack:** C, Linux kernel module, amdgpu
- **Status:** research, incomplete · **When:** Oct 2026
- **Results:** Staged bring-up module (dry run, software, hardware) with safety guards; hardware stage does not yet pass.
- **Code:** local only

#### Self-hosted media and services stack
Docker-based home server with Jellyfin, a private tailnet and per-user access.

- **Role:** Sole author
- **Stack:** Docker Compose, Tailscale, Jellyfin, Linux
- **Status:** running · **When:** Oct 2026 - ongoing
- **Results:** Services bound to the private network only; rebuild notes kept in a knowledge graph.
- **Code:** local only

### AI tooling

#### MCP servers: WhatsApp, Google Workspace, Moodle, campus portal, Photos, Classroom
Model Context Protocol servers that let an AI assistant work with real accounts safely.

- **Role:** Author; the WhatsApp server builds on an open-source project and I rebuilt and patched its bridge
- **Stack:** Python, Go, MCP, OAuth, Playwright
- **Status:** working · **When:** Oct-Nov 2026
- **Results:** Design rules: deletes and sends are confirm-guarded, the campus portal server is read-only, and the Moodle server deliberately has no quiz tools.
- **Code:** local only
- **Note:** Accounts and tokens are not part of this portfolio.

#### surf: headless browser plugin
A Playwright MCP server plus plugin shell that routes web tasks to a real headless Chromium and remembers corrections.

- **Role:** Sole author
- **Stack:** Python, Playwright, MCP, Claude Code plugin
- **Status:** working · **When:** Oct 2026
- **Results:** Text, vision and auto modes, with lessons that are replayed whenever a matching site is opened.
- **Code:** local only

#### Claude Code plugins and skills
A set of plugins that package my own workflows.

- **Role:** Sole author
- **Stack:** Claude Code plugins, Python, Bash, SWI-Prolog
- **Status:** working · **When:** Oct-Nov 2026
- **Results:** Includes ethics-paper (nine skills plus a checker), concept-note (research writing workflow), git-gh (identity and push guard), whatsapp, wolf, octave, hyperspeed-protocol and trading-executor.
- **Code:** local only

#### vedit: ffmpeg short-form video editor
A command-line editor that turns one JSON spec into a finished short video, with cloud storage as input and output.

- **Role:** Sole author
- **Stack:** Python (stdlib only), ffmpeg, rclone
- **Status:** working · **When:** Oct-Nov 2026
- **Results:** About 1,000 lines; one engine handles clips, trims, captions, title cards and music, and every one-shot command builds a spec for it. Used to make beat-locked edits.
- **Code:** local only

### Coursework & research writing

#### Signals and communications labs (MATLAB/Octave)
Lab solutions with scripted checks that the output PDFs match the activity sheets.

- **Role:** Sole author
- **Stack:** MATLAB/Octave, Bash
- **Status:** complete (coursework) · **When:** Oct-Nov 2026
- **Results:** Labs 3 and 4 plus a signals set, each with a gate script.
- **Code:** local only

#### GSM and Bluetooth research piece
A researched write-up with a case study, revised through a second version.

- **Role:** Author
- **Stack:** Writing, Research
- **Status:** complete · **When:** 2026
- **Results:** Two drafts with acceptance gates.
- **Code:** documents local

### Small business concept sites

#### Small business concept sites
My freelance web-development venture builds a demo site first and pitches second. These are concept demos for local businesses, not delivered client work.

- **Role:** Designer and developer
- **Stack:** HTML/CSS/JS, Responsive web design
- **Status:** concept demos · **When:** 2026
- **Results:** Demos: Jus Natural Hair Studio, Scotchies Jamaica, Flag City Negril, Riverside Tours Jamaica.
- **Code:** demo files not found on this machine
- **Note:** The demo sources are not on this machine, so there are no screenshots or links yet.

## What is not in here
- Trading: the executor is described as a system only. No balances, accounts or credentials are included, and it runs on a demo account.
- Open-source projects I only cloned (OpenCut, watermarks-remover) are not listed as mine.
