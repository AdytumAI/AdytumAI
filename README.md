# AdytumAI

Secure automation, reliable agents, and privacy-conscious information systems.

I design Python automation that treats security and operational reliability as part of the architecture—not as an afterthought. My work focuses on bounded agents, deterministic workflows, defensive API integrations, and data minimization.

> Production repositories are private because they contain operational logic and integrations. This public repository documents the engineering approach and includes a small, synthetic example that uses no production data or credentials.

## Engineering focus

- **Python automation** — maintainable services, scheduled jobs, API clients, validation, retries, deduplication, and state management.
- **Secure-by-design agents** — explicit capabilities, destination allowlists, least privilege, secret isolation, and fail-closed behavior.
- **Privacy-conscious systems** — data minimization, redacted logs, bounded retention, and separation between content and identifiers.
- **Operational reliability** — idempotent processing, testable failure modes, health signals, and recovery without duplicate side effects.

## Selected private case studies

### Read-only notification agent

A scheduled Python agent monitors an authenticated information source and sends only new events to an approved notification channel. The design separates collection, normalization, state, and delivery. Credentials are kept outside the repository; persistent state is encrypted; successful delivery is recorded only after acknowledgement.

**Controls:** read-only capability boundary, outbound-host allowlist, encrypted state, log redaction, deduplication, bounded retries, and explicit failure notification.

### Deterministic information digest

A pipeline collects structured updates, removes duplicates, classifies them with explicit rules, and produces concise digests. Deterministic processing is preferred when it provides sufficient accuracy, auditability, and predictable cost.

**Controls:** schema validation, source attribution, time bounds, reproducible output, and graceful degradation when a source is unavailable.

### Automated content workflow

A modular workflow prepares and distributes approved content across scheduled channels while keeping generation, review, publication, and audit concerns separate.

**Controls:** staged execution, explicit publication boundary, environment separation, idempotency keys, and minimal service permissions.

## Public engineering sample

A synthetic defensive event-normalization sample is available in this repository. It validates untrusted input, minimizes retained data, redacts common secret patterns, and produces stable event fingerprints for idempotent processing.

The sample has no network access, no external dependencies, and no claim to be a complete security product. Tests document its intended boundary.

## Security principles

1. Define the capability boundary before implementation.
2. Reject unexpected input and destinations by default.
3. Keep secrets out of source, logs, and persisted application state.
4. Minimize collected data and retain only what the workflow requires.
5. Make side effects idempotent and observable.
6. Document residual risk and operational limits explicitly.

## Contact

- [adytumai.com](https://adytumai.com)
- [LinkedIn](https://www.linkedin.com/in/claudio-t/)
