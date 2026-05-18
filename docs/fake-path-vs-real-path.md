# Fake Path vs Real Path

Protected code can contain paths that look important but do not affect the final result.

Common examples include:

- Dead code that is never reached.
- Fake functions with realistic names or constants.
- Fake jumps that lead to decoy logic.
- Branches that run only under unused modes.
- Values that are calculated but never consumed.

A path is not real just because it looks complex in a decompiler. A path is real when runtime evidence shows that it runs and its output reaches the value being studied.

Useful validation questions:

- Does execution reach this block with the chosen input?
- If the block is skipped, does the final output change?
- If an intermediate value changes, does the final output change?
- Is the value overwritten later?
- Is the branch only used for error handling or compatibility behavior?

For a toy example, imagine two functions named `build_demo_header` and `build_backup_header`. The backup function may contain hashing and byte transforms, but if the dispatcher never routes to it during normal input, it is not part of the real path.

The safest public write-up explains the validation method without publishing target-specific branches, offsets, or bypass steps.
