# CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT — Implementation tasks

Governing spec: [spec.md](spec.md). Design: [plan.md](plan.md). Rows: [requirements.md](requirements.md).

Each task line reads `- [ ] T001 [P] [US1] <ID>-R012.4 description`. Order is producer first.

- [x] T001 [US1] CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R002 Stop declaring :Author in the shared namespace.
- [x] T002 [US1] CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R001 Default content.
- [x] T003 [US1] CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R003 Run on the scion-sdk the connector declares: bind the installed-version test.
- [ ] T004 [US1] CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R004.1 Regenerate the client and the served surface from the pinned upstream OpenAPI spec so the `Authors` group's 8 operations are served; bound test `tests/test_surface_contracts.py::test_tag_group_authors_is_served` (planned).
- [ ] T005 [US1] CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R004.2 Regenerate the client and the served surface from the pinned upstream OpenAPI spec so the `Libraries` group's 8 operations are served; bound test `tests/test_surface_contracts.py::test_tag_group_libraries_is_served` (planned).
- [ ] T006 [US1] CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R004.3 Regenerate the client and the served surface from the pinned upstream OpenAPI spec so the `Notification` group's 3 operations are served; bound test `tests/test_surface_contracts.py::test_tag_group_notification_is_served` (planned).
- [ ] T007 [US1] CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R004.4 Regenerate the client and the served surface from the pinned upstream OpenAPI spec so the `Podcasts` group's 9 operations are served; bound test `tests/test_surface_contracts.py::test_tag_group_podcasts_is_served` (planned).
- [ ] T008 [US1] CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R004.5 Regenerate the client and the served surface from the pinned upstream OpenAPI spec so the `Series` group's 2 operations are served; bound test `tests/test_surface_contracts.py::test_tag_group_series_is_served` (planned).
- [x] T009 [US1] CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R005 Declare the peer edge of the media-library-link contract on the library items source and bind the test.
- [ ] T010 [US1] CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R006 Serve the surface through the package aggregator: keep the declaration module as the re-export, keep the served surface byte-identical and bind the differential test.
- [ ] T011 [US1] CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R007 Collection curator agent: curate collections and playlists so listeners can find related books.
- [ ] T012 [US1] CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R008 Librarian agent.
- [ ] T013 [US1] CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R009 Listener support agent.
- [ ] T014 [US1] CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R010 Audiobookshelf operator agent.
- [ ] T015 [US1] CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R011 Podcast manager agent.
- [ ] T016 [US1] CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R012 Server administrator agent.
- [ ] T017 [US1] CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R013 The connector declares what it provides to the core.
