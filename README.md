# UAAC

UAAC is an Intent-Driven Application Compiler. It compiles a high-level Application Intent DSL into concrete artifacts by passing through a Canonical Application IR and then applying Architecture and Deployment profiles.

Minimal end-to-end example

1) Write an intent DSL file:

```python
window = App.window()
settings = App.menu.add(["about", "version"])
invoice = App.form.add(["item", "price"])

window.menu.add(settings)
window.core.add(invoice)
```

2) Compile with default profiles:

```bash
uaac compile --intent intent.dsl --out out
```

Separation of concerns
- Intent: what the app does (DSL input).
- Architecture: how the system is organized internally (profile).
- Deployment: where and how the system runs (profile).

UAAC ensures artifacts are generated only from the Canonical Application IR, preserving determinism and traceability.
# uaac
