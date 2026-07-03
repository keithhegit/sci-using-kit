# sci-using-kit

[![Skills](https://img.shields.io/badge/Codex-Skills-blue)](#skills-library)
[![SCI Writing](https://img.shields.io/badge/SCI-Evidence--Bounded-green)](#methodology-core)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

An evidence-bounded SCI manuscript workflow skill family for Codex.

`sci-using-kit` gives research-writing agents a superpowers-style entry point and a set of branch skills for literature vetting, paper revision, evidence-to-discussion writing, comparative positioning, reviewer preflight, LaTeX editing, and submission packaging.

The goal is not to auto-generate a paper. The goal is to keep claims, citations, experiments, and manuscript prose aligned.

## Why This Exists

Scientific writing agents often fail in predictable ways:

- They let literature-search context pollute the main writing context.
- They turn weak evidence into strong claims.
- They compare against prior work with incompatible tasks, hardware, datasets, or metrics.
- They polish prose by deleting necessary caveats.
- They publish source packages with private paths or local-only assumptions.

This kit gives agents a structured path:

```text
sci-using-kit
  -> classify project phase
  -> emit Routing Decision
  -> choose a branch skill
  -> preserve prompt kernels
  -> report evidence, risks, and verification
```

## Installation

### Windows PowerShell

```powershell
git clone https://github.com/keithhegit/sci-using-kit.git
cd sci-using-kit
.\scripts\install.ps1
```

### macOS / Linux

```bash
git clone https://github.com/keithhegit/sci-using-kit.git
cd sci-using-kit
bash scripts/install.sh
```

By default, the scripts copy all folders under `skills/` into:

- Windows: `%USERPROFILE%\.codex\skills`
- macOS/Linux: `$HOME/.codex/skills`

You can also copy the skill folders manually.

## Starting Workflow

In a new Codex thread, start with:

```text
Use $sci-using-kit for this SCI manuscript task.
```

The entry skill should produce:

```markdown
**Routing Decision**
- Project phase:
- Task type:
- Primary branch skill:
- Additional gate skills:
- Evidence bundle to read:
- Output expected:
```

Project phases:

- `kickoff`
- `drafting`
- `revision`
- `arXiv preflight`
- `SCI Track B`
- `repo release`

## Skills Library

| Skill | Use when |
|---|---|
| `sci-using-kit` | Starting or resuming any SCI paper task. |
| `sci-issue-intake` | A request, reviewer comment, or advisor note is vague or multi-step. |
| `sci-literature-vetting` | Adding, checking, or repairing citations and related work. |
| `literature-review-search` | Searching and organizing references into citation-safe literature tables. |
| `sci-paper-revision` | Rewriting or polishing manuscript prose without strengthening claims. |
| `sci-evidence-discussion` | Turning tables, logs, figures, HIL/simulation outputs, or measurements into results/discussion text. |
| `sci-comparative-positioning` | Claiming novelty, speedup, efficiency, improvement, or value over prior work. |
| `sci-reviewer-preflight` | Auditing a manuscript before arXiv, advisor review, or SCI submission. |
| `sci-latex-editing` | Editing live LaTeX sources, Overleaf exports, figures, citations, labels, or appendix files. |
| `sci-submission-preflight` | Preparing arXiv, journal, conference, source zip, metadata, or public-release packages. |

## Methodology Core

This kit uses a superpowers-style shell with an SCI evidence-writing soul.

It preserves these prompt kernels:

- **State recovery:** important claims, evidence, decisions, and open questions should survive across sessions.
- **Literature isolation:** literature-heavy work should produce compressed matrices, not pollute the main writing context.
- **Claim/evidence discipline:** do not fill evidence gaps with confident prose.
- **Evidence-to-discussion separation:** distinguish observation, interpretation, scope, limitation, and next evidence.
- **Comparative legitimacy:** no "better/faster/improved" claim unless task, data, hardware, metric, and evidence level are comparable.
- **Reviewer perspective:** find the objection before the reviewer does.
- **LaTeX safety:** make section-scoped edits and avoid changing structure and scientific content in the same pass.

The full prompt-kernel reference lives at:

```text
skills/sci-using-kit/references/prompt-kernels.cn.md
```

## Repository Layout

```text
sci-using-kit/
  README.md
  LICENSE
  .gitignore
  skills/
    sci-using-kit/
    sci-issue-intake/
    sci-literature-vetting/
    literature-review-search/
    sci-paper-revision/
    sci-evidence-discussion/
    sci-comparative-positioning/
    sci-reviewer-preflight/
    sci-latex-editing/
    sci-submission-preflight/
  scripts/
    install.ps1
    install.sh
    validate_skills.py
  .github/workflows/
    validate.yml
```

## Validation

```bash
python scripts/validate_skills.py
```

On Windows PowerShell:

```powershell
$env:PYTHONUTF8='1'
python scripts\validate_skills.py
```

## Important Boundary

This repository intentionally does not include:

- private manuscripts
- local research logs
- unpublished project data
- local Windows paths
- paper-specific drafts
- workflow audit reports

Only reusable skill folders and public helper scripts belong here.

## License

MIT License. See [LICENSE](LICENSE).

---

## 中文说明

`sci-using-kit` 是一套面向 Codex 的 SCI 论文写作 skill family。

它参考了 `superpowers` 的入口/分支组织方式，但核心目标是 SCI 论文写作中的证据约束、文献隔离、claim/evidence 对齐、审稿预检和投稿安全。

它不负责自动生成整篇论文，而是帮助 agent 在写作、修订、引用、实验讨论和投稿前检查时不越过证据边界。

推荐入口：

```text
Use $sci-using-kit for this SCI manuscript task.
```

核心原则：

- 文献检索和主写作上下文分离。
- 所有重要 claim 必须能回到 evidence。
- 没有验证的引用不能写进正文。
- 不可比较的 prior work 不能写成直接提升。
- HIL、simulation、field validation、RF validation 等证据等级必须区分。
- LaTeX 修改要尽量局部、可编译、可追踪。
