# VM Protection Overview

Some native protection systems avoid normal control flow by translating logic into a small private bytecode format. A dispatcher loop reads that bytecode and calls handlers for each virtual instruction. In this lab, any concrete names use dummy placeholders such as `ExampleApp` and `libsecurity_demo.so`.

In a toy VM, the pieces usually look like this:

- Bytecode: compact bytes that describe virtual operations.
- Dispatcher: a loop that reads the next opcode.
- Handlers: functions that implement each opcode.
- Virtual instruction pointer: a variable that tracks where the VM is inside the bytecode.
- Virtual registers or stack: temporary storage used by handlers.

A simplified example might have opcodes like `LOAD_CONST`, `XOR_BYTE`, and `RETURN`. The native function does not show a clean sequence of normal operations. Instead, the decompiler mostly shows the dispatcher, state mutation, and many indirect branches.

That is why decompiler output can become messy. The important behavior is spread across handlers and runtime state. Static output can still help, but it is easy to mistake the dispatcher machinery for the actual algorithm.

For public research, a toy VM is enough to explain the idea. Publishing real bytecode, real handler maps, or real native offsets from a protected target can cross the line from education into operational reuse.
