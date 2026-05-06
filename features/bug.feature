Feature: Bool active-tag matching

    @use.with_flag=true
    Scenario: flag is true
        Given a passing step

    @use.with_flag=false
    Scenario: flag is false
        Given a passing step
