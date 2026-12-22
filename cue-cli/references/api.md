# Cue tasks for an existing API integration

Use an approved Cue service origin and its existing server-side credential provider. Never expose a Key in chat, URLs, logs or generated examples. Use the same account for submission, recovery and billing. Do not replay work already started through CLI or MCP.

Before sending, check spending permission in the calling agent. A plain question may trigger research. Never submit a preview to check the price.

Base path `/api/v1/cue`. Send one JSON body to `POST /tasks` with Bearer authentication, JSON content type and a unique `Idempotency-Key` saved before sending. Only retry the same operation with the same key and identical body. If the outcome is unknown and the key is lost, stop. On rate limits respect Retry-After.

| Requested action | Body |
| --- | --- |
| Let Cue route | `{"input":{"query":"Compare the latest results"}}` |
| Data lookup only | `{"kind":"search","input":{"query":"Latest annual revenue and source"}}` |
| One research report | `{"kind":"research","input":{"query":"Compare the last three years"}}` |
| Parse a URL | `{"kind":"reader","input":{"source":{"url":"https://example.org/"}}}` |

Only automatic routing needs `resolved_kind`. Explicit research starts immediately by default. Add either the exact `input.buddy_name` or, on an explicit request, `input.clarify=true`. Do not put either on automatic requests. Use `GET /reader/capabilities` before choosing optional Reader detail. For local files prefer the CLI or an existing authorized uploader. Never put a path or file bytes in the URL field.

Save the returned task `id`. Read `GET /tasks/{id}` until terminal or awaiting input, respecting the server's polling interval. Only for a pending clarification, submit answers against its current form via `POST /tasks/{id}/confirm` according to the deployed schema. Keep `choice_id` and `plan_revision` from the original form when required. For a legacy task without a form use only its existing choices and revision. Never use this endpoint for spending approval. Do not create another task to recover a result.

Read `GET /tasks/{id}/billing` and, if requested, `GET /credits/balance`. Verify that billing `task_id` matches the task’s `id` and that the returned `kind` matches. Keep pending or unavailable charges distinct from zero. Follow the parent Skill's result checks. Scheduling belongs to the website or external agent.
