# Algebraic degrees and an alternative to the Open Math Agents proof of Mathar's binomial-sum recurrence

Build the note with `tectonic note.tex` (Tectonic 0.17.0), or run
`pdflatex note.tex` twice with Latin Modern, AMS-LaTeX, `booktabs`,
`geometry`, `hyperref` and `xurl` installed. The bibliography is embedded.

Run `python3 check.py` with Python 3.8 or later. The checker uses exact
integer arithmetic to compare every coefficient in six polynomial certificates,
the lag-three dependence identity and the A116881 differential identity.
It also checks the seven recurrences by direct summation from the first
defined index through n = 100.

The written proof uses the rational parametrization in equation (3).
The [Lean declaration `MatharA386844.result`](https://github.com/the-omega-institute/trureturing/blob/742ce086eb9c8e6e36cde0fcdf712f63260c045c/D5/S3/ArithSums/MatharA386844.lean#L454)
proves Theorem 1: the lag-3 recurrence for every n ≥ 3, the lag-2
recurrence for every n ≥ 2, and D-finiteness of the complete ordinary
generating series of the defining sum.

The other Lean declarations cited in the note cover both recurrences for
the neighboring m=2 and m=4 sums, the lag-three recurrence for m=3 and
the recurrence for the coefficients of the generating function in A116881.
The exact algebraic degree, common generating function, hypergeometric
expression, equivalence and asymptotic have written proofs.

License: CC BY 4.0.
