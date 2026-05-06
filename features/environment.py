import os

from behave.tag_matcher import (
    ActiveTagMatcher,
    BoolValueObject,
    setup_active_tag_values,
)


active_tag_value_provider = {"flag": "undefined"}
active_tag_matcher = ActiveTagMatcher(active_tag_value_provider)


def before_all(context) -> None:
    flag = os.getenv("FLAG", "false").lower() == "true"
    use_workaround = context.config.userdata.get("use_workaround", "0") == "1"

    if use_workaround:
        # Works: behave's BoolValueObject coerces the tag's "true"/"false"
        # string back to a bool before comparing.
        value = BoolValueObject(flag)
    else:
        # Broken: ActiveTagMatcher wraps a raw bool in the base ValueObject,
        # which compares with operator.eq -> True == "true" is False.
        value = flag

    setup_active_tag_values(active_tag_value_provider, {"flag": value})
    print(f"[env] FLAG={flag!r} use_workaround={use_workaround} -> provider value={value!r}")


def before_scenario(context, scenario) -> None:
    if active_tag_matcher.should_exclude_with(scenario.effective_tags):
        scenario.skip(reason="DISABLED ACTIVE-TAG")
