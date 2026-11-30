# CODE-15% data evidence and Part A boundaries

## Release and attribution

Ribeiro AH, Paixao GMM, Lima EM, Horta Ribeiro M, Pinto Filho MM, Gomes PR,
Oliveira DM, Meira Jr W, Schön TB, Ribeiro ALP. **CODE-15%: a large scale
annotated dataset of 12-lead ECGs**, version1.0.0, Zenodo2021.
[Dataset DOI10.5281/zenodo.4916206](https://doi.org/10.5281/zenodo.4916206).
The official record and API identify CC BY4.0; retain dataset attribution and
[licence terms](https://creativecommons.org/licenses/by/4.0/). Attribution does
not establish clinical endpoint equivalence. No source data, patient IDs or
per-record predictions belong in the public repository.

Related articles: Ribeiro et al., Nature Communications11,1760(2020),
[doi10.1038/s41467-020-15432-4](https://doi.org/10.1038/s41467-020-15432-4);
Lima et al., Nature Communications12,5117(2021),
[doi10.1038/s41467-021-25351-7](https://doi.org/10.1038/s41467-021-25351-7).
SSL inspiration: [SimCLR](https://proceedings.mlr.press/v119/chen20j.html) and
[CLOCS](https://proceedings.mlr.press/v139/kiyasseh21a.html); the fixed recipe
here is an adaptation, not an exact replication of either paper.

## Verified acquisition and patient assignment

The official API metadata lists19 files totaling46,303,010,761bytes:
`exams.csv` plus `exams_part0.zip` through `exams_part17.zip`.
[ZENODO_RELEASE.json](ZENODO_RELEASE.json) pins official filenames, sizes, MD5s
and URLs. MD5 verification detects transfer corruption; it is not a digital
signature, scientific approval or permission to decode reserved variables.
The downloader preserves partial transfers, checks exact archive members and
never interprets CSV/HDF5 clinical contents.

`exams.csv` passed the publisher checksum. A byte-span projector materialized
only exam_id,patient_id,trace_file to allocate all345,779exams/233,770patients.
Mortality columns were not decoded, returned, logged or used. Hashing/downloading
opaque release bytes is distinct from decoding individual columns; no whole
CSV data row is decoded, even for an allowed pool record. After assignment,
only the target-pool rows can expose the permitted diagnostic/age/sex fields.

Patient IDs sorted as strings then permuted with NumPy PCG64 seed97101; first
floor(7N/10) SSL, next floor(N/10) target pool, remainder locked test. Every exam
of a patient stays in one partition; no labels or signals determine assignment.

| Partition | Patients | Assigned exams | Physical eligible N |
|---|---:|---:|---|
| SSL |163639|242121|233917|
| Target pool |23377|34552|33327|
| Locked test |46754|69106|Not accessed; determined only in authorized Part B|

Patient/exam overlaps:0. Private assignment, row order, hashes and linkage are
in the gitignored Phase7 CODE directory. No test prevalence is computed.

## Actual HDF5 schema and short recordings

The release description names tracings/exam_id, whereas its sample code names
signal/id_exam. Neither example is treated as evidence of the local keys.
`GuardedHDF` inspects downloaded HDF5 keys/shapes/dtypes before choosing one
recognized identity dataset and one signal dataset. Unexpected/mixed contents
are refused. The checksum-verified Part17 has actual keys `exam_id` and
`tracings`, shapes (5780,) and (5780,4096,12), int64 and float32 respectively.
Its CSV contains5779 assigned exams; the extra HDF ID0 storage row is unmapped
and its signal is never read. No unit, scale or sampling-rate attributes were
present. Reads are guarded against SSL/pool membership and actual HDF identity;
locked rows remain unopened.

Documented shape is(N,4096,12),400Hz, with canonical lead order
I,II,III,aVR,aVL,aVF,V1–V6. The documentation describes centered7s/10s
lengths2800/4000. Allowed Part17 records also include unpadded4096 and asymmetric
zero margins. Before any model fitting, the reader was corrected to recognize
centered2800 first, then centered4000, otherwise trim exact joint all-lead-zero
edge margins only. Require4000 remaining samples; discard shorter recordings
rather than extending them. All-zero or nonfinite recordings are separately
counted physical exclusions. Flat individual leads and internal zero intervals
remain included. Natural joint-zero margins can make this detector conservative;
native duration is not perfectly recoverable without original length metadata.
The failed first cache is preserved; fresh `shards_v2` outputs use the same rule.

Part17 allowed-row audit: SSL4030 assigned,3896 eligible,127 short and7 physically
invalid; pool600 assigned,588 eligible,11 short and1 physically invalid.
Flat-lead records retained:11 SSL and1 pool. This is one shard, not the complete
analytic cohort. Locked signal/label rows read:0. Final whole-release counts
require all18 shards. Apply the identical physical rule to the locked cohort
later, without consulting outcomes.

## Physical scale: evidence and explicit production-derived conversion

**Current rule: stored ×1024/2000.** The conditional0.5 assumption below failed
on the permitted references and is preserved as historical evidence. The author
adopted the label-blind [units amendment](UNITS_AMENDMENT.md) after all36 leads
passed its fixed correlation, lag and RMS criteria. New physical caches use
`shards_v3_units`; old caches and failed comparisons are retained unchanged.

The diagnostic-model README's description of scale is internally inconsistent,
so its prose alone is not used to calibrate mV. The dataset author's
[preprocessing README](https://github.com/antonior92/ecg-preprocessing#available-datasets-in-hdf5)
specifically states that CODE-15% was generated with scale2. The author's
[preprocess_ecg](https://github.com/antonior92/ecg-preprocessing/blob/master/ecgprep/preprocess.py)
applies that factor multiplicatively; its
[read_dict_tnmg/convert_to_mv](https://github.com/antonior92/ecg-preprocessing/blob/master/ecgprep/read_ecg.py)
returns physicalmV. The production-derived conversion is therefore stored
amplitude×0.5 to recovermV, **conditional on the documented scale2 applying to
these release files**. Inspect any actual file unit/scale attributes before
execution; contradictions stop preparation rather than trigger amplitude-based
rescaling. Do not infer units from model performance or typical waveform size.
Before SSL, require paired agreement with publisher-provided raw physical-mV
reference recordings whose IDs already belong to SSL/pool. The reference loader
copies physical WFDB prefix fields only and never reads diagnosis comments;
locked reference records are refused. The original strict comparison failed
after Part0 became available and is retained. The author-adopted gate and common
conversion are specified in the units amendment; no real SSL job starts without
that successful gate and the fully rebuilt cache.
No baseline filter or new lead synthesis is added. After removing padding and
convertingmV, reuse committed `phase3.signals.to_100hz_first10`, then only the
frozen PTB training normalization. Never fit CODE-based normalization.

## Endpoint scope

CODE target label: CD_strict =1dAVb OR RBBB OR LBBB. ST means sinus tachycardia;
it is not STTC, so no CODE STTC values are created. Source CD/STTC logits are
projected to their CD component for CODE adaptation/evaluation. The unused
STTC component is not assigned negative labels. Exact subtype equivalence and
annotation-negative limitations must be reported separately in the descriptive
harmonization analysis; generic RBBB/LBBB codes in other cohorts are not silently
promoted to complete subtypes. No mortality/survival analysis is part of Phase7.

## Complete allowed-role physical audit

All18 archives passed publisher MD5 and extracted-member CRC/SHA checks.
ssl: 233917 eligible exams / 160213 patients; 7719 short and 485 physically invalid exclusions; 656 flat-lead records retained.

pool: 33327 eligible exams / 22874 patients; 1165 short and 60 physically invalid exclusions; 111 flat-lead records retained.

The locked partition remains an assignment count only; no test eligibility or prevalence was read.
