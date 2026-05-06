# Behave bool active-tag minimal reproduction

Demonstrates that when an active-tag value provider holds a Python `bool`,
`ActiveTagMatcher` does **not** correctly match `@use.with_<cat>=true` /
`=false` tags. Users must manually wrap the value in `BoolValueObject`.

## Setup

```sh
uv sync
. .venv/bin/activate
```

## Reproduce the issue

```sh
FLAG=true behave features/bug.feature
```

Expected: the `flag is true` scenario runs, the `flag is false` scenario is
skipped.
Actual: **both scenarios are skipped** (`operator.eq(True, "true")` is `False`,
so neither positive tag matches).

```sh
FLAG=false behave features/bug.feature
```

Same story — both scenarios skipped, since `operator.eq(False, "false")` is
also `False`.

## Workaround (the "fix")

Run the same feature against the workaround environment that wraps the bool in
`BoolValueObject`:

```sh
FLAG=true behave -D use_workaround=1 features/bug.feature
FLAG=false behave -D use_workaround=1 features/bug.feature
```

Now exactly one scenario runs in each invocation, as you'd expect.

## Files

- `features/environment.py` — registers the active-tag provider. Reads
  `behave -D use_workaround=1` to toggle between the broken raw-bool path and
  the `BoolValueObject`-wrapped path.
- `features/bug.feature` — two scenarios gated by `@use.with_flag=true` and
  `@use.with_flag=false`.
- `features/steps/steps.py` — trivial pass-through step.
