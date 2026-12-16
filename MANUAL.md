# Manual — Tien's coding-agent skill setup

What you have, how to use it, and how to fix it when it breaks.
Each skill's own `SKILL.md` has the detail; this is the map.

---

## TL;DR — how to use it

**Just talk normally. There is nothing to run.**

Skills fire on their own from what you say. "Số liệu này sai" pulls in `metric-integrity`;
"ship it" pulls in `shipping-changes`; "sao lại lỗi" pulls in `investigating-bugs`. You
never have to remember a skill name.

Three things worth remembering, and only three:

| You want | Say / run |
| --- | --- |
| Update everything | "upgrade skills" — or `python3 ~/.conan-agent-skills/ref-skills/refsync.py upgrade` |
| New machine | `harness.py apply --target all --profile auto --with-mcp` |
| Audit SDLC của một repo cho agent | "audit our SDLC" / "cải tổ quy trình cho agent" (`agentic-sdlc-audit`, mặc định chỉ đọc) |
| Kiểm tra cấu trúc, budget & độ phình skill | `python3 ~/.conan-agent-skills/skill-miner/validate_skills.py` · `context_budget.py --report` · `ablation_eval.py audit-repo --root .` |
| Chấm kết quả thí nghiệm ablation | `python3 ~/.conan-agent-skills/skill-miner/ablation_eval.py score .agents/ablation.json` |
| Undo the whole setup | See §7 Rollback |

Everything below is reference. You do not need it day to day.

---

## 1. Prerequisites

On **this** machine: nothing. It is already set up.

On a **new** machine you need only:

| Need | Why | Check |
| --- | --- | --- |
| `git` | clone the skills repo | `git --version` |
| `python3` (3.9+) | every tool here is stdlib-only — no pip install, ever | `python3 --version` |
| at least one agent CLI (Claude Code, Codex, or agy) | the thing that loads skills | `claude --version` / `codex --version` / `agy --version` |

That is the whole hard requirement. Optional, per what you actually do: `node`/`pnpm`
(JS projects), `gh` (PRs), `rg` (fast search), `docker` (containerised stacks).

Full new-machine runbook: `coding-env-bootstrap/BOOTSTRAP.md` — point an agent at it and
it installs and verifies itself.

---

## 2. Directories and roles

| Directory | What it is | Who owns it |
| --- | --- | --- |
| `~/.conan-agent-skills` | **Source of truth.** Your skills, in git, pushed to GitHub | You |
| `~/.shared-ai-skills` | leftover tree from an older gstack install — **not active**; wraps read `.vendor/gstack/` instead | gstack's old installer |
| `~/.claude/skills` | **Claude, active.** Symlinks built from `loadout.txt` (`claude-dev`) | `refsync.py` |
| `~/.agents/skills` | **Codex, active** (its documented user scope). Repo-owned links curated; unrelated suites preserved | `refsync.py` + other installers |
| `~/.gemini/config/skills` | **Antigravity CLI (agy), active.** Its user-skill scope for global skills | `refsync.py` |
| `~/.agents/skills.retired` | Parked third-party skills — moved out, not deleted. Move a folder back to re-enable | You |

Ba profile, ba kích cỡ khác nhau — vì mỗi agent nhét description của **mọi** skill vào
system prompt và cắt theo một trần khác nhau:

| Agent | Profile | Bộ skill hiện tại | Trần |
| --- | --- | --- | --- |
| Claude | `claude-dev` | 40 entries: 39 first-party và React skill tùy chọn | 1% context window; skill ít dùng bị bỏ description trước. 11 skill chuyên biệt/gọi bằng tên để `name-only` (`skillOverrides`) |
| Codex | `codex-dev` | Cùng bộ 40 entries | `skills.max_context_tokens`: 2% window, tối đa 10,000 token; 8,000 ký tự chỉ khi không biết window |
| agy | `agy-dev` | Cùng bộ 40 entries | Kiểm tra catalog thực tế sau apply; số entry không chứng minh skill đã được load |

Cả hai agent **cắt description từ cuối trước khi bỏ skill**, nên mọi description mở đầu
bằng câu "Use when…" (`validate_skills.py` cảnh báo nếu không). `codex-dev` giờ có đủ bộ
first-party vì vẫn nằm dưới trần. Skill không nằm trong load-out vẫn dùng được: bảo nó đọc
`~/.conan-agent-skills/<tên>/SKILL.md` rồi làm theo. Load-out chỉ quản việc **tự động
fire**, không quản việc có sẵn hay không.

The point: **"installed" ≠ "active."** gstack's installer would write its whole suite; you run 41 (40 in `loadout.txt` +
`impeccable` from `keep.txt`). Inactive skills are invisible to the model; the wrappers
read the fetched upstream markdown in `.vendor/gstack/` by path.

For a production server, do not copy the 41-skill workstation set. Apply the self-contained
`core` profile to all targets (or `--target both` for Claude + Codex only):

```bash
python3 ~/.conan-agent-skills/coding-env-bootstrap/harness.py \
  apply --target all --profile core --with-mcp
```

Codex jobs use the installed bounded profile with `codex --profile production`.

`refsync.py loadout` and `refsync.py upgrade` use `auto` when one target is selected. On Claude, auto requires a detected real browser runtime and a complete workstation dependency tree; otherwise it selects the headless `core` profile and reports what it skipped. `CONAN_AGENT_HEADLESS=1` or `CONAN_AGENT_BROWSER=0` forces `core`; `CONAN_AGENT_BROWSER=1` is an explicit opt-in for a supported remote browser session. An explicit `--profile claude-dev` or `codex-dev` remains strict and fails on missing entries.

**Why bother:** every active skill's description competes for attention when the model
picks which one to fire. Đo 2026-09-05: gstack's installer đã ghi đè load-out và đẩy
`~/.claude/skills` lên **101 skills / 47,035 ký tự (~11.8k token mỗi session)**. Áp lại
load-out đưa về **50 / 25,733 (~6.4k token)**. Đây là bài toán độ chính xác, không phải
dung lượng đĩa — và trên Codex nó còn là bài toán bị cắt cụt.

---

## 3. What you have (40 active on Claude + impeccable)

### Yours — correctness checks
| Skill | Fires when |
| --- | --- |
| `metric-integrity` | Any displayed number: dashboard, KPI, report, chart |
| `backtest-integrity` | Trading research, backtests, Sharpe ratios |
| `anti-slop-review` | Content, courses, docs — fact-check and de-slop |
| `secure-code-audit` | Security pass before going public or shipping |
| `web-perf-audit` | Slow page, Core Web Vitals, compression (`br`/`zstd`), caching, Early Hints, font/CSS/RSC waterfalls (works with or without CDN) |
| `a11y-audit` | Is this UI actually WCAG-correct |
| `bug-class-audits` | Lỗi lặp lại theo class → chặn ở tầng mạnh nhất trong scope: API/type trước, mở rộng check/CI sẵn có tiếp theo, viết script audit khi cần, chỉ ghi prose rule cho phần cần phán đoán |
| `agentic-sdlc-audit` | On-demand: audit/cải tổ SDLC của một repo cho coding agent (anti-pattern, runtime verification, selective property testing, ablation rule, feedback loop); mặc định chỉ đọc |
| `tenant-scope-integrity` | Multi-tenant/brand/org: scope phải là điều kiện của MỌI write, key upsert phải có scope, picker phải nhớ lựa chọn |

### Yours — how work gets done
| Skill | Fires when |
| --- | --- |
| `senior-operator` | Hard or ambiguous task. Read **before** acting |
| `agent-orchestration` | Lead của harness đang chạy lập kế hoạch, phân việc độc lập cho worker, kiểm tra evidence và chịu trách nhiệm chất lượng cuối cùng |
| `investigating-bugs` | Something is broken — reproduce before editing |
| `effective-development` | Chốt domain-matched proof trước khi sửa (`VERIFICATION-EVIDENCE.md`: UI/analytics/API/stateful/distributed; cold-start + known-failure cho harness mới; selective property/formal); affected checks per batch, widening, reuse evidence; "đừng chạy full test", "test cái liên quan thôi" |
| `shipping-changes` | Commit + push (repository branch/review policy, your identity, hooks must pass) |
| `web-platform-baseline` | Code đằng sau UI web (form, input, focus, dialog, touch, motion, loading, theme): luật nền tảng web dùng chung; "chuẩn web", "modern web guidance", retrofit codebase |
| `verify` | Trước khi commit: chạy gate của repo với exit code, kiểm tra residue, replay flow và xác nhận có đủ domain proof; chặn commit nếu thiếu hoặc fail |
| `browsing-web` | Anything involving a browser |
| `web-qa` | Test a running web app (reports by default; fixes only if you ask) |
| `design-qa` | "Nhìn xấu / không hài hoà / nhìn như lỗi / rớt hàng" — chấm rubric có đếm số trên screenshot, cả 2 theme + 390px |
| `frontend-design` | Mọi thay đổi UI nhìn thấy được, kể cả sửa nhỏ ở top bar/menu/icon: vòng ground → plan → build → shot → critique → iterate |
| `resilient-data-harvest` | Scraping, backfills, system-to-system migration — và sync lần sau không được đè lên sửa tay |
| `autonomous-loops` | "Treo lịch", "chạy mỗi đêm", cron, routine: loop phải có trigger, prompt file, gate, stop condition |
| `dev-env-lifecycle` | Bật/tắt dev stack: `down` phải dọn HẾT, không để rác, hỏi trước khi xoá |
| `remote-host-access` | "Mở port rồi mà vẫn không connect" — thang bậc từ DNS → firewall nào đang cầm trịch → bind address; + session agent bền trên server |
| `reference-parity` | Làm lại cho giống một artifact có sẵn — liệt kê đủ tab/state/content trước, checklist parity là định nghĩa của "xong" |

### Yours — building things
| Skill | Fires when |
| --- | --- |
| `brainstorming` | Start dự án / feature mới, "phản biện" plan, research idea: forcing questions, lenses, research có nguồn + evidence against, 2–3 approach, rồi ra spec pack (brief, PRD, architecture, ADR, roadmap, AGENTS.md seed) |
| `interactive-course-builder` | HTML courses |
| `mobile-app-playbook` | Mobile app/game, build through store (để `name-only` trên Claude) |
| `appstore-review-guard` | Before any store submission |
| `store-screenshots` | Store marketing screenshots and preview videos |
| `admin-crud-standards` | Admin / list / CRUD / upload screens |
| `demo-data-craft` | Demo and seed data |
| `docs-sync` | Bringing docs back in line with what shipped |
| `ai-film-production` | Làm phim AI có thoại, sửa khớp miệng (`lay back the locked voice`), review bản dựng cuối với Seedance, Flow và Omni (để `name-only` trên Claude) |
| `product-demo-video` | Quay/dựng video demo sản phẩm, walkthrough, hackathon/launch video (FFmpeg hoặc Remotion) khớp từng beat theo voiceover + QC từng frame (để `name-only` trên Claude) |

### Yours — infrastructure
| Skill | Fires when |
| --- | --- |
| `skill-miner` | Quét lịch sử Claude Code, Codex và agy khi được phép; đề xuất add/consolidate/simplify/retire/promote-local và chấm controlled ablation (`ablation_eval.py`), tách biệt discovery / trigger / task performance. |
| `ref-skills` | **Upgrade everything** (§5) |
| `coding-env-bootstrap` | Set up a new or production machine |
| `agent-session-backup` | Back up / restore session history |

### Third-party (reviewed 2026-11-05)
| Tool | Kind | Use when |
| --- | --- | --- |
| `vercel-react-best-practices` | skill, `~/.shared-ai-skills/` (vercel-labs/agent-skills @1a2c79d, pin in `SOURCE.txt`) | Viết/review component, data fetching, bundle React/Next.js; `web-perf-audit` đo kết quả |
| `context7` | MCP (`harness.py --with-mcp`) | Cần docs hiện hành của một thư viện thay vì trí nhớ của model |
| OpenAI docs | MCP cho Codex (`harness.py --with-mcp`) | Tra API/model OpenAI |

16 tên third-party cũ đã gỡ khỏi `loadout.txt` (lý do ghi ở cuối file đó). Máy mới:
copy lại theo `SOURCE.txt`, rồi `refsync.py loadout --apply`.

**Design stack** (2026-12-07): mọi thay đổi UI người dùng nhìn thấy đi qua một cửa là
`frontend-design` (conan): grounding vào DESIGN.md và token → plan → build → screenshot
1440/390 light+dark → một reader khác chấm theo rubric + DOM probe của `design-qa` → sửa → báo cáo
before/after. `impeccable` (upstream 4.13.x, trong `keep.txt`) được gọi theo tên lệnh từ vòng đó
(`critique`, `polish`, `layout`, `typeset`, `clarify`, `adapt`, `harden`, `live`, `generate`, `document`);
hook detector của nó chỉ quét source. Taste gate T1-T9 (taste-skill 2.5.1, vendored trong
`frontend-design/upstream/`) chỉ chạy khi thiết kế mới/redesign, review UI, hoặc khi được yêu cầu. Với dự án greenfield chưa có `DESIGN.md`, có thể tra palette/font/style một lần qua `nextlevelbuilder/ui-ux-pro-max-skill` rồi khoá vào `DESIGN.md` (không bật song song với `frontend-design`). Plugin `frontend-design` của
Anthropic chỉ cho gu trang marketing. Bản `~/.shared-ai-skills/frontend-design` đã gỡ từ 2026-09-05.

---

## 4. The quality bar (always on)

`~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md` and `~/.gemini/AGENTS.md` hold a managed **Quality bar** block that applies to every request, even
a throwaway one: consider more than one approach → pick the best solution, not the first
one that works → verify against reality instead of memory → test and review before
reporting → report honestly, including what was skipped.

This is deliberately **not** a skill. A skill has to be triggered, so it would stay silent
exactly when you are chatting casually — which is when you said you most want it applied.

**Model policy:** lead slot thuộc về harness đang chạy — session cha đang chạy chính là
lead, bất kể model nào. Lead chịu trách nhiệm chất lượng cuối cùng; worker làm phần
việc đã có tiêu chí và không bao giờ tự accept. Không thay lead giữa các harness: nếu không gọi được lead của harness hiện tại,
báo final review là pending thay vì tự duyệt. Việc nhỏ hoặc tuần tự lead làm trực tiếp.
Bảng model ID, giá, ngày retirement và harness mechanics chỉ nằm ở một chỗ:
[routing](agent-orchestration/sections/routing.md).
Kết quả rà soát mới nhất (2026-11-24, 35 skills): [SKILL-AUDIT.md](SKILL-AUDIT.md).

---

## 5. Upgrading — one command

```bash
python3 ~/.conan-agent-skills/ref-skills/refsync.py upgrade
```

Or just say **"upgrade skills"**.

It runs in order: fast-forward this repo (skips a dirty tree) → fetch the gstack
markdown the wrappers read (`.vendor/gstack/`, not a gstack install) and update
impeccable when the selected profile needs it → check each wrapper's upstream for
drift → merge forks / flag wraps for review → run the validator → **re-apply the
load-out**. Default target is every agent; default profile is `auto`.

On a production box, pin the headless set: `harness.py apply --target all --profile core`.

> **Do not run `/gstack-upgrade` or gstack `./setup`.** They write the whole gstack suite into
> `~/.claude/skills`. This repo fetches only the markdown the wrappers need. If you
> already ran one by hand: `python3 refsync.py loadout --apply`.

Other commands:

```bash
refsync.py status                  # what drifted + load-out diff; changes nothing
refsync.py status --all-upstreams  # + check vendored SOURCE.txt (taste-skill) & npx (impeccable)
refsync.py status --drift-only     # CI-safe (used weekly by .github/workflows/upstream-drift.yml)
refsync.py loadout                 # dry-run the auto-selected load-out diff
refsync.py loadout --apply         # apply the auto-selected load-out; explicit profiles stay strict
refsync.py loadout --target codex --profile codex-dev --apply  # explicit workstation profile
refsync.py rescue                  # list skills that exist ONLY on this machine
refsync.py rescue --out ~/Backups  # tarball them (skips node_modules etc.)

python3 skill-miner/validate_skills.py ~/.claude/skills          # or ~/.agents/skills, ~/.gemini/config/skills
```

**Chống lạc hậu định kỳ:** `.github/workflows/upstream-drift.yml` chạy read-only mỗi sáng Thứ Hai (09:00 ICT) qua `refsync.py status --drift-only` — fail và gửi thông báo ngay khi `gstack`, Chrome/Vercel baseline, `taste-skill` hoặc `impeccable` có bản mới (không auto-merge prompt từ upstream chưa review). Khi nhận cảnh báo, chạy `refsync.py upgrade` trên máy để review diff và nâng pin.

---

## 6. Adding, evolving or retiring a skill

**Tiến hóa dựa trên bằng chứng (`skill-miner`):** nói "scan my history for skills" hoặc
chạy `ablation_eval.py`. Đánh giá đủ 5 hướng thay vì chỉ thêm skill mới (chi tiết tại
`skill-miner/EVOLUTION-AND-ABLATION.md`):

1. **Add** — thêm quy trình còn thiếu (ưu tiên thêm mục vào skill cũ; skill mới phải qua
   4 tiêu chí: lặp lại ở ≥ 2 dự án độc lập, tổng quát được, có bước thực thi, chưa bị trùng).
2. **Consolidate** — gộp hướng dẫn trùng/xung đột về một nguồn duy nhất.
3. **Simplify** — tách nội dung dài khỏi `SKILL.md` vào file on-demand (`sections/`) để
   giảm eager context.
4. **Retire** — chỉ gỡ rule/skill lỗi thời sau khi controlled ablation trên ≥ 2 task độc
   lập và ≥ 3 cặp chạy chứng minh không gây regression (`ablation_eval.py score`).
5. **Promote-local** — đẩy luật đặc thù của một repo từ prose lên API/type/linter/CI ngay
   trong repo đó (`bug-class-audits`), không nhét vào global skill.

Tách biệt 3 tầng kiểm chứng: **Discovery** (`validate_skills.py`, `context_budget.py`) ≠
**Trigger accuracy** (`trigger_eval.py`) ≠ **Task performance** (paired ablation). Không
xóa rule có ích từ 1 thử nghiệm, không claim cải thiện khi chưa đo, không tự sửa shared
skill từ lịch sử của 1 dự án.

**A skill based on someone else's:** read `ref-skills/SKILL.md`.
- Upstream is large or binary-backed (all of gstack) → **wrap**: write ~50 lines of your
  own and point at the original by path. Never copy it.
- Upstream is small, pure prose, and you want to change its *content* → **fork**: vendor
  it as a merge base and 3-way merge on upgrade.

**Sau mỗi lần sửa skill, luôn chạy:**
```bash
python3 ~/.conan-agent-skills/coding-env-bootstrap/project_rules.py check --root ~/.conan-agent-skills
python3 ~/.conan-agent-skills/skill-miner/validate_skills.py
python3 ~/.conan-agent-skills/skill-miner/context_budget.py --no-ratchet
python3 ~/.conan-agent-skills/skill-miner/ablation_eval.py audit-repo --root ~/.conan-agent-skills
```
Nếu sửa frontmatter `description`, chạy thêm `skill-miner/trigger_eval.py` trên isolated
fixture cho từng harness đang dùng (recall ≥ 85%, negatives sạch). Lỗi validator sẽ làm
skill **tàng hình trong im lặng** — không báo lỗi khi chạy session.

---

## 7. Rollback

| Problem | Fix |
| --- | --- |
| Load-out wrong / a skill vanished | `python3 ~/.conan-agent-skills/ref-skills/refsync.py loadout --apply` |
| Undo the whole load-out change | `mv ~/.claude/skills ~/.claude/skills.pre-rollback && mv ~/.claude/skills.symlink-backup-2026-07-25 ~/.claude/skills` — reverts to the 2026-07-25 gstack-owned layout and drops everything since; prefer `loadout --apply` |
| A wrapper's upstream file is missing | `python3 ~/.conan-agent-skills/ref-skills/refsync.py ensure` — fetches into `.vendor/` |
| Claude Code settings broken | newest `~/.claude/settings.json.bak-<stamp>` written by `harness.py apply` (the 2026-07-25 backup still holds plaintext tokens, see §8) |
| Codex broken | `~/.codex/config.toml.bak-20260725` |
| A skill won't fire | Run `validate_skills.py` first |

---

## 8. Still open

- **Rotate the provider API tokens.** They sat in plaintext in `settings.json`; they are
  now in `~/.config/agent-keys.env` (chmod 600), but the old value may have been copied
  elsewhere. `~/.claude/settings.json.bak-20260725` still contains them — delete it once
  you are happy.
- **`~/.shared-ai-skills` has no git remote.** 16 skills exist only there — 428 KB of real
  content once vendored dependencies are excluded, including local fixes made on
  2026-07-25 to `interview-spec`, `spec-task-breakdown`, `frontend-responsive-ui` and
  `excalidraw-diagram-skill`. Run `refsync.py rescue --out <somewhere off this machine>`.
  Vendoring them into this repo instead would make them git-backed automatically, but
  this repo is public — that is a licensing call, not a technical one.
- **Orphan third-party skills in `~/.shared-ai-skills` still have no installer.** A fresh
  machine skips them instead of aborting; they come back only if you copy them or add
  an upstream entry in `ref-skills/upstreams.ini`.
