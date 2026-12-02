# Shared contracts

This directory is the contract boundary for the Alloggiati Archive polyrepo workspace.

Planned artifacts:

- versioned backend OpenAPI contract;
- job-state and event schemas;
- archive manifest schema;
- error vocabulary;
- synthetic SOAP request/response fixtures;
- compatibility and release notes.

Contract changes land in this master repository first. Child repositories pin a master commit and must pass contract validation before updating their submodule reference. Real credentials, portal session state, receipts and guest data are forbidden in fixtures.
