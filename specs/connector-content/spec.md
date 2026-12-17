# CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT — The connector serves its packaged content

Part: conn.media.audiobookshelf-mcp — audiobookshelf-mcp

Owner: audiobookshelf-mcp. Cross-repo IDs: `SCION-CONNECTOR-CONTROL-R071`, `SCION-CONNECTOR-CONTROL-R073`.

## Purpose and user stories

The `audiobookshelf-mcp` server serves its packaged skills, prompts and ontology to any client, with no wiring of its own.

## Why a new spec

The specs of this repository were read; none owns this capability. This spec states it for this connector only.

## Scope and interfaces

In scope: the rows of [requirements.md](requirements.md). Out of scope: the SDK modules and the engine, which own the shared capabilities.

## User Scenarios & Testing

### User Story 1 - The connector serves its packaged content (Priority: P1)

The `audiobookshelf-mcp` server serves its packaged skills, prompts and ontology to any client, with no wiring of its own.

**Acceptance Scenarios**:

1. **Given** the connector is configured, **When** the behaviour of row `CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R002` (stop declaring :author in the shared namespace) is exercised, **Then** stop declaring :Author in the shared namespace.
2. **Given** the connector is configured, **When** the behaviour of row `CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R001` (default content) is exercised, **Then** `resources/list` includes `skill://` and `ontology://`; `prompts/list` includes each packaged prompt.

### Edge Cases

- If `CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R002` is not met, its proving test fails: stop declaring :author in the shared namespace.
- If `CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R001` is not met, its proving test fails: default content.

## Requirements

- **FR-001**: Stop declaring :Author in the shared namespace. Rows: `CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R002`.
- **FR-002**: Default content. Rows: `CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R001`.
- **FR-003**: Collection curator agent: curate collections and playlists so listeners can find related books. Rows: `CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R007`.
- **FR-004**: Librarian agent. Rows: `CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R008`.
- **FR-005**: Listener support agent. Rows: `CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R009`.
- **FR-006**: Audiobookshelf operator agent. Rows: `CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R010`.
- **FR-007**: Podcast manager agent. Rows: `CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R011`.
- **FR-008**: Server administrator agent. Rows: `CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R012`.

## Success Criteria

- **SC-001**: Stop declaring :Author in the shared namespace. Rows: `CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R002`.
- **SC-002**: `resources/list` includes `skill://` and `ontology://`; `prompts/list` includes each packaged prompt. Rows: `CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R001`.
- **SC-003**: The prompt `audiobookshelf-collection-curator` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R007`.
- **SC-004**: The prompt `audiobookshelf-librarian` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R008`.
- **SC-005**: The prompt `audiobookshelf-listener-support` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R009`.
- **SC-006**: The prompt `audiobookshelf-operator` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R010`.
- **SC-007**: The prompt `audiobookshelf-podcast-manager` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R011`.
- **SC-008**: The prompt `audiobookshelf-server-administrator` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R012`.

## Assumptions

- The external system is reachable with operator-supplied credentials.
- The SDK and engine contracts the rows cite are at the floors declared in `pyproject.toml`.

## Traceability

| Label | Rows | Design section | Test ID | Evidence |
|---|---|---|---|---|
| FR-001 | `CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R002` | [plan.md](plan.md) | T-001 | [test-spec.md](test-spec.md) |
| FR-002 | `CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R001` | [plan.md](plan.md) | T-002 | [test-spec.md](test-spec.md) |
| FR-003 | `CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R007` | [plan.md](plan.md) | T-002 | [test-spec.md](test-spec.md) |
| FR-004 | `CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R008` | [plan.md](plan.md) | T-003 | [test-spec.md](test-spec.md) |
| FR-005 | `CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R009` | [plan.md](plan.md) | T-004 | [test-spec.md](test-spec.md) |
| FR-006 | `CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R010` | [plan.md](plan.md) | T-005 | [test-spec.md](test-spec.md) |
| FR-007 | `CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R011` | [plan.md](plan.md) | T-006 | [test-spec.md](test-spec.md) |
| FR-008 | `CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R012` | [plan.md](plan.md) | T-007 | [test-spec.md](test-spec.md) |

## Cross-connector use cases

The library item classes join with the classes other fleet connectors serve through the shared media key of the media-library-link contract. Each competency question joins this connector's classes with the classes served by at least two other fleet connectors.

### CQ-1 Which audiobooks does the library hold that a media server or a file store also holds?

- Join keys: the media key: the SHA-256 of the kind, the folded title and the published year
- OWL: Book hasLinkKey LinkKey; hasLinkKey is a sub-property of core:sameMediaItem
- SHACL: every item with a kind, a title and a four-digit year has exactly one media key
- UQL: SELECT ?a ?b WHERE { ?a a core:Book ; core:sameMediaItem ?b . ?b a core:MediaItem }

The join properties the ontology declares for this question:

- `:hasLinkKey` joins `:Book` onto the key class `:LinkKey`, a subclass of the declared core class `core:Concept`.

### CQ-2 Which library items were also downloaded as a media artifact?

- Join keys: the media key shared by the library item and the downloaded artifact
- OWL: Book hasLinkKey LinkKey; two items on the same key are core:sameMediaItem
- SHACL: an item names its title and its year before it takes a key
- UQL: SELECT ?book ?artifact WHERE { ?book a core:Book ; core:sameMediaItem ?artifact . ?artifact a core:MediaItem }

The join properties the ontology declares for this question:

- `:hasLinkKey` joins `:Book` onto the key class `:LinkKey`, a subclass of the declared core class `core:Concept`.

### CQ-3 Which works appear in more than one library across the fleet?

- Join keys: the media key shared by every connector that serves the item
- OWL: Book hasLinkKey LinkKey; the derived core:sameMediaItem is symmetric
- SHACL: a refused key leaves the item and its other edges in the batch
- UQL: SELECT ?m ?x WHERE { ?m core:sameMediaItem ?x . FILTER(?m != ?x) }

The join properties the ontology declares for this question:

- `:hasLinkKey` joins `:Book` onto the key class `:LinkKey`, a subclass of the declared core class `core:Concept`.
