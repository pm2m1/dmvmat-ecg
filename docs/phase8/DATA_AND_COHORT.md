# Phase 8 — CODE-15% mortality cohort

The [publisher](https://zenodo.org/records/4916206) supplies mortality follow-up on each patient's first exam. CODE-15% is distributed under CC BY 4.0. The [published study table](https://www.nature.com/articles/s41467-021-25351-7/tables/1) identifies follow-up units as years.

| partition | assigned_patients | eligible_first_exams | excluded | deaths |
|---|---|---|---|---|
| ssl | 163639 | 158887 | 4752 | 5762 |
| pool | 23377 | 22706 | 671 | 772 |
| locked test | 46754 | NOT_ACCESSED | NOT_ACCESSED | NOT_ACCESSED |

Patient allocation seed97101 is unchanged. Development allocation seed98101 is label-blind, 80/20 before exclusions. There is exactly one eligible first exam per included patient; missing first-exam mortality or a physically ineligible first exam is never replaced with a later exam. No minimum exam-ID chronology assumption.

Combined development exclusions: {"first_exam_physical_ineligible": 5325, "first_exam_unknown_both_outcomes_missing": 98}.

| split | allocated | N | events | zero_followup | followup_Q25 | followup_median | followup_Q75 | followup_max | known_3y | events_by_3y | censored_before_3y |
|---|---|---|---|---|---|---|---|---|---|---|---|
| train | 149612 | 145299 | 5208 | 25 | 2.104108 | 3.460271 | 5.224653 | 7.676706 | 89507 | 3848 | 55792 |
| validation | 37404 | 36294 | 1326 | 6 | 2.112327 | 3.443833 | 5.219174 | 7.676706 | 22391 | 992 | 13903 |

Fixed Uno horizon: 5.0 years; supported censoring endpoint (exclusive): 7.676706 years. IBS uses 101 fixed points.

TRAIN resource cap: 143763 / 145299; validation unchanged.

Signals reuse the unchanged Phase7 physical rules and .512 mV conversion. No raw waveform rebuilding or test cache read occurs. Frozen source normalization; age standardization uses training patients only. Diagnoses are not primary inputs. normal_ecg defines descriptive subgroups only; the external predicted-age gap is used only by the separately labelled comparator.

The pretrained encoder saw some development-validation ECGs in the earlier unlabelled SSL allocation. Their mortality labels were unseen. Test patients were outside SSL, but previously scored for CD in Phase7. Their death/timey remain unread in PartA.
