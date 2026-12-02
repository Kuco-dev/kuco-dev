<div align="center">

<img src="./assets/header.svg" width="100%" alt="Kuco — Systems & AI Infrastructure Developer. kTLS, zero-copy, SmartNIC/DPU, multi-GPU LLM serving and API gateways.">

[![Typing SVG](https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=22&pause=1200&color=58A6FF&center=true&vCenter=true&width=900&lines=Systems+%26+AI+Infrastructure+Developer;Linux+Networking+%7C+kTLS+%7C+Zero-copy;Local+LLM+%7C+GPU+Serving+%7C+API+Gateway;SmartNIC+%7C+DPU+%7C+High-performance+Networking;Self-hosted+Platforms+%7C+Automation)](https://git.io/typing-svg)

**Building reliable infrastructure, high-performance networks, and self-hosted AI systems.**

</div>

<img src="./assets/divider.svg" width="100%" alt="">

## About Me

I am a systems and infrastructure developer focused on building and operating:

* Local LLM serving and multi-GPU inference infrastructure
* OpenAI- and Anthropic-compatible API gateways
* Linux networking and secure content-delivery systems
* SmartNIC, DPU, kTLS, and zero-copy acceleration
* Self-hosted collaboration and development platforms
* Backend services, automation tools, and community-operated web platforms

My current interests include **high-performance networking**, **GPU inference optimization**, **AI agent infrastructure**, and **reliable self-hosted systems**.

## Now Building

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/now-dark.svg">
  <img src="./assets/now-light.svg" width="100%" alt="Current projects: lms-automation-platform v0.2.0 (active), youtube-account-migrator 1.0.0-rc.1 (release candidate), furriverse-pos v1.1.0 (released), kemonofantasy-ai-platform (pre-deployment validation), ai-status-monitor v1.0.1 (stable), and kTLS/DPU research at NCLab (exploring).">
</picture>

<img src="./assets/divider.svg" width="100%" alt="">

## Areas of Focus

| Area                     | Experience                                                                  |
| ------------------------ | --------------------------------------------------------------------------- |
| **AI Infrastructure**    | Multi-GPU model serving, local LLM deployment, inference optimization       |
| **API Gateway**          | OpenAI/Anthropic-compatible APIs, routing, authentication, usage management |
| **Linux Networking**     | kTLS, zero-copy, NGINX, OpenSSL, TLS offloading, performance analysis       |
| **SmartNIC / DPU**       | NVIDIA ConnectX and BlueField platforms, DOCA, XLIO                         |
| **Platform Engineering** | Ubuntu Server, Docker, Proxmox, GitLab, Mattermost, OpenProject             |
| **Backend Development**  | TypeScript, Node.js, Fastify, NestJS, Express, EJS, REST APIs, automation   |
| **Network Operations**   | Cloudflare, WireGuard, VLAN, reverse proxy, remote-access infrastructure    |

<img src="./assets/divider.svg" width="100%" alt="">

## Selected Work

### Kemonofantasy AI Platform

`Private repository` · `In development and validation`

A wiki-based AI web service for questions about fictional worlds and characters, character interpretation, and creative conversations. It connects the web UI, API, asynchronous workers, databases, retrieval and inference pipelines, and the deployment environment.

* Wiki ingestion that maps redirects to canonical document aliases and keeps character attributes, affiliations, and origins from infoboxes
* **Qwen-based retrieval and reranking** with expanded candidates and exact-title matching, including FP32 reranking on a GTX 1650, plus a bounded external-search agent with admin controls
* Answer citations and source previews, with response policies that separate wiki-grounded facts from character speculation, fan fiction, and roleplay

<details>
<summary><b>More details</b></summary>

<br>

* Live generation-progress UI with expandable stage timings, immediate display of submitted questions, message editing, an auto-resizing input, suggested questions, and conversation-based titles
* Unavailable models blocked in both the selection UI and the API; Markdown and citation rendering improved while external images and raw HTML stay restricted
* Sidebar settings and user profiles with activity statistics, annual heatmaps, model preferences, and usage patterns; quota balances, reset times, 7- and 30-day token usage, and completed-response counts by model
* Gravatar and avatar uploads with in-browser pan, zoom, and crop, plus server-side file validation, orientation correction, resizing, and WebP conversion using **Sharp**
* Wiki-linked account eligibility checks, sessions, and TOTP security; configurable role badges, audit logs, a local test-account CLI with explicit eligibility exceptions, and database schema migrations
* Web, API, worker, and shared packages in a **pnpm and Turborepo monorepo**, with Docker Compose builds, deployments, and database migrations
* Vitest tests, type checks, and linting; Playwright checks for desktop and mobile layouts, image cropping, and CSP behavior

</details>

Stack: **TypeScript · Python**, Next.js · React, Fastify, PostgreSQL · Prisma · Redis, Qwen · Qdrant, Sharp, pnpm · Turborepo, Vitest · Playwright · ESLint, Docker Compose · GitHub

### LMS Automation & Monitoring Platform

`Private repository` · `v0.2.0` · `Active development`

A multi-user web platform for Hoseo University's LMS. It plays published lectures at normal speed in isolated browser sessions that each user signs in to, then verifies the result against the LMS's official progress and completion status. Built as an approved alternative final assignment, with permission from the professor and the university.

* Isolated Chrome sessions managed by a supervisor, with a noVNC remote viewer and a BullMQ job queue
* Email sign-up with school-address verification and MFA for administrators; Google SSO implemented, awaiting live OAuth verification
* User and admin dashboards, monitoring with alert mail, encrypted backups, and data retention
* Latest work: assignment detection and per-user submission status
* CI, Docker images, Compose, and Nginx; GHCR-based CD with approval-gated deployment and rollback

Stack: **TypeScript**, NestJS · Fastify, React · Vite, PostgreSQL · Drizzle, Redis · BullMQ, Selenium, Docker · GitHub Actions · Cloudflare Tunnel

### Desktop and Event Tools

<details>
<summary><b>YouTube Account Migrator</b> · <code>1.0.0-rc.1</code> · Windows desktop app (Electron)</summary>

<br>

* Moves liked videos, user-created playlists, and channel subscriptions from one YouTube account to another, entirely on the local machine
* Reads the source account with read-only scope, backs it up first (JSON + CSV with SHA-256 checksums), and shows a dry-run preview before writing
* Resumes from checkpoints, waits out the daily API quota, and produces a verification report (JSON, CSV, HTML) after migration
* Release candidate: automated tests run against a fake YouTube server; it has not yet been run against real accounts

Stack: TypeScript, Electron · React · Vite, Google APIs, Vitest · Playwright

</details>

<details>
<summary><b>Furriverse POS</b> · <code>v1.1.0</code> · Offline point-of-sale for event booths</summary>

<br>

* One local server on a laptop, connecting a seller POS (laptop or phone) and a read-only customer display (tablet), with no internet needed after installation
* Cash with change calculation, and bank transfers through **dynamic Toss transfer QR codes** with the amount pre-filled
* Post-sale edits, partial and full refunds, change history, per-product and per-option statistics, and PNG, Excel, and CSV export
* Automatic backups, JSON backup and restore, data-integrity checks, and seller PIN authentication

Stack: TypeScript, Fastify · WebSocket, React · Vite, Sharp, ExcelJS, Vitest · Playwright

</details>

<details>
<summary><b>AI Status Monitor</b> · <code>v1.0.1</code> · Discord bot for official AI service status</summary>

<br>

* Polls official OpenAI, Claude, and Google (Gemini) status sources and posts incidents, degradations, maintenance, and recoveries to Discord
* Persistent de-duplication in SQLite, so restarts never resend the same update; each server receives its own deliveries
* Sends the original text first, then edits the same message with an optional translation; attaches a PNG status card rendered from SVG with Sharp

Stack: TypeScript, discord.js, SQLite, Sharp, Docker

</details>

### Secure Content Delivery Optimization

* Researched secure content-transfer optimization using **Linux zero-copy and kTLS**
* Evaluated software and hardware-assisted TLS transmission
* Built performance-testing environments with **NGINX, OpenSSL, ConnectX, and BlueField**
* Analyzed throughput, latency, CPU utilization, and TLS-offload counters
* Worked with high-speed Ethernet environments up to **100 GbE**
* Measurement servers and scripts: [`nclab_xlio`](https://github.com/Kuco-dev/nclab_xlio)

### Infrastructure and Operations

<details>
<summary><b>Local LLM and GPU Infrastructure</b></summary>

<br>

* Deployed and operated models using **SGLang, vLLM, Ollama, and Open WebUI**
* Built multi-GPU inference environments with tensor parallelism
* Configured reasoning parsers, model context limits, and serving parameters
* Integrated local models with development tools and AI coding agents
* Operated OpenAI- and Anthropic-compatible API endpoints

</details>

<details>
<summary><b>AI Gateway and Agent Systems</b></summary>

<br>

* Built and maintained AI gateway environments using LiteLLM Proxy, CLIProxyAPI, One API, and Anthropic-compatible proxies
* Wrote two CLIProxyAPI plugins in Go: [usage statistics and cost](https://github.com/Kuco-dev/cpa-plugin-usage-statistics) and [per-key model access and token quotas](https://github.com/Kuco-dev/cpa-plugin-api-key-policy)
* Built [`tossinvest-api-mcp`](https://github.com/Kuco-dev/tossinvest-api-mcp), an MCP server whose tools are generated from an official OpenAPI spec
* Integrated AI models with VS Code, Claude Code, Copilot agents, and automation systems
* Investigated authentication, rate limiting, model routing, and reasoning controls

</details>

<details>
<summary><b>Self-hosted Platform Engineering</b></summary>

<br>

* Deployed and operated services on **Ubuntu Server and Proxmox**
* Managed containerized services with Docker and systemd
* Configured GitLab, Mattermost, OpenProject, PostgreSQL, MongoDB, and Redis
* Built remote-access environments using Cloudflare and WireGuard
* Diagnosed DNS, TLS, SMTP, routing, VLAN, and reverse-proxy issues

</details>

<details>
<summary><b>Web and Community Services</b></summary>

<br>

* Developed Node.js and Express-based web services and Discord bots
* Built server-rendered applications with EJS, JavaScript, and CSS
* Operated community platforms backed by MongoDB, Redis, and Meilisearch, and a Discord bot backed by MariaDB
* Implemented authentication, search, backups, monitoring, and service migration
* Maintained long-running community-operated infrastructure

</details>

<img src="./assets/divider.svg" width="100%" alt="">

## Open Source

<div align="center">

<a href="https://github.com/Kuco-dev/tossinvest-api-mcp"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/cards/tossinvest-api-mcp-dark.svg"><img src="./assets/cards/tossinvest-api-mcp-light.svg" width="49%" alt="tossinvest-api-mcp: local MCP server for the Toss Securities Open API (TypeScript)"></picture></a> <a href="https://github.com/Kuco-dev/cpa-plugin-usage-statistics"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/cards/cpa-plugin-usage-statistics-dark.svg"><img src="./assets/cards/cpa-plugin-usage-statistics-light.svg" width="49%" alt="cpa-plugin-usage-statistics: CLIProxyAPI token usage and cost plugin (Go)"></picture></a>
<a href="https://github.com/Kuco-dev/cpa-plugin-api-key-policy"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/cards/cpa-plugin-api-key-policy-dark.svg"><img src="./assets/cards/cpa-plugin-api-key-policy-light.svg" width="49%" alt="cpa-plugin-api-key-policy: CLIProxyAPI per-key model access and quota plugin (Go)"></picture></a> <a href="https://github.com/Kuco-dev/supply-chain-db"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/cards/supply-chain-db-dark.svg"><img src="./assets/cards/supply-chain-db-light.svg" width="49%" alt="supply-chain-db: PyPI, npm and Maven metadata collector (TypeScript, work in progress)"></picture></a>
<a href="https://github.com/Kuco-dev/nclab_xlio"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/cards/nclab_xlio-dark.svg"><img src="./assets/cards/nclab_xlio-light.svg" width="49%" alt="nclab_xlio: XLIO and kTLS measurement servers (C)"></picture></a> <a href="https://github.com/Kuco-dev/discord-korweather-bot"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/cards/discord-korweather-bot-dark.svg"><img src="./assets/cards/discord-korweather-bot-light.svg" width="49%" alt="discord-korweather-bot: Korean weather Discord bot (JavaScript)"></picture></a>

</div>

<img src="./assets/divider.svg" width="100%" alt="">

## Tech Stack

| Area | Stack |
| :-- | :-- |
| **Languages** | <img src="https://skillicons.dev/icons?i=ts,js,py,go,kotlin,c,bash,html,css&perline=9" height="40" alt="TypeScript, JavaScript, Python, Go, Kotlin, C, Bash, HTML, CSS"> |
| **Backend & Web** | <img src="https://skillicons.dev/icons?i=nodejs,nestjs,express,nextjs,react,vite,electron&perline=7" height="40" alt="Node.js, NestJS, Express, Next.js, React, Vite, Electron"><br><img src="https://img.shields.io/badge/Fastify-000000?style=flat-square&logo=fastify&logoColor=white" alt="Fastify"> |
| **Infrastructure** | <img src="https://skillicons.dev/icons?i=linux,ubuntu,docker,nginx,cloudflare,gitlab,githubactions&perline=7" height="40" alt="Linux, Ubuntu, Docker, NGINX, Cloudflare, GitLab, GitHub Actions"><br><img src="https://img.shields.io/badge/Proxmox-E57000?style=flat-square&logo=proxmox&logoColor=white" alt="Proxmox"> <img src="https://img.shields.io/badge/WireGuard-88171A?style=flat-square&logo=wireguard&logoColor=white" alt="WireGuard"> |
| **Data & Search** | <img src="https://skillicons.dev/icons?i=postgres,redis,mongodb,sqlite,prisma&perline=7" height="40" alt="PostgreSQL, Redis, MongoDB, SQLite, Prisma"><br><img src="https://img.shields.io/badge/MariaDB-003545?style=flat-square&logo=mariadb&logoColor=white" alt="MariaDB"> <img src="https://img.shields.io/badge/Meilisearch-FF5CAA?style=flat-square&logo=meilisearch&logoColor=white" alt="Meilisearch"> <img src="https://img.shields.io/badge/Qdrant-DC244C?style=flat-square&logo=qdrant&logoColor=white" alt="Qdrant"> |
| **AI & GPU** | <img src="https://skillicons.dev/icons?i=pytorch" height="40" alt="PyTorch"><br><img src="https://img.shields.io/badge/NVIDIA-76B900?style=flat-square&logo=nvidia&logoColor=white" alt="NVIDIA"> <img src="https://img.shields.io/badge/vLLM-GPU%20Inference-4B8BBE?style=flat-square" alt="vLLM"> <img src="https://img.shields.io/badge/SGLang-LLM%20Serving-7C3AED?style=flat-square" alt="SGLang"> <img src="https://img.shields.io/badge/Ollama-000000?style=flat-square&logo=ollama&logoColor=white" alt="Ollama"> <img src="https://img.shields.io/badge/Hugging%20Face-FFD21E?style=flat-square&logo=huggingface&logoColor=black" alt="Hugging Face"> |
| **Networking** | <img src="https://img.shields.io/badge/OpenSSL-721412?style=flat-square&logo=openssl&logoColor=white" alt="OpenSSL"> <img src="https://img.shields.io/badge/kTLS-Kernel%20TLS-58A6FF?style=flat-square" alt="kTLS"> <img src="https://img.shields.io/badge/SmartNIC%20%2F%20DPU-ConnectX%20%C2%B7%20BlueField-76B900?style=flat-square" alt="SmartNIC and DPU: ConnectX, BlueField"> <img src="https://img.shields.io/badge/DOCA%20%C2%B7%20XLIO-Acceleration-76B900?style=flat-square" alt="DOCA and XLIO"> |
| **Testing** | <img src="https://skillicons.dev/icons?i=vitest,selenium" height="40" alt="Vitest, Selenium"><br><img src="https://img.shields.io/badge/Playwright-2EAD33?style=flat-square" alt="Playwright"> |

<img src="./assets/divider.svg" width="100%" alt="">

## Activity

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Kuco-dev/kuco-dev/output/snake-dark.svg">
  <img src="https://raw.githubusercontent.com/Kuco-dev/kuco-dev/output/snake-light.svg" width="100%" alt="A snake eating the contribution graph of @Kuco-dev">
</picture>

[![Tokscale Stats](https://tokscale.ai/api/embed/Kuco-dev/svg?view=3d&sort=cost)](https://tokscale.ai/u/Kuco-dev)

</div>

<img src="./assets/divider.svg" width="100%" alt="">

## Currently Exploring

```text
Local LLM Infrastructure
├── Multi-GPU inference
├── Reasoning model integration
├── OpenAI / Anthropic compatible gateways
├── AI coding agents and MCP servers
└── Usage and cost observability

High-performance Networking
├── Linux zero-copy
├── Kernel TLS
├── SmartNIC and DPU offloading
├── NGINX and OpenSSL optimization
├── 100 GbE performance analysis
└── 200 GbE performance analysis

Platform Engineering
├── Containerized self-hosting
├── Service monitoring
├── Secure remote access
├── Infrastructure automation
└── Reliable backup and recovery
```

<img src="./assets/footer.svg" width="100%" alt="Build. Measure. Optimize. Repeat.">
