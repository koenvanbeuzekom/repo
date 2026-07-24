---
source: "Statistical Power Analysis for the Behavioral Sciences"
author: "Jacob Cohen"
chapter: 10
title: "Set Correlation and Multivariate Methods"
tags: [cohen, power-analysis, statistics]
---

# Chapter 10: Set Correlation and Multivariate Methods

CHAPTER 10 
Set Correlation and Multivariate Methods 
10.1 INTRODUCTION AND USE 
The introduction to the preceding chapter described how multiple regres
sion and correlation analysis (MRC) has come in recent years to be under
stood as a flexible data-analytic procedure because of its generality. The ex
amples in that chapter demonstrated that it subsumed as special cases not 
only simple correlation and regression, but also the analysis of variance 
(ANOV A) and the analysis of covariance (ANCOVA). Moreover, its gener
ality makes possible novel analytic forms, for example, the Analysis of Par
tial Variance (see, for example, Cohen & Cohen, 1983, pp. 403-406, and ex
ample 9.8). 
As a data-analytic system, MRC is general because it is a realization of 
the univariate general linear model, univariate because however many inde
pendent variables it may employ, it deals with only one dependent variable 
at a time. The multivariate general linear model is a further generalization 
that deals with sets of dependent variables simultaneously. Each standard 
univariate method, e.g., ANOVA, ANCOVA, has its analogous 
multivariate method, multivariate analysis of variance (MANOV A), and 
multivariate analysis of covariance (MANCOV A). In the mathematics, the 
N values of a single variable are replaced by theN sets (vectors) of values of a 
group of variables and the latter are treated simultaneously by 
matrix-algebraic operations. 
Set correlation (SC) is a realization of the multivariate general linear 
model and thus a generalization of multiple correlation (Cohen, 1982). 
Cohen & Cohen (1983) and Pedhazur (1982) serve as general references to 
467

468 10 SET CORRELATION AND MULTIVARIATE METHODS 
MRC as a general (univariate) data-analytic system. SC can employ all the 
coding devices, error models, and analytic strategies of MRC not only for in
dependent variables, but also for dependent variables. Most important, the 
use of partialling (residualization) of sets by other sets, used for a variety of 
purposes in MRC for independent variables, becomes available for the de
pendent variables as well in SC. 
The fact that SC is a multivariate generalization of MRC, which is in 
turn a generalization of the standard univariate methods, makes of SC a 
flexible data-analytic tool that subsumes contemporary standard methods as 
special cases and makes possible the generation of novel procedures that are 
uniquely appropriate to the special circumstances cast up in research in be
havioral science. 
An extensive exposition of SC is obviously beyond the scope of this chap
ter. The reader will need to refer to the basic reference, Cohen (1982), which 
is reprinted in Cohen & Cohen (1983, Appendix 4). Unbiased (shrunken) es
timators of measures of set correlation are given by Cohen & Nee (1984). A 
personal computer program for SC, SETCOR, is a SYSTAT supplementary 
module (Cohen, 1989), and a Fortran IV program for SC is described by Cohen 
& Nee (1983). 
Although this chapter is oriented toward SC, which provides its frame
work, the power-analytic procedures for the standard multivariate methods 
are covered as special cases. 
10.1.1 MULTIVARIATE R2v,x· Many measures of association between 
two sets of variables have been proposed (Cramer & Nicewander, 1979; 
Cohen, 1982). Of these, R2v,x• the multivariate R2 between a set Y made up 
of kv variables and a set X made up of kx variables, a direct generalization of 
multiple R2, provides the basis for the effect size measure used in this chap
ter. Using determinants of correlation matrices, 
(10.1.1) R2v,x = 1 
where Rvx is the full correlation matrix of the Y and X variables, 
Rv is the matrix of correlations among the variables of set Y, and 
Rx is the matrix of correlations among the variables of set X. 
This equation also holds when covariance or sums of products matrices re
place the correlation matrices. 
R2 v,x may also be written as a function of the q squared canonical corre
lations (CR2) where q = min (kv, kx), the number of variables in the smaller 
ofthe two sets:

10.1 INTRODUCTION AND USE 469 
(10.1.2) 
R2 Y,X is a generalization of the simple bivariate r yx• and is properly inter
preted as the proportion of the generalized variance or multivariance of set Y 
accounted for by set X (or vice versa, because like all product-moment corre
lation coefficients, it is symmetrical). Multivariance is the generalization of 
the univariate concept of variance to a set of variables and is defined as the 
determinant of the set's variance-covariance matrix. One may interpret pro
portions of multivariance much as one does proportions of variance of a sin
gle variable. Indeed, in the multivariate context of this chapter, the 
term "variance" when applied to a set of variables should be understood to 
mean "generalized variance" or "multivariance." R2 v,x may also be inter
preted geometrically as the degree of overlap of the spaces defined by the 
two sets, and is therefore invariant over nonsingular transformations (rota
tions) of the two sets, so that, for example, R2 v,x does not change with 
changes in the coding of nominal scales. See Cohen (1982) for the justifica
tion of these statements and a discussion of these and other properties of 
R2v,x· 
Sets Y and X are to be understood as generic. Set Y may be a set of depen
dent variables 0, or a set of dependent variables 0 from which another set C 
has been partialled, represented as D•C. Similarly, set X may be a set ofinde
pendent variables 8, or a set of independent variables 8 from which another 
set A has been partialled, 8•A. Note that because the number of variables in 
set X, kx, is not affected by partialling, kx = k8 for all types of association. 
Similarly, ky always equals k0 . 
There are thus five types of association possible in SC: 
Set Y-Dependent Set X-Independent 
Whole: set 0 with set B 
Partial: set D•A with set B•A 
Y semipartial: set D•C with set B 
X semipartial: set D with set B•A 
Bipartial: set D•C with set B•A 
Following an SC analysis, further analytic detail is provided by output 
for MRC analyses for each generic y variable on the set of generic x variables 
(and the reverse), y and x being single variables in their respective sets. Thus, 
it is for the individual variables, partialled or whole depending on the type of 
association, that the regression and correlation results are provided. 
10.1.2 SIGNIFICANCE TESTING: WILKS L AND THE RAO F TEST. 
There are several approaches to testing the null hypothesis in multivariate 
analysis (Olson, 1976). Stevens (1986) provides an excellent discussion of

470 I 0 SET CORRELATION AND MUL TIV ARIA TE METHODS 
these (and of multivariate analysis, generally) and concludes that the major 
alternatives are of comparable power and robustness (Olson, 1974). I have 
chosen the approach using Wilks' L (or lambda) and the Rao F test because it 
is a generalization of the conventional F test for proportion of variance in 
MRC (9.1.2), because in several cases Lis the complement of R2v,x• and be
cause it is reasonably robust (Cohen, 1982). 
A fundamental function for significance testing and effect size measure
ment in multivariate analysis is Wilks' (1932) lambda or likelihood ratio, 
(10.1.3) L = lEI 
IE+HI 
where E is an error matrix, and 
His an hypothesis matrix. 
Like R2 v,x• L is invariant over changes in the scaling of the matrix elements: 
In conventional MANOV A and MANCOV A, these matrices are expressed 
in terms of sums of squares and products, and in SC, as covariance or corre
lation matrices. The values for H and E depend on the type of association 
and error model used (Cohen & Cohen, 1983; Cohen, 1982): 
Model 1 error. The residual variance remaining in set Y after the vari
ance associated with sets Band A (when A exists) is removed. (This is exem
plified for MRC in Cases 0 and 1 in Section 9 .1.) 
Model 2 error. The residual variance of Model I error is reduced by re
moving from it the variance associated with a set G of independent variables 
not involved in the hypothesis. Error Model 2 is traditionally used, for ex
ample, when within cell error is used to test a main effect or interaction in 
ANOVA or MANCO VA (Sections 9.3.3, 10.3.5, 10.3.6). 
Cohen (1982, Table 2) gives the matrix expressions for Hand the error 
matrices of the two models for all five types of association. When Model I 
error is used, for all but the bipartial type of association, it can be shown 
that 
(10.1.4) L = 1 - R2Y,X• 
so that L is simply the complement of the proportion of set Y's generalized 
variance accounted for by set X; L thus measures degree of association back
wards: small values of Limply strong association, and conversely. 
Once Lis determined for a sample, Rao's F test (1975) may be applied in 
order to test the null hypothesis that there is no linear association between 
sets X andY (Cohen, 1982; Cohen & Nee, 1983; Eber & Cohen, 1987). As 
adapted for SC, the test is quite general, covering all five types of association 
and both error models. As should be the case, when kv (or kx) = 1, where 
multivariate R\x specializes to multiple R2y.x (or R2x.v), the Rao F test spe-

10.1 INTRODUCTION AND USE 471 
cializes to the standard null hypothesis F test for a proportion of variance in 
MRC (9.1.2). For this case, and for the case where the smaller set is made up 
of no more than two variables, the Rao F test is exact; otherwise, it provides 
a good approximation. 
(10.1.5) 
where 
(10.1.6) 
(10.1.7) 
(10.1.8) 
(10.1.9) 
F = (L- ItS -1)! , 
u 
u = numerator df = kv kx, 
v = denominator df = ms + 1 - u/2, where 
m = N -max (kc,kA + k0 ) - (kv + kx + 3)/2, and 
k2vk2x- 4 
k2v + k2x- 5 
except that when k2 v kx 2 = 4, s = 1. For partial R2 v.x• set A = set C, so kA = 
kc is the number of variables in the set that is being partialled, and for whole 
R2 v.x• neither set A nor set C exists. Set G is the set of variables used for 
Model 2 error reduction (see Cohen, 1982, and Section 10.3). Recall that kv 
is k0 and kx is k8 (because partialling has no effect on the number of vari
ables), and that kc, kA, and k0 are zero when the set does not exist for the 
type of association or error model in question. 
The statistical assumptions generalize from those described in Section 
9.1 for a test of a variance proportion: the variables in set X are taken as 
fixed and those of set Y are assumed to be multivariate normal, but the test is 
fairly robust against assumption failure (Olson, 1974). 1 
Note that all of the foregoing has been concerned with testing the null hy
pothesis using the sample R2 v.x value and sample values of hypothesis and 
error matrices given in formula (10.1.3). The value reported in standard 
multivariate computer output as Wilks' L (lambda) is the likelihood ratio of 
determinants of observed sample results, subject to significance testing. 
1 Although this test assumes multivariate normality for the Y set, preliminary Monte Carlo 
results suggest that the test is quite robust for samples of 60 or more, even for discrete binary or 
trinary distributions.

472 10 SET CORRELATION AND MULTIVARIATE METHODS 
10.1.3 SAMPLE AND POPULATION VALUES OF R2v,x· Working in SC, 
one quickly discovers that sample values of R2 v,x tend to run high. This is 
partly because, like all squared correlations (multiple R2, simple r'-), it is pos
itively biased; that is, on the average, it overestimates its population value. 
When the population R2 v.x = 0, the average or expected sample R2 v,x is a 
function solely of the numerator (u) and denominator (v) degrees of freedom 
of the F test and the s: 
(10.1.10) Exp0 (R2 v x) = 1 - ( _v_ ) 2 
. v + u 
(Cohen & Nee, 1984). It can be seen that as the product of the set sizes u in
creases relative to v (which is dominated by the sample size), Exp0 (R2 v,x) in
creases. For example, consider the case of whole association between sets of 
kv = 4 and kx = 5 variables for a sample of N = 60 cases. From Equation 
(10.1.9) (or Table 10.2.1 below), s = 3.32, u = 4 (5) = 20, and from 
(10.1.7) and (10.1.8), v = 170. Now, from (10.1.10), Exp0(R2v,x) = 1 
-(170/(170 + 20))3·32 = .31. This means that even when the population 
R2 v,x = 0, the average R2 v,xvalue of 60-case samples drawn from the popu
lation will be .31, an apparently impressive value. If N = 100, u and s re
main as before, but vis now 303, and Exp0 (R (R2v,x) = .19, still an appar
ently large value. 
When the population R2 v,x > 0, too, sample R2 v,x's exaggerate the pro
portion of variance accounted for, on the average. Cohen & Nee (1984, p. 
911) provide a "shrinkage" formula for sample R2 v.x• that is, an almost unbi
ased estimate of the population value, 
(10.1.11) 2 2 y + u ( ). 
Rv,x = 1 - (1 - R v,x) -Y- • 
Solving this equation for R2 v,x• we obtain an approximation of the expected 
(average) value of the sample R2 v.x for a given value of the population R2 v,x: 
(10.1.12) 2 2 v ( ). 
Exp1 (R v,x) = 1 - (1 - R v,x) v + u • 
Thus, for example, for the previous specifications (ky = 4, kx = 5, N = 60, 
which led to u = 20, v = 170, s = 3.32), when the population R2 v x = .20, 
the average sample R2v,x = 1 -(1 -.20) (170 /(170 + 20))3·32 = .45. 
Changing N to 100 (which makes v = 303) results in an average sample R2 v,x 
= .35. If we posit a population R2 v,x = .10, then for N = 60, Exp1 (R2 v,x) = 
.38, and for N = 100, it equals .27. Small wonder that sample R2 v,x's run 
high. The moral is that analysts should not be seduced by the relatively large

10.2 THE EFFECT SIZE INDEX: 12 473 
sample R2 v,x's they are likely to encounter to expect that population R2v,x's 
are similarly large. The sample R2 v,x is a biased estimate of its population 
value, potentially strongly so, and much more so than is the multiple R2 • In
cidentally, Equations (10.1.10), (10.1.11), and (10.1.12) specialize to the 
correct values for multiple R2, and simple r. For example, for multiple R2 , 
kv = 1, kx = u, so s = 1 and v = N -kx -1), so (10.1.11) becomes the 
standard Wherry shrinkage formula for R2 (Cohen & Cohen, 1983, pp. 
105-106). 
However, the tendency for R2 v,x's to be high is not entirely a consequence 
of the positive bias of sample values. Multivariate R2 v,x is cumulative in the 
same sense as multiple R2 is cumulative: just as a multiple R2 must be at least 
as large as the largest r between the (single) dependent variable and the kx 
independent variables, so must R2 v x be at least as large as the largest of the 
kv multiple R2 between the kv vari~bles and the set of kx variables or the kx 
multiple R2 between the kx variables and the set of kv variables. The addition 
of a variable can never result in the reduction of either multiple R2 or 
multivariate R2 v.x• and will almost always result in an increase. Such, how
ever, is not the case for f2 in SC, as the next section shows. 
10.2 THE EFFECT SIZE INDEX: J2 
Since SC is a generalization of univariate methods, we can generalize the 
f of ANOV A and f2 of MRC for use as the effect size (ES) measure in SC. 
The last section was concerned with sample results. Now, as has been the 
case throughout this book, we define the ES in the population. 
First, we restate Wilks' likelihood ratio: 
(10.2.1) _ lEI L-IE+ HI' 
but specify that E and H now refer to population error and hypothesis matri
ces. 
Then, we generalize the f2 signal to noise ratio as our ES measure: 
(10.2.2) f2 = L- liS - 1 
-·~IE+ HI -·~lEf 
- ·~lEf 
the latter form makes it apparent that it is a signal to noise ratio. Note the 
parallel to MRC: f2 defined on the population is the ES portion of the F test 
of equation (I 0.1.5). That equation (10.2.2) is in fact a generalization of the 
f2 of MRC can be seen when we specialize it for the MRC case where set Y

474 10 SET CORRELATION AND MULTIVARIATE METHODS 
contains a single variable: when kv = 1, whatever the value of kx, we see 
from (10.1.9) that s = 1. If s = 1 and equation (10.1.4) are then substituted 
in (10.2.2), the Model 1 error equations for f2 in MRC, (9.2.2) and (9.2.3), 
result. 
10.2.1 f2 , s, L, AND R2 v,x· The relationship between f2 and R2 v,x is 
complex. First, f2 is a function of the sth root of L, where sis the function of 
kv and kx given in Equation (10.1.9) (and is not in general an integer). Sec
ond, Lis a function of the determinants of the population hypothesis and er
ror matrices (10.2.1), and these vary with type of association and error 
model (formulas given in Cohen, 1982, Table 5). Since R2 v,x is a relatively 
accessible proportion of variance measure, and because in simple cases, L is 
the complement of R2 v,x (10.1.4), it is conceptually useful to seek an under
standing of f2 by means of these "R2-complementary" cases. 
First considers. Table 10.2.1 provides solutions of equation (10.1.9) for 
some values of kv and kx; it gives s as a function of the sizes of the two sets. 
Since (10.1.5) is symmetrical in kv and kx, the two are interchangeable. Re
call that q = min(kv, kx). When q equals 1 (as in MRC) or 2, s = q. For q > 
2, s < q. With q held constant, as the larger set increases, s approaches q. 
Note particularly that the size of the smaller set strongly influences the value 
ofs. 
In turn, s strongly influences the effect size, f2 , as can be seen in formula 
(10.2.1). Table 10.2.2 shows how f2 varies as a function of sand L. The table 
also gives the R2 v,x values for the R2-complementary cases. (Remember that 
these are population R2 v,x values, smaller than the sample values one en
counters in practice-see Section 10.1.) Note how for values of R2v,x < .10, 
f2 becomes very small when s increases to 4 or 5; i.e., when the smaller set 
contains 5 variables (see Table 10.2.1). Even fairly robust R2 v,x values of .25 
to .50 dwindle to quite modest f2 values when s is as large as 5 and to rather 
small values when sis as large as 10. 
Thus, Tables 10.2.1 and 10.2.2 teach us the first lesson about power in 
multivariate analysis: there is a price to be paid in ES magnitude in the em
ployment of multiple dependent variables with multiple independent vari
ables. When set X accounts for what appears to be a substantial proportion 
of the (generalized) variance of set Y, say = .30, if set Y contains 5 variables 
and set X no fewer, s = 4, and f2 = .09 or less. Note that for the same pro
portion of variance, when there is only one dependent variable, i.e., in the 
(univariate) multiple correlation case, no matter how many variables in set 
X, s = 1, and f2 = .43, a value larger than the R2v,x of .30. Note further that 
when kv ( = q) goes from 1 to 2, for the same .30 proportion of variance, f2 
drops to .20. 
Large set sizes have a negative effect on power not only through their ef
fect on f2, but also through their effect on u, the numerator df. As noted

-~ 
N 
--1 
:z:: 
trl 
Table 10.2.1 trl 
s as a Function of ky and kx ~ n 
ky --1 
Cll 
1 2 3 4 5 6 7 8 9 10 12 14 16 20 30 50 N 
kx trl 
1 1 z 
2 1 2 t:) 
trl 
3 1 2 2.43 ~ 
4 1 2 2.65 3.06 -" 
5 1 2 2.76 3.32 3.71 
6 1 2 2.83 3.49 4.00 4.39 
7 1 2 2.87 3.62 4.21 4.69 5.08 
8 1 2 2.90 3.69 4.36 4.92 5.39 5.77 
9 1 2 2.92 3.75 4.47 5.10 5.63 6.08 6.46 
10 1 2 2.94 3.79 4.56 5.24 5.83 6.34 6.78 7.16 
12 1 2 2.95 3.85 4.68 5.44 6.12 6.74 7.28 7.76 8.56 
14 1 2 2.97 3.89 4.76 5.57 6.32 7.01 7.64 8.21 9.18 9.96 
16 1 2 2.97 3.91 4.81 5.67 6.47 7.21 7.90 8.54 9.66 10.59 11.37 
20 1 2 2.98 3.94 4.88 5.79 6.64 7.47 8.43 8.99 10.34 11.52 12.54 14.18 
30 1 2 2.99 3.98 4.94 5.90 6.83 7.75 8.64 9.51 11.17 12.72 14.15 16.67 21.24 
50 1 2 3.00 3.99 4.98 5.96 6.94 7.91 8.87 9.82 11.68 13.49 15.25 18.58 25.74 35.37 
5t

476 10 SET CORRELATION AND MULTIVARIATE METHODS 
Table 10.2.2 
12 as a function of s and L or R2v,x 
R2v,x 
.04 .06 .08 .10 .12 .15 .20 .25 
L 
s .96 .94 .92 .90 .88 .85 .80 .75 
1 04 06 09 11 14 18 25 33 
2 02 03 04 05 07 08 12 15 
2.5 02 03 03 04 05 07 09 12 
3 01 02 03 04 04 06 08 10 
3.5 01 02 02 03 04 05 07 09 
4 01 02 02 03 03 04 06 07 
4.5 01 01 02 02 03 04 05 07 
5 01 01 02 02 03 03 05 06 
5.5 01 01 02 02 02 03 04 05 
6 01 01 01 02 02 03 04 05 
6.5 01 01 01 02 02 03 03 05 
7 01 01 01 02 02 02 03 04 
8 01 01 01 01 02 02 03 04 
9 00 01 01 01 01 02 03 03 
10 00 01 01 01 01 02 02 03 
12 00 01 01 01 01 01 02 02 
15 00 00 01 01 01 01 01 02 
20 00 00 00 01 01 01 01 01 
30 00 00 00 00 00 01 01 01 
R2v,x 
.30 .40 .50 .60 .70 .80 .90 
L 
s .70 .60 .50 .40 .30 .20 .10 
1 43 67 100 150 233 400 900 
2 20 29 41 58 83 124 216 
2.5 15 23 32 44 62 90 151 
3 13 19 26 36 49 71 115 
3.5 11 16 22 30 41 58 93 
4 09 14 19 26 35 50 78 
4.5 08 12 17 23 31 43 67 
5 07 11 15 20 27 38 58 
5.5 07 10 13 18 24 34 52 
6 06 09 12 16 22 31 47 
6.5 06 08 11 15 20 28 43 
7 05 08 10 14 19 26 39 
8 05 07 09 12 16 22 33 
9 04 06 08 11 14 20 29 
10 04 05 07 10 13 17 26 
12 03 04 06 08 11 14 21 
15 02 03 05 06 08 11 17 
20 02 03 04 05 06 08 12

10.2 THE EFFECT SIZE INDEX: f2 477 
with regard to the power tables in Chapter 9, power decreases as u increases. 
Now in SC, as Equation (10.1.6) shows, u is equal to the product of the two 
set sizes. Thus, the effect of having many variables in either set takes its toll 
in power not only through the increase in s with its attendant decrease in 12, 
but also through the increase in u. Multivariate or otherwise, the same old 
principle applies-the fewer variables the better-less is more (Cohen & 
Cohen, 1983, pp. 169-171). 
1 0.2.2 "SMALL," "MEDIUM," AND "LARGE" 12 VALUES. The simplicity 
and familiarity of univariate ES measures has made the setting, explanation, 
and exemplification of operational or conventional definitions of small, me
dium, and large ES in the earlier chapters a comparatively easy task. With its 
dependence on set sizes and Wilks' L or R2 v,x• 12 is neither simple nor famil
iar, nor is there much literature available from which to draw examples. 
In the interest of consistency and continuity, we shall employ the same 
values as were used in the operational definitions for MRC. The implica
tions of this are most readily perceived in the R2-complementary cases. We 
have seen in Table 2.2.2 how a given R2 v,x results in diminishing values of 12 
ass increases. Now, the relationship will be reversed and we shall see, for ex
ample, how 12 for MRC (in the present context, where s = 1) implies a 
smaller (possibly much smaller) proportion of variance (R2 v,x) than the same 
12 in SC, where, with at least two variables in each set, s ~ 2 (see Table 
10.2.1). 
The value of L or R2 v,x implied by any given 12 can be found by rewriting 
(10.2.2) as 
(10.2.3) 
which, when L = 1 - R2 v,x becomes 
(10.2.4) 
Table 10.2.3 gives the solution of these equations: the R2v,x (or 1 - L) 
values implied by 12 ass increases. As the size of the smaller set, and there
fore s, increases, any given level of the effect size, 12, implies increasing 
R2 v,x· Table 10.2.3 will facilitate our understanding of the operational defi
nitions of small, medium, and large f2 values in terms of the implied R2v,x 
(and 1 - L) values. 
Small Effect Size: f2 = .02. In MRC, this implies R2 = (.0196 =) .02 (see 
Section 9.2.2), as can be seen for s = 1 in Table 10.2.3. In SC, for 2 depen
dent variables (s = 2), 12 = .02 implies R2 v,x = .04, still small, but twice as 
large as for MRC. For large sets, let us say, for example, when kv = 6 and kx 
= 8, s "" 5 and 12 = .02 implies R2 v,x = .10.

478 10 SET CORRELATION AND MULTIVARIATE METHODS 
Medium Effect Size: f2 = .15. While in MRC (where s = 1), this implies 
R2 = .13, even for a modest s = 2, f2 = .15 implies R2v,x = .25 (Table 
1 0.2.3). We are not accustomed to thinking of .25 of the variance amounting 
to only a medium ES- for a simple bivariate ..Z, that was defined as a large 
effect (see Section 3.2.1). For large set sizes, say, when s = 5, f2 = .15 im
plies R2 v,x = .50. Again we see how severely a proportion of variance is dis
counted under the stress of large set sizes. 
Large Effect Size: f2 = .35. In MRC, this implies R2 = .26. In SC, for s 
= 2, f2 = .35 implies R2v,x = .45. Consider a somewhat larger value of s: 
for example when s = 4, which occurs when kv = 5, kx = 6 (Table 10.2.1), 
f2 = .35impliesR 2v,x = .70. Whens ""7(say,forkv = 8,kx = 14,orforkv 
= 7, kx = 50 or more, see Table 10.2.1), a large effect implies R2 v,x = .88. 
I am even more diffident in offering the above operational definitions 
for f2 in SC than for the other ESs in this book. Because of the novelty of 
SC and the neglect of the issue of the size of multivariate effects in standard 
methods, the definitions offered stem from no more reliable a source than 
my intuition. With the accumulation of experience, they may well require re
vision (I suspect downward). 
Although Tables 10.2.1, 10.2.2, and 10.2.3 may be of some incidental 
use in facilitating calculation, they are offered primarily to help the reader 
get a feel for how set sizes influences and how s, in turn, mediates the rela
tionship between the effect size measure, f2, and R2 v.x (in the 
R2-comp1ementary cases) and L. They should be of some use in making deci
sions in research planning. 
10.2.3 SETTING f2 • There are several alternative routes by which one 
can arrive at the f2 value needed for power and sample size analysis: 
1. Using the Correlation Matrix and the SC program. The idea is to 
fool the SC program (Cohen & Nee, 1983; Eber & Cohen, 1987) into finding 
f2 (as well as the degrees of freedom) for the power analysis. First, posit the 
alternate-hypothetical population matrix of correlation coefficients for all 
the variables in the analysis and enter them into the program as if they were 
sample results. Then, for problems where power is to be determined (Section 
10.3), enter the specified value for N. When the program is run for the rele
vant type of association, it will produce a (phony) F ratio and the (correct) 
degrees of freedom (u and v). Since the L- 115 - 1 term of (10.1.5) equals the 
f2 given as (10.2.2), simple algebraic manipulation yields 
(10.2.5) 
Since power is fully determined by f2, u, and v (and a), this procedure will 
generally be preferred.

10.2 THE EFFECT SIZE INDEX: f 2 479 
Table 10.2.3 
R2v.x or 1 - L as a function of f 2 and s 
f2 
s .02 .05 .10 .15 .20 .25 .30 
1 02 05 09 13 17 20 23 
2 04 09 17 24 31 36 41 
2.5 05 11 21 29 37 43 48 
3 06 14 25 34 42 49 54 
3.5 07 16 28 39 47 54 60 
4 08 18 32 43 52 59 65 
4.5 09 20 35 47 56 63 69 
5 09 22 38 50 60 67 73 
5.5 10 24 41 54 63 71 76 
6 11 25 44 57 67 74 79 
6.5 12 27 46 60 69 77 82 
7 13 29 49 62 72 79 84 
8 15 32 53 67 77 83 88 
9 16 36 58 72 81 87 91 
10 18 39 61 75 84 89 93 
12 21 44 68 81 89 93 96 
15 26 52 76 88 94 96 98 
20 33 62 85 94 97 99 99 
30 45 77 94 98 100 100 100 
f2 
s .35 .40 .50 .60 .70 .80 .90 
1 26 29 33 38 41 44 47 
2 45 49 56 61 65 69 72 
2.5 53 57 64 69 73 77 80 
3 59 64 70 76 80 83 85 
3.5 65 69 76 81 84 87 89 
4 70 74 80 85 88 90 92 
4.5 74 78 84 88 91 93 94 
5 78 81 87 90 93 95 96 
5.5 81 84 89 92 95 96 97 
6 83 87 91 94 96 97 98 
6.5 86 89 93 95 97 98 98 
7 88 91 94 96 98 98 99 
8 91 93 96 98 99 99 99 
9 93 95 97 99 99 99 100 
10 95 97 98 99 100 100 100 
12 97 98 99 100 100 100 100 
15 99 99 100 100 100 100 100 
20 100 100 100 100 100 100 100 
30 100 100 100 100 100 100 100 
Decimal points omitted. Read as X.XX. 
R2v,x holds only for R2-complementary cases. See text. 
When the problem is determining N (Section 10.4), simply supply the SC 
program with the correlation matrix as above together with an arbitrary

480 10 SET CORRELATION AND MULTIVARIATE METHODS 
value for N, say, N = 1000. Substituting the F, u, and v produced by the pro
gram in (10.2.5) will yield the proper f2 . 
2. Using R2v,x· For Model 1 error, use the following L formulas for 
whole, partial, Y semipartial, and X semipartial association, respectively: 
(10.2.6) 
(10.2.7) 
(10.2.8) Lvs = 1 - R2 o.c,a 
(10.2.9) 
Thus, Lis simply the complement of the appropriate R~.x in these cases, and 
f2 is found from (10.2.2); i.e., as L- 115 - 1. Note that the bipartial f2 cannot 
be found by this R2-complement route, and that to determine the X 
semi partial f2 by this procedure, it is the R2 v,x for the partial R2 that is re
quired, as is the case in MRC. 
With Model2 error, set G reduces the error variance from lEd to IE2 1. 
Let g express this reduction as a proportion, i.e., 
(10.2.10) 
The f2 for Model 2 error is adequately approximated by dividing the 
Model 1 f2 by g, thus 
(10.2.11) 
For example, assume that the type of association involved is Y 
semipartial, and f21 for Modell error is found from (10.2.8) and (10.2.2) to 
equal .12. The investigator estimates that the Model2 error variance is .80 
(=g) as large as the Model 1 error variance. The Model 2 f2 2 is therefore 
.12/.80 = .15. 
This procedure avoids the necessity for positing each entry of what may 
well be a large correlation matrix in favor of positing a single R2 v,x· But this 
road to f2 may well be a rocky one, particularly when Model 2 error is to be 
employed. 
3. Using the operational ES definitions. In Section 10.2.2, values of 
f2 of .02, .15, and .35 were proposed to operationally (or conventionally) de
fine small, medium, and large ES, respectively, in SC. They were offered 
with at least as much diffidence as throughout this handbook. One would 
prefer, when possible, to use f2 values specific to the problem at hand. The

10.3 DETERMINIG POWER 481 
operational definitions are most useful when there has been little 
multivariate analysis in the area under study to provide rough guidance in 
the sizes of effects than can be expected. They also serve usefully as conven
tions. 
Analysts are of course not restricted to the values .02, .15, and .35. They 
can, for example, set f2 = .1 0 as a "small to medium" ES, or .25 as a "me
dium to large" ES, or .SO as a "very large" ES. 
It is generally helpful to check the implications of any given f2 that the 
analyst plans to specify. For example, if one is considering setting f2 at the 
medium .15 value, one should check the R2 v.x (or L) that it implies, given the 
s value that obtains, using Table 10.2.3. Conversely, if one has provisionally 
set R2 v.x• one should consider the magnitude of the f2 that is implied relative 
to the operational definitions. 
Despite the extent of commitment that it seems to entail, the first meth
od, that of writing the full correlation matrix, is generally preferred. What 
commends it is the fact that it requires familiar product-moment correla
tions rather than either proportions of generalized variance (R2 v.x's) or 
multivariate signal to noise ratios. 
10.3 DETERMINING POWER 
In Chapter 9, we saw that power in MRC is a function of the ES (f2), the 
numerator (u) and denominator (v) degrees of freedom of the F ratio, and 
the criterion for statistical significance (a). Under the pressure of this many 
parameters, unlike the earlier chapters, the power tables were written not for 
entry of the ES measure (f2), but rather for A, the noncentrality parameter of 
the noncentral F distribution (see Equation 9.3.1): 
(10.3.1) A = f2 (u + v + 1). 
Note that A combines multiplicatively f2 , the size of the effect in the first 
term, with the amount of information about the effect in the second term, 
which depends heavily on N. A, with its accompanying degrees of freedom 
and a, give the power value. 
Because the Rao F ratio is a generalization of the ordinary F ratio, we can 
use the power tables of Chapter 9, Tables 9.3.1 and 9.3.2, for determining 
power in SC. Recall from Section 10.1.1 that 
(10.1.6) u = numerator df = kv kx, 
and 
(10.1.7) v = demonimator df = ms + 1 - u/2,

482 I 0 SET CORRELATION AND MULTIVARIATE METHODS 
where 
(10.1.8) m = N -max (kc,kA + k0 ) - (kv + kx + 3)/2. 
Given 12, u and v,}.. is computed using (10.3.1). Then Table 9.3.1 (for a 
= .01) or Table 9.3.2 (for a = .05) is entered and power is read out, interpo
lating as necessary (see Section 9.3 for details). 
10.3.1 WHOLE ASSOCIATION: QUANTITATIVE WITH QUANTITATIVE. 
Illustrative Examples 
10.1 A psychologist is interested in studying the relationship between 
the cognitive and personality domains. The plan is to obtain 4 cognitive and 
5 personality trait measures from a sample of 60 introductory psychology 
students. Although there exists some fuzzy theory that suggests some spe
cific between-domain pairwise relationships, the researcher decides to accept 
the discipline that a "significant" individual pairwise correlation is only to be 
accepted as such if there is a significant (a = .01) relationship between the 
two sets. 
I strongly endorse this practice. Consider that there will be a total of (4 
(5) =) 20 between-set r's. To merely "harvest" and interpret those followed 
by asterisks on the computer output as "significant" (as is encouraged by 
some statistical computer packages) may well be an exercise in capitalization 
on chance. SC (and multivariate techniques in general) provides a formal 
significance test on the overall association. It is a prudent practice to provide 
some "protection" for the validity of positive conclusions about individual 
pairs (much as is done by Fisher's protected t test) by setting as a condition 
for interpreting any of the pairwise r's as significant that the multivariate 
R2 v,x between sets be significant. 
Our psychologist employs the first method for setting 12: The matrix of 
population r's that is posited is given as Table 10.3.1. This matrix is entered 
(as if it were a sample matrix) in the SC computer program for the whole 
type of association (sets D with B) and N = 60. The program duly reports 
that R2 v,x = .3810 (which is not required for our immediate purpose) and 
the (phony) F = 1.323 for u = 20 and v = 170 degrees of freedom. 2 Substi
tuting in (10.2.5), 12 = 1.323 (20/170) = .1556, completing the ingredients 
for (10.3.1) to find}.. as .1556 (20 + 170 + 1) = 29.7. The specifications for 
the determination of power are thus: 
2Error df (v) for the Rao F test are always greater than N when the smaller set contains at 
least 2 variables, and ass increases, much greater. Also, note that vis not, in general, an inte
ger, but is rounded to the nearest whole number.

10.3 DETERMINING POWER 483 
a= .01 u = 20 v = 170 A= 29.7. 
Recall that the power tables and the interpolation formula (9.3.2) in Chapter 
9 are used in this chapter. (See Chapter 9 for the details of their use.) Enter
ing Table 9.3.1 (for a = .01) in block u = 20, and interpolation between A= 
28 and 30 and between v = 120 and oo gives power = .77. Given the invest
ment in this research, this may well be considered a little short of ideal. 
Therefore, the psychologist determines what the power would be for N = 
70. Although this can be done as before with the SC program, because nei
ther 12 nor u changes, all that is needed is the new v. For this, s is 
needed, which, reading from Table 10.2.1, for kv = k 0 = 4 and kx = k 8 = 
5, is found to be 3.32. Then, from (10.1.8), m = 70 - (4 + 5 + 3)/2 = 63, 
andfrom(I0.1.7),v = 63(3.32) +I -20/2 = 203. Thenew}. = .1556(20 
+ 203 + l) = 34.9 and the specifications are now: 
a= .01 u = 20 v = 203 A= 34.9, 
and interpolation in Table 9.3.1 gives power = .87. The researcher might 
well decide to scrape up another 10 subjects. 
An interesting aspect of the relationship between univariate and 
multivariate power may be pursued here. Assume that the population r's are 
exactly as were posited in Table 10.3.1. Note that the highest of the 20 
pairwise r's between a cognitive and a personality measure is .3, which ob
tained for three pairs. If we go back to Chapter 3 and check the power to de
tect a population r of .3 for N = 70 at the a2 = .051evel, we find it to be only 
.72 (Table 3.3.5). Thus, the probability of detecting any given one of the 
three as significant is not very high, and the probability of finding all three 
significant is approximately (. 723) = . 37. In the light of this, perhaps our psy-
Table 10.3.1 
Population Correlation Matrix for 4 Cognitive and 5 Personality Measures 
Cognitive Personality 
d1 d2 d3 b1 
d1 1.0 
d2 .3 1.0 
d3 .4 .5 1.0 
d4 .5 .5 .4 1.0 
b1 .1 .0 .2 .2 1.0 
b2 .0 .0 .0 .3 .2 1.0 
b3 .0 .2 .1 .2 .3 .3 1.0 
b4 .3 .2 .2 .3 .4. .4 .4 1.0 
b5 .2 .0 .0 .2 .4 .3 .3 .5 1.0

484 l 0 SET CORRELATION AND MULTIVARIATE METHODS 
chologist should consider using an even larger sample size to improve the 
power to detect individual r's as significant. 
This problem also illustrates the cumulative property of R2 v.x• one of the 
reasons that it tends to run high. In Table 10.3.1, the 20 individual popula
tion correlations between sets are quite modest: three .3s, eight .2s, and the 
rest .Os and .Is. Yet R2v,x = .3810, an apparently impressive value. 
We should note, however, that R2 v,x depends not only on the between-set 
but also on the within-set correlations, and does so in a very complex way. 
For example, for the same between-set correlations in Table 10.3.1, if we 
were to posit instead a uniform r = 0 for all the 16 within-set correlations, 
then R2 v,x = .55; for within-set r = .3, R2 v,x = .34; for r = .5, R2 v,x = .44; 
for r = .7,R2v,x = .80! What we see here is the operation of multivariate 
suppression, a rather complicated form of the phenomenon encountered in 
MRC. What is clear, however, is that in positing population correlations, 
the within-set correlations are important in determining R2 Y,X• upon which e 
and therefore }.. depend. 
This problem is also instructive with regard to the relationship between 
R2v,x and f2 and our operational definitions of effect sizes. We found f2 = 
.1556, almost identically the operational definition of a medium ES in SC. 
While R2 v,x = .3810 may have suggested a stronger relationship, the set sizes 
and resulting s = 3.32 produced an f2 less than half as large as R2 v,x· 
Finally, the reader is reminded that the R2 v,x of .3810 is a (hypothesized) 
population value. A sample R2v,x of .3810 in a sample of 60 for the present 
parameters would be quite unimpressive, because by Equation (lO.l.ll) we 
would estimate its population value as (i.e., "shrink" it to) .10. Another way 
to be unimpressed by the sample R2v,x of .3810 is to compute the expected 
value of the sample R2 v,x when the population R2v,x = 0; for the present pa
rameters, Equation (10.1.10) gives Exp0 (R2v,x) = .31, as noted in Section 
10.1.3. 
10.2 A psychiatric epidemiologist has plans to generate a data base of 
(N =) 100 delinquent adolescents in community mental health treatment 
centers which will contain measures reflecting frequency of (kv =) 8 types of 
offense (e.g., mugging, assault, vandalism, etc.) and ratings on (kx =) 6 psy
chopathology dimensions (e.g., anxiety, depression, oppositional disorder, 
etc.). Since in the course of this investigation multiple significance tests will 
be performed, in order to hold down the experimentwise a level, a = .01 
is to be used for this and subsequent tests. She uses the second method of ar
riving at f2 , and posits that the population R2 v,x = .25 between the two sets. 
The type of association is whole, so from (10.2.6), Lw = l -.25 = .75. 
From Table 10.2.1 she finds that for sets of 6 and 8 variables, s = 4.92 (re
member that because of symmetry, kv and kx are interchangeable). Then, 
from (10.2.2) f2 = . 75 - 114•92 - 1 = .0602. From (10.1.6) u = 8 (6) = 48,

10.3 DETERMINING POWER 485 
from(10.1.8)m = 100 -(8 + 6 + 3)/2 = 91.5,sofrom(l0.1.7)v = 91.5 
(4.92) + 1 -48/2 = 427. We can now find from (10.3.1) the noncentrality 
parameter A = .0602 (48 + 427 + 1) = 28.7. The specification summary is: 
a= .01 u = 48 v = 427 A= 28.7. 
Using the interpolation formula (9.3.2) in Table 9.3.1 (for a = .01) in block 
u = 48 between A = 28 and 30 and between 120 and oo gives power = .51. 
Even using a questionable a = .05 criterion, the same procedure with the 
values of Table 9.3.2 gives power of only .74. (See example 10.17.) 
If you are surprised by the poor power for a good-sized sample and what 
seems like a chunky R2v,x = .25, note that under the press of the large set 
sizes and resulting s = 4.92, the effect size f2 of .06 is quite modest. The pos
itive effect on A of the large v is offset by the lower power that accompanies 
large u in the power tables. 
10.3 Our epidemiologist of the preceding example teconsiders her 
plans. If the large set sizes are the problem, she can deal with them by reduc
ing them either in advance by an a priori combination and exclusion on the
oretical grounds, or after the data are collected, by factor or cluster analysis. 
Assume that this process results in kv = 3 and kx = 2. She estimates that 
with the reduction of information that would result, for these new measures 
R2v,x = .20 (down from .25). Now, from Table 10.2.1, s = 2 (down from 
(4.92), and (10.2.2) gives f2 = .so-.s -1 = .1180 (up from .0602). For the 
df, u = 2 (3) = 6 (down from 48), m = 100 - 100 - (2 + 3 + 3)/2 = 96, so 
v = 96 (2) + 1 -6/2 = 190 (down from 427). From (10.3.1) we can now 
find>.. = .1180 (6 + 190 + 1) = 23.2. The new specifications are: 
a= .01 U=6 v = 190 A= 23.2. 
Note that although A, too, is down (from 28. 7), it makes an enormous differ
ence that we now enter Table 9.3.1 for u = 6 rather than 48: interpolating 
with (9.3.2), we find power for the revised specifications of .88, compared to 
.51 before. This is obviously a far more viable result. Even if the posited 
R2 v,x = .20 was overestimated (which has been known to happen), and the 
population R2v,x is actually only .175, f2 works out to .1010, and because the 
df remain the same, A becomes 19.9 and power .80, a quite tolerable level. 
(See example 10.18.) 
10.4 A clinical psychologist plans a research to investigate the relation
ship between 3 ( = kx) physiologically based measures of anxiety and 2 (kv) 
behaviorally based anxiety scales in an available clinic sample of 38 ( = N) 
cases, and intends to use the a = .05 significance criterion. He posits the

486 10 SET CORRELATION AND MULTIVARIATE METHODS 
(alternative-hypothetical) population matrix shown in Table 10.3.2 in order 
to determine the f2 and df for the analysis. 
He enters this matrix in a computer program for SC together with the N 
= 38 (as if they were sample data) and the output gives R2 v,x = .2653 (which 
is not needed for the power calculation), and F = 1.833, u = 6, and v = 66. 
From the latter, he finds from (10.2.5) that f2 = 1.833 (6/66) = .1666, and 
then from (10.31.1) that A = .1666 (6 + 66 + 1) = 12.2. Following are the 
specifications: 
a= .05 U=6 v = 66 A= 12.2. 
Interpolating in Table 9.3.2 (for a = .05) gives power = .69. 
He finds this value disappointing. Moreover, it occurs to him that slight 
changes in the actual population matrix from those of Table 10.3 .2 might re
duce the R2 v,x and therefore the f2 and A, with the result that the actual 
power might well be less than .69. 
He then considers that as he conceives the population matrix (Table 
10.3.2), the relationships of the physiologically based measures to the sec
ond anxiety scale are not as strong as with the first, and that dropping d2 
might actually increase power. Note that with a single dependent variable, 
he now has that special case of SC that is MRC, and so could analyze the 
problem using the methods of the preceding chapter. However, let's have 
him proceed with the SC method. He drops d2 and runs the SC program on 
the remaining variables with kv = 1 and kx = 3. 
He now finds R2 v,x = .2008, F = 2.847, u = 3, and v = 34. Using 
(10.2.5), he finds f2 = 2.847 (3)/34 = .2512, or equivalently, using equation 
(9.2.2) in Chapter 9, f2 = .2008/(1 - .2008) = .2513. From (10.3.1), A = 
.2512 (3 + 34 + 1) = 9.5. His new specifications are: 
a= .05 u=3 v = 34 A= 9.5, 
Table 10.3.2 
Population Correlation Matrix for 2 Behavioral and 3 Physiological Measures of 
Anxiety 
Behavioral 
d, 
d, 1.0 
d2 .3 
b, .4 
b2 .3 
b3 .2 
d2 
1.0 
.1 
.0 
.2 
b, 
1.0 
.3 
.4 
Physiolog leal 
1.0 
.6 1.0

10.3 DETERMINING POWER 487 
and, interpolating in Table 9.3.2, he finds power to be .68, slightly less than 
it was for the original problem. 
Why did his effort to attain greater power fail? In dropping d2 , despite 
the fact that it was the more weakly related variable, R2 v x dropped from 
.2653 to .2512, and although f2 increased from .1666 to .2S12, the decrease 
in v in (10.3.1) for A reduced it too sharply to be offset by the decrease in u. 
The reader might find it useful to track these changes in detail. 
The bottom line here is that our psychologist can either follow his origi
nal plan with 38 cases and .69 power, or seek an increase inN. With N =50, 
power works out to .85, which the reader may seek to confirm as an exercise. 
(Also, see example 10.19.) 
10.3.2 WHOLE ASSOCIATION: CATEGORICAL WITH QUANTITATIVE; 
K-GROUP MANOV A. I wish to emphasize that in this and later sections 
where standard multivariate methods are illustrated using SC, the standard 
methods are simply special cases of SC. It is conventional in MANOV A, as 
in ANOV A, to use sums of squares/products matrices rather than 
variance/covariance matrices. These differ, however, only by a multiplica
tive constant, and because it is ratios of matrix determinants that define 
R2 v x and f2, the constant factors out, so we can use either. The SC results 
are thus not approximations but rather exactly those of the standard meth
ods. (For an alternative method of power analysis in MANOV A, see 
Stevens, 1986, pp. 139-143, 187-190.) 
From the perspective of SC, the standard one-way K-group multivariate 
analysis of variance (MANOV A) is simply a whole association in which one 
set (usually D) is made up of quantitative variables and the other (usually B), 
represents membership in one of K groups. The latter, a categorical or nom
inal scale, is coded using whichever coding method is appropriate to the 
problem (Cohen & Cohen, 1983, Chapter 5). Thus, kv = k0 and kx = K -1, 
where K is the number of groups. 
It should also be pointed out that K-group discriminant analysis, em
ployed to generate linear functions of a set of variables that maximally dis
criminate among the groups, shares the same null hypothesis, assumptions, 
and significance test with K-group MANOV A, and hence the same power 
analysis. 
Investigators may use any ofthe methods of Section 10.2.3 for setting f2. 
For example, they may posit a population R2 v.x• determines from Equation 
(10.1.9) or Table 10.2.1, and then f2 from Table 10.2.2. Alternatively, they 
may posit a value of f2, either ad hoc or using a conventional definition (Sec
tion 10.2.2), checking Table 10.2.3 for the R2 v x it implies. The set sizes and N 
determine u and v using Equations (10.1.6-8), and A is found, as always, from 
Equation (10.3.1). Then A is entered with u and v in Table 9.3.1 (a = .01) or 
Table 9.3.2 (a = .05), and power is read out, interpolating as necessary.

488 10 SETCORRELATIONANDMULTIVARIATEMETHODS 
Illustrative Examples 
10.5 An experimental psychologist plans a learning study using a con
trol and three experimental groups of 20, 10, 10, and 10 cases, respectively 
(total N = 50), with a time score and an error score constituting the depen
dent variable set. He may use any method for coding the set X group mem
bership variables and obtain the same setwise results, but follow-up tests of 
each experimental group vs. the control group will be facilitated if dummy 
variable coding is used (see Cohen & Cohen, 1983, Chapter 5 and example 
10.9). He estimates that in the population, he can account for R2v,x = .15 of 
the (multi)variance of the two scores in a MAN OVA at the .05 level. For kv 
= 2, kx = K -1 = 3, Table 10.2.1 gives s = 2, and Equation (10.2.2) gives 
12 = .0847. From Equation (10.1.6), u = 2 (3) = 6, from (10.1.8), m = SO 
- (2 + 3 + 3)/2 = 46, so from (10.1.7) v = 46 (2) + 1 -6/2 = 90. Finally, 
Equation (10.3.1) gives A = .0847 (6 + 90 + 1) = 8.2. The specification 
summary is: 
a= .OS u=6 v = 90 A= 8.2. 
Entering Table 9.3.2 (for a = .05) in block u = 6, and interpolating for v = 
90 and A = 8.2 via (9.3.2) gives power = .51, a fifty-fifty proposition. Note 
that although 150Jo of the variance is a sizable chunk by univariate stand
ards, when it is expressed as f2 for s = 2, it comes to only .0847, a value that 
falls almost exactly between the operational definitions of small and medi
um. It is instructive to note how it compares with the 12 that would result if 
there were only one dependent varible, i.e., if this were a multiple correla
tion (or a univariate analysis of variance). For s = 1, the R2v,x of .15 yields 
12 = .1765; for these specifications, A = 8.8, not much different from be
fore, but it is evaluated at u = 3, v = 46, and Table 9.3.2 gives power = .66, 
distinctly higher than for two dependent variables. This makes sense intu
itively: if an additional variable in either set leads to no increase in R2 v.x• it 
simply "dilutes" the power. 
Power would, of course, improve if the psychologist could posit an R2 v,x 
= .25. Then Equation (10.2.2) gives 12 = .1547 and (10.3.1) gives A = 15.0. 
The specifications would now be: 
a= .OS u+6 v = 90 A= 15.0, 
and interpolating in Table 9.3.2 gives power= .81. On the other hand, if the 
population R2v,x should be .10, then 12 = .0541, A = 5.2, and power works 
out to .35. 
See example 10.9 below for the power analysis of individual contrasts, 
and example 10.20 for finding Nasa function of power.

10.3 DETERMINING POWER 489 
10.6 MANOV A is frequently used for a set of kv variables as a prelimi
nary test to prevent escalation of the experimentwise a error. If significant, 
the investigator then performs an ANOV A on each of the kv variables, much 
in the spirit of Fisher's protected t test (Cliff, 1987, p. 411). 
An advertising researcher plans a study of the differences among users of 
four brands of detergents in ratings of 12 product characteristics, for which 
a total sample of 120 cases is available. She plans first to do a MAN OVA at a 
= .05 on the kv = 12 variables in the interest of experimentwise Type I error 
control. She posits that, in the population, R2 v,x = .15 of the multi variance 
of the set of characteristics will be accounted for by the K - 1 = kx = 3 vari
ables needed to code brand membership for the four groups. For kv = 12, kx 
= 3, we find from Table 10.2.1 that s = 2.95 (remember that sis symmetric 
in kv and kx), and Equation (10.2.2) gives f2 = .0566. From Equations 
(10.1.6-8), u = 36, m = 111, so v = 310. We find from Equation (10.3.1) 
that>. = .0566 (36 + 310 + 1) = 19.6. The specification summary is: 
a= .05 u = 36 v=310 A= 19.6. 
Entering Table 9.3.2 (for a = .05), we must interpolate using Equation 
(9.3.2) not only for A between 18 and 20 and v between 120 and oo, but then, 
between those results, inversely for u between 30 and 40. The result is power 
=.58. 
This is not very good. If she proceeds on this basis, unless R2v,x is actu
ally greater than .15 or she is lucky, she may well not get the significant 
MANOV A result she needs to prudently test for brand group differences in 
the individual characteristics. She realizes, however, that there is likely to be 
a considerable amount of redundancy in the ratings of the 12 characteristics. 
Redundancy among dependent variables in multivariate analysis is as delete
rious to power as is redundancy among independent variables in MRC. 
(Remember the special-case nature of the latter and the symmetry of SC.) 
Accordingly, she expects that a factor-analytic reduction to three or four 
common factors might well exhaust the reliable information in the 12 scales. 
She assumes that she can generate three factor scores from the data and per
form the analysis on the basis of these summary scores rather than the 12 
scales. What would the power of the MANOV A on the three summary 
scores be? 
She posits R2v,x = .15, N = 120, and kx = 3 as before, but now kv = 3 
(instead of 12). Table 10.2.1 gives s = 2.43 (instead of 2.95), and Equation 
(10.2.2) gives f2 = .0692, some 220/o larger than the .0566 found before, u = 
9 (instead of 36), and v = 280. A = .0692 (9 + 280 + I) = 20.1. The new 
specifications are: 
a= .05 u=9 v = 280 A = 20.1.

490 10 SET CORRELATION AND MULTIVARIATE METHODS 
Table 9.3.2 is now entered for u = 9 (instead of 36), and power is now found 
to be .89, a far and happy cry from the .58 of the previous specifications. 
Let's hold the other specifications (R2v,x = .15, N = 120, and kx = 3) con
stant, and see how power varies as a function of kv: 
ky 1 2 3 4 5 
Power .98 .94 .89 .84 .81 
6 
.77 
8 10 12 
.70 .64 .58 
16 
.50 
Although the rate at which power declines as kv (or kx) increases will vary as 
a function of the values chosen for the other parameters, the rate we see here 
is fairly representative of what occurs in practice. 
Now assuming that her MANOV A will prove significant, what is the 
power for the tests of brand group differences on the three individual sum
mary scores? First, note that these tests are now univariate anovas, or, 
equivalently, MRC analyses. Given the generality of SC, however, we can 
continue the power analysis of this special case exactly as we performed the 
other. She can not, of course, assume that she can expect to account for .15 
of the variance of individual scores. Let's say she now posits R2 v,x = multi
ple R2 = .05. Since kv = 1, s = 1, f2 = .05/(1 - .05) = .0526, u = 3, and v 
= (120 -3 - 1 = ) 116. Therefore,>. = .0526 (3 + 116 + 1) = 6.3. Sum
marizing, 
a= .05 u=3 v = 116 ). = 6.3. 
From Table 9.3.2, power works out to .52. This phase of the study is obvi
ously underpowered. She will need either to increase her N or hope that the 
population R2 v,x for the individual summary scores is substantially larger 
than .05. (See the denouement in example 10.21.) 
10.3.2.1 2-GROUP MANOVA. Hotelling (1931) offered the T2 test as a 
multivariate generalization of the Student t test, i.e., a test of the hypothesis 
that two groups have equal means on all the kv variables in theY set. When T2 
is determined from a sample, multiplication by (v - 2)/v, where v = N -2, 
produces F for I and v degrees of freedom. This obviously parallels the 
univariate t2 = F relationship. Thus, we do not need tables for the T2 distri
bution because we can treat it as a special case of the F distribution, just as 
we strictly do not need tables for the t distribution. 
It is nevertheless instructive to pursue the 2-group case. Mahalanobis' 
(1936) generalized distance, 02 , is a generalization of d2 , where dis the stan
dardized difference between population means that was employed as the ef
fect size measure in Chapter 2 (2.2.1) (Flury & Riedwyl, 1986). If we square 
both sides of the Chapter 2 Equation (2.2. 7) that relates the product moment 
r to d, we obtain

10.3 DETERMINING POWER 491 
(10.3.2) 
where pis the proportion of the combined populations in either of the popu
lations (see Section 2.2.2). 
In the 2-group case of MANOV A, the special case of R2 v,x where kx = K 
- l = 1, R2 v,x becomes the multiple R2x-v between the single group member
ship variable x, which we can score 0, 1, and theY set of kv variables. (It may 
seem strange to have set Y as "independent" variables and a single x variable 
the "dependent" variable, but recall the symmetry of the X andY sets in SC.) 
It can be demonstrated that (10.3.2) generalizes to 
(10.3.3) R2 - 02 
x-Y - 0 2 + [1/p (1 _ p)] · 
Thus, if the investigator can posit the effect size as a Mahalanobis 02, he can 
readily translate it into proportion of variance terms. Alternatively, if he is 
prepared to posit the ES in proportion of variance terms, he can assess the 02 
which is implied. Also, because one-way MANOV As are 
R2-complementary, he can transform freely among R2, 02, and A. Note also 
that for this case, f2 = R2 /(1 - R2). 
Finally, the significance test for a 2-group discriminant analysis is the 
same as for a 2-group MANOV A, therefore the power analysis is the same. 
The discriminant analysis is performed to determine the weights for the lin
ear combination of the variables in the Y set that maximally discriminates 
between the two groups. The computer programs for SC (Cohen & Nee, 
1983; Eber & Cohen, 1987) provide these weights: they are the standardized 
regression coefficients of the multiple R2 x-v· 
Illustrative Example 
10.7 A neuropsychologist plans a study of the difference between pa
tients with Alzheimer disease and normal controls of similar age on six vari
ables derived from CAT scan measurements. He has available records for 50 
patients and 40 controls, and will use the a = .05 significance criterion. For 
his ES estimate, in addition to the methods for setting f2 described in Section 
10.2.3, he may posit Mahalanobis' 02 and (for p = 50/90) find R2 v,x ( = 
R2x-Y) from Equation (10.3.3); because the R2 v,x here is a multiple R2, s = 
1, and f2 = R2 v,x/(1 - R2 v,x). 
As already noted, it generally would be salutary to use more than one of 
the above approaches, checking one against another, to zero in on an f2 that 
he finds compelling.

492 10 SET CORRELATION AND MULTIVARIATE METHODS 
Assume he ends up positing R2v.x = .125, so 12 = .125/(1 - .125) = 
.1429. u = 6, v = (90 -6 -1 =) 83, and therefore X = .1429 ( 6 + 83 + 1) 
= 12.9. The summary: 
a= .05 u=6 v = 83 }. = 12.9. 
Interpolating with (9.3.1) in Table 9.3.2 in block u = 6 for v = 83 and}. = 
12.9 gives power = .73. Not too bad. 
The follow-up tests on the individual CAT scan measures may be accom
plished by ordinary 2-sample t tests, and their power analysis may be accom
plished by the methods of Chapter 2. Continuing, however, in our general 
SC framework, he posits an R2 v x (in this special case actually an r2 pb) of .05, 2 • 
thus an f = .05/(1 - .05) = .0526. u = 1, v = 90 -2 = 88, and}. = .0526 
(1 + 88 + 1) = 4. 7. The specifications for an individual summary score's 
test are: 
a= .05 u = 1 v = 88 }. = 4.7, 
and Table 9.3.2 gives an interpolated value for power = .57. That's not very 
good. 
However, he selected the R2 v,x = .05 value out of the blue. Let's treat 
this as an ordinary t test and use the methods of Chapter 2 to fix on an ES. In 
terms of d, if we posit a medium ES of d = .5 and apply (10.3.2), with p = 
.556, then 
r-2= .52 + (1/(.556) (.444)) = .0581, 
so the R2 v.x = .05 value we chose was somewhat smaller than what Chapter 
2 defines as a medium difference between means. If we recalculate power for 
R2v,x = .0581, f2 = .05811(1 - .0581) = .0617,}. = .0617(1 + 88 + 1) = 
5.6, and power is found from Table 9.4.1 to be .64. If you go back to Chap
ter 2 and use the unequal sample procedure of Section 2.3.2 (Case 1), ford 
= .5 and n' = 44.4, you also get power = .64-the results agree as they 
should, barring rounding error. (See example 10.22 for finding N's necessary 
for power = .80.) 
If the neuropsychologist plans a discriminant analysis, no separate 
power analysis is necessary because he has already determined the power of 
the overall test of the groups' mean differences on the six variables for the 
relevant specifications(. 73). With the sample data in hand, assuming that a

10.3 DETERMINING POWER 493 
significant R2v,x has been achieved in an SC (or MRC) analysis, the regres
sion coefficients of the six variables on the Alzheimer-control (0, 1) variable 
may be used as (standardized) weights that will maximize the difference be
tween groups. 
10.3.3 THE ANALYSIS OF PARTIAL VARIANCE AND THE ANALYSIS OF 
COVARIANCE. In SC, partial association is defined as the R2 v,x between 
D·A and B·A, that is, between sets D and B, from both of which a set A has 
been partialled. It is thus a generalization to sets of variables of the familiar 
bivariate partial r, and of the multiple partial R2 of MRC. In its general 
form, it is the multivariate generalization of "the analysis of partial vari
ance"-APV (Cohen & Cohen, 1983, Chapter 10 and pp. 512-515). 
There are two consequences of partialling set A. The first is the removal 
from set D of what would otherwise be error variance, thus generally increas
ing the power of the test. It is used for this purpose in experiments in which 
there is random assignment and thus no expected correlation between sets A 
and B. The second is that partialling set A from sets D and B assures that all 
the variables in the partialled sets D and B correlate zero with all the vari
ables in the set A. This being the case, none of the variance shared by D·A 
and B·A can be a consequence of variability in the variables in set A. In a 
causal framework, to the extent to which A causes D and B, the degree of as
sociation observed between D·A and B·A can not be due to the causal effect 
of the variables in set A. This is the sense in which one "statistically controls" 
set A in the association between sets D and B. For example, a strong correla
tion found between weight and interest in the opposite sex in elementary 
school boys does not warrant the conclusion, "fat boys are lovers." If one 
were to partial age and height from the two variables, their partial (residual, 
net) correlation would likely approximate zero. 
In SC's APV, there is no constraint on the nature of sets B, 0, and A
they may be nominal scales, linear or nonlinear (e.g., polynomial) functions 
of quantitative variables or combinations thereof, in short, they may con
tain information in any form so one can partial anything from anything. 
From the perspective of the generality of SC, the multivariate analysis of 
covariance (MANCO VA) is that special case of partial association in which 
sets D and A are quantitative and set B is a nominal scale describing group 
membership. (See Sections 10.3.3.1 and 10.3.6.) 
There is, however, in APV as in the analysis of covariance, the presump
tion that the relationship between sets A and D be the same for all sets of val
ues for B, that is, that the relationship between sets A and D not be condi
tional on the values of set B. More formally, it is that the regressions of the 
variables in Don the set A variables be the same for all combinations of set B 
values. This is a generalization of the "homogeneity of regression" or "paral-

494 10 SET CORRELATION AND MULTIVARIATE METHODS 
lelism of slopes" assumption of the analysis of covariance that is tested by 
assessing the interaction of groups by covariates (Cohen & Cohen, 1983). In 
SC, this is generalized by assessing the set B by set A interaction. 
Illustrative Example 
10.8 A psychologist plans an investigation of the relationship between 
ability and memory, for which he has kv = 3 memory measures, kx = 2 abil
ity measures, and a sample of N = 100 cases; his a is to be .01. Since both 
age and education are likely to account for variance in these measures, he 
plans to partial them out of both sets. Further, because both age and educa
tion may well be nonlinearly related, he plans to make provision for this pos
sibility by also including their squares (or, preferably the squares of their de
viations from their respective means-see Centering, Cohen & Cohen, 1983, 
pp. 237-238). Thus, the set A that is to be partialled will contain (kA =) 4 
variables. He posits that the population R2 v,x between sets D·A and B·A is 
.25. 
For kv = 3, kx = 2, from Table 10.2.1, s = 2. Then, from (10.2. 7), LP = 
1-.25 = .75,andfrom(10.2.2),f 2 = .75- 112 -1 = .1547.From(l0.1.6), 
u = 2 (3) = 6, from (10.1.8) m = 100 - 4 - (2 + 3 + 3)/2 = 92, so from 
(1 0.1. 7) v = 92 (2) + I - 6/3 = 182. With the necessary ingredients at hand, 
he can find from (10.3.1) A = .1547 (6 + 182 + I) = 29.2, so the specifica
tions for the determination of power are: 
a= .01 u=6 v = 182 A= 29.2. 
Interpolating with (9.3.2) in Table 9.3.1 (for a = .01) gives power = .93, a 
most reassuring value. 
However, if the relationship between the memory measures and the abil
ity measures are different for different sets of values of age and education, 
that is, if there is evidence for an age/ ed x ability interaction, then the homo
geneity of regression assumption fails, and the results of the analysis are am
biguous. He therefore needs to assess the power of the test of this interaction. 
It is now necessary that he redefine the meaning of sets B and A. When 
the time comes to analyze his data he will construct a product set made up of 
the 8 variables that result when each of the 4 age/ed variables is multiplied 
by each of the 2 ability measures, so k8 = kx = 8. The interaction is this 
product set from which the age/ed and ability sets are partialled, so the total 
number of variables to be partialled, kA = 4 + 2 = 6. He wishes to be able 
to detect a partial R2 v,x for this interaction if it is as large as .10, and to im
prove his power to detect such a hypothesized interaction, will use the a = 
.05 criterion.

10.3 DETERMINING POWER 495 
Forkv = 3andkx = 8,s = 2.90andu = 3(8) = 24.3 WithN = 100and 
kA = 6,m = 100-6 -(3 + 8 + 3)12 = 87,sov = 87(2.90) + 1 + 24/2 = 
241. Then, f2 = (1 - .10)2·90 - 1 = .0370, and A = .0370 (24 + 24 + 1) = 
9.8, so the specifications are: 
a= .05 u = 24 v = 241 A= 9.8. 
The interpolated power value from Table 9.3.2 (for a = .05) is a poor .34. 
We see here the debilitating effect of large u on power. Scanning the power 
values for the block u = 24 reveals that it takes large A values to reach ade
quate power levels. 
There are follow-up tests that will be of interest, for example, the rela
tionship of unique aspects of the ability measures to the set of memory meas
ures. The "unique" aspect of a variable in a set is that variable from which all 
the other variables in the set have been partialled. This partialling effects an 
orthogonalization of the variables, that is, whatever variance each shares 
with the others is removed, hence the term "unique." Here, where there are 
two ability measures, these would be ability 1•ability 2 and ability 2•ability 
1. For ability l•ability 2, for example, note that, in addition to the age/ed 
set, one other variable (ability 2) is being partialled from both sides, so set A 
contains kA = 4 + 1 = 5 variables. Set 8 is the single variable, ability 1, so 
kx = k8 = 1, and kv = k0 remains 3. TheY set is the three memory measures 
from which are partialled the age/ed variables and ability 2 and the X set is 
ability 1 partialling the same variables. Assume that he posits a partial R2 v,x 
= .15 for each of these unique ability variables. What is the power of these 
tests? 
u = 3 (1) = 3, m = 100 -5 - (3 + 1 + 3)/2 = 91.5, so v = 91.5 (1) + 1 
- 3/2 = 91. Since one of the sets (X) has only one variable, s = 1, so f2 = 
.15/(1 - .15) = .1765, and A= .1765 (3 + 91 + 1) = 16.8. Summarizing, 
a= .01 u=3 v = 91 A= 16.8. 
The interpolated power value from Table 9.3.1 is .81. 
Two other types of follow-up tests would likely be pursued. One is the 
test of each of the three unique memory variables (e.g., memory 2 partialling 
memory 1 and memory 3) against the ability measures set, partialling in ad
dition the age/ed variables as before. If the partial R2 v,x = .12 is posited, 
power at a = .01 works out to .73, and at a = .05 power is .89. The other 
test is between the unique aspect of a memory measure and the unique aspect 
of an ability score (e.g., memory 2 partialling memory 1 and memory 3 with 
31 abandon the repetitive references to the standard equations for the ingredients of the 
power analysis, but continue to show the substitutions of the parameters.

496 10 SET CORRELATION AND MULTIVARIATE METHODS 
ability 1 partialling ability 2), again also partialling the age/ed variables. 
(Note that this is a simple bivariate partial r with a total of 7 variables being 
partialled.) If the partial R2v,x is posited to be .10, power at .01 is .72 and at 
.05, .89. Readers may wish to see if they can arrive at these power values as 
an exercise. 
Except for the poor power for testing the homogeneity of covariance as
sumption (i.e., the interaction), a chronic problem in both univariate and 
multivariate analysis of covariance, the planned tests show good to excellent 
power even at the a = .Ollevel. The psychologist will need to decide whether 
to increase his sample size to improve the power of the interaction test (see 
example 10.23), or to risk the assumption that the interaction effect is non
existent or small and proceed with the research, as planned. 
10.3.3.1 K-GROUP MANCOV A. The multivariate analysis of covariance 
(MANCOVA), as has already been noted, is that special case of the 
multivariate APV wherein set B represents group membership in one or 
more nominal scales·. From another perspective, it is a MANOV A to which 
there is added a set of covariates that is partialled from both the D and B sets. 
It has already been noted that covariates serve two important functions in 
data analysis: they reduce error variance (and thus increase power), and they 
"control" ("adjust for," "hold constant statistically") sources of variance 
that the analyst means to exclude from the analysis (Cohen & Cohen, 1982, 
Chapter 10). 
From the perspective of SC, MANOV A calls upon the partial type of as
sociation, that is R2 D·A,B·A• where A is the covariate set. For simple K-group 
(one-way) MANCOVA, Model 1 error is used (as it has been throughout to 
this point). 
Illustrative Example 
10.9 Let us return to the experimental psychologist in example 10.5 
who plans a learning experiment involving three experimental and one con
trol group (with a total N = 50) and a D set made up of a time and an error 
score, with R2 0 ,8 = .15. These specifications led to unsatisfactory power= 
.51 (at a = .05). Assume now that there is available a set of 2 verbal ability 
measures that relate to learning ability for this task. To the extent to which 
they do so there will be variance in the D set that is irrelevant to the issue of 
differences among the groups. If he treats these measures as a covariate set A 
and partials them from both D and B, his experiment is no longer about time 
and error scores, but rather about time and error scores from which ability 
variance has been removed. He can similarly conceptualize the groups as 
having had that ability variance removed; that is, the groups are "equated" 
for verbal ability: B·A. Whereas originally he estimated R2 0 ,8 = .15, he has

10.3 DETERMINING POWER 497 
every reason to believe that with the variance in verbal ability removed, sub
stantially more than .15 of the remaining variance in time and error scores 
can be accounted for. He may directly estimate a value for R2M0 .A,B·A• or he 
may find it by positing population values for R2o,A and R2o,A+a· 4 As given 
in Cohen (1982, p. 308, Equation 7), 
(10.3.4) R2 - R2 R2 - D.A+B D.A 
D·A,B·A - 1 R2 
- D,A 
Thus,ifhepositsthatR 2o,A+B = .50andR 2o,A = .35,thenR 20 .A,B·A = .23. 
From (10.2.7), LP = 1 -.23 = .77. Since kv = 2 and kx = 3, s = 2 and u = 
2(3) = 6 (all as before), but f2 now equals .1396. Since the covariate set has 2 
variables, kA = 2, so m = 50 - 2 - (2 + 3 + 3)/2 = 44 and v = 44 (2) + 1 
-6/2 = 86. Finally, A = .1396 (6 + 86 + 1) = 13.0. The new specifications 
are: 
a= .05 u=6 v = 86 A= 13.0 
Interpolating in Table 9.3.2, we find power = .74, far better than the .51 
that was obtained in the absence of the covariate set. Note, however, that in 
increasing the proportion of variance some 500Jo (from .15 to .23), he is as
suming a strong covariate set, that is, R2 o,A = . 3 5. 
Given that the dummy coding employed for treatments has the effect 
that each of the three variables in set B, when partialled by the other two, 
carries an experimental-control contrast, he can readily assess the power of 
these tests. Each of these is also of the partial type of association, but the 
covariate set now includes, in addition to the two ability measures, the other 
two dummy variables (Cohen & Cohen, 1983, Chapter 5). For example, 
x1•x2 + x3 represents the experimental Group 1 vs. Control Group contrast. 
Combining these with the verbal ability covariates (v 1, v2) results in the com
plete covariate set A for this contrast being v1 +v2+x2+x3 (so kA = 4), and 
set B is made up of the single variable x1 (so kx = k8 = 1). kv = k0 = 2, as 
before. Since the smaller set has only one variable, s = 1. Assume that he 
positsR 20 .A,B·A = .15.Sinces = l,f2 = .15/(1 -.15) = .1765. Thenumer
ator df, u = kv kx = 2, and given that m =50 -4 -(2 + 1 + 3)/2 = 43, 
thedenominatordf, v= 43 (1) + 1 -2(1)/2 = 43. Then, A= 1.765 (2 + 43 
+ 1) = 8.1, and he has the specification summary: 
a= .05 u=2 v = 43 A= 8.1. 
"The"+" sign between variables or sets signifies their combination. Thus, x1•x2 +x3 is x1 
from which x2 and x3 are partialled.

498 10 SET CORRELATION AND MULTIVARIATE METHODS 
Interpolating in Table 9.3.2 with (9.3.2), he finds power for the three indi
vidual tests of experimental-control contrasts to be .69. He may well con
sider increasing his sample size. (See example 10.24.) 
10.3.3.2 BIPARTIAL ANALYSIS. The logic of some investigations that re
late two or more partialled sets requires that the partialling sets not be the 
same, thus R2v,x is R20 .c,B·A• where sets C and A are not (exactly) the same. 
This occurs for the obvious reason that what needs to be controlled in one set 
is not the same as what needs to be controlled in the other. For example, 
when working with a battery of cognitive ability scores B that are not 
age-standardized, the use of the partialled set B·A, where A is an age set, 
would be desirable, but whether the set to which it is to be related should also 
be partialled by A depends on the nature of the investigation and the hypoth
esis to be tested. 
The reader may recall that 12 for the bipartial is not R2-complimentary 
(Section 10.2.3). It is best set by positing the population matrix and using the 
SC computer program to obtain the output from which 12 is computed using 
Equation (10.2.5). Otherwise, the analyst has the option of using the con
ventional definitions of Section 10.2.2 or of directly positing 12, .guided by 
experience. 
Illustrative Example 
10.10 A medical research team mounts an experiment on the effect of 
nutritional supplementation during pregnancy on newborn somatic and be
havioral characteristics with a plan to use a sample of 300 patients of a clinic 
in an urban ghetto. The women are to be randomly assigned to two treat
ment groups and a control groups (TRT, to be dummy coded; kTRT = 2), 
and the babies assessed at birth for weight, length, and head circumference 
(SOM; ksoM = 3) and also, within 48-96 hours after birth, for scores on 
four factors derived from a behavioral examination (BEH; ksEH = 4). In or
der to adjust for (and reduce irrelevant variance in) differences among 
mothers in regard to such variables as prepregnant weight, parity, number 
of past low birth weight infants, etc., a set of maternal attribute variables will 
be employed as covariates (COV; kcov = 5). In addition, the infant's sex is 
to be partialled from SOM and BEH to control for possible sex differences 
in those variables, and the infant's age in hours at the time of the behavioral 
examination is to be partialled from the BEH scores in order to control for 
the rapid changes in behavior that occur during that period. 
In summary, the research factors to be studied are TRT·COV, 
SOM•COV +Sex, and BEH•COV +Sex+Age at Exam. The primary aim 
of the research is to test for treatment effects on the somatic and behavioral 
variables, but the team is also interested in the effect of the somatic set on

10.3 DETERMINING POWER 499 
the behavioral variables. Since none of the sets to be partialled are the same, 
the form of association here is of the bipartial type, that is, D·C with B·A. 
All tests are to be performed using the a = .01 significance criterion. 
For the treatment effects on the somatic variables, D = SOM, C = 
COV +Sex, B = TRT, and A= COV. Thus, kv = k0 = 3, kx = k8 = 2, 
and for the partialling sets, kc = 6 and kA = 5. Therefore, s = 2, u = 3 (2) 
= 6, and given that m = 300 - 6 - (3 + 2 + 3)/2 = 290, v = 290 (2) + 1 
-6/2 = 578. Either by positing the population correlation matrix or di
rectly they set 12 = .04. Therefore, A = .04 (6 + 578 + 1) = 23.4. The spec
ifications are thus: 
a= .01 u=6 v = 578 A= 23.4, 
and interpolating in Table 9.3.1, power is found to be .89. 
On the assumption that this test will prove to be significant, they wish to 
determine the power of a follow-up test. If the two dummy variables ofTRT 
are designated t 1 and t2, then t 1 • t2 and t2 • t 1 carry, respectively, the Treat
ment 1 vs. Control and Treatment 2 vs. Control contrasts. The sets for the 
bipartial for the Treatment 1 contrast remain as before for D and C, but B is 
now t 1 and A is now t2 + COV. (For the Treatment 2 contrast, t 1 and t2 are 
simply reversed.) Therefore, kv remains 3, but kx = 1; kc remains 6, but kA 
is now also 6. With only one variable in B, s = 1. For the df, u = 3 (1) = 3, 
and given that m = 300 -6 - (3 + 1 + 3)/2 = 290.5, v = 290.5 + 1 -3/2 
= 290. The team posits f2 = .04 for these two tests, so their A = .04 (3 + 290 
+ 1) = 11.8. Their power specifications are: 
a= .01 u = 3 v = 290 }\=11.8, 
and Table 9.3.1 gives power = .63 for a = .01. At a = .OS, Table 9.3.2 gives 
power= .83. 
Further follow-up tests may be employed to assess the two treatment vs. 
control contrasts on the individual SOM variables or on unique aspects of 
the SOM variables (designated p1, p2, p3), e.g., p1 •p2 +p3 • An example of 
one of the latter six tests is the treatment 1 vs. control contrast (adjusted by 
COV) of unique p1 (adjusted by COV and Sex): the bipartial between 
t2 •t2 +C0Vand p1•p2 +p3 +COV +Sex. Sets Band A remain as before, but 
set Dis now p1, and set Cis now p2 + p3 + COV +Sex. Thus, kv = k0 = 1, kx 
= k8 = 1, kc = 8, and kA = 6. Note that this is a bivariate relationship, so s 
= u = 1. m = 300 - 8 - (1 + 1 + 3)/2 = 289.5, so v = 289.5 (1) + 1 -1/2 
= 290. They posit f2 = .03, so A = .03 (1 + 290 + 1) = 8.8. The specifica
tion summary is: 
a= .01 u =I v = 290 A= 8.8,

500 10 SET CORRELATION AND MULTIVARIATE METHODS 
and Table 9.3.1 gives power = .64. Checking Table 9.3.2 for a = .05 gives 
power= .84. 
For the treatment effects on the set of behavioral variables, set B = TRT 
and set A = COV as before (so kx = k8 = 2 and kA = 5), and set D = BEH 
and set C = COV + Sex + Age, so kv = k0 = 4 and kc = 7. s is again 2, u 
= 4 (2) = 8, m = 300 -7 -(4 + 2 + 3)/2= 288.5, so v = 2 (288.5) + 1 
-812 = 574. f2 is posited as .03, so A = .03 (8 + 574 + 1) = 17.5. Summa
rizing, 
a= .01 U=8 v = 574 A= 17.5, 
and Table 9.3.1 gives power = .70. At a = .05, power = .86. 
I omit detailing the power analysis of the treatment contrasts for the 
BEH set and the unique aspects of its variables because it is identical in form 
to that for the SOM set described above. 
The research team will also assess the association between the two sets of 
outcome variables. SOM•COV +Sex with BEH•COV +Sex+Age. Now kx 
= 3, kv = 4, kA = 6, and kc = 7. From Table 10.2.1, s = 2.65. Forthedf, u 
= 4(3) = 12,andm = 300-7 -(4 + 3 + 3)/2 = 288,sov = 288(2.65) + 
1 - 12/2 = 758. They posit an f2 = .05, so A = .05 (12 + 758 + 1) = 38.6. 
Summarizing, 
a= .01 u = 12 v = 758 >.. = 38.6, 
and Table 9.3.1 gives power = .98. 
The pursuit of the setwise relationship between SOM and BEH down to 
unique aspects of each, e.g., of p2 •p2 +p3 with b1•b2 +b3 +b4 , is left to the 
reader as an exercise. If f2 = .03, power at a = .01 works out to .64. 
It is worth noting that when this study was actually done, the sample size 
was 650 (Cohen, 1982, pp. 326-329; Rush, Stein, & Susser, 1980). (See ex
ample 10.25.) 
10.3.4 HIERARCHICAL ANALYSIS. Research designs frequently em
ploy more than one research factor operating on the dependent variable set. 
Each research factor is represented as a set of one or more variables, and the 
research factor becomes the unit of analysis. A familiar example of such de
signs is the balanced (orthogonal) factorial design of the analysis of variance 
(univariate or multivariate), but this is a rather special case (see Sections 
10.3.2, 10.3.5, and 10.3.6). More generally, the research factors may be cor
related with each other, with or without a compelling theory as to how this 
correlation comes about, and they may be quantitative or qualitative, or 
some of each. Depending on the nature of a given research factor U, the in-

10.3 DETERMINING POWER 501 
vestigator may be interested in its relationship to Y ignoring the other re
search factors or with one or more of them partialled out. 
In hierarchical analysis, the research factors are ordered in a hierarchy at 
each stage of which the previously entered factors are partialled from the 
analysis. Thus, if the factors are ordered U, V, W, they are analyzed as these
ries of X sets: U, V•U, and W•U + V. It should be apparent that a hierar
chical analysis is a series of APVs, in which each research factor is assessed 
in order and is then partialled from its successors in the hierarchy. 
An important use of the hierarchical procedure occurs when an investi
gator posits an order of causal priority among research factors. The above 
ordering assumes that U's effect on the dependent variables may be assessed 
ignoring V and W, because neither V nor W can cause (i.e., produce variation 
in) U. Generally, it is assumed that no later set can be a cause of an earlier 
set, although an earlier set need not be a cause of any later set. The effect of 
the partialling is to assure that variance in the dependent variables shared by 
research factors is systematically attributed to the set assumed to have causal 
priority. 
Another application of hierarchical analysis occurs in exploratory stud
ies where the investigator can assign, a priori, substantially different magni
tudes of effects to the multiple research factors available for study, which 
are usually related to each other. Thus, the above ordering may reflect a 
study that is mostly about set U's effects on set Y, with set V distinctly more 
weakly related and set W more weakly related still. This strategy tends to 
maximize power for the research factor of primary interest while highlight
ing unique effects of other research factors when they are present. 
Illustrative Examples 
10.11 A psychiatric research team plans a records study of length of 
stay and level of functioning (kv = 2) using 400 ( = N) randomly selected 
psychiatric admissions to eight hospitals in a state system. The three research 
factors to be studied are: 
I. Set U, the patients' demographic characteristics (e.g., age, sex, socio
economic status, ethnicity); ku = 9. 
2. Set V, scores on the nine scales of the Minnesota Multiphasic Person
ality Inventory (MMPI) given shortly after admission plus a missing data di
chotomy; kv = 10. 
3. Set W, an effects-coded nominal (qualitative) scale that identifies 
from which of the eight hospitals the patient was admitted; kw = 7. 
The research factors are ordered in presumed causal priority. Thus, it is a 
safe bet that neither MMPI nor hospital can produce variation in demo
graphic characteristics and that hospital cannot cause admission MMPI. 
Power analysis is to be applied first to U, then to V • U, and finally to W • U + V. 
The .01 significance criterion is to be used throughout.

502 10 SET CORRELATION AND MULTIVARIATE METHODS 
The team posits that the research factor U accounts for .10 of the vari
ance of the (kv =) 2 dependent variables, so the whole association R2 o,a = 
.10. kx = 9 and s = 2. Since Lw = 1 - R20 ,8 = .90, t2 = .90- 112 -1 = 
.0541. u = 2 (9) = 18, m = 400 - (2 + 9 + 3)/2 = 393, so v = 393 (2) + 1 
- 18/2 = 778. The noncentrality parameter, A= .0541 (18 + 778 + 1) = 
43.1. The complete specifications are: 
a= .01 u = 18 v = 778 A= 43.1 
Reference to Table 9.3.1 reveals that the A value is beyond the table's limit 
and for u = 18, power exceeds .96. 
Next in the hierarchy is the MMPI set, V. With set U partialled from both 
the dependent variable set and V, they posit that the proportion of variance 
accounted for is .05; this is the partial type of association, R2 D·A.B·A• where 
D is the dependent variable set, B is the research factor V, and A is the re
search factor U that is to be partialled. kx = 10, kv remains 2, and kA = 9. s 
= 2, and from (10.2.7), Lp = 1 - R20 .A,B·A = .95, so f2 = .95- 112 - 1 = 
.0260. u = 2 (10) = 20, m = 400 -9 -(2 + 10 + 3)/2 = 383.5, so v = 
383.5 (2) + 1 + 20/2 = 758. Finally, A= .0260(20 + 758 + 1) = 20.3. The 
specification summary is: 
a= .01 u = 20 v = 758 A= 20.3, 
and interpolation in Table 9.3.1 yields power = .55. 
The last research factor in the hierarchy is hospital membership, W. The 
research team posits that it accounts for .075 ofthe variance in the set oftwo 
dependent variables, after both U and V have been partialled. Thus again the 
form of association is partial, but now set A is made up of research factors U 
and V. Since s remains 2, f2 = (1 - .075)- 112 - 1 = .0398. kv remains 2, kx 
= 7, and kA = 9 + 10 = 19. For the df, u = 2 (7) = 14, and given that m = 
400 -19 - (2 + 7 + 3)/2 = 375, v = 375 (2) + 1 - 14/2 = 744. A = .0398 
(14 + 744 + 1) = 30.2, so the specification summary is: 
a= .01 u = 14 v = 744 A= 30.2, 
and Table 9.3.1 yields the interpolated power value of .89. 
See example 10.26 for another perspective on this problem. 
It is worth noting that the last analysis is in fact a "K-group MANCOV A" 
(see Section 10.3.3.1) on hospitals, with the covariate set comprised of re
search factors U and V. That is, it may be viewed as an assessment of hospital 
differences in the length of stay/level of functioning set, statistically control
ling for the demographic characteristics and admission MMPI of the pa
tients. If, instead of representing group membership, theW research factor

10.3 DETERMINING POWER 503 
were a set of seven quantitative variables, say symptom rating scale scores on 
admission, the last analysis would more generally have been an APV, but 
would have been carried out identically, and with identical results. 
10.12 A developmental psychologist is studying the persistence of per
sonality traits using a data base for 120 ( = N) subjects that contains ratings 
on three personality variables obtained at age 10. These three variables were 
rated by the subjects themselves (U), jointly by their parents (V), and by 
their teachers (W). The subjects rated themselves again for these variables 
when they were in their middle twenties, the latter constituting the depen
dent variable set. She anticipates that the three sets of ratings at age 10 are 
correlated with each other, but believes that the self ratings are much more 
strongly correlated with the young adult ratings than the other sets and par
ticularly that the latter have less unique predictive ability. Her ordering for 
presumed potency is U, V, W, and she will use the a = .05 significance crite
rion. 
She hypothesizes that the age 10 self-ratings (U) will account for .15 of 
the adult ratings variance. Since kv = kx = 3, s = 2.43 (from Table 10.2.1). 
This is a whole association R2-complimentary case, so f2 = (I - .15)- 112·43 
- I = .0692. She determines u = 3 (3) = 9 and m = 120 - (3 + 3 + 3)/2 = 
115.5,sov = 115.5(2.43) + 1 -9/2 = 277. Thus,>..= .0692(9 + 277 + 1) 
= 19.9. Her specifications are: 
a= .05 u=9 v = 277 >.. = 19.9. 
Interpolating with (9.3.2) in Table 9.3.2, she finds that the power for this 
test is .89. 
Her next test will be of the parents' ratings, partialling the self-ratings. 
She posits .075 as the partial R2 D·A,B·A• where Dis the dependent variable set 
of adult self-ratings, ~is the parent's ratings (V), and the set to be partialled, 
A, is the set of child's self-ratings (U); kA = 3. This .075 represents the vari
ance overlap of the parents' ratings and adult self-ratings when the child's 
self-ratings have been partialled from both, and is thus variance that is 
uniquely due to parents' ratings. 
kv = kx = 3, s = 2.43, and u = 9 (all as before). Since partial associa
tion is R2-complimentary (10.2. 7), f2 = (1 - .075)- 112 .43 - 1 = .0326. m = 
120 -3 - (3 + 3 + 3)/2 = 112.5, so v = 112.5 (2.43) + 1 -912 = 270, and 
}.. = .0326 (9 + 270 + 1) = 9.1, resulting in the specifications: 
a= .05 U=9 v = 270 >.. = 9.1. 
The interpolated power value from Table 9.3.2 is .50. (See example 10.27 for 
determination of theN necessary for power= .75.)

504 I 0 SET CORRELATION AND MULTIVARIATE METHODS 
Finally, the partial association for the teacher ratings, R2 D·A,B·A• where D 
is (as throughout) the young adult self-ratings, B is the teacher ratings set 
(W), and A is the combined child self-ratings and parent ratings sets (U + V), 
is hypothesized to be .05. This represents unique (relative to child 
self-ratings and parent ratings) variance in adult self-ratings accounted for 
by teacher ratings 
kv = kx = 3, s = 2.43, and u = 9 (as throughout), but kA is now 3 + 3 
= 6. f2 for the partial is (I - .05)- 112·43 - I = .02I3. m now equals I20 -
6 - (3 + 3 + 3)/2 = I09.5, so v = I09.5 (2.43) + I - 912 = 263. A = 
.0213 (9 + 263 + I) = 5.8, and the specification summary is: 
a= .05 u=9 v = 263 A= 5.8, 
and power is found from Table 9.3.2 to equal .32. 
Thus, good power (.89) characterizes the analysis of the main research 
factor, but power for the tests of the unique relationships of the others is 
poor. For her to find the latter significant when the tests are performed 
would require either that the strength of association be greater than she sup
poses or that she be lucky (or both). It is important to note that if matters are 
pretty much as she suspects, then an ordering of the three sets in which the 
main factor was not first would produce less power for its test, exactly as 
would be the case if the research factor sets were instead single variables. 
10.13 A political polling organization is planning a large-scale inquiry 
into political attitudes and preferences of the electorate using a probability 
sample of about 900 cases. Their data include the respondents' demographic 
characteristics and their ratings of three prospective presidential candidates 
of the same party. They plan a hierarchical analysis of the following four de
mographic characteristics, each to be treated as a research factor, in the or
der given: Age (I variable), Sex (I variable), Race (3 levels, hence 2 vari
ables), and Education (2 variables, years of education and centered years of 
education squared). 
It is decided that Model 2 error will be used, that is, at each level of the 
hierarchy, the error matrix will be the residual from prediction by all four re
search factors. The first series will use as the dependent variable set the 3 ( = 
kv) candidate ratings, and, where the research factor is found to be signifi
cant, a second series of analyses will be performed on the unique candidate 
ratings, that is, each candidate's ratings from which the other two candi
dates' ratings have been partialled. This should have the effect of removing 
"halo" and result in a measure of candidate preference. The .01 significance 
criterion is to be used. Table 10.3.3 gives the relevant parameters for the 
analyses of the planned tests and provides the resulting power values as ob
tained from interpolating in Tables 9.3.1.

10.3 DETERMINING POWER 505 
Table10.3.3 
Power Analysis Parameters and Results of Political Polling Study 
(Example 10.13) 
First Series: kv = k0 = 3 
Power at 
X kx kc kA ko s u v f2 ). a= .01 
Age 1 0 0 5 1 3 891 .02 17.9 .86 
Sex·Age 1 0 1 4 1 3 891 .03 26.9 .97 
Race•Age + Sex 2 0 2 2 2 6 1782 .01 17.9 .76 
Ed·Age + Sex + Race 2 0 4 0 2 6 1782 .02 35.8 .99 
Second Series: kv = k0 = 1 
Age 1 2 0 5 1 1 893 .015 13.4 .86 
Sex·Age 1 2 1 4 1 1 893 .015 13.4 .86 
Race•Age + Sex 2 2 2 2 1 2 893 .01 9.0 .55 
Ed·Age + Sex + Race 2 2 4 0 1 2 893 .015 13.4 .77 
Note that this design results in the use of four types of association: whole 
(for Age in the first series), X-semipartial (for the remainder of the first se
ries), Y-semipartial (for Age in the second series), and bipartial (for there
mainder of the second series). The type of association and error model is im
plied by where the zeros occur for kc, kA, and k0 in Table 10.3.3. 
As can be seen in the table, it is expected that the ES values for these re
search factors will be small, the directly posited f2 values ranging from .01 to 
.03. These are for Model2 error (except for Education, the last factor in the 
hierarchy, where k0 = 0 and 1~1 = lEI) and involve four different types of 
association. 
Note that despite the small effect sizes posited and the .01 significance 
criterion, the power values are generally high (but see example 10.28). This is 
due to the large N in combination with the small set sizes that result in small 
u and s. The second series is, in fact, made up of hierarchical univariate 
MRC analyses, that is, they involve a single (albeit partialled) dependent 
variable. 
10.3.S FACTORIAL DESIGN MANOVA. SC handles factorial design 
MANOV A by the use of Model2 error. Consider a two-factor design for the 
factors (main effects) U and V, and the U x Vinteraction. 
If U and V are orthogonal (balanced) experimentally manipulated condi
tions, then we will be interested in each unpartialled by (because they are in
dependent of) the other. If nonorthogonal, to obtain "pure" main effects, 
we will need to assess the effects of U • V and V • U. 
If either U or V (or both) are nonexperimental (e.g., diagnosis, college 
major) they must be entered hierarchically, ordered by assumed causal pri
ority (see Section 10.3.4).

506 10 SET CORRELATION AND MULTIVARIATE METHODS 
Thus, we may be interested in assessing the variance accounted for by 
any ofthe following sources: U, U•V, V, V•U, and the U x Vinteraction: 
1. The proportion of variance U accounts for in the dependent variable 
set D, thus R2 v,x is R2 o,u• the whole type of association that we treated in the 
K-group MANOV A above. 
2. The proportion of variance that U·Vaccounts for in set D, thus R2v,x 
is R2 o,u.v• an X semi partial type of association. 
3. The same two types for Vand V•U. 
4. The proportion of variance accounted for by the U x V interaction, in 
which case R2v,x is R2o,uv.u+V• where UV is the usual product set (Cohen & 
Cohen, 1983, Chapter 8), and U +Vis the combination of the two sets. 
In the one-way MANOV A whole-association cases illustrated in the pre
ceding examples we used Modell error. In those cases, the lEI of Equation 
(10.2.1) for Lis simply the complement of the IHI matrix. Thus, scaled as 
correlation, to test for any source of variance (the hypothesis) X, IHI is R2 v,x 
and the lEI for error Model I is 
(10.3.5) 
In factorial designs, we wish to exclude from error, not only the variance 
due to the hypothesis X, but all the other research factors and interactions 
that together comprise the set G. Thus, 
(10.3.6) IE21 = I - R2 Y,X + 0 
or, equivalently, 
(10.3. 7) 
IE2 1 is thus the within-cell or "pure" error variance that is standard in facto
rial designs. 
For power analysis of any hypothesis in factorial designs (main effects or 
interactions), we specialize the error reduction ratio g of Equation (10.2.10) 
to 
(10.3.8) 
We then determine the Modell Las before, and from it the t21• As noted in 
Section 2, to find the Model 2 t2 we employ 
(10.2.11)

10.3 DETERMINING POWER 507 
For example, in the two factor design, take U as the source of variance X 
whose 122 is to be found. We posit R20 ,u, take its complement as Lw (10.2.6), 
and determine 121 as L - 115 -1 (10.2.2). We then estimate R2o,cens as the 
proportion of between-cells variance, and its complement as l£2 1. Since l£11 
is 1 - R2 o,u• we can find g from (10.3.8) and 122 from (10.2.11). 
When X is U•V, the operation proceeds similarly. Since this is an X 
semi partial type of association, find Lxs from the posited 1 - R2 0 .v,u.v 
(10.2.9), then 121 from (10.2.2). The within cell error l£2 1 remains as before, 
but l£11 is now 1 - R2 o,u.v• so the g ratio differs from before. Dividing 121 by 
g produces 12 2• 
For the UV product set to be the U x Vinteraction, it must have partialled 
from it the U and V sets. Thus, the variance it accounts for is the X 
semipartial R2o,uv.u+v· In a two-factor design, the interaction is analyzed 
using Model 1 error, because there are no further sources of variance that 
can be used to reduce error. 
The above generalizes to multifactor MANOV As. The source of vari
ance (X) of interest may be an unpartialled main effect or a main effect 
partialled by one or more other main effects. This will determine the type of 
association to employ for R2 v,x and L, and l£11 and l£21 are defined by 
Equations (10.3.5) and (10.3. 7), respectively, and g from Equation (10.3.8). 
The highest order interaction effect (if it is to be power-analyzed) includes all 
the main effects and all the other interactions in its definition, and it alone is 
therefore analyzed with Model 1 error. 
Illustrative Example 
10.14 A psychiatric research team plans a cooperative research study in 
which patients in four mental hospitals are to be assigned randomly to two 
innovative treatment groups and one control group, and assessed following 
treatment. Hospitals (H) comprise a set of (kH = ) 3 effects-coded variables 
and treatments (T) a set of (kT) = 2 dummy coded variables, the control 
group being the reference group. (See Cohen & Cohen, 1983, pp. 335-345 
for the coding details and an MRC analysis of this design.) The dependent 
variable set D is made up of a· mental status rating by an independent psychi
atric rater and the patient's self rating of symptom status, thus k0 = 2. Al
lowing for attrition, the research team plans a total N = 120, and they as
sume that, given the vagaries of clinical research, the cell sample sizes in this 
3 x 4 design will not be equal or proportional, hence the design will be 
nonorthogonal. They intend that the a = .05 significance criterion will be 
used. 
The research team is not much interested in hospital effects as such; they 
are included to serve as a statistical control variable in the assessment of 
treatments, and to assess the possibility that the treatment effects vary over

508 10 SET CORRELATION AND MULTIVARIATE METHODS 
(are conditional on) hospitals; that is, that there is an H x T interaction. 
Thus, for this research, a power analysis of the H main effect need not be un
dertaken. However, in the interest of completeness, we will have them go 
through a power analysis of H. 
They posit a value of R2 v,x = R 2 D,H = .02. For this test, kv = k0 = 2, kx 
= kH = 3 (the number of hospitals less 1), so s = 2 (Table 10.2.1). Since the 
type of association is whole, from (10.2.6) we find that Lw = 1 - .02 = .98, 
and from (10.2.2), f2 = .0102. This is Model 1 t2, and presumes l£11 = 1 
- R 2 D,H = .98. They anticipate that R2 v, Cells (based on 11 df for the 12 cells of 
the design) = .22, so from (10.3.7), l£11 = .78, and from (10.3.8), g = 
.78/.98 = .1959. Then from (10.2.11), the desired f22 = .0102/.7959 = 
.0128. (Presumably, in a study in which H was of serious interest, we would 
have a more robust ES for this main effect.) u = 2 (3) = 6, m = 120 - 11 
- (2 + 3 + 3)/2 = 105, so v = 107.5 (2) + 1 - (2) (2)/2 = 214. Finally we 
find). = .0813 (4 + 214 + 1) = 2.8. The specification summary is: 
a= .OS u=6 v = 208 ). = 2.8. 
A glance at Table 9.3.2 at block u = 6 in the vicinity of>.= 2 shows that it is 
hardly worth the trouble to crank up the interpolation Equation (9.3.2) to 
determine power. Nevertheless, dutifully doing so, we find power = .19. 
(The research team reminds me that this test and its power is irrelevant to 
their research purpose. I, in turn, apologize for my pedagogic zeal.) 
Their central interest is in the effect of treatments controlled for what
ever hospital effects exist, that is, in T • H. The team's collective judgment is 
that the population R2 o,T·H (an X semipartial) is somewhere in the vicinity of 
.12. For this test, k, = 2, kx = kT = 2, so s = 2. To find t2, they need the Lxs 
of (10.2.9), which calls for the partial R20 .H,T·H• which they posit to be .13. 
Note that this is assumed to be only slightly larger than the semipartial, be
cause they do not expect a large H effect on D. From (10.2.2), they find f2 = 
.0721. This is the Modell f2, and presumes lEI = 1 - R2o,T·H = .88. Be
cause, as noted above, they anticipate that R2 v,cens = .22, from (10.3. 7) l£2 1 
= .78, and from (10.3.1), g = .78/.88 = .8864. Then, from (10.2.11), the 
desired f22 = .0721/.8864 = .0813. 
u = 2 (2) = 4, m = 120 - (3 + 6) - (2 + 2 + 3)/2 = 107 .5, so v = 
107.5 (2) + 1 - (2) (2)/2 = .0813 (4 + 214 + 1) = 17.8. The specification 
summary is: 
a= .05 U=3 y = 214 ). = 17.8. 
Entering Table 9.3.2 (for a = .05) and interpolating via (9.3.2) gives power 
= .93. That's splendid! They wonder what power would be at a = .01. From 
Table 9.3.1, for the same parameters, power is .82. Not bad at all.

10.3 DETERMINING POWER 509 
The existence of an H x T interaction would indicate that the treatment 
effects vary across hospitals, a matter of considerable interest and concern, 
because it would mean that conclusions about treatment efficacy would re
quire qualification. They posit that the proportion of the variance accounted 
for by the interaction, the X semipartial R2 o,HT·H+T = .08, an amount they 
judge large enough to be important. As planned, what is the power of the in
teraction test? 
To find.f2 requires the partial R2o.H+T,HT·H+T> which they posit to be .09, 
and for s = 2 gives .0483 for the 12 , which employs Model I error, I 
- R2 o,HT·H+T· (Since H, T, and their interaction exhaust the between cells 
variance, set G is empty, so it is Model I error we employ in testing the inter
action in a two-factor design.) For the df, u = kv kx = k0 kHT = 2 (6) = 12, m 
= 120 - 5 - (2 + 6 + 3)/2 = 109.5, so v = 109.5 (2) + I - (2) (6)/2 = 214. 
Then, A = .0483 (12 + 214 + I) = 11.0, so the summary of the specifica
tions for the interaction test is: 
a= .05 u = 12 v = 214 A= 11.0. 
Entering Table 9.3.2 and interpolating via (9.3.2) gives power = .53. That's 
rather poor. 
Thus, although there is power to spare for the test of treatments, if the 
interaction accounts for as much as .09 of the variance, it is a fifty-fifty 
proposition that it will be detected. 
If it is important to detect an interaction of that magnitude using this de
sign, there is no avoiding increasing N. Let's check out the effect of increas
ing N by 500Jo (to 180). Increasing N by 60 increases v by 2 (60) to 334. A is 
now.0483(12 + 334 + 1) = 16.9,whichyieldspower = .77,whichmaybe 
found satisfactory by the research team. We return to this question after we 
have considered the rest of the power analysis. (Also, see example 10.29.) 
A useful feature of SC (although not of MANOV A) is its ability to focus 
on unique aspects of a variable by partialling from it the other variables in its 
set, as we have already seen. The two dependent variables here, psychiatrist
and self-rating, d1 and d2 , are likely to be correlated to some degree, yet the 
team is interested in that which is unique to each relative to the other. This is 
defined as each partialled by the other, d1 •d2 and d2 •d1 . They are interested 
in a power analysis of the a proportion of variance accounted for by T • H in 
each of these unique dependent variables, which they posit to be .05. While 
this is a bipartial type of association, note that kv = I, hence this can be 
treated (approximately) as a semipartial multiple R2 with a partialled depen
dent variable, and from (9.2.2), 12 1 = .05/.95 = .0526, which presumes 1£.1 
= .95. Since l£21 = I - R 2v,cens = .78, we find from (10.2.10) g = .78/.95 
= .8211, and from (10.2.11) 122 = .0526/.8211 = .0641.

510 10 SET CORRELATION AND MULTIVARIATE METHODS 
Since kv = 1 and kx = kT = 2, for the df, u = 1 (2) = 2, m = 120 - (3 + 
6) - (1 + 2 + 3)/2 = 108, so v = 108 (1) + 1 -2/2 = 108. From (10.3.1), 
A = .0641 (2 + 108 + 1) = 7 .1. The specifications for these two tests of the 
unique components are: 
a= .05 U=2 v = 108 A= 7.1 
From the power Table 9.3.2, interpolating in u = 2 for A = 7.1 and v = 108 
with Equation (9.3.2), we find power = .65. One wishes it were higher. 
Finally, because of the coding employed for T, the unique aspects of 
those two variables, t1 •t2 + H represent the contrast of each of the treatment 
groups with the control group, controlled for hospital differences. Each may 
be related to both the whole set D and the two unique dependent variables 
just considered. 
Taking first the whole D, they posit f2 2 directly as .08. Since kv = 2 and 
kx = 1,s = l.u = 2(1) = 2,m = 120 -(4 + 6) -(2 + 1 + 3)/2 = 107,so 
v = 107 (1) + 1 -2 (1)/2 = 107. Now A = .08 (2 + 107 + 1) = 8.8. The 
summary for these tests: 
a= .05 u=2 v = 107 A= 8.8. 
Table 9.3.2 gives the interpolated power value of .76. At least some of the 
team members are likely to consider this not high enough, because the hy
potheses of the effect of each treatment compared to the control are central 
to the investigation. There may also be some nervousness about the ES being 
overestimated (often, sadly, the case). 
They then consider finally the effect of each treatment on the unique as
pects of each outcome rating. They are interested in being able to detect an 
ES as large as f2 2 = .05 for any of these four hypotheses. Note that we are 
now considering bipartials between two single variables, for example 
t1 •t2 +H with d2 •d1 , so kv = kx = 1, u = 1, and s = 1. m = 120 -(4 + 6) 
- (1 + 1 + 3)/2 = 107.5, so v = 107.5 (1) + 1 -112 = 108. Thus, A= .05 
(1 + 108 + 1) = 5.5. The summary specifications for each of these four 
tests is: 
a= .05 u = 1 v = 108 A= 5.5. 
Interpolating in Table 9.3.2, we find power = .64. Although these hypothe
ses are presumably not central to the investigation, the research team is dis
appointed to find power here so low. 
On the whole, for the specifications used, it seems that with theN = 120 
that is planned, only the overall test of treatments would have good power 
(.93). The power of the test on each of the two treatment contrasts on the set

10.3 DETERMINING POWER 511 
of two dependent variables might seem barely adequate (.76), but that of 
treatments on unique aspects of the two ratings is rather poor (.65), and that 
of the treatment contrasts on unique ratings no better (.64). What is likely to 
be a more serious deficiency than the latter, however, is that the power to 
test the H x T interaction is so low (.53) that a serious inconsistency of ef
fects across hospitals might well go undetected. 
In the framework of this design and these parameters, it seems desirable 
to expend the necessary additional effort to increase the sample size. (See ex
ample 10.29 in Section 10.4 for determining theN necessary for power = 
.80.) However, an alternative design may result in greater power for these 
parameters. See example 10.15 for the factorial MANCOV A in the next sec
tion. 
10.3.6 FACTORIAL DESIGN MANCOVA. When, to a factorial design 
MANOV A we add a covariate set, we have a factorial design MANCOV A. 
Since a covariate set is involved, the basic type of association is partial, and 
because we will normally use within cells error to test main effects and inter
actions, we will employ Model2 error. 
Illustrative Example 
10.15 We return to our psychiatric research team of example 10.14. 
They were planning a cooperative research effort involving (T) two treat
ments and a control {ky = 2), crossed with four (H) hospitals (kH = 3), and 
utilizing psychiatrist rating and patient self-rating (k0 = 2) as the dependent 
variable set. The total N was planned to be 120, and the tests were to be per
formed using an a = .05 significance criterion. Planned as a MANOV A, 
while the power for the test on treatments (T • H) was high, power for other 
important tests in the design was poor, and a substantial increase in sample 
size seemed indicated. 
Enter MANCOV A. The psychologist on the team suggested that their 
problem was that they had been planning for only post-treatment ratings. If 
they could organize the research so as to obtain pre-treatment ratings, they 
could study change rather than post-treatment status. Specifically, if the two 
pre-treatment ratings were used as a covariate set, they would in effect be 
studying regressed change, with a likely substantial increase in power. This 
tactic ("blocking," "having each subject serve as his or her own control") is a 
well established method for "improving precision," "increasing efficiency," 
or "reducing error" in experimental design. (See Section 11.4.) 
Again, despite its irrelevance to the research but in the interest of com
pleteness (and with apology), consider the power of the test on the hospital 
main effect, whose R2 v,x = R2 o,H = .02. With the pre-treatment covariates 
partialled, they now posit R2v,x = R2 0 .A,H·A = .04. From (10.2.7), L = 1

512 10 SET CORRELATION AND MULTIVARIATE METHODS 
- .04 = .96. For s = 2, from (10.2.2), the Model 1 f2 = .0206. This pre
sumes l£11 = 1 - R2 o,H +A> which, because of the strong relationship they 
expect between D and A (post and pre), they posit to be .45. But the Model2 
error that the analysis will employ will also remove from error the variance 
due to T and the H x T interaction, l£2 1 = 1 - R2o,H+T+HT+A• or 1 
- R2 o,cens+A• which they posit to be .25. (Note that in all, there are 13 inde
pendent variables in this R2.) Thus, from (10.2.10), g = .25/.45 = .5556, 
and from (10.2.11), 122 = .0206/.5556 = .0371. Note that although this ES 
remains quite small, it is nevertheless three times as large as in the original 
design (.0128). u = 2 (3) = 6 (as before), m = 120 - (2 + 8) - (2 + 3 + 
3)/2 = 106, so v = 106 (2) + 1 -2 (3)/2 = 210. Finally, from (10.3.1), we 
have>. = .0371 (6 + 210 + 1) = 8.1. The specifications are: 
a= .05 u=6 v = 210 )., = 8.1, 
and interpolating in Table 9.3.2, we find power = .52. It is just as well that 
this test is not relevant to this research; nevertheless, it is noteworthy that the 
use of these covariates almost tripled the ES and strongly increased power. 
But note, too, that the covariate set was strongly related to the 
post-treatment measures, D; however, this is often the case when they are 
pre-treatment measures. 
Turning to the test of major interest, that ofT • H, they hardly need to im
prove its power of .93 as found in the original design for which they posited 
R2o,T·H = .12. Now it is the partial association they want, and in addition to 
the pair of pre-measures, H will be partialled from both sides: Set A in the ex
pression R2 D·A,T·A contains five variables, the two pre-measures and the 
three variables that code H. They posit that T, adjusted for H and pre-test 
measures will account for .25 of the variance in post-test measures, also ad
justed for H and pre-test measures. A less formal statement might be that Tis 
believed to account for .25 of the variance in (regressed) change, controlling 
for hospital effects. 
kv = 2, and kx = ky = 2, so s = 2. From (10.2.7), they find L = 1 -.25 
= .75, and from (10.2.2), the Modell 12 = .1547. They expect that when 
l£21 = 1 - R2 o,cens is used, it will be about (g =) .90 as large, so from 
(10.2.11), 122 = .1547/.90 = .1719. For the df, u = 2 (2) = 4, m = 120 - (5 
+ 6) - (2 + 2 + 3)/2 = 105.5, so v = 105.5 (2) + 1 - 2 (2)/2 = 210. Then,>. 
= .1719 (4 + 210 + 1) = 37.0. The specification summary is: 
a= .05 u=4 v = 210 )., = 37.0. 
No interpolation is necessary in Table 9.3.2-power is greater than .995. If a 
= .01 (Table 9.3.1) were specified, power would still be greater than .99! 
It is for the test of the H x T interaction that the original design was

10.3 DETERMINING POWER 513 
underpowered-.53. They posited that the interaction accounted for 
(R2o,HT·H+T =) .09 of the variance in D. With the pretest measures to be em
ployed as covariates, they need to posit the proportion of the variance in re
gressed change (i.e., in covariate-adjusted post-treatment ratings) for which 
the interaction accounts; they hypothesize that to be .16. The partial R2 that 
they need in order to find Lp from Equation (10.2.7) includes in its set of 
covariates, not only the two pre-experimental ratings, but also the combined 
H and T sets, the partialling of which from the HT product set defines the H 
x T interaction. Thus, the full covariate set A in R2 D·A,HT·A contains (kA =) 7 
variables. They posit R2 D·A,HT·A = .18. SoL = 1 - .18 = .82, and, for s = 2, 
from (10.2.2) the Modell f2 = .1043. (Recall that it is Modell error that is 
appropriate for this interaction test.) 
As in the original design, u = kv kx = k0 kHT = 2 (6) = 12. m is now 120 
-7 -(2 + 6 + 3)/2 = 107.5,sov = 107.5(2) +I -2(6)/2 = 210. Thus,>.. 
= .1043 (12 + 210 + 1) = 23.3. The specifications for this MANCOVA 
are: 
a= .05 u = 12 v=210 ).. = 23.3. 
Table 9.3.2 gives the interpolated power value of .90. 
Compare this with the original design's .53 power with N = 120, or even 
the .77 power found for N = 180. It is true that these results depend on a 
strong covariate set, but such increases in power are not atypical when the 
measures used for pre and post have good psychometric properties. 
Consider now the tests involving the two unique dependent variables, 
d1 •d2 and d2 •d1 • With the two baseline ratings as covariates, they posit the 
effect ofT•H on each ofthese as f22 = .14. Thus, kv = 1, kx = kT = 2, and s 
= 1. For the df, u = 1 (2) = 2, m = 120- (5 + 6) -1 + 2 + 3)/2 = 106, so 
v = 106 (1) + 1 -1 (2)/2 = 106. >.. = .14 (2 + 106 + 1) = 15.3, so the spec
ification summary is: 
a= .05 u=2 v = 106 ).. = 15.3. 
Interpolation in Table 9.3.2 gives power = .94. Compare this with the previ
ous value in the MANOV A version of .65. 
They now consider the tests of the contrasts of each of the treatment 
groups with the control group, controlled for hospital differences (as be
fore), but now also controlled for the two pre-experimental rating 
covariates. For these two tests they posit f2 2 = .16. As in the MAN OVA ver
sion for these contrasts, kv = 2, and kx = 1, so s = 1 and u = 2. m = 120 
-(6 + 6) -2 (2 + I + 3)/2 = 105, so v = 105 (1) + 1 -2 (1)/2 = 105. 
From (10.3.1), >.. = .16 (2 + 105 + 1) = 17.3, so

514 10 SET CORRELATION AND MULTIVARIATE METHODS 
a= .05 u=2 v = 105 h = 17.3. 
Eyeball interpolation in Table 9.3.2 gives power = .96 for these two tests. 
Without the covariates, i.e., when the X set was post-ratings rather than re
gressed change in ratings, power was . 76. 
Finally, they assess the power of the four tests: each treatment contrast 
for each unique rating component, but now also employing the covariates. 
Because of the potent covariates, they now posit 12 2 = .09. The associations 
here are bipartials between two single variables, for example, t1 •t2 + H +A 
with d2 •d1 +H. Thus, kv = kx = s = u = 1 (as before); m = 120 - (6 + 6) 
-(1 + 1 + 3)/2 = 105.5, so v = 105.5 (1) + 1 (1)/2 = 106. h = .09 (1 + 
106 + 1) = 9. 7. The summary specification: 
a= .05 u = 1 v = 106 h = 9.7. 
Interpolating in Table 9.3.2 using (9.3.2) gives power = .87. Without the 
covariates, power for these four tests was .64. 
The increase in power provided by the inclusion of the pre-experimental 
ratings as covariates on the tests involving unique components of D and T • H 
is sufficient to make the increase inN from 120 to 180 that was contemplated 
by the research team unnecessary. In fact, the use of a covariate set that 
greatly reduced error variance (without a material reduction of hypothesis 
variance) increased power more than the sample size increase with the 
MANOV A design. 
With all that power, the research team contemplates the possibility of a 
budget reduction with its attendant reduction inN. What N would they need 
for power to be at least .80? See example 10.30. 
10.4 DETERMINING SAMPLE SIZE 
The determination of the N necessary to attain a desired level of power 
(given the other parameters) proceeds by inverting the procedures of the pre
ceding section, where power was found as a function of N. As was the case 
there, we will employ the noncentrality parameter A, a function of 12 (the ef
fect size), and the numerator and denominator degrees of freedom, u and v, 
respectively, as shown in Equation (10.3.1). 
Tables 9.4.1 and 9.4.2 of Chapter 9 give the A necessary for power values 
of .25, .50, .60, 2/3, .70(.05).95, and .99, for u = 1(1)15, 18, 24, 30, 40, 48, 
60, and 120, and v = 20, 60, 120, and oo. Interpolation for u and vis linear 
in their reciprocals (see below). 
The procedure for determining N is as follows:

10.4 DETERMINING SAMPLE SIZE 515 
1. Enter Table 9.4.1 (for a = .01) or Table 9.4.2 (for a = .05) with the 
desired power, u, and a trial value ofv, usually v = 120, and determine the 
value of>-.. 
2. Inverting Equation (10.3.1), a value ofv is implied by this>-., f2, and u: 
(10.4.1) }.. 
v=pu-1. 
f2 is set by means of the methods of Section 10.2.2. 
3. To find the }.. for the implied v, one must interpolate in Tables 
9.4.1-2. Interpolation between}.. values for a given vis linear in the recipro
cals of the v's. For the lower and upper tabled v values between which the im
plied v falls (vL, Yu) and their respective }.. values (AL, Au), the interpolated 
value of}.. for vis given by Equation (9.4.2), restated here for convenience: 
(10.4.2) 1/vL - 1/v {\ - }.. ) 
1/vL - llvu '"L u . 
Note that when the trial v = 120 and the implied v > 120, which is fre
quently the case, vL = 120, 1/vL = .00833, and Yu = oo, so llvu = 0. 
4. Substitute this}.. in Equation (10.4.1) to obtain the iterated value ofv. 
Then, to find N, substitute in 
(10.4.3) 1 ( u 1) kv + kx + 3 ( k ) N = s v + 2 - + 2 + max kc, A + k0 , 
whose terms are as defined in Equations (10.1.6-9). 
The procedure is illustrated in the examples, which are organized by 
types of design, as in Section 10.3. The reader will find it useful to refer to 
Section 10.3 for a more detailed exposition of the particulars of the designs, 
and of the particulars and the rationale for setting the parameters for the ex
amples, as needed. 
10.4.1 WHOLE ASSOCIATION: QUANTITATIVE WITH QUANTITATIVE. 
In these problems, in R2 v,x• Y is a set D and X a set B, both made up of quan
titative variables. For these problems, where neither partialled sets (A or C) 
nor Model 2 error and hence a set G (Section 10.1.2) are involved, the last 
term in Equation (10.4.3) equals zero. 
Illustrative Examples 
10.16 A market research company is planning an investigation of the 
relationship between personality traits and consumer attitudes, represented

516 10 SET CORRELATION AND MULTIVARIATE METHODS 
respectively by 6 and 4 measures. They estimate that the population R2 v,x be
tween these sets is .20. Using a = .01, for power = .90, what N is required? 
For kv = 6, kx = 4, Table 10.2.1 gives s = 3.49. Since for whole associ
ation, Lis R2-complementary, from (10.2.2), f2 = (1 - .80)- 113·49 -1 = 
.0660. u = 6 (4) = 24. Summarizing the ingredients for the determination of 
N, 
a= .01 
f2 = .0660 
u = 24 
s = 3.49 
power= .90 
kv = 6 kx = 4. 
First, Table 9.4.1 (for a = .01) gives for u = 24 at power = .90 for trial 
v = 120,A = 42.7,andforv = oo,A = 36.1. Tofindtheimpliedv,(10.4.1) 
gives 42.7 I .0660 -24 - 1 = 622. Then, Equation (10.4.2) gives the interpo
lated A= 
42.7- ·~~~3; ~~22 (42.7- 36.1) = 37.4, 
which, when substituted back in Equation (10.4.1), gives the iterated value: 
v = 37.4/.0660 - 24 - 1 = 542. Substituting this value together with the 
other parameters in Equation (10.4.3), gives 
N = - 1- (542 + 24 - 1) + 4 + 6 + 3 + o = 165 3.49 2 2 . 
Thus, a sample of 165 cases will have a probability of rejecting the null 
hypothesis (at a = .01) in the relationship between the sets of personality 
and consumer attitude measures if the population R2 v,x = .20. 
They will of course also be interested in various follow-up tests. One set 
of these is made up of the relationship between the set of personality meas
ures and each of the unique consumer attitudes, the latter defined as an atti
tude score from which the other three attitude scores have been partialled. 
The form of association of R2 v xis Y -semi partial, R2 0 .c 8 , where B is the per-. ' 
sonality set, D is one of the attitude scores (say, a2), and C is a set made up of 
the other attitude scores (a1 + a3 + a4). They posit f2 = .075 (conventional
ly, between a "small" and "medium" ES), and wish to determine the N for 
power= .90, at a = .01, as before. Now kv = k 0 = 1, kx = k 8 = 3, and kc 
= 3. With one dependent variable, what they have now is a multiple correla
tion with a partialled dependent variable, so s = 1, and u = 3. The specifi
cations for these four tests are:

10.4 DETERMINING SAMPLE SIZE 517 
a= .01 u = 3 power = . 90 
f2 = .075 s = 1 kv = 1 kx = 3 kc = 3. 
Table 9.4.1 gives for power = .90, u = 3, for trial v = 120, A = 20.1, and at 
v = oo,A = 19.2.From(10.4.1},theimpliedvis20.1/.075 -3-1 = 264. 
Interpolating with (10.4.2) yields A = 19.6, and substituting that value back 
into (10.4.1) gives an iterated v = 257. When this value and the other param
eters are substituted in (10.4.3), N = 264. 
Since this value is much larger than the 165 required for the test of the 
whole association, they check out the N for these tests when the desired 
power is dropped to .80. When the above procedure is repeated for the A val
ues at power = .80 (16.1, 15.5), N works out to 214. 
When the other hypotheses of interest to them are assessed for necessary 
N they will need to reconcile these demands as a function of their importance 
and the marginal cost of acquiring data (Cohen & Cohen, 1983, pp. 162, 
164-165). 
10.17 In example 10.2, a psychiatric epidemiologist was planning to 
study, in a sample of 100 delinquent adolescents, the relationship between 
(kv =) 8 measures of offense frequency and (kx =) 6 ratings on dimensions 
of psychopathology. Her posited R2 v,x of .25, given that s = 4.92, resulted 
in f2 = .0602. She found that power for the test at the intended a = .01 was 
.51. Let's determine what sample size would be necessary for power to be .80 
for these specifications: 
a= .01 u = 48 power= .80 
f2 = .0602 s = 4.92 ky = 8 kx = 6. 
Table 9.4.1 gives, for u = 48 and power= .80, for trial v = 120, A= 51.2, 
and for v = oo, A= 39.3. From (10.4.1}, the implied v = 801, from (10.4.2), 
the interpolated A= 41.1; substituting this in (10.4.1) gives the iterated v = 
633. Finally, (10.4.3) gives N = 142. 
We then checked power at the more lenient a = .05 criterion, and found 
it to be . 74. What N would be necessary for power = .80 using a = .05? Ex
cept for the latter, the specifications are as above. Entering Table 9.4.2 (for 
a = .05}, we find for u = 48 and power = .80, for trial v = 120, A = 37.5, 
and for v = oo, A = 29.7. Again, (10.4.1) gives the implied v = 574, which, 
when substituted in (10.4.2), gives the interpolated A = 31.3. When this is 
substituted in (10.4.1), the iterated v = 471, which finally from (10.4.3) 
gives N = 109. 
Thus, the epidemiologist would need to increase her sample by about 
400Jo to attain .90 power, and by about IOOJo for .80 power, given the original 
parameters.

518 10 SET CORRELATION AND MULTIVARIATE METHODS 
10.18 In example 10.3, our epidemiologist changed her plans. Retain
ing the planned N of 100, she planned to reduce kv to 3 and kx to 2, in order 
to reduce s and thereby increase 12 from .0660 to .1180, and also to reduce u 
from 48 to 6. Thus revised, she found power to be .88. She wondered what 
sample size would be needed to increase power to .90 for the revised specifi
cations: 
a= .01 
12 = .1180 
u=6 
s=2 
power= .90 
kv = 3 kx = 2. 
From Table 9.4.1, for u = 6 at power = .90, for trial v = 120, A = 24.8, and 
for V = oo, A = 23.2. From (10.4.1), the implied v = 203. Interpolating with 
(10.4.2), A = 24.1 which, when entered into (10.4.1) yields the iterated v = 
198, which, entered into (10.4.3) with the other parameters, yields N = 104. 
a slight increase over the 100 she was provisionally planning. 
However, the idea had occurred to her that the posited R2v.x = .20 may 
be overestimated, and she checked the power on the possibility that R2 v,x = 
.175, leading to 12 = .1010, which she found to be .80. Assuming this re
duced ES, what N would she need to detect it? Except for this 12 = .1010, the 
specifications remain as before, and going through the series of equations, 
the v implied by 12 and u is 239, the interpolated A = 24.0, the iterated v = 
231, and N = 120. Thus, the addition of 20 cases beyond her original plan 
will provide some insurance, in the event that the population R2v,x = .175, 
that power will be .90. 
10.19 Let's review, from example 10.4, the clinical psychologist's plan
ning of a study of the relationship between (kx =) 3 physiological anxiety 
measures and (kv =) 2 behavioral anxiety ratings in a sample of 38 cases, 
where an alternative-hypothetical population matrix yielded an R2 v,x = 
.2653, which led, given that s = 2, to an 12 = .1666. The test was to be per
formed at a = .OS. These specifications resulted in power = .69. What N 
would be required for the conventional .80 power? The complete specifica
tions are: 
a= .05 
12 = .1666 
u=6 
s=2 
power= .80 
kv = 2 kx = 3. 
In Table 9.4.2, we find that at u = 6 for power = .80, at trial v = 120, A = 
14.3. Equation (10.4.1) gives the implied vas 79. With A = 15.0 at v = 60, 
(10.4.2) gives the interpolated A as 14.7, the iterated v from (10.4.1) is 81, and 
(10.4.3) gives the necessary N = 45. (Note that despite the fact that the trial v 
of 120 is much larger than the iterated v of 80, it is the case that either 
beginning with a trial v of 60, or reiterating the iterated value, or both, results

10.4 DETERMINING SAMPLE SIZE 519 
in the same necessary N = 45. It is usually the case that following the pro
posed procedure with trial v = 120 will provide sufficient accuracy.) Thus, an 
increase of sample size from 38 to 45 will, for these specifications, increase 
power from .69 to .80. 
In example 10.4, the clinical psychologist tried to improve power without 
increasing sample size by dropping one of the behavioral anxiety scales, 
which was relatively weakly related to the physiological set (see Table 
10.3.2). This resulted in R2 v,x = .2008 (actually a multiple R2, because now 
kv = 1), and, with s = 1, t2 = .2512. He was disappointed to discover that 
for these revised specifications, power was .68, less than the .69 of his origi
nal plans. Clearly, there is no power advantage in dropping the anxiety scale. 
Nevertheless, out of curiosity perhaps, what sample size would be required 
for the revised plans to have power = .80? The specifications summary is: 
a= .05 u = 3 
t2 = .2512 s = 1 
power= .80 
kv = 1 kx = 3. 
For u = 3 and power = .80, Table 9.4.1 gives for trial v = 120, A = 11.1 
and Equation (10.4.1)gives thevimplied to be40. Forv = 20, A= 13.2, and 
for v = 60, A = 11.5, and (10.4.2) gives the interpolated A = 11.9. Substitut
ing this in (10.4.1) gives the iterated v = 43, and (10.4.3) gives the necessary 
N for the revised specifications as 47. 
10.4.2 WHOLE ASSOCIATION: CATEGORICAL WITH QUANTITATIVE; K 
GROUP MANOV A. The conditions here are as in the preceding section, ex
cept that set X ( = set B) is a categorical variable (nominal scale); that is, one 
made up of K mutually exclusive and exhaustive groups, and kx = K - 1. 
These conditions are those of a simple (one-way) MANOVA or discriminant 
analysis. TheN that is solved for is the total N. The distribution of N over the 
K groups partly determines R2 v,x (as in MRC, see Cohen & Cohen, 1983, pp. 
190-193) and therefore f2 , so it must be taken into consideration when set
ting the latter. 
Illustrative Examples 
10.20 The experimental psychologist of example 10.5 was planning a 
learning study involving samples of 20 control and 10 each of three experi
mental groups, total N = 50. The dependent variable set was made up of a 
time and an error score, kv = 2, and the independent variable set was made 
up of kx = K - 1 = 3 dummy variables coding group membership. He esti
mated that (R2 v.x =) .15 of the variance was accounted for in the population, 
and planned a test at a = .05. Since s = 2, t2 = .0847. These specifications 
led to the determination that power would be .51. How larger need N be for 
power to be .80? The specifications are:

520 10 SET CORRELATION AND MULTIVARIATE METHODS 
a= .05 
f2 = .0847 
u=6 
s=2 
power= .80 
kv = 2 kx = 3. 
In Table 9.4.2, at u = 6 and power = .80, for trial v = 120, A = 14.3, and 
for v = oo, A = 13.6. Applying (10.4.1), the implied v = 162, and from 
(10.4.2) the interpolated A = 14.1. Re-applying (10.4.1) to this value, the it
erated v = 160, and finally (10.4.3) gives the necessary N = 85. Since R2v,x 
(like all squared correlation coefficients) depends in part on the relative fre
quencies in the categorical variable, the total N here should be divided 
34,17,17,17. (It is fortuitous, of course, that it can be exactly divided in the 
same proportions.) 
Thus, the sample size would need to be increased by 700Jo to achieve the 
conventional power of .80. 
In example 10.5, we investigated the consequence to power of dropping 
one of the two dependent variables while maintaining the R2 v,x (now a mul
tiple R2) at .15. Since sis now 1, f2 more than doubles to .1765, and power 
worked out to .66, a clear improvement over the .51 when kv = 2. We deter
mine the N that would be required by the new specifications, which are: 
a= .05 u = 3 power= .80 
f2 = .1765 s = 1 kv = 1 kx = 3. 
Table 9.4.2 gives for u = 3 and power = .80 the necessary A values to substi
tute in Equations (10.4.1-3), and the necessary N is found to be 65 (which 
would be divided 26,13,13,13, again a fortuitously proportionately exact di
vision). 
10.21 The advertising researcher in example 10.6 planned a MANOV A 
in a multivariable study primarily as a device to control experimentwise 
Type I error. Her plan to study the ratings of users of four brands of deter
gents (kx = K -1 = 3) on 12 ( = kv) product characteristics, posited an 
overall R2 v,x = .15, which results in f2 = .0566, and she determined that at a 
= .05, power was .58. What N would be necessary for power to be .80 for 
these specifications, which are summarized as follows: 
a= .05 u = 36 power= .80 
f2 = .0566 s = 2.95 kv = 12 kx = 3? 
There is no block of values in Table 9.4.2 for u = 36, so to obtain the neces
sary A values, linear interpolation in the reciprocals of uL = 30 and Uu = 40 
is necessary. W.e can employ Equation (10.4.2) for this purpose, replacing v 
byu:

10.4 DETERMINING SAMPLE SIZE 521 
(10.4.4) 
In Table 9.4.2, for power = .80 and trial v = 120: for u = 30, AL = 29.0 and 
for u = 40, Au = 33.8. Substituting in (10.4.2) gives for u = 36 and v = 120, 
A = 32.2. Similarly, applying (10.4.4) at v = oo, where AL = 24.5 and Au = 
27.6, gives for u = 36 and v = oo, A= 26.6. We can now find from (10.4.1) 
using the trial value of 120 for v, the implied v = 32.2/.0566 - 36 - 1 = 
532, from (10.4.2) the interpolated A= 27.9, from (10.4.1) the iterated v = 
455, and finally, from (10.4.3), N = 169. 
Then our advertising psychologist considered an alternative plan in 
which she would reduce her 12 ratings to kv = 3 summary scores and posit 
the same R2v x = .15. With the news =2.43, f2 = .0692, and for the original 
N = 120, at a = .05, power = .89. If she follows this plan and is prepared to 
have power = .80, she can do the study with fewer than 120 cases. How 
many fewer? The specifications are: 
a= .05 
e = .o692 
u=9 
s = 2.43 
power= .80 
kv = 3 kx = 3. 
The values needed from Table 9.4.2 are, for u = 9 and power = .80, at trial 
v = 120, A = 16.7, and at v = oo, A = 15.6. Going through the cycle of 
Equations (10.4.1-3), we find that N = 98 cases will provide .80 power, are
duction of 22 (180Jo). 
But she also found that the ANOV A test of each of the three individual 
summary scores, positing R2 v,x = .05 (now a multiple R2 or 712- see Cohen & 
Cohen, 1983, pp. 196-198),had power = .52 for N = 120. Clearly,it would 
not do to reduce the sample size because of the power of the MANOV A. But 
now she asks, "What N do I need for .80 power for these individual tests?" 
The specifications are now: 
a= .05 
f2 = .0526 
u = 3 power = . 80 
s = 1 kv = 1 kx = 3. 
For u = 3 and power = .80 in Table 9.4.2, at trial v = 120, A = 11.1, and v 
= oo, A = 10.9. Equations (10.4.1-3) yield N = 209. Thus, rather than drop 
her N of 120 because of the power of the MANOVA, she would need to in
crease it substantially in order to have adequate power for the ANOV A tests 
of the summary scores, which are, after all, the purpose of the investigation. 
This fable offers some morals. Obviously, and most generally, theN re
quired for an investigation is the N required by its most important hypothe
ses. It may be increased to accommodate less central hypotheses, but is de
creased at the peril of the investigation. Less obviously, it will frequently be

522 10 SET CORRELATION AND MULTIVARIATE METHODS 
the case that the follow-up hypotheses, focusing on specific issues and there
fore involving few (often one) hypothesis dl ( = u), will have lower power 
and therefore require greater N than do the overall setwise relationships. 
10.4.2.1 2-GROUP MANOV A AND HOTELLING'S T2• In Section 10.3.2.1, 
it was pointed out that Hotelling's T2 is the special case for K = 2 of the one
way K-group MANOV A. Except for its provision of the Mahalanobis 02 as 
an ES measure, it offers nothing new for power analysis. See Section 
10.3.2.1 for the relationship between 02 and R2v,x· 
It was also pointed that the significance test and therefore the power 
analysis for a 2-group discriminant analysis is the same as for the 2-group 
MANOVA. 
Illustrative Example 
10.22 The neuropsychologist in example 10.7 was planning a 2-group 
MANOV A comparing 50 Alzheimer patients and 40 normal controls on (kx 
=) 6 CAT scan measurements using the .05 significance level. His posited 
R2v,x = .125,whichfors = 1,1edtof 2 = .1429,andforthesespecifications, 
power was found to be .73. We compute theN necessary to bring power up 
to the conventional .80 level. The complete specifications are: 
a= .05 
12 = .1429 
u=6 
s = 1 
power= .80 
kv = 1 kx = 6. 
Table 9.4.2 for u = 6 at power = .80 gives for trial v = 120, A = 14.3, so 
Equation (10.4.1) gives the implied v = 14.3/.1429 -6 -1 = 93. Table 
9.4.2 gives, for v = 60, A = 15.0, and (10.4.2) then gives the interpolated A 
= 14.5, which, when substituted in (10.4.2) gives the iterated v = 94. Final
ly, (10.4.3) gives the necessary (total) N = 101. 
The power analysis of the tests of individual CAT scan measures could 
be analyzed as ordinary t tests, but he elected to test them in the SC frame
work. He posited R2 v,x = (r-2 pb =) .05, so 12 = .0526, and found that power 
for the planned N of 90 cases was .57. The specifications for the N necessary 
for power = .80 are: 
a= .05 u = 1 power= .80 
e = .o526 s = 1 kv = 1 kx = 1. 
In Table 9.4.2 for u = 1 and power = .80, at both v = 120 and v = oo, A= 
7 .8, and the implied v from (10.4.1) is 146. No interpolation for A nor there
fore iteration ofv is necessary, so, substituting in (10.4.3) results inN = 148.

I 0.4 DETERMINING SAMPLE SIZE 523 
On further consideration, for reasons given in example I 0. 7, he also checked 
the necessary N for f2 = .0581. With none of the other parameters changed, 
the procedure gives N = 126. 
10.4.3 THE ANALYSIS OF PARTIAL VARIANCE AND THE ANALYSIS OF 
CovARIANCE. In SC analysis of partial variance (APV), the form of asso
ciation is partial-set Y is D·A and set X is B·A. For partial association, 
Wilks' Lis R2-complementary, which facilitates setting f2 (see Section 10.2). 
In APV, the sets may contain variables of any kind. In the special case of the 
multivariate analysis of covariance (MANCOV A), set B is categorical and 
sets D and A are quantitative. (See Section 10.4.2 and Cohen & Cohen, 1983, 
Chapter 10, for details). 
Illustrative Example 
10.23 A study of the relationship between ability and memory de
scribed in example 10.8 was planned for N = 100. Although for a = .01 and 
the other parameters, power for the test of the overall relationship between 
three memory (D) and two ability (B) measures with age and education (A) 
partialled was .93, and was also satisfactory for the various follow-up tests 
contemplated (at least when a = .05), a problem was posed by the test of the 
ability by age/ed interaction, the existence of which would render invalid the 
assumption of regression homogeneity and therewith make the meaning of 
the ability-memory relationship ambiguous (see example 10.8 for the details 
of how this test is formulated). 
It was found that, as planned, power ofthis test at a = .01 was .15. Mat
ters were not much better if a was set at .05: power = .34. What N would be 
required for power = .80 for the interaction test? The specifications sum
mary is: 
a = .01 u = 24 power = .80 
f2 = .0370 S = 2.90 kv = 3 kx = 8 kA = 6. 
Table 9.4.1, for u = 24 and power = .80, gives at trial v = 120,). = 35.6, 
and at v = oo, ). = 30.1. Equation (10.4.1) gives implied v = 937, (10.4.2) 
gives the interpolated ). = 30.8, which, when substituted in (10.4.1), gives 
the iterated v = 808, and (10.4.3) gives N = 295. At a = .05, Table 9.4.2 
gives). = 25.9 at v = 120 and). = 22.5 at v = oo, and the result is N = 224. 
These sample size far exceed his resources. It occurs to him that it may 
turn out that the relationships with age and education over his age range may 
turn out to be linear, in which case he can drop the squared terms from the 
age/ed set, leaving only two variables. This should help, because now the 
product set will have only (kx =) 4 (instead of 8) variables, and the inter-

524 10 SET CORRELATION AND MULTIVARIATE METHODS 
action test will have u = 12 (instead of 24). Keeping the other parameters as 
before, the reader is invited to work out the sample size demand. The answer 
is that at a = .01, N = 251 (compared to 295), and at a = .05, N = 190. 
Thus, it helped, but not very much. 
10.4.3.1 K-GROUP MANCO VA. This is the special case of the APV in which 
set B is a categorical variable (nominal scale) made up of K groups. As not
ed, Equation (10.4.3) gives the total N, and its distribution over the K groups 
relates to R2 v,x and 12 • When not otherwise specified, equality is presumed. 
Illustrative Example 
10.24 Our experimental psychologist of examples 10.5, 10.9, and 10.20 
was planning a learning study involving 3 experimental groups of 10 cases 
each and one control group of 20 cases (total N = 50, kx = K - 1 = 3) using 
time and error scores as dependent variables (kv = 2). In example 10.5, he 
found that for R20,8 = .15 (12 = .0847), power at a= .05 was .51. In exam
ple 10.20, he learned that for power = .80, his total N had to be 85. In exam
ple 10.9, he considered the effect of using a set of (kA =) 2 verbal ability 
measures as covariates with the originally planned N = 50. The partial 
R20 .A,B·A that was posited was .23, and 12 = .1396. At a = .05, he found 
power = .74. What N would be needed to get power up to .80? 
a= .05 u = 6 power= .80 
12 = .1396 s = 2 kv = 2 kx = 3 
The necessary values are found in Table 9.4.2 for u = 6 and power = .80: at 
trial v = 120, A = 14.3, so Equation (10.4.1) gives the implied v = 95. The 
table gives for the lower v = 60, A = 15.0, so (10.4.2) gives the interpolated A 
as 14.5. Iterating v and substituting in (10.4.3) gives N = 55, slightly more 
than originally planned, as expected. 
But it was noted in example 10.9 that the follow-up tests of the contrasts 
of each experimental group with the control group resulted in power = .69, 
rather less than he would like. To increase this to .80, the specifications for N 
are (see example 10.9 for the rationale): 
a= .05 u = 2 power = .80 
12 = .1765 s = 1 kv = 2 kx = 1 
The values needed from Table 9.4.2 are, for u = 2 and power = .80, at trial 
v = 120, A = 9.7, at v = 20, A = 11.1, and at v = 60, A = 10.0. Cycling

10.4 DETERMINING SAMPLE SIZE 525 
through Equations 10.4.1-3, we find N = 61. (Using 60 as the trial v gives 
the same result.) 
It would seem that anN of about 60, with 24 in the control group and 12 
in each experimental group, would provide reasonably adequate power for 
these tests, and therefore power greater than .80 for the overall test. This 
presumes, of course, that neither the strength of the experimental effect nor 
that of the verbal ability covariates has been overestimated. 
10.4.3.2 BIPARTIAL ANALYSIS. In this form of analysis, the generic R2 v,x 
is realized as R2 0 .c,B·A• the partialling sets differing for the dependent and 
independent variables. See Section 10.3.3.2 for the circumstances that re
quire this design and the setting of f2 for bipartial association. 
Illustrative Example 
10.25 The bipartial analysis described in example 10.10, based on a 
sample of 300 pregnant women in an urban clinic, studied the effect of two 
nutritional supplementation treatments and a control on three somatic and 
four behavioral characteristics of their newborn infants. The treatments, 
and the somatic and behavioral characteristics were each controlled by 
partialling relevant sets of variables; see example I 0.10 for the details. 
With the planned N = 300, it was found that the major setwise bipartial 
associations had power greater than .80 at a = .01. However, follow-up in
dividual treatment contrasts on the set of somatic variables and on the 
unique components of these individual behavior factors were found to have 
power respectively of .63 and .64. What N's would be required for power = 
.80 at a = .01 for these tests? 
Referring back to the details given in example 10.10, the two tests of 
treatment contrasts on the three somatic variables have the following specifi
cations: 
a= .01 u = 3 power= .80 
s =I kv = 3 kx = I kc = 6 
From Table 9 .4.1, we have at u = 3 and power = .80, A = 16.1 for trial v = 
120 and A = 15.5 for v = oo. Applying the procedure described in Section 
3.4 using Equations (10.4.1-3), we find that the necessary N = 398. 
The six tests comprised by the two treatment contrasts of the three 
unique somatic variables, described in detail in example 10.10, for N = 300 
at a = .01 had power = .64. The specifications for the necessary N for 
power = .80 for these tests are:

526 10 SET CORRELATION AND MULTIVARIATE METHODS 
a = .01 u = 1 power = .80 
s = 1 kv = 1 kx = 1 kc = 8 
Finding the relevant A values for u = 1 and power = .80 and applying Equa
tions (10.4.1-3), we get N = 400. 
10.4.4 HIERARCHICAL ANALYSIS. When two or more research fac
tors operate as independent variables, they may be ordered, with each factor 
partialled from those that succeed it in accounting for variance in the depen
dent variable set. The order may be one of presumed causal priority, defin
ing a simple causal model. Another use of hierarchical analysis is in an effort 
to protect from power loss the major issues in an investigation while explor
ing secondary or tertiary issues. Section 10.3.4 provides details about the 
employment of these strategies. 
Illustrative Examples 
10.26 The psychiatric research team in example 10.11 was planning a 
records study of N = 400 state hospital psychiatric admissions. Using length 
of stay and level of functioning as a dependent variable set (kv = 2), they set 
up a hierarchy of the causal factors in the following order: U, demographic 
variables (ku = 9), V, MMPI variables (kv = 10), and W, a categorical vari
able coding which of eight hospitals the patient was in (kw = 7). While 
power was quite high for the demographic variables and hospitals for the f2's 
posited and a = .01, for the MMPI set, power was only .55. What N would 
be needed for this test to have power of .80? The specifications (see example 
10.11 for the rationale) are: 
a= .01 u = 20 
f2 = .0260 s = 2 ky = 2 
power= .80 
kx = 10 
Table 9.4.1 (for a = .01) gives from u = 20 for power = .80, at trial v = 
120,). = 32.6, and at v = oo,). = 28.2. Equation (10.4.1) gives the implied v 
= 1233, (10.4.2) gives the interpolated). for this vas 28.6, which, when sub
stituted in (10.4.1), gives an iterated v = 1080. When this is entered with the 
other parameters in (10.4.3), the necessary N is found to be 561. 
The planned N of 400 falls far short of this N demands. The investigators 
may not have the option of increasing the sample size. Since they have pos
ited that the MMPI has a small ES, they may decide to forego trying to in
crease the power to detect it. If, when the investigation is undertaken (with N 
= 400), the MMPI effect is not significant, they should acknowledge the 
ambiguity of this result. 
Alternatively, it is quite possible that a much smaller set of MMPI vari-

10.4 DETERMINING SAMPLE SIZE 527 
abies, selected either a priori or by factor- or cluster-analytic reduction, may 
be expected to account for all or nearly all of this multivariate relationship, 
and so may have greater power. 
10.27 The longitudinal study by the developmental psychologist in ex
ample 10.12 had, for a sample of N = 120 subjects, four sets of ratings on 
three personality variables: one set each by the subjects themselves, by their 
parents, and by their teachers, all at age 10, and a fourth set by the subjects 
made in their middle twenties. With the latter as the dependent variable set, 
the design was a hierarchical analysis with the three age 10 sets in the above 
order. 
When power-analyzed in example 10.12, for the posited f2's at a = .05, 
the test of the (whole) association of the age 10 self-ratings was found to 
have power = .89, but the tests of the partial associations of the parent and 
teacher ratings were respectively .50 and .32. Assuming that the data gather
ing has been completed, she does not have the option of increasing the sam
ple size. However, she might wonder how large an N she would have needed 
for these two tests to have power equal to (for the sake of variety) . 75. 
For the partial association of parents' ratings with the adult self-ratings, 
partialling the child self-ratings, she had posited R2 v,x = .075, which, for kv 
= kx = 3 and hence s = 2.43, results in f2 = .0692. The full specifications 
for determining this N are: 
a= .05 u = 9 power = . 75 
f2 = .0692 s = 2.43 kv = 3 kx = 3 
Table 9.4.2 gives for u = 9 and power= .75, at trial v = 120,}.. = 15.1 and 
at v = oo, }.. = 14.2. Applying (10.4.1), the implied v = 453 and (10.4.2) 
gives the interpolated}..= 14.2. Applying (10.4.1) to this >-.yields the iterated 
v = 433, and (10.4.3) finally gives the necessary N = 187, some 500Jo more 
than she has available. 
For the third set in the hierarchy, the teachers' ratings, the posited R2v,x 
with the adult self-ratings, partialling both the child self-ratings and the par
ents' ratings, was .05. With the same kv = kx = 3, s = 2.43, but now kA = 
6, the specification summary is: 
a= .05 u = 9 power = . 75 
s = 2.43 kv = 3 kx = 3 = 3 
As before, the relevant }..'s are 15.1 for trial v = 120 and 14.2 for v = oo. The 
cycle of Equations (9.4.1-3) gives the necessary N = 285, more than twice 
the number available.

528 10 SET CORRELATION AND MULTIVARIATE METHODS 
10.28 The study of attitudes toward presidential candidates planned by 
the political polling organization in example 10.13 had good power for most 
of the tests checked there. However, using Model2 error with N = 900 and a 
= .01, the power of the test of the effect of Race partialling Age and Sex on 
unique candidate ratings was only .55 (see example 10.13 and Table 10.3.3 
for the relevant parameters). What N would be needed for power = .80? 
The specification summary is: 
a= .01 u = 2 power= .80 
s = 1 kv = 1 kx = 2 kA = 2 k0 = 2. 
Table 9.4.1 gives for u = 2 at power = .80, at trial v = 120, A= 14.3 and at 
v = oo,A = 13.9.Equations(10.4.1-3)giveN = 1397,some500!omorethan 
planned. 
Assuming their budget cannot support so large a sample, they may have 
to settle for less power, but surely, not .55! "What N do we need," there
search director asks, "for two to one odds?", i.e., power = 2/3. The relevant 
A values from Table 9.4.1 are 11.2 and 10.9, and N works out to 1097. While 
pondering whether the costs of a 20% increase can be tolerated, the staff 
statistician points out that if the test meets the .05 significance criterion, the 
analyst will inevitably interpret it as real. Practically, then, the effective sig
nificance criterion is a = .05, not .01. What then is theN necessary for .80 
power at a = .05? 
The specifications are otherwise exactly as they were originally, but the 
relevant A values are obtained from Table 9.4.2. They are, for v = 120 and 
oo, respectively 9.7 and 9.6. Putting them through the cycle of Equations 
(10.4.1-3), N = 965 is found. The research director okays N = 1000 for the 
study. 
Note their forbearance in not tampering with the posited f2 = .01, the 
main source of their low power. In doing power analysis, the temptation is 
great to overstate the ES, a sure way to increase the computed power or re
duce the computed necessary N. Obviously, however, doing so is 
self-deluding: an overstated ES simply results in overestimated power or un
derestimated N. 
10.4.5 FACTORIAL DESIGN MANOVA. In factorial design it is con
ventional to use the within cells variance for the error term for the main ef
fects and interactions. This implies that, in general, Model 2 error will be 
employed in Wilks' L (10.2.1) and thus f2 (10.2.2). See Sections 10.2.3 and 
10.3.5 for the details. 
Illustrative Example 
10.29 Example 10.14 described a psychiatric research team planning a 
cooperative study involving two innovative treatments and a control treat-

10.4 DETERMINING SAMPLE SIZE 529 
ment (T, kT = 2) replicated in four hospitals (H, kH = 3). The dependent 
variable set was made up of the patient's self-rating and a psychiatrist's rat
ing on overall improvement. A total N = 120 was planned, with a = .05 as 
the significance criterion. 
The research focus was, of course, on the treatment effects. The role of 
the H factor was primarily to allow for possible systematic hospital effects. 
The H x T interaction was also of interest, because, to the extent to which it 
operated, it would mean that the treatment effects were not the same in the 
four hospitals. 
It was found in example 10.14 that while power for the test of T•H was 
quite high, power for the H x T interaction for the ES posited was only .53. 
Furthermore, the follow-up tests' power was not high, and one of them, the 
group of tests on the bipartials of the individual treatment effects on unique 
(mutually partialled) patient and psychiatrist improvement ratings was very 
poor, .54. 
The effect of increasing N to 180 on the power of the H x T interaction 
was determined in example 10.14 to be .77. What N would be necessary for 
power = .80? The full specifications are: 
a = .05 u = 12 power= .80 
t2 = .0483 S = 2 kv = 2 kx = 6 
In Table 9.4.2, at u = 12 and power = .80, at trial v = 120, A = 18.8 and at 
v = oo, A= 17.8. Equation (9.4.1) gives implied v = 376, Equation (9.4.2) 
gives the interpolated A = 18.1, which, substituted in Equation (9.4.1), gives 
the iterated v = 362. Finally, Equation (9.4.3) gives N = 194, slightly more 
than the power = .77 for N = 180, as would be expected. 
As for the N necessary for power = .80 for the follow-up tests of the in
dividual treatment effects on the unique outcome ratings, the specifications 
are: 
a = .05 u = 1 power= .80 
s = 1 kv = 1 kx = 1 kA = 4 k0 = 6. 
Table 9.4.2 at u = 1 and power = .80 gives A = 7.8 at both v = 120 and v = 
oo, so no iteration of v is necessary. When the v implied in Equation (9 .4.1) is 
substituted in Equation (9.4.3), the necessary N is found to be 166. 
10.4.6 FACTORIAL DESIGN MANCOVA. The addition of a covariate 
set to a factorial design MANOV A results in a factorial design 
MANCOV A. The basic form of association is partial, and as in factorial de
sign generally, within cell error, hence Model2 error, is used.

530 10 SET CORRELATION AND MULTIVARIATE METHODS 
Illustrative Example 
10.30 In the cooperative psychiatric study described in examples 10.14, 
10.15, and 10.29, it was found that for the original MANOVA design, with 
the originally planned N = 120 and the ES's posited, power at a = .05 for 
several of the tests that would be performed was quite poor (example 10.14). 
In example 10.29 just above, it was found that for that design, a sample of 
194 would be necessary for the interaction test to have power = .80. There
search problem was reconsidered in example 10.15 as a MANCOVA, using 
two pre-test ratings paralleling the post-test ratings originally planned, re
sulting in what was in fact regressed change as the effective dependent vari
able set. The use of what was posited to be a powerful covariate set, that is, 
one that substantially reduced error variance, was to greatly increase the f2's 
and therefore the power of all the tests: the interaction test had power = .90, 
and the individual treatment contrasts on the unique ratings had power = 
.87. 
So the research team has no problem about low power for even their 
weakest ES's with the planned N = 120. But it occurs to them that when the 
funding decision is made, it may be necessary for them to reduce their 
planned sample size. They then ask with regard to the interaction test, what 
N would be necessary for power to be at the conventional .80 level? The 
specifications for this test are: 
a= .05 u = 12 
12 = .1043 s = 2 ky = 2 
power= .80 
kx = 6 
The relevant A values from Table 9.4.2 (u = 12, power = .80) are 18.8 for v 
= 120 and 17.8 for v = oo ). Applying the standard procedure and Equa
tions (10.4.1-3) gives N = 95. 
The lowest power value in example 10.15 was .87, for the individual 
treatment contrasts on the unique outcome ratings. What N is required for 
power = .80 for these tests? The specification are: 
a= .05 u = 1 power= .80 
12 = .05 s = 1 kv = 1 kx = 1 kA = 4 k0 = 6. 
Table 9.4.2 gives A = 7.8 for both v = 120 and v = oo for the relevant u = 1, 
power = .80. N works out to 97. 
Without the pressure of a cut in funding they would be ill-advised to re
duce the planned N of 120. In power analysis it should always be kept in 
mind that power or necessary N is conditional on the posited ES, and that 
the latter may well be overstated.