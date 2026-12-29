"""Standalone demonstration of injection-safe MCP install recipes.

Exercises ``mcp_vulnerabilities.audit.recipes`` across four scenarios:
1. Shell-metacharacter, newline, option-flag, and XSS injection rejection
2. Unpinned floating, wildcard, and compound Docker tag rejection
3. Vulnerable-version policy gate (refusal + upgrade recommendation + downgrade block)
4. Pinned multi-ecosystem InstallRecipe + HTML-escaped portal output
"""

from __future__ import annotations

import json

from mcp_vulnerabilities.audit.recipes import (
    RecipeValidationError,
    escape_for_html,
    generate_install_recipe,
    validate_env_vars,
)


def section(title: str) -> None:
    print(f"\n=== {title} ===")


def main() -> None:
    section("1. Shell Metacharacter & Injection Rejection")
    injection_cases = [
        ("npm", "$(id)", "1.0.0"),
        ("npm", "pkg\nmalicious", "1.0.0"),
        ("pypi", "pkg;rm -rf /", "1.0.0"),
        ("pypi", "--option-injection", "1.0.0"),
        ("npm", "acme-mcp", "1.0.0$(evil)"),
        ("npm", "<script>alert(1)</script>", "1.0.0"),
    ]
    for eco, pkg, ver in injection_cases:
        try:
            generate_install_recipe(eco, pkg, ver)
        except RecipeValidationError as exc:
            print(f"[BLOCKED] ({eco}, {pkg!r}, {ver!r}) -> {exc}")

    try:
        validate_env_vars({"API_KEY": "$(cat /etc/passwd)"})
    except RecipeValidationError as exc:
        print(f"[BLOCKED] env placeholder -> {exc}")

    section("2. Unpinned Floating & Wildcard Version Refusal")
    floating_cases = [
        ("npm", "@acme/mcp-server", "latest"),
        ("pypi", "mcp-server-sqlite", "1.x.0"),
        ("docker", "mcp/server-fetch", "1.0-nightly"),
    ]
    for eco, pkg, ver in floating_cases:
        try:
            generate_install_recipe(eco, pkg, ver)
        except RecipeValidationError as exc:
            print(f"[BLOCKED] ({eco}, {pkg}, {ver!r}) -> {exc}")

    section("3. Vulnerable-Version Policy Gate")
    vuln_with_fix = generate_install_recipe(
        "npm",
        "@acme/mcp-db",
        "1.0.0",
        is_vulnerable=True,
        recommended_safe_version="1.2.4",
        advisory_ids=["CVE-2025-0001", "<script>alert(1)</script>"],
    )
    print(
        f"[WARN] status={vuln_with_fix.status} is_safe={vuln_with_fix.is_safe} "
        f"cli_command={vuln_with_fix.cli_command!r} "
        f"advisory_ids={vuln_with_fix.advisory_ids}"
    )
    print(f"       warning: {vuln_with_fix.warning}")
    assert vuln_with_fix.recommended_recipe is not None
    print(f"       recommended_cli: {vuln_with_fix.recommended_recipe.cli_command}")

    vuln_no_fix = generate_install_recipe(
        "pypi",
        "vuln-mcp",
        "0.1.0",
        is_vulnerable=True,
        advisory_ids=["OSV-2025-9999"],
    )
    print(
        f"[WARN] status={vuln_no_fix.status} is_safe={vuln_no_fix.is_safe} "
        f"cli_command={vuln_no_fix.cli_command!r}"
    )

    try:
        generate_install_recipe(
            "npm",
            "@acme/mcp-db",
            "1.10.0",
            is_vulnerable=True,
            recommended_safe_version="1.2.0",
        )
    except RecipeValidationError as exc:
        print(f"[BLOCKED] downgrade -> {exc}")

    section("4. Pinned Multi-Ecosystem Recipes & HTML-Escaped Portal Output")
    recipes = [
        generate_install_recipe(
            "npm",
            "@modelcontextprotocol/server-filesystem",
            "0.6.2",
        ),
        generate_install_recipe(
            "pypi",
            "mcp-server-sqlite",
            "2025.1.14",
            env_vars=["DB_PATH", "API_TOKEN"],
        ),
        generate_install_recipe(
            "docker",
            "mcp/server-fetch",
            "sha256:" + "a" * 64,
        ),
        generate_install_recipe(
            "go",
            "github.com/org/repo/v2",
            "2.1.0",
        ),
    ]
    for r in recipes:
        print(f"[{r.ecosystem}] cli={r.cli_command} | runtime_cmd={r.command}")

    print("\nClaude Desktop snippet (pypi):")
    print(recipes[1].client_snippets["claude_desktop"])

    escaped_html = escape_for_html(recipes[1].cli_command or "")
    escaped_xss = escape_for_html('<script>"x\'&y</script>')
    print(f"\nHTML-escaped CLI: {escaped_html}")
    print(f"HTML-escaped XSS: {escaped_xss}")
    assert json.loads(recipes[1].client_snippets["mcp.json"]) == recipes[1].client_configs["mcp.json"]


if __name__ == "__main__":
    main()
