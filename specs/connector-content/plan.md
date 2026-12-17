# CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT — Implementation plan

Governing spec: [spec.md](spec.md). Rows: [requirements.md](requirements.md).

## Summary

`pyproject.toml` declares `audiobookshelf-mcp` as the connector identity. `create_mcp_server` resolves the packaged content of `audiobookshelf_mcp` from it.

## Technical Context

- **Language/Version**: Python 3.14 (floor 3.12)
- **Primary Dependencies**: scion-sdk, fastmcp
- **Storage**: N/A; the connector stores nothing
- **Testing**: pytest; the proof level each row names
- **Target Platform**: Linux containers
- **Project Type**: connector (MCP server)
- **Performance Goals**: N/A
- **Constraints**: one tool per API operation; shared capabilities come from the SDK
- **Scale/Scope**: 2 rows

## Constitution Check

- One owner per concept: pass. The connector owns one external system's calls, mappings and tools only.
- Connectors depend on the SDK and are called through arbora: pass.
- No ratchets: pass. The rows add no suppression.

## Project Structure

```text
audiobookshelf_mcp/ontology/audiobookshelf.ttl  existing
pyproject.toml  existing
```

## Phase 0: Research

No unknowns. Each row names the code it touches.

## Phase 1: Design

The rows are delivered in place; the design is the caller chain below.

## Phase 2: Task approach

`tasks.md` holds one task line per row, producer first.

## Complexity Tracking

None. The constitution check passed.

## Build contract

The repository pre-commit hooks apply: `ruff-format`, `connector-standard`, `secrets`, `tests-fast`. Each row names its proving test. No suppression and no duplicate implementation.

## Production caller chain

1. `CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R002`: the `audiobookshelf-mcp` console script (`scion_sdk.cli:serve`) loads `audiobookshelf_mcp:connector` (`audiobookshelf_mcp/__init__.py:15`), whose packaged `audiobookshelf_mcp/ontology/audiobookshelf.ttl` declares `:Author` at line 37 and `writtenBy` at line 53.
2. `CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R001`: the `audiobookshelf-mcp` console script (`scion_sdk.cli:serve`) loads the `scion_sdk.connector` entry point `audiobookshelf_mcp:connector` (`audiobookshelf_mcp/__init__.py:15`), which the SDK `build_server` turns into the served MCP server and its resources and prompts.
3. `CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R007`: MCP `prompts/list` -> `audiobookshelf_mcp/prompts/audiobookshelf-collection-curator.json` served by the SDK from the package.
4. `CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R008`: MCP `prompts/list` -> `audiobookshelf_mcp/prompts/audiobookshelf-librarian.json` served by the SDK from the package.
5. `CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R009`: MCP `prompts/list` -> `audiobookshelf_mcp/prompts/audiobookshelf-listener-support.json` served by the SDK from the package.
6. `CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R010`: MCP `prompts/list` -> `audiobookshelf_mcp/prompts/audiobookshelf-operator.json` served by the SDK from the package.
7. `CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R011`: MCP `prompts/list` -> `audiobookshelf_mcp/prompts/audiobookshelf-podcast-manager.json` served by the SDK from the package.
8. `CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R012`: MCP `prompts/list` -> `audiobookshelf_mcp/prompts/audiobookshelf-server-administrator.json` served by the SDK from the package.

## Cross-repo seams

none. The cited owner rows are library capabilities the connector calls in process; spec.md names them.
