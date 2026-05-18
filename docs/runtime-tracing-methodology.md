# Runtime Tracing Methodology

A safer way to study protected signing code is to start from observable behavior.

The basic loop is:

- Choose controlled inputs.
- Record the output.
- Change one input at a time.
- Compare what changed.
- Look for choke points where important values are assembled or returned.

Decompiler output is useful, but it should not be treated as proof. VM-style code, inlined helpers, fake branches, and optimized native code can produce misleading static views.

Runtime tracing helps answer practical questions:

- Which input fields affect the final output?
- Is a branch actually executed?
- Does a helper return a value that reaches the final header?
- Does a timestamp, nonce, body digest, or query value change the result?

Instrumentation should be minimal and focused. The goal is to observe dataflow, not to publish reusable bypass scripts. Public notes should avoid real offsets, target package names, live endpoints, or instrumentation code that can be directly applied to a real app.

The most useful evidence is often a small table of controlled inputs and outputs. If a claim cannot be shown with runtime behavior, treat it as a hypothesis.
