# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semverdoc.org/).

## [0.1.0]

+ Based on release 0.7.1 of the [EUDI Issuer](https://github.com/eu-digital-identity-wallet/eudi-srv-web-issuing-eudiw-py).

## [0.2.0]

### Changed
+ Upgraded to oid4vci draft 15 as of release 0.8.0 of the [EUDI Issuer](https://github.com/eu-digital-identity-wallet/eudi-srv-web-issuing-eudiw-py).

+ Updated max batch size to 30

+ Proof of age doctype and attributes

## [0.2.1]

### Changed
+ Updated IACA certificate

### Fixes
+ Fix oauth2 metadata

+ State echo bug in authorization endpoint

## [0.2.2]
### Changed
+ UI upgrades

## [0.3.0]
### Changed
+ AV as a front-end only service

## [0.4.0]
### Changed
+ Based on release 0.11.0 (tag `v0.11.0`) of the [EUDI Issuer Front End](https://github.com/eu-digital-identity-wallet/eudi-srv-web-issuing-frontend-eudiw-py).
+ Issuer metadata (and signed metadata) is provided by the back end (`/metadata/<frontend_id>`, `backend_api_key`); the AV credential list moved from the front-end configuration (`credentials_supported`) to the back end (`frontend.frontends_config.<frontend_id>.credentials_supported`). `oauth_url` was removed.
+ Security hardening from upstream: Content-Security-Policy with nonces, no inline event handlers, backend URL pinning, signed display payloads (`payload_key`), no session cookie, non-root Docker image.
+ The issuer logo published in the metadata (`/ic-logo.png`) is the AV logo; `/ic-logo.svg` is still served.
+ Signed metadata is optional: when the back end has no metadata signing key for this front-end (`404 signed_metadata_not_configured`), the front-end starts and serves unsigned metadata only.
+ `/.well-known/openid-credential-issuer` always answers `200` (OpenID4VCI 1.0, 12.2.2): the signed metadata when the wallet asks for `application/jwt` explicitly and it is configured, the unsigned metadata otherwise; it no longer answers `406`.

### Added
+ Unit and security tests (`tests/`), Semgrep rules (`.semgrep/`), and the upstream CI workflows (tests, SonarCloud, gitleaks).
