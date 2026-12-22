# PC-3956 • Recovering a curved spacetime slab from one finite order

The principal manuscript is [PC3956.pdf](output/pdf/PC3956.pdf) and the editable source is [PROOF.md](PROOF.md). Version 1.2 is dated 22 December 2026. It incorporates the Section 5 literature attribution to Mathias Braun (`arXiv:2507.01907v1`, Theorem 1.4 and Lemma 2.10), presenting exact one-intensity identifiability as an alternative derivation of Braun's theorem while highlighting the quantitative total variation bound (14) and finite-density slab reconstruction estimates, and retains the Section 8 scale bound 25a < min(1, inj(S)).

## Claims and inputs

* Sections 1–5 give a cubic order algorithm, explicit finite-density error exponents, the quantitative total variation lower bound (14), and an alternative derivation of Braun's exact identifiability conclusion (`arXiv:2507.01907v1`, Theorem 1.4 and Lemma 2.10) at one known intensity. Bounds for geometry and local volume comparison, the density and a tolerance are inputs. No spacetime coordinates enter the directed time estimator.
* Sections 6–7 give a confidence criterion and a finite smooth-model search with slack on the time-dependent three-torus class. The search can be prohibitively expensive. Rejection only rules out a survivor of that finite test.
* Section 8 reconstructs ordinary spatial distances in ultrastatic slabs. Section 9 compares all compatible smooth models on the entire closed slab using matched local coordinates. The theorem uses bounded geometry, a uniform injectivity radius for the initial spatial metric and a global synchronous time. The geometry estimates contain class-dependent constants.
* Section 10 reports a numerical check. Confidence penalties zero most short intervals for that finite draw. This is a check of the order algorithm and a one-sided estimate. It does not implement the finite continuum search or certify the sharpness of the asymptotic exponents.

## Reproduction

Use Python with NumPy. The reference run used Python 3.12.13 and NumPy 2.5.5. Run in this directory with assertions enabled.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 python3 check.py > comparison.txt
diff -u check.log comparison.txt
~~~

Small floating-point differences in the random-order comparison are possible on other platforms. The test includes independent counting and path routines, followed by an ultrastatic product of a round sphere and a circle with uniformly random Poisson events. The input to the estimator is a list of Python integers, with bit j of row i indicating strict chronology i before j. The function checks that the supplied relation is transitively closed. Future rows may be in any common labelling.

For the paper, compile the included TeX twice with pdfLaTeX using the supplied witness figure. The driver also regenerates the TeX and vector figure from Markdown via Pandoc, PyPandoc, ReportLab and PyPDF. The reference versions of the last three are 1.17, 5.1.3 and 7.4.2.

~~~sh
python3 make_paper.py
~~~

The source bibliography gives the primary documents. The review of the earlier papers used Physics Commons issues 375, 706 and 2702 with comments, and the original manuscripts of Madsen. External papers and third-party submissions are omitted from this archive.

## AI trajectory

- Chronological sanitized trace: [trace/session_trace.jsonl](trace/session_trace.jsonl) (61 UTC events across 3 sessions)
- Overview: [AI_TRAJECTORY.md](AI_TRAJECTORY.md)
