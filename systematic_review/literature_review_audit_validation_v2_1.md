# Validation and statistical audit of AI-assisted exclusions

Version 2.1 · 16 December 2026 · Optional module for tasks with delegation or a quantitative claim. Does not replace statistical advice or method requirements.
Version 2.1: English translation of v2.0

## 1. Distinct targets

Define before observing data: unit, stage, human reference, target population, minimum recall R (0 < R ≤ 1), maximum absolute residual loss L (integer ≥ 0, if applicable), confidence 1−α and tolerance for substantive impact. No threshold is universal. In title/abstract, positive means forward to full text (including uncertain ones); in full text, it means meeting the criteria. Do not mix units or stages. A record eligible for the next phase is not equivalent to a finally included study. The audit does not measure losses prior to the formation of the corpus.

F5 validation estimates the performance of a configuration on held-out cases; F8 bounds losses in the finite set actually excluded. These are different inferences. An operational human standard may be fallible relative to substantive eligibility. The guarantee is relative to the reference classification assumed correct, not to the unknown universe of studies.

## 2. F5 held-out test

Fix metrics and thresholds per task. For screening sensitivity, with m independent and representative eligible cases, k correctly forwarded, use the one-sided exact binomial bound (Clopper–Pearson), at level 1−α. For k=m>0, lower bound α^(1/m). With 59/59 and α=0.05, bound ≈0.9505. With k=0, bound 0; m=0, not estimable. With results clustered by study or targeted selection, the simple binomial model may not be valid; use the corresponding design/estimator or declare the restriction. Do not confuse recall of the pilot corpus with that of the future application. Enrichment with positives does not directly estimate precision/prevalence; sample strata according to objectives and report the design. Do not use the same held-out sample to tune and to confirm. When there is a joint claim over validations or selection among repeatedly tested configurations, reserve alpha per eligible test and control the selection procedure; do not call each isolated test a global guarantee.

## 3. F8 hypergeometric audit

Freeze a set of N excluded records. K positives outside this set, complete and correctly classified at the same stage and unit. Sample n without replacement by simple random sampling, independent of eligibility status. Let M be the unknown total of positives among N; X the number found by the error-free reference. Then

P(X=j|M) = C(M,j) C(N−M,n−j) / C(N,n), with support max(0,n−(N−M)) ≤ j ≤ min(M,n).

Define M_U = largest integer M in [x,N] for which P(X≤x|M)>α. The distribution is stochastically increasing in M (coupling by making one additional record positive while keeping the same sample), so the non-rejected set is an interval up to M_U. By inversion of the one-sided discrete test, P_M(M_U≥M)≥1−α. It is not a posterior probability of M. The use of >α fixes the convention at the boundary. For a census, M_U=x; for n=0, M_U=N. If the sample is not random or the reference fails, the interpretation no longer holds in the stated terms.

Before recovery, recall = K/(K+M). After recovering all x positives found, recall = (K+x)/(K+M); the number of residual losses is M−x. In the coverage event M≤M_U, the corresponding lower bounds are K/(K+M_U) and (K+x)/(K+M_U), and residual losses are at most M_U−x. If the denominator of the bound is zero, recall is undefined: do not report 100%. If K=0 and M_U>0, the pre-recovery bound is zero (when true recall is defined). There is no defined recall if K=M=0. Approval may depend on zero absolute loss, without a recall claim, if the protocol so fixes. Recovering requires actually recording and forwarding each positive.

Joint criteria when both were prescribed:

- Pre-recovery: K/(K+M_U)≥R and M_U≤L.
- Post-recovery: (K+x)/(K+M_U)≥R and M_U−x≤L.

If the denominator is zero, do not declare that the recall criterion was met. The post-recovery algebraic equivalence is M_U≤(K+x)/R−K, provided the denominator is positive. L is an independent substantive tolerance, not simply the value derived from R. The condition on impact on the synthesis is another assessment; not even the two inequalities together certify it.

## 4. Prior planning and example

With zero findings and a perfect reference, P(X=0|M)=C(N−M,n)/C(N,n). To prove M_U≤m, reject M=m+1, that is, P(X=0|m+1)≤α (if m<N). Choose the smallest n that satisfies this; the computation is monotonic in n. If m≥N, n=0 suffices for that absolute bound. If m<0, the target is impossible. With m=0, n≥ceil((1−α)N). With K>0, for zero findings and recall R, m=floor(K(1−R)/R), further limited by L if present. K is unknown before screening: plan scenarios, do not guarantee a size. If K=0, zero findings do not demonstrate positive recall. If the required n is nearly equivalent to a full review, prefer reviewing everything or not delegating. A sample planned for zero findings does not guarantee approval: other x may require review.

Example inherited from v1.3: N=3000, n=600, K=120, α=0.05.

| x | s (see §5) | M_U | recall before | recall after (full recovery) |
|---:|---:|---:|---:|---:|
| 0 | 1 | 13 | 0.902 | 0.902 |
| 0 | 0.9 | 15 | 0.889 | 0.889 |
| 0 | 0.8 | 17 | 0.876 | 0.876 |
| 1 | 1 | 21 | 0.851 | 0.858 |

For R=0.95 and zero findings, m=6; minimum n=1044. For R=0.98, m=2; minimum n=1895. With K=20, n=600 and x=0, bound 20/33≈0.606. For R=0.95 with K<19, m=0 (K positive). The binomial approximation 1−α^(1/n) ≈3/n for α=0.05 serves only for scale; use the finite one for decisions. The included calculator reproduces these values; its tests are software tests, not validation of the reference or of the protocol.

## 5. Imperfect human sensitivity

As a scenario, suppose that, given the j true positives sampled, each is detected independently with common probability s, with no false positives. Then Y|X=j ~ Binomial(j,s), P(Y≤x|M,s)=Σ_j P(X=j|M)P(Bin(j,s)≤x). Invert the tail in M to obtain M_U(s). With s=1, §3 is recovered; with s=0 there is no information and only x=0 is compatible. With a census and s<1, M_U may be larger than x. The same monotonicity holds in the model by coupling of detections. The bound is also conditional on K being complete/correct and on x true positives being recovered. Use an s justified for the excluded set, not a global average without evidence. Do not estimate s from the finding count itself without additional information. False positives, dependence, heterogeneity and systematic errors shared between human and AI are not handled by this formula. Double human review also does not prove absence of error. If the model is not defensible, limit claims to the operational reference standard or increase supervision/adjudication; do not describe sensitivity analysis as an unconditional conservative guarantee. If s is estimated, its uncertainty requires its own treatment for a joint guarantee.

## 6. Batches, stages, re-audit and joint confidence

For a previously defined family of claims, assign α_i>0 with Σα_i≤α_global (Bonferroni). The union inequality does not require independence, but each bound must be valid under its own design, including conditionally on the history if used adaptively. Do not confuse per-batch confidence with confidence of the review. For disjoint batches, same unit/stage, compatible reference and counts K_i without overlap, on the simultaneous event:

- total initially excluded positives ≤ Σ M_U,i;
- total residual ≤ Σ (M_U,i−x_i);
- post-recovery recall ≥ (Σ K_i+Σ x_i)/(Σ K_i+Σ M_U,i), if the denominator is positive.

A simple random sample of the frozen union allows a single pooled hypergeometric bound. With stratified samples, use simultaneous bounds per stratum and sum them, or a joint method that handles the unknown allocation of positives; do not treat a stratified sample as simple or presume a single convolution with unknown per-stratum totals. If there is dependence among records of one study, the formula still describes a finite population of records with fixed labels; it does not turn into per-study inference.

For several stages, define family and budgets separately. Add losses across stages only if units and positives are aligned, sets are disjoint and the final denominator is known/bounded; otherwise report per stage. Do not automatically multiply title/abstract and full-text recalls, since the targets may differ. Nothing here covers search losses or studies without text.

Re-audit: freeze the residual, preserve still-valid human decisions, remove already-read records, update K and N, sample again. Example: after an audit with x recovered positives, they move into K; do not add x again. If criteria changed, reassess the relevance of previous decisions. If accepting among multiple attempts or examining growing samples, define alpha per attempt/stage before the result, or use a sequential procedure with demonstrated validity. A new sample by itself does not solve multiplicity. In a living review, a sequence α_i=α_global/2^i for i≥1 is an example of a summable budget, potentially conservative. The code checks the sum of alphas; it does not design sequential inference or validate adaptive decisions.

## 7. Other audits and impact analysis

For non-critical extraction or justifications, when the method permits, sample studies without replacement and mark each study with at least one error in the predefined list of fields. Apply the hypergeometric bound to the number of studies with an error; divide by N for a rate. Do not assume independent fields. Critical fields and judgments subject to double review follow the required full verification. False negatives and critical errors demand cause analysis, identification of dependent batches and correction. Simulate the effect of plausible losses, including high-weight studies and opposite directions; do not interpret scenarios as automatic correction of bias.

## 8. Using the calculator and its limits

`python audit_calculator.py example`; `python audit_calculator.py limit --N 3000 --n 600 --x 0 --K 120 --R 0.95 --s 1`; `python audit_calculator.py plan --N 3000 --K 120 --R 0.95`; `python -m unittest -v test_audit_calculator.py`.

For s=1 it uses integer/rational comparison with the hypergeometric tail, with no floating-point approximation in the acceptance test. For 0<s<1 it uses SciPy with numerical evaluation, not certified arithmetic; boundaries close to α are flagged for external verification. Requires Python 3.10+; SciPy only for imperfect s. Binary search over M and n; the cost of the coefficients can be high for very large corpora. The sample size planner is for s=1 and zero findings. It does not implement a per-study estimator, correction of the human reference or impact analysis. The code by itself authorizes no exclusion. Check the plan and boundary cases with a statistician before consequential application.
