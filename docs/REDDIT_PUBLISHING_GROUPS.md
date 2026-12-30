# Reddit Publishing Groups & Live Rule Matrix

> **Verified Live on `reddit.com`:** `2026-12-30` (via authenticated `/r/<sub>/about.json` and `/r/<sub>/about/rules.json`).
> Always re-check `/r/<sub>/submit/` before posting in case moderator rules or flairs change.

---

## 1. Approved Primary Targets (Core `security_articles` Rotation)

| Subreddit | Members | Inline Images | Flair Required | Key Posting & Self-Promotion Rules | Best-Fit `security_articles` Topics |
| :--- | :---: | :---: | :---: | :--- | :--- |
| **[`r/mcp`](https://www.reddit.com/r/mcp/)** | `138,424` | Yes | Optional (`showcase` required for own work) | **1)** No waitlists (launched tools only); **2)** No AI-generated slop; **3)** No astroturfing (disclose authorship); **4)** Use **`showcase`** flair (under *View all*) when sharing your own MCP work. | `N03` (batch quarantine), `N05` (tool collisions), `N10` (seeded MCP fuzzing), `N11` (live proxy CVE/`MAL-*` blocking) |
| **[`r/devops`](https://www.reddit.com/r/devops/)** | `528,106` | Yes | Yes | Top personal affiliation disclaimer required; posts must be self-contained (do not funnel traffic to external blogs); pure tool promos go in weekly self-promo thread. | `N02` (Cosign + `O_NOFOLLOW`), `N06` (CST patching + CI doc parity), `N09` (pure-stdlib LSP) |
| **[`r/cybersecurity`](https://www.reddit.com/r/cybersecurity/)** | `1,633,893` | No | Yes (`Corporate Blog` if promo) | Strictly `< 10%` self-promo and `<= 1x/week` per promoted entity; problem-first SecOps framing; link screenshots via GitHub `blob/main/...`. | `#01` (shadow MCP fleet audit), `N01` (localhost bridge hardening), `N07` (KEV + EPSS + `MAL-*`), `N08` (safe install recipes) |

---

## 2. MCP Directory & Ecosystem Communities

| Subreddit | Members | Key Rules & Restrictions | Best-Fit Topics |
| :--- | :---: | :--- | :--- |
| **[`r/MCPservers`](https://www.reddit.com/r/MCPservers/)** | `33,174` | MCP-only links, flairs required, self-promotion rules apply. | Releasing/cataloging `mcp-fingerprints` / `mcp-vulnerabilities` server tools (`#01`, `N08`). |
| **[`r/modelcontextprotocol`](https://www.reddit.com/r/modelcontextprotocol/)** | `25,845` | No custom subreddit rules listed (follow Reddit Content Policy). | General MCP protocol & security discussions. |

---

## 3. AI Coding Assistants & IDE Config Communities

| Subreddit | Members | Key Rules & Restrictions | Best-Fit Topics |
| :--- | :---: | :--- | :--- |
| **[`r/ClaudeAI`](https://www.reddit.com/r/ClaudeAI/)** | `1,440,033` | Must be relevant to Claude / Claude Code; showcases encouraged **only** if built specifically for/with Claude and educational; flair required; bug/limit complaints go in megathreads. | Shadow MCP across `~/.claude.json` & Claude Desktop (`#01`), config normalization (`N06`), LSP diagnostics (`N09`) framed for Claude users. |
| **[`r/ClaudeCode`](https://www.reddit.com/r/ClaudeCode/)** | `568,741` | Must be about Claude Code; simple project shares go in **weekly showcase thread**; standalone *Built with Claude Code* posts require deep implementation detail & lessons learned. | Claude Code MCP config security, LSP linting (`N09`), and hook/CLI guardrails (`#01`, `N06`). |
| **[`r/cursor`](https://www.reddit.com/r/cursor/)** | `164,174` | Must relate to Cursor/AI coding; `<= 10%` Reddit-wide self-promo; no AI slop; flair required; no paid content. | `.cursor/mcp.json` tool collisions (`N05`), CST config patching (`N06`), LSP diagnostics (`N09`). |

---

## 4. AI Agents & LLM Engineering Communities

| Subreddit | Members | Key Rules & Restrictions | Best-Fit Topics |
| :--- | :---: | :--- | :--- |
| **[`r/AI_Agents`](https://www.reddit.com/r/AI_Agents/)** | `516,904` | **Put links in comments, not in the post body**; project showcases go in weekly project display thread; `~10%` (`1 in 10`) self-promo cap. | Mid-session `tools/list_changed` quarantine (`N03`), live proxy CVE/`MAL-*` blocking (`N11`), seeded `tools/call` fuzzing (`N10`) with links in first comment. |
| **[`r/LLMDevs`](https://www.reddit.com/r/LLMDevs/)** | `189,051` | Commercial self-promo banned; **open-source / free sharing allowed** if genuine (no disguised marketing or feedback-bait) and well-cited. | Differential fuzzing with Hypothesis + `tiktoken` (`N04`), live proxy CVE blocking (`N11`), injection-safe recipes (`N08`). |
| **[`r/LocalLLaMA`](https://www.reddit.com/r/LocalLLaMA/)** | `933,024` | Limit self-promotion; no low-effort or off-topic posts. | Localhost AI bridge hardening (`N01`), pure-stdlib LSP (`N09`) for local agent setups. |
| **[`r/LangChain`](https://www.reddit.com/r/LangChain/)** | `114,110` | **Strict:** *"No solicitation or self-promotion"*; keep posts strictly about LangChain/LangGraph without repo promotion. | Pure LangGraph/PydanticAI error-handling patterns (`N03`, `N11`) without self-promotion. |

---

## 5. Blue Team, DevSecOps & Python Engineering (Strict Rules)

| Subreddit | Members | Key Rules & Restrictions | Best-Fit Topics |
| :--- | :---: | :--- | :--- |
| **[`r/blueteamsec`](https://www.reddit.com/r/blueteamsec/)** | `76,984` | Must be useful to operational blue teams; original/close-to-source technical analysis only; no cyber-influencer copy or paywalls. | KEV + EPSS + `MAL-*` triage (`N07`), JSONL proxy audit logging (`N03`, `N11`), localhost bridge detection (`N01`). |
| **[`r/devsecops`](https://www.reddit.com/r/devsecops/)** | `24,787` | Commercial ads discouraged; low-engagement posts may be removed. | Keyless Cosign + `O_NOFOLLOW` (`N02`), differential fuzzing CI gates (`N04`), safe install recipes (`N08`). |
| **[`r/netsec`](https://www.reddit.com/r/netsec/)** | `582,666` | **No tool posts** on main feed (raw tools go in monthly discussion/tool thread); link posts to original technical vulnerability research only; no AI-generated posts; no inline images. | Link post to original technical research write-ups only (no GitHub repo/README submissions). |
| **[`r/Python`](https://www.reddit.com/r/Python/)** | `1,529,437` | **No main-feed showcases** (AI/GitHub showcases go in monthly showcase thread); main feed is strictly for pure Python engineering discussions (**Option A**: no repo links). | Streaming subprocess pipe deadlocks, pure-stdlib LSP (`N09`), Hypothesis + `tiktoken` (`N04`) via **Option A** (pure Python internals only). |
| `r/appsec` | `513` | No custom rules listed; very low activity (`513` members). | Generally skip in favor of `r/cybersecurity`, `r/blueteamsec`, or `r/devsecops`. |
