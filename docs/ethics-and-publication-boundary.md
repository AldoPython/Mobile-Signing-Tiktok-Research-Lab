# Ethics and Publication Boundary

Research notes become more useful when they are safe to publish.

A public repository should not include production secrets, signing keys, dynamic seeds, real device identifiers, session values, cookies, account-specific values, live endpoints, real package names, valid service headers, exact native offsets, or working signing logic for a third-party service.

There is a difference between learning how protected systems are designed and giving people a working path to abuse a service. The first can help engineers understand obfuscation, validation, and defensive testing. The second can enable scraping, account abuse, or unauthorized access.

This repository keeps that boundary by using:

- Dummy app names such as `ExampleApp`.
- Dummy library names such as `libsecurity_demo.so`.
- Dummy endpoints.
- Dummy header names.
- Toy transforms.
- Deterministic tests that only validate local behavior.

Do not use this project to attack services, bypass access controls, evade rate limits, or impersonate clients. Security testing should be permission-based and scoped.
