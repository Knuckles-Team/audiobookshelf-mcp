# CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT — Implementation tasks

Governing spec: [spec.md](spec.md). Design: [plan.md](plan.md). Rows: [requirements.md](requirements.md).

Each task line reads `- [ ] T001 [P] [US1] <ID>-R012.4 description`. Order is producer first.

- [x] T001 [US1] CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R002 Stop declaring :Author in the shared namespace.
- [x] T002 [US1] CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R001 Default content.
- [x] T003 [US1] CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R003 Serve the scion-sdk 0.17 line: move the pin, relock, and bind the test.
- [ ] T004 [US1] CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R004.1 Regenerate the client and the served surface from the pinned upstream OpenAPI spec so the `Authors` group's 8 operations are served; bound test `tests/test_surface_contracts.py::test_tag_group_authors_is_served` (planned).
- [ ] T005 [US1] CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R004.2 Regenerate the client and the served surface from the pinned upstream OpenAPI spec so the `Libraries` group's 8 operations are served; bound test `tests/test_surface_contracts.py::test_tag_group_libraries_is_served` (planned).
- [ ] T006 [US1] CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R004.3 Regenerate the client and the served surface from the pinned upstream OpenAPI spec so the `Notification` group's 3 operations are served; bound test `tests/test_surface_contracts.py::test_tag_group_notification_is_served` (planned).
- [ ] T007 [US1] CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R004.4 Regenerate the client and the served surface from the pinned upstream OpenAPI spec so the `Podcasts` group's 9 operations are served; bound test `tests/test_surface_contracts.py::test_tag_group_podcasts_is_served` (planned).
- [ ] T008 [US1] CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R004.5 Regenerate the client and the served surface from the pinned upstream OpenAPI spec so the `Series` group's 2 operations are served; bound test `tests/test_surface_contracts.py::test_tag_group_series_is_served` (planned).
- [x] T009 [US1] CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R005 Declare the peer edge of the media-library-link contract on the library items source and bind the test.
- [ ] T010 [US1] CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R006 Serve the surface through the package aggregator: keep the declaration module as the re-export, keep the served surface byte-identical and bind the differential test.
- [ ] T011 [US1] CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R007 Commit the narration source (docs/video/script.json + scene.json) and the scene content digest record.
- [ ] T012 [US1] CONN-AUDIOBOOKSHELF-MCP-CONNECTOR-CONTENT-R008 Bind the contract test, embed the video by release asset URL in README.md and keep the digest record in step with the sources.
