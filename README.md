# Mobile Signing Tiktok Research Lab

Mobile Signing Tiktok Research Lab is a sanitized educational lab for understanding how mobile apps can protect request-signing logic using obfuscation, VM-style dispatchers, custom byte transforms, request canonicalization, runtime state, and validation.

This repository is inspired by real-world mobile request-signing systems, including TikTok-style signing protection, but it is not a signer for any real app or service. The public code uses toy behavior, dummy names, and dummy constants only.

## What This Is

- A learning lab.
- A safe toy model.
- A public write-up of methodology.
- A portfolio project showing reverse-engineering process and careful validation.

## What This Is Not

- Not a bypass tool.
- Not a TikTok signer.
- Not a scraper helper.
- Not a working authentication generator.
- Not a collection of production secrets.
- Not a replacement for permission-based security testing.

## Background

This project started from curiosity about how real mobile apps protect request-signing logic. Public implementations for similar signing systems were often outdated, incomplete, or tied to specific app versions.

Early attempts that relied only on decompiler output or AI guesses produced false paths. Some routines looked important in static output but did not control the final value at runtime. Other code paths were decoys, compatibility branches, or dead code.

The research approach shifted toward manual runtime tracing, dataflow validation, and controlled input/output comparison. That made it easier to separate useful observations from noise. This public repository is the sanitized version of that learning process and contains toy code only.

## Key Concepts

- **Canonical request input**: signing systems usually normalize URL paths, query values, body data, and metadata before hashing or transforming them.
- **Body hash / stub**: request bodies are commonly reduced to a digest so the signing input can refer to a compact body fingerprint.
- **Timestamp relation**: time values often become part of the signed material and must be tested with fixed values during research.
- **VM-style dispatcher**: protected native code may use a dispatcher loop that reads virtual bytecode instead of exposing normal control flow.
- **Handler-based logic**: each virtual opcode can jump into a handler that mutates virtual registers, a stack, or temporary state.
- **Fake paths and dead code**: protected binaries often include branches that look meaningful but do not affect the final output.
- **Runtime state**: values produced at runtime can matter more than constants visible in a decompiler.
- **Deterministic testing with fixed random values**: fixed timestamps, fixed nonces, and controlled inputs make output comparisons useful.
- **Input/output validation**: observed behavior matters more than trusting decompiler output or a plausible explanation.

## AI-Assisted Workflow Disclosure

This project was AI-assisted. AI helped with brainstorming, code organization, and hypothesis generation. The important conclusions were manually checked through runtime tracing, input/output comparison, and controlled validation.

Several AI-generated assumptions were wrong during the research, especially around VM-style control flow and fake execution paths.

## Safety Notes

This repository does not contain working third-party signing logic. It does not include real production secrets, signing keys, dynamic seeds, device identifiers, session values, cookies, target package names, real endpoints, valid service headers, native offsets, hook scripts, or bypass instructions.

When a concrete name is needed, the docs use placeholders such as `ExampleApp`, `libsecurity_demo.so`, and `demo_signer`. Use this project only for learning, defensive research practice, and toy modeling.

## Project Structure

```text
.
├── docs/
│   ├── ai-assisted-research.md
│   ├── ethics-and-publication-boundary.md
│   ├── fake-path-vs-real-path.md
│   ├── runtime-tracing-methodology.md
│   └── vm-protection-overview.md
├── examples/
│   ├── demo_request.json
│   ├── run_demo.ps1
│   └── run_demo.sh
├── src/
│   └── mobile_signing_lab/
│       ├── __init__.py
│       ├── demo.py
│       ├── toy_hash.py
│       ├── toy_signer.py
│       └── toy_transform.py
└── tests/
    └── test_toy_signer.py
```

- `src/mobile_signing_lab/`: safe toy implementation for demo headers.
- `docs/`: methodology notes and publication boundaries.
- `examples/`: example input and local demo commands.
- `tests/`: deterministic tests for the toy signer.
- `private_references/`: ignored local folder for private source notes, not part of the public repository.

## Installation

Windows:

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
pip install -e .
```

Linux/macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pip install -e .
```

## Usage

Generate dummy demo headers:

```powershell
python -m mobile_signing_lab.demo --url "https://example.invalid/api/demo?aid=123456" --body "{\"hello\":\"world\"}" --timestamp 1712345678
```

Run tests:

```powershell
python -m pytest
```

## Example Output

```json
{
  "X-Demo-Argus": "...",
  "X-Demo-Gorgon": "...",
  "X-Demo-Khronos": "1712345678",
  "X-Demo-Ladon": "...",
  "X-Demo-Stub": "..."
}
```

## Roadmap

- Add more toy VM examples.
- Add diagrams.
- Add a walkthrough.
- Add more tests.
- Add notes on safe research workflows.

## License

MIT
