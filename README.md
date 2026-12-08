# `security_articles`

Repository for drafting, reviewing, and publishing technical security research articles on the **Model Context Protocol (MCP)**, along with per-article plans, competitive comparisons, and publication tracking metadata.

## Promoted Open-Source Projects (Strict Scope)

1. **[`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints)** — Open-Source MCP Server Passport & Tool Signature Knowledge Base.
2. **[`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)** — Open-Source OSV 1.6 Model Context Protocol Vulnerability Advisory Database & Defense Toolkit.

## Repository Structure

Each article has its own self-contained folder inside the appropriate thematic directory:

```text
security_articles/
├── AGENT.md                         # Instructions & rules for the article writer
├── mcp-fingerprints/                # 15 articles on detection, hashing, AST & SBOM
│   ├── README.md
│   └── <NN-article-slug>/
│       ├── plan.md                  # Idea, Persona Card, outline, references & soft tie-in
│       ├── technical_background.md  # Fresh repo research dossier (generated via subagent + DeepSeek)
│       ├── comparison.md            # Topic-specific comparison table vs parallel tools
│       ├── article.md               # Pre-populated article template ready for writing
│       └── publishing.md            # Target platforms, URLs, status & checklist
├── mcp-vulnerabilities/             # 17 articles on rug pulls, exploits, drift & defense
│   ├── README.md
│   └── <NN-article-slug>/
│       ├── plan.md
│       ├── comparison.md
│       ├── article.md
│       └── publishing.md
└── reports/
    └── README.md                    # Master publishing status table linking all 32 folders
```

## Quick Links

- [`PERSONAS.md`](PERSONAS.md): 10-persona taxonomy (`P1`–`P10`), Persona & Problem-Fit Card template, and 32-article persona distribution matrix.
- [`AGENT.md`](AGENT.md): Writer workflow, Persona Alignment & Anti-Boilerplate rules, soft-promotion rules, and fact-checking standards.
- [`mcp-fingerprints/README.md`](mcp-fingerprints/README.md): Index of all 15 fingerprinting & attribution article folders.
- [`mcp-vulnerabilities/README.md`](mcp-vulnerabilities/README.md): Index of all 17 vulnerability & defense article folders.
- [`reports/README.md`](reports/README.md): Master 32-article publishing tracker.
