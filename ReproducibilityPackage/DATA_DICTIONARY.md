# Data dictionary

| File | Field | Meaning | Unit / values |
|---|---|---|---|
| S1_team_item_scores.csv | item, category, checklist_item | 47-item checklist row | 1-47 |
| | team_A, team_B | Auditor-consensus status | Pass, Partial, Fail |
| | team_C_consensus | Auditor-consensus status for Team C (items 30, 44, 47 were Fail in an earlier column; see S1 Revision Log) | Pass, Partial, Fail |
| | overall_worst_of_teams | Lowest status across the three teams | Pass, Partial, Fail |
| derived_coverage_by_team.csv | strict_pass_pct | Pass / 47 (Partial and Fail count as not passing) | percent |
| S2_phase_means.csv | scrum_days, ai_factory_no_casl_days, casl_days | Mean days per lifecycle phase (SDD not generated for non-CASL) | calendar days |
| S2_feature_sample_24.csv | total_days; srs/sad/ha_gate_days | 24-record illustrative CASL sample; gate days per human gate | calendar days |
| S3_acceptance_by_agent.csv | outputs, accepted_no_minor, major_revision, rejected | Reviewer dispositions per agent role | counts |
| S3_disposition_log_40.csv | disposition | First 40 of 467 recorded dispositions (not used to compute totals) | Accepted, Major Revision, Rejected |
