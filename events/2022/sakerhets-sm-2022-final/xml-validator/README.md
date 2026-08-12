---
title: XML Validator
event: Säkerhets-SM 2022 Final
year: 2022
category: web
difficulty: unknown
tags: [xxe, xml]
authors: [Calle Svensson]
source_repo: git@github.com:Kodsport/sakerhetssm-2022.git
source_path: final/web/xml-validator
---

# XML Validator

Vi har skapat en tjänst för att enkelt validera XML-filer. Den är
fortfarande i beta-stadiet så du kan få testa den helt gratis så länge.
PS. Flaggan ligger i /flag.txt. ("We've created a service to easily
validate XML files. It's still in beta so you can try it for free for
now. PS. The flag is in /flag.txt.")

## Context

An XXE (XML External Entity) injection challenge against a PHP-based
"XML validator" web service, served over HTTPS in its own container.

## Files

- `container/` — the PHP app (`index.php`), Apache config, Dockerfile,
  and TLS cert material for the HTTPS deployment.
- `solution/`, `solution-jonathan/` — solve payloads/notes.
- `challenge.yml` — challenge metadata (author, flag, deployment config).
