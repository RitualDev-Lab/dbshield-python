# Changelog

All notable changes to **dbshield-defense** (Python SDK) are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

## [0.2.2] - 2026-12-07

### Added
- PEP 561 `py.typed` marker and `Typing :: Typed` classifier synced with `DBShield` `v0.2.2`.
- Automated PyPI publish support via `PYPI_API_TOKEN` and OIDC fallback.

## [0.2.1] - 2026-11-24

### Added
- SQL AST guardrail wrapper for Python database drivers (`sqlite3`, `psycopg`, SQLAlchemy) with read-only & WHERE-clause safety enforcement.
