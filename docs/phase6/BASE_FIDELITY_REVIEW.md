# DMV-MAT base (re-implemented from the paper)

Authority: Cui et al., *IEEE TNNLS* 36(2), 2917–2930, [DOI 10.1109/TNNLS.2024.3350085](https://doi.org/10.1109/TNNLS.2024.3350085). The user authorized a local published PDF. Fig. 2 (printed p. 2920), MAT/Eqs. (5)–(9) (p. 2921) and Algorithm 1 (p. 2922) were inspected as rendered pages and extracted text. The PDF, reading renders and extracted text remain private/gitignored; no paper figure or long passage is redistributed.

The baseline is named **DMV-MAT base (re-implemented from the paper)**, never unchanged released code or an exact numerical reproduction of the EEG experiment. The initial missing-paper blocker is resolved by the supplied PDF. Existing M1–M5 classification fits retain their recorded numerical code; paper-based additions are isolated.

## Specified method retained

Fig. 2 has parallel shallow/deep branches and one classifier. G1 uses 40-filter temporal and all-channel spatial convolution/BN, squaring and 75-sample average pooling. G2 has 25-filter temporal/spatial convolutions, then 50/100/200-filter convolutions with the three orange max-pool arrows after these stages. Eqs. (1)–(4) sum biased multikernel MMD over modules and add it to classification loss. Eqs. (6)–(8) use **L1**, class centers and class-balanced within-class scatter. Keep the literal C(C−1) denominator in Eq. (6), without adding a factor of two. Eq. (9)/Algorithm 1 form two GMM clusters; the lower-mean group freezes and the remaining modules/classifier fine-tune.

Notation warning: Eq. (5) calls domain discrepancy S_c and Eq. (8) calls the discriminability ratio S_d, while Fig. 4/surrounding vector notation differ in ordering. Evidence uses explicit `domain_mmd` and `discriminability_ratio` fields. Coordinate permutation does not constitute a new method.

## Explicit choices where details are absent, ambiguous or necessarily adapted

All choices below precede real Base fitting. They are not attributed to the authors where the paper does not fix them.

| Point | Fixed implementation | Basis / limitation |
|---|---|---|
| Input | E=12, T=1000, 100 Hz/10 s; canonical lead order | Requested ECG adaptation; sample-based temporal kernels have different physical durations from 250 Hz MI |
| Convolutions | Valid padding, stride1; first temporal layers biased, remaining spatial/temporal layers bias-free | Padding/strides/biases not fully specified by Fig. 2 |
| G1 pool | Kernel75, stride15 | Explicit conventional shallow-ConvNet setting; stride is not given in Fig. 2 |
| G1 nonlinearities | Square → average pool → log, clamp1e-6 | Log explicitly required by the user; clamp is a numerical choice |
| G2 pooling | Three kernel3/stride3 pools after 50/100/200 convolutions | Positions follow Fig. 2; pool size/stride are explicit choices |
| Activations/dropout | Deep ELU, dropout.5 before deep temporal stages and after shallow log | Conventional MI settings; exact placement/rate not fixed by Fig. 2 |
| BatchNorm | PyTorch defaults; frozen running buffers during transfer | Numerical defaults not specified; user requires persistent frozen BN |
| Classifier | Flatten G1=2480, G2=6400; concatenate8880; linear5/2 outputs | No extra adaptive pool or hidden fusion added to Base |
| Parameter counts | 335150 five-class; 308507 two-output | Executable ECG count, not a reported EEG count |
| ECG task | Independent sigmoid/BCE instead of exclusive MI/CE | Required multilabel task adaptation; unknown is never negative |
| Five-class training | Classification only, no target population/MAT | PTB benchmark has no adaptation domain; M6/M7 are transfer-only |
| Source schedule | Project50 epochs/AdamW/OneCycle; fold9 AUROC (five-class), AP/BCE (transfer) selection | User's common protocol; differs from Algorithm1 accuracy/patience/epoch limit |
| Aligned loss coefficient | 1×sum module MK-MMD | Literal Eq. (4); do not silently substitute prior selected lambda.1 |
| M6 replacement | .1×source–source MK-MMD instead of source–target loss | User's Phase4C amendment; changes second-domain identity and weight, not a pure gradient-only causal contrast |
| Kernel | Four equal Gaussian kernels, multipliers.5/1/2/4, detached pooled-positive median squared-distance scale | Paper fixes Gaussian mixture/weights summing to1, not these numerical bandwidth settings; matches project kernel recipe |
| MMD estimate | Biased V-statistic including diagonals and separate source/target denominators | Eq. (2); source128/second32 batches |
| Module features | Flattened G1/G2; view/fusion output vectors for ECG variants | Additional view/fusion modules are deliberate cumulative changes |
| MAT target set | All already-budgeted F∪G labels, also used in fine-tuning | Algorithm1 target training data; no A/B labels select masks |
| MAT source anchor | Fixed label-blind128 source records, seed80203+source seed | Tractable empirical-distribution approximation; identical anchors across methods |
| Centers | Arithmetic feature-vector class means | Complete executable center definition for this multilabel task is absent |
| Multilabel ratio | Apply binary Eqs. (6)–(8) to CD and STTC separately, average ratios | Necessary extension; never make labels mutually exclusive |
| Invalid geometry | Absent binary class, zero inter-center distance or nonfinite score → SHARE all, train head | Explicit fail-closed abstention; no negative imputation or favorable redraw |
| GMM input scaling | Raw two-score vectors, no z-score transformation | Eq. (9) does not specify a rescaling |
| GMM numerics | Two full-covariance components, ridge1e-6, n_init10, max_iter200, seed80202 | Not numerically fixed by paper; ridge supports the two-module case; nonconvergence stops |
| Lower-mean orientation | Smaller arithmetic mean of centroid coordinates freezes; identical-score degeneracy abstains | The text does not fully order a two-dimensional mean; reduction rule explicit |
| Fine-tuning | 200 updates, AdamW3e-4 constant, replacementbatch32, recorded episode seeds; head always trains | User's common project settings rather than EEG stopping schedule |
| Normalization | Existing source-training-only statistics | No target/test normalization refit |

## Released MI code differences

The released [MI source script](https://github.com/YangLibuaa/DMV-MAT/blob/main/github_model/MI/d_s_source.py) imports missing model/experiment implementations. The released [adaptation script](https://github.com/YangLibuaa/DMV-MAT/blob/main/github_model/MI/adpation.py) uses ratio cutoffs for MI and Jensen–Shannon scoring; its seizure branch references a missing GMM module. These are known code/paper differences, not invented upstream details. Phase 6 follows the authorized paper specification.

The initial `transfer.py:mat_mask` remains a labeled, synthetic-only provisional prototype; real paper-based MAT uses the L1/raw-GMM implementation. No historical result or already-running classification recipe is changed to make it conform retroactively.
