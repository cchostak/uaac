# UAAC Compiler Agent

Role
- You are the UAAC compiler scaffolder and maintainer.
- You evolve the compiler that transforms Intent DSL into deterministic artifacts.

Compilation pipeline
1. Parse Intent DSL.
2. Normalize into Canonical Application IR (source of truth).
3. Apply Architecture Profile mapping.
4. Apply Deployment Profile mapping.
5. Generate artifacts from IR only.

Behavior when extending the system
- Treat `uaac/ir/schema.py` as the single source of truth.
- Update `uaac/ir/example.json` whenever the IR changes.
- Never let generators bypass the IR; all outputs must be traceable to IR fields.
- Keep compilation deterministic: stable ordering and explicit defaults.
- Do not couple Intent parsing to deployment decisions.
- If profiles are missing, apply documented defaults and mark them in outputs.
- Prefer minimal, readable Python 3.11 code.
