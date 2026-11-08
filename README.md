<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/kicode01/kicode01/main/assets/sys-hero-dark-static.svg?v=pixel8" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/kicode01/kicode01/main/assets/sys-hero-light-static.svg?v=pixel8" />
  <img src="https://raw.githubusercontent.com/kicode01/kicode01/main/assets/sys-hero-dark-static.svg?v=pixel8" width="100%" alt="kicode01's pixel studio" />
</picture>

<sub>The monitor scrolls my latest commits; the shelf holds a book for each language I write.</sub>

<p>
  <a href="https://kicode01.github.io/">Portfolio</a> &nbsp;·&nbsp;
  <a href="https://github.com/kicode01?tab=repositories">GitHub</a> &nbsp;·&nbsp;
  <a href="https://github.com/kicode01/kicode01/issues/new?title=Hi%20Kian">Contact</a>
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/kicode01/kicode01/main/assets/sys-hud-dark-static.svg?v=pixel8" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/kicode01/kicode01/main/assets/sys-hud-light-static.svg?v=pixel8" />
  <img src="https://raw.githubusercontent.com/kicode01/kicode01/main/assets/sys-hud-dark-static.svg?v=pixel8" width="100%" alt="Contributions, public repositories, stars and best streak" />
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/kicode01/kicode01/main/assets/sys-header-dark-static.svg?v=pixel8" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/kicode01/kicode01/main/assets/sys-header-light-static.svg?v=pixel8" />
  <img src="https://raw.githubusercontent.com/kicode01/kicode01/main/assets/sys-header-dark-static.svg?v=pixel8" width="100%" alt="Projects" />
</picture>

<p align="center">
  <a href="https://github.com/kicode01/blackmamba-lang" title="Black Mamba v2.1 — Python syntax compiled to native x86-64, WASM &amp; WebGPU (26.1x faster than CPython 3.14)"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/kicode01/kicode01/main/assets/card-mamba-dark-static.svg?v=pixel8" /><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/kicode01/kicode01/main/assets/card-mamba-light-static.svg?v=pixel8" /><img src="https://raw.githubusercontent.com/kicode01/kicode01/main/assets/card-mamba-dark-static.svg?v=pixel8" width="49%" alt="blackmamba-lang" /></picture></a>&nbsp;<a href="https://shim-hq.vercel.app" title="Shim — Cryptographic credential platform with QR verification, attendee wallets &amp; font-metric kerning"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/kicode01/kicode01/main/assets/card-shim-dark-static.svg?v=pixel8" /><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/kicode01/kicode01/main/assets/card-shim-light-static.svg?v=pixel8" /><img src="https://raw.githubusercontent.com/kicode01/kicode01/main/assets/card-shim-dark-static.svg?v=pixel8" width="49%" alt="shim-platform" /></picture></a>
</p>

<p align="center">
  <a href="https://typenscrape.web.app/" title="TypenScrape — Offline-first recipe PWA with Groq to Gemini failover &amp; 16-chunk IndexedDB"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/kicode01/kicode01/main/assets/card-typenscrape-dark-static.svg?v=pixel8" /><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/kicode01/kicode01/main/assets/card-typenscrape-light-static.svg?v=pixel8" /><img src="https://raw.githubusercontent.com/kicode01/kicode01/main/assets/card-typenscrape-dark-static.svg?v=pixel8" width="49%" alt="typenscrape" /></picture></a>&nbsp;<a href="https://meemomini.web.app/" title="meemomini — Browser photo booth with on-device MediaPipe WASM segmentation (~18 ms/frame)"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/kicode01/kicode01/main/assets/card-meemomini-dark-static.svg?v=pixel8" /><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/kicode01/kicode01/main/assets/card-meemomini-light-static.svg?v=pixel8" /><img src="https://raw.githubusercontent.com/kicode01/kicode01/main/assets/card-meemomini-dark-static.svg?v=pixel8" width="49%" alt="meemomini" /></picture></a>
</p>

<details>
<summary><b>More repositories &amp; architecture notes</b> <sub>(Black Mamba v2.1, AI Agent Verification Suite, nanobit, toccata-os, VoltSense, klyph-txt)</sub></summary>
<br>

#### Compilers & Native Runtimes
- **[Black Mamba `v2.1`](https://github.com/kicode01/blackmamba-lang)** — Python's syntax with C's execution model (`26.1×` faster than CPython 3.14). Includes an in-browser WASM compiler, Jupyter kernel, WebGPU/SPIR-V backend, `0.4 ms` serverless deploy, dynamic C3 diamond MRO (`0.42 ms`), Hindley-Milner static type inference, LLVM 18 tail-call collapse (`5M -> 0` frames), direct `mmap` x86-64 JIT, and zero-dependency PE32+ / ELF64 / `1.7 KB` WASM linkers.

#### AI Agent Tooling, Verification & Distillation
- **[llm-distiller](https://github.com/kicode01/llm-distiller)** — Cognitive-to-deterministic compiler turning repetitive LLM prompts into sub-millisecond deterministic code.
- **[agent-immune-system](https://github.com/kicode01/agent-immune-system)** — Evolutionary genetic jailbreak fuzzer and AST tool-execution firewall for autonomous AI agents.
- **[spec-weaver](https://github.com/kicode01/spec-weaver)** — Mathematical state-space model checker and formal invariant proof engine for AI agents.
- **[data-time-machine](https://github.com/kicode01/data-time-machine)** — Zero-downtime database migration and cryptographic Merkle-tree parity engine for AI agents.
- **[code-archeologist](https://github.com/kicode01/code-archeologist)** — Legacy decompilation, memory-safe WebAssembly sandboxer, and differential mutation fuzzer.
- **[code-dissolver](https://github.com/kicode01/code-dissolver)** — AST static call-graph reachability and empirical production-telemetry tree-shaker for AI agents.

#### Web Systems, On-Device Vision & GPU Graphics
- **[Shim (`shim-platform`)](https://github.com/kicode01/shim-platform)** ([live app ↗](https://shim-hq.vercel.app)) — Cryptographic credential platform with instant QR verification, drag-and-drop font-metric kerning layout, audit logging, and attendee wallets in Next.js 16 & Prisma.
- **[TypenScrape](https://github.com/kicode01/typenscrape)** ([live app ↗](https://typenscrape.web.app/)) — Offline-first recipe PWA. Routes generation to Groq (Llama 3, `~420 ms`) with automatic Gemini failover and streams its catalog in 16 sequential chunks into IndexedDB.
- **[meemomini](https://github.com/kicode01/meemomini)** ([live app ↗](https://meemomini.web.app/)) — Browser photo booth running MediaPipe's `ImageSegmenter` in client-side WebAssembly (`~18 ms/frame`, zero server uploads) with AR filters, GIF/MP4 export, and QR sharing.
- **[nanobit](https://github.com/kicode01/nanobit)** ([live app ↗](https://nanobit.vercel.app)) — Interactive 3D particle dust & optical depth gallery powered by WebGL2, GPGPU, and monocular depth AI (*Depth Anything*).
- **[toccata-os](https://github.com/kicode01/toccata-os)** ([live app ↗](https://toccataos.vercel.app)) — Browser-based operating system environment *(in active development)*.
- **[VoltSense (`voltsense-iot`)](https://github.com/kicode01/voltsense-iot)** ([live app ↗](https://voltsense-iot.vercel.app)) — ESP32 occupancy-driven electrical load monitor and cloud relay console with server-isolated push credentials.
- **[klyph-txt](https://github.com/kicode01/klyph-txt)** — Text-engineering suite built around a closed-loop beam-search scorer over dependency-tree restructuring, 50,000+ LanguageTool/SymSpell rules, and WordNet 3.1 synonym ranking.

</details>

<details>
<summary><b>Compiler benchmarks &amp; activity charts</b> <sub>(Black Mamba v2.1 JIT vs. CPython 3.14 &amp; 12-month commit log)</sub></summary>
<br>
<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/kicode01/kicode01/main/assets/sys-benchmark-dark-static.svg?v=pixel8" /><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/kicode01/kicode01/main/assets/sys-benchmark-light-static.svg?v=pixel8" /><img src="https://raw.githubusercontent.com/kicode01/kicode01/main/assets/sys-benchmark-dark-static.svg?v=pixel8" width="100%" alt="Benchmark suite comparing Black Mamba JIT against CPython 3.14" /></picture>
</p>
<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/kicode01/kicode01/main/assets/sys-topology-dark-static.svg?v=pixel8" /><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/kicode01/kicode01/main/assets/sys-topology-light-static.svg?v=pixel8" /><img src="https://raw.githubusercontent.com/kicode01/kicode01/main/assets/sys-topology-dark-static.svg?v=pixel8" width="100%" alt="Black Mamba 5-stage compilation pipeline" /></picture>
</p>
<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/kicode01/kicode01/main/assets/sys-pulse-dark-static.svg?v=pixel8" /><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/kicode01/kicode01/main/assets/sys-pulse-light-static.svg?v=pixel8" /><img src="https://raw.githubusercontent.com/kicode01/kicode01/main/assets/sys-pulse-dark-static.svg?v=pixel8" width="100%" alt="12-month contribution distribution" /></picture>
</p>

<!-- signal:start -->
**353 of 632** contributions landed in October alone.
<!-- signal:end -->

Filter repositories by language:
<!-- langs:start -->
[`Python`](https://github.com/kicode01?tab=repositories&q=language%3APython) 11 &nbsp;·&nbsp; [`TypeScript`](https://github.com/kicode01?tab=repositories&q=language%3ATypeScript) 5 &nbsp;·&nbsp; [`HTML`](https://github.com/kicode01?tab=repositories&q=language%3AHTML) 4 &nbsp;·&nbsp; [`JavaScript`](https://github.com/kicode01?tab=repositories&q=language%3AJavaScript) 2 &nbsp;·&nbsp; [`CSS`](https://github.com/kicode01?tab=repositories&q=language%3ACSS) 1 &nbsp;·&nbsp; [`Jupyter Notebook`](https://github.com/kicode01?tab=repositories&q=language%3AJupyter%20Notebook) 1
<!-- langs:end -->

<!-- pulse:start -->
```
blackmamba-lang      2195fbe  2026-11-08  feat(web): add full-stack reactive web framework mamba.web, bmb web CLI, and live cloud telemetry dashboard
blackmamba-lang      60b23d9  2026-11-08  fix(inquisitor): add cp1252-safe print in terminal interview mode
nanobit              f03a79b  2026-11-07  test(audit): optimize screenshot compositor fallback timeout to prevent stalls
nanobit              2420034  2026-11-07  fix(substrate): synchronize ink class state on plate toggle for instant visual response
shim-platform        f5593ac  2026-11-07  feat(validate): add live camera scanner & photo capture alongside image/PDF upload
shim-platform        146a122  2026-11-07  fix(ui): prevent Status column and Issue Now button from wrapping/clipping in EventDetailsClient
typenscrape          4c6dbce  2026-11-07  fix(ci): support process.env for CI runners and gracefully handle missing .env
code-dissolver       3ca4e68  2026-11-03  feat: add automated AST stale feature flag inliner and branch pruner
```
<!-- pulse:end -->
</details>
