---
source: "Statistical Power Analysis for the Behavioral Sciences"
author: "Jacob Cohen"
chapter: 9
title: "Multiple Regression and Correlation Analysis"
tags: [cohen, power-analysis, statistics]
---

# Chapter 9: Multiple Regression and Correlation Analysis

CHAPTER 
Multiple Regression and 
Correlation Analysis 
9.1 INTRODUCTION AND USE 
9 
During the past decade, under the impetus of the computer revolution 
and increasing sophistication in statistics and research design among be
havioral scientists, multiple regression and correlation analysis (MRC) has 
come to be understood as an exceedingly flexible data-analytic procedure re
markably suited to the variety and types of problems encountered in be
havioral research (Cohen & Cohen, 1983; Pedhazur, 1982; McNeil, Kelly & 
McNeil, 1975; Ward & Jennings, 1973). Although long a part of the con
tent of statistics textbooks, it had been relegated to the limited 
role of studying linear relationships among quantitative variables, usually in 
the applied technology of social science. For example, in psychology it was 
largely employed in the forecasting of success or outcome using psychological 
tests and ratings as predictors in personnel selection, college admission, 
psychodiagnosis, and the like. In its" new look," fixed model MRC is a highly 
general data-analytic system that can be employed whenever a quantitative 
"dependent variable" (Y) is to be studied in its relationship to one or more 
research factors of interest, where each research factor (A, B, etc.) is a set 
made up of one or more" independent variables" {IVs). The form of there
lationship is not constrained: it may be straight-line or curvilinear, general or 
407

408 9 f TESTS OF VARIANCE PROPORTIONS 
conditional, whole or partial. The nature of the research factors is also not 
constrained: they may be quantitative or qualitative (nominal scales), main 
effects or interactions, variates of direct interest, or covariates to be partialled 
(as in the analysis of covariance). Research factors and their constituent IVs 
may be correlated with each other or uncorrelated (as in the factorial designs 
discussed in the preceding chapter), naturally occurring properties like sex or 
religion or IQ or, alternatively, experimentally manipulated "treatments." 
In short, virtually any information may be represented as a research factor and 
its relationship to (or effect on) Y studied by MRC. 1 
The details of the methods of representation and study of research factors 
in general MRC are obviously beyond the scope of this chapter. The reader 
is referred to Cohen & Cohen (1983), which provides a comprehensive expo
sition of the system. Its major features will, however, be conveyed in the 
course of describing and exemplifying its power analysis. 
One of the interesting properties of general MRC, already implied, is that 
its generality is such as to incorporate the analysis of variance and the analysis 
of covariance as special cases (Cohen, 1968; Cohen & Cohen, 1983; Overall & 
Spiegel, 1969; Overall, Spiegel, & Cohen, 197 5). Being more general, however, 
it allows greater scope in data analyses. For example, it can represent in sets 
of IVs interactions of quantitative as well as qualitative (nominal) variables 
and can employ as covariates variables that are curvilinearly related, variables 
with missing data, and nominal scales. An important advantage when one 
leaves the beaten path of simple experimental designs is that any data structure 
containing a dependent variable can be fully analyzed using any "canned" 
multiple regression computer program. 
The statistical assumptions are those of all fixed model least-squares pro
cedures that use the F (or t) distribution: the IVs are taken to be fixed, and 
for each combination of values of the IVs, the Y observations are assumed to 
be independent, normally distributed, and of constant variance across com
binations. These F tests are, however," robust" (Scheffe, 1959, Chapter 10; 
Cohen, 1983, pp. 112-114), so that moderate departures from these assump
tions will have generally little effect on the validity of null hypothesis tests and 
power analyses. 
The F test in fixed MRC analysis can be understood as a test of the null 
hypothesis that the proportion of the variance in Y accounted for by some 
source (PV 5) is zero in the population. It can be most generally written 
(9.1.1) (df = u, v), 
where PV 5 is the proportion of Y variance accounted for by that source (S) 
in the sample; PV E is the proportion of error (E) or residual variance; u is the 
1See Chapter 10 for power analysis in set correlation, a multivariate generalization of 
MRC.

9 .I INTRODUCTION AND USE 409 
number ofiVs for the source, hence the dffor the numerator; vis the number 
of df for the error variance, i.e., the denominator df. 
As written, (9.1.1) contains in both numerator and denominator a pro
portion of Y variance divided by its df, hence a normalized mean square. Thus, 
as in the analysis of variance, F is a ratio of mean squares, each based on a 
given number of df. We shall shortly see that the PVs are functions of squared 
multiple correlations (R2 s). 
It is useful to rewrite equation (9.1.1) as 
(9.1.2) PVs v f=-XpyE U 
(df = u, v). 
The left-hand term is a measure of effect size (ES) in the sample, the propor
tion of Y variance accounted for by the source in question relative to the 
proportion of error, a signal-to-noise ratio. The right-hand term carries infor
mation about the size of the experiment ( N) and the number of variables 
required to represent the source. The degree of significance, as always, is a 
multiplicative function of effect size and experiment size. The power of the 
test is the same type of function, but now it is the population ES that is 
involved. 
Dependent on how the source and error are defined, the formulas for F 
given above are variously specialized, and, in parallel, so are their respective 
power-analytic procedures. Three cases may be distinguished: 
Case 0. A set B, made up of u variables, is related to Y, and R~. 8 is 
determined; its complement, 1 - Ri.8 , is the error variance proportion. The 
null hypothesis is that the population value of R~. 8 is zero. 
Case 1. The proportion of Y variance accounted for by a set B, over and 
above what is accounted for by another set A, is determined. This quantity is 
given by R?.A,a- Ri.A· The source ofYvariance under test may be repre
sented as B · A, i.e., set B from which set A has been partialled, or, the 
unique contribution of set B in accounting for Y variance. The null hypothesis 
is that B · A accounts for no Y variance in the population. In Case I, the 
error variance proportion is 1 - R?. A, a· 
Case 2. As in Case 1, the source of variance under test is B · A, its sample 
value is R?.A,B - Ri·A• and the null hypothesis holds that the latter value is 
zero in the population. In Case 2, however, there are yet other variables (set C) 
employed in the definition of the error term, which is now 1 - R~·A,a,c· It 
will be shown that this is the most general case-Cases 0 and 1 (and others) 
may be derived from it as special cases.

410 9 f TESTS OF VARIANCE PROPORTIONS 
9.2 THE EFFECT SIZE INDEX: f2 
Since the same F sampling distribution is used here as in the analysis of 
variance, the same ES index, f, is employed. However, since the MRC system 
proceeds more naturally with PVs, i.e., squared correlation values, it is more 
convenient to work directly with f 2 rather than f. We emphasize, however, 
that the index is fundamentally the same, and that the properties and relation
ships described for fin the context of Chapter 8, e.g., as a standard deviation 
of standardized means, continue to hold here. 
The left-hand term of the general F formula (9.1.2) above is defined on 
the sample, but if we instead define it on the population, it becomes the general 
formula for f2, thus 
(9.2.1) f2 = PVs 
PVE' 
a population signal-to-noise ratio. For each of the Cases 0, l, and 2, the 
source/error population variances are differently operationalized, as they are 
in the F tests, but they have the same conceptual meaning. 
In the simple Case 0 applications, with the source of Y variance of interest 
defined as set B, only a single population parameter is involved: PV 5 is R?. 8 , 
PVE is I - R? .•. so 
(9.2.2) f 2- R?.a 
- 2 I- Ry. 8 
Thus, if the alternate hypothesis for a set B comprised of u variables is that 
R~ .• = .20, then the ES employed in power and sample size analyses is 
.20/(1 - .20) = .25. 
In Case l applications, it is the partialled B · A that is the source of in
terest, so the PV 5 is R?.A,a - R?.A· Since the proportion R~·A,B of the Y 
variance in the population has been accounted for by sets A and B, PV E = 
I - R~·A,a (Model I error; see Cohen & Cohen, 1983, pp. 155 -158); thus, 
(9 .2.1) specializes to 
(9.2.3) f 2- R?.A,B- R?.A 
- 2 
I- Ry.A,B 
Note that two population R2s must be posited to determine f 2 (but see the 
next section.) If it is assumed that set A accounts for .30 ( = R?.A) of the Y 
variance, and that sets A and B account together for .45 ( = R?.A,a) of the 
Y variance, then B ·A (orB uniquely) accounts for .15 ( = R?.A,B- R?.A) of 
theY variance; .55 ( = l - R?.A,a) is the Case 1 error variance proportion, 
and f 2 = .I5/.55 = .2727.

9.2 THE EFFECT SIZE INDEX: f 2 411 
Finally, in Case 2 applications, the same B · A source of Y variance is 
under scrutiny, so PV s is again R~. A,a - R~. A· But the "noise" is further 
reduced by the other variables, comprising a set C, so PVE = I - R~·A,a,c 
(Model II error, Cohen & Cohen, 1983, pp. 158-160). With the PVs thus 
specified, formula (9.2.1) becomes 
f2 = R~·A,.- R~.A 
R2 • 
I - Y·A,B,C 
(9.2.4) 
Here, three population parameter R2 values must be posited (or, at least the 
difference between two for the numerator and a third for the denominator) 
in order to determine f 2 . Thus, if as before, set B accounts uniquely (relative 
to set A) for .15 (= R~·A,a- R~.A = .45- .30) of theY variance, and 
R?.A.a,c = .60, then the Model II error is 1 - R~·A,a,c = .40, and f 2 = 
.15/.40 = .3750. Note that for the same proportion of Y variance accounted 
for by B · A, f 2 in Case 2 cannot be smaller than in Case 1 and will generally 
be larger. This is because R?.A.a,c is generally larger than R?.A,B• and in any 
case cannot be smaller. 
9.2.1 f 2 , R2 , SEMIPARTIAL AND PARTIAL R2 , AND rt We have seen 
above that f 2 for a set B is, in general, a function of R2 values and that in 
Case 0 it is simply R?.a/(1 - R~. 8 ). If this; relationship is inverted, one can 
determine what value of R~. 8 is implied by any given value off 2 in Case 0: 
(9.2.5) 
f2 
R?.a = 1 + f2. 
If this relationship seems familiar, it is because the right-hand expression is 
identically what was given in the formula for 7] 2 in Chapter 8 (8.2.19). As was 
briefly noted there, when group membership (a nominal scale) is rendered as 
a set of IVs (set B here), the proportion of Y variance it accounts for is R~. 8 . 
Thus, as an example of the generality of the MRC system, we see that the 7]2 
of the one-way analysis of variance is a special case of R2 . 
But set B need not, of course, represent group membership. It may carry 
any kind of information (e.g., linear and nonlinear aspects of quantitative 
research factors), and R?.a is interpreted as the PV in Y for which it accounts 
(Cohen & Cohen, 1983, Chapter 4-7). 
In Cases I and 2, the PV5 is R?.A,a- R?·A• the proportion of Y variance 
accounted for by B ·A. So conceived, it may be symbolized as R?·<B·A>• a 
squared multiple semiportial (or part) correlation. Thus, as above, if R?.A = 
.30 and R?.A,a = .45, then the increment due to Bover A is R~·A,B- R~.A = 
.15 = R?. < 8 . A)· The notation and conception are analogous to those for 
single variables; as the subscripts indicate, it relates Y to B · A. It is a semi
partial R2 because A is partialled from B, but not from Y. When A is par-

412. 9 f TESTS OF VARIANCE PROPORTIONS 
tialled from both B and Y, the resulting coefficient is a squared multiple 
partial correlation, symbolized as R?8 .A, whose formula is 
R2 - R?.A,8- R?.A- R?·(8·A) 
Y8. A - I R2 - I R2 . - Y·A - Y·A 
(9.2.6) 
Instead of expressing the Y variance due to B · A as a proportion of the total 
Y variance, as does the semipartial R2 , the partial R2 expresses it as a propor
tion of that part of the total Y variance not accounted for by set A, i.e., of 
1- R?.A· Thus, with R?.A.8 - R?.A = .45- .30 = .15 = R?.<8·A)• R?8.A = 
.15/(1 - .30) = .2143. Another and perhaps most useful conception of R?8 .A 
is that it is the proportion of Y variance accounted for by set B (on the 
average) in subsets of the cases in the population having the same scores on 
the variables in set A; therefore, it is R?. 8 when set A is" held constant," or 
"statistically controlled." Thus, the interpretation of multiple partial cor
relation follows, for sets, the same interpretation as for partial correlations 
for single variables. 
In Case I circumstances, when an investigator can express his alternate 
hypothesis in terms of a value for R?8 . A, that is the only parameter necessary 
to determine f 2 . Some simple algebraic manipulation demonstrates that the 
Case I f 2 can be written as 
(9.2.7) f2 _ R?8·A 
-I- R? •.• 
i.e., exactly as for Case 0, but substituting the R?8.A for R?. 8. For the 
R?8 .A = .2143 exemplified above, (9.2.7) gives .2143/(1 - .2143) = .2727, the 
same f 2 as was found from (9.2.3). 
If (9.2.7) is inverted, one ·obtains the partial R2 implied by f 2 in a Case I 
application, 
f2 
R?8. A = 1 + f 2 ' (9.2.8) 
exactly the same expression as for R?. 8 in Case 0, formula (9.2.5). Note that 
these relationships are the same as between f 2 and partial7J 2 (Section 8.3.3), 
thus demonstrating that partial 7]2 is merely a special case of partial R 2 , just 
as 7]2 is a special case of R2 . 
9.2.2 "SMALL," "MEDIUM," AND "LARGE" f 2 VALUES. In MRC ap
plications, the natural means of expressing alternate hypotheses is in terms of 
proportions of variance in Y (the dependent variable) accounted for by the 
source under study, i.e., as an R2 , partial R2 , or semipartial R2 . These may 
then be translated into f 2 values using the formulas of the preceding section. 
Since, as we have seen throughout this book, PV constitutes a quasi-universal

9.2 THE EFFECT SIZE INDEX: f 2 413 
and fairly readily understood measure of strength of relationship or effect 
size when the dependent variable is an interval, ratio, or dichotomous scale, 
the need to think in terms of f 2 is reduced, and with it, the need to rely on 
conventional operational definitions of " small," " medium," and "large" 
values for f 2. We nevertheless offer such conventions for the frame of re
ference that they provide, and for use in power surveys and other methodo
logical investigations. We reiterate the caveat that they can represent only a 
crude guide in as diverse a colleciton of areas as fall under the rubric of 
behavioral science. 
The values for f 2 that follow are somewhat larger than strict equivalence 
with the operational definitions for the other tests in this book would dictate. 
For example, when there is only 1 ( = u) independent variable, the F test for 
R2 specializes to t 2 of the t test for r, whose ES operational definitions are 
respectively .10, .30, and .50 (Section 3.2.1), hence, for r 2 , .01, .09, and .25. 
These in turn yield f 2 values (for Case 0), respectively, of .01, .10, and .33 
(from formula 9.2.2), each smaller than the respective f 2 value given below. 
The reason for somewhat higher standards for f 2 for the operational defini
tions in MRC is the expectation that the number of IVs in typical applications 
will be several (if not many). It seems intuitively evident that, for example, 
if f 2 = .10 defines a "medium" r 2 (= .09), it is reasonable for f 2 = .15 to 
define a" medium" R2 (or partial R2) of .15 when several IVs are involved. 
SMALL EFFECT SIZE: f 2 = .02. Translated into R2 (9.2.5) or partial R2 
for Case I (9.1.8), this gives .02/(l + .02) = .0196. We thus define a small 
effect as one that accounts for 2% of the Y variance (in contrast with l % for 
r), and translate to an R = J.0196 = .14 (compared to .10 for r). This is a 
modest enough amount, just barely escaping triviality and (alas!) all too fre
quently in practice represents the true order of magnitude of the effect being 
tested. The discussion under " Small Effect Size" in Section 3.2.1 is relevant 
here: what may be a moderate theoretical ES may easily, in a "noisy" 
research, be no larger than what is defined here as small. 
MEDIUM EFFECT SIZE: f 2 = .15. In PV terms, this amounts to an R2 or 
partial R2 of .15/(1 + .15) = .13, hence R or partial R = .36 (compared to 
r = .30 for a medium ES). It may seem that 13% is a paltry amount of 
variance to define as "medium" when a set made up of several variables is 
used, but keep in mind that we are defining population values-these are not 
subject to the inflation (least squares overfitting) which requires correction for 
shrinkage of a sample R2 (Cohen & Cohen, 1983, pp. 105-107). In any case, 
if an investigator finds this criterion too small (or, for that matter, too large) 
for an area in which he is experienced, he clearly has no need for conventions 
-he should specify the R2 (or partial R2) appropriate to his substantive con
tent and type ofF test, and determine the f 2 from the relevant formula in the 
preceding material.

414 9 MULTIPLE REGRESSION AND CORRELATION ANALYSIS 
LARGE EFFECT SIZE: f2 = .35. This translates into PV = .26 for R2 
and partial R2, which in terms of correlation, gives .51 (slightly larger than 
the r = .50 defining a "large mount" of correlation). This value seems about 
right for defining a large effect in the middle of the range of fields we cover. 
It will undoubtedly be often found to be small in sociology, economics, and 
psychophysics on the one hand, and too large in personality, clinical, and so
cial psychology on the other. As always, this criterion is a compromise that 
should be rejected when it seems unsuited to the substantive content of any 
given investigation. 
9.3 POWERTABLES 
The determination of power as a function of the other parameters pro
ceeds differently in this chapter than in those preceding. Whereas for the 
other tests, the power tables were entered with the ES index and sample size, 
here the noncentrality parameter of the noncentral F distribution, A, is 
used. A is a simple function of the ES index and the numerator and denomi
nator df, respectively u and v: 
(9.3.1) A = f2 (u + v + 1). 
We have seen that f2 and the error model differ in the three cases, so each 
case has its own function of population R2 values for f and its own function 
of Nand number of IVs (u) for v. These will be made explicit as each case is 
discussed. 
The three tables in this section yield power values for the F tests on the 
proportion of Y variance accounted for by a set of u variables B (or a 
partialled set, B·A). To read out power, the tables are entered with a, A, u, 
andv. 
1. Significance Criterion, a. Tables 9.3.1 and 9.3.2 are for a = .01 and 
.OS, respectively. 
2. A, the Noncentrality Parameter. A is tabled over the most useful range 
for typical MRC applications.Power values are provided at the following 15 
A values: 2 (2) 20 (4) 40. Since A is a continuous function, interpolation will 
generally be necessary. Linear interpolation is quite adequate for virtually 
all purposes, and, because of the intervals tabled, can frequently be done by 
mental arithmetic. (For interpolation when A < 2, note that at A = 0, for all 
values ofu, power= a.) 
3. Degrees of Freedom of the Numerator of the F Ratio, u. This is also 
the number of variables in the set B which represents the source of variance 
under study. Each table provides entries for the following 23 values of u: 1 
(1) 15, 18, 20, 24, 30, 40, 48, 60, 120. (The larger values are rarely used in

9.3 POWER TABLES 415 
MRC.) When necessary, linear interpolation will yield good approxima
tions. 
4. Degrees of Freedom of the Denominator of the F Ratio, v. For each 
value of u, power entries for the following four values of v are provided: 20, 
60, 120, and oo. Interpolation between v values should be linear in the recip
rocals ofv, specifically in 1/20, 1/60, 1/120, and 0, respectively. 
In a typical problem, power is to be found for a given A for a given v, 
where v falls between vL and Yu, the lower and upper values tabled in 9.3.1 
and 9.3.2, e.g., vL = 60, vu = 120. The power values Power Land Power u 
are obtained for A at vL and at Vu by linear interpolation. Then, to obtain 
power for the given v, substitute in 
) 1/vL- 1/v (9.3.2 Power = PowerL + 11 11 (Poweru - PowerL). VL- Vu 
Note that for Vu = oo, llvu = 0, so that for v > 120, the denominator 
of (9.3.2) = 1/120 - 0 = .0833. 
As throughout this manual, the values in the table are power times 100, 
the percent of significance tests performed on random samples (under the 
conditions specified for a, u, v, and A) which will yield a value of F that re
sults in rejecting the null hypothesis. They are rounded to the nearest unit 
and are accurate to within one unit as tabled. 
9.3.1 CASE 0: TEST OF R2• The simplest case is one in which a set B, 
made up of a number (u) of independent variables, is correlated with a de
pendent variable Y, and R;,.8 , the PV of Y accounted for by the set B, is de
termined. The null hypothesis is simply that the population R2v.a is zero. 
Specializing the general F test of formula (9 .1.2) for Case 0, PV s is the sam
ple R;_.8 , PVE = 1 - R;_.8 , and N = u + v + 1. 
For the power analysis, only the alternate-hypothetical population R2v.a 
is required, since f2 = R;,.8 /(1 - R;..8 ), as given in (9.2.2). (Alternatively, a 
conventional f2 value may be used.) Thus, formula (9 .3 .1) becomes for Case 0 
~ = R~.~ N n. I R X • - Y·B (9.3.3) 
Since in the MRC system virtually any information can be represented as 
a set of IVs, the MRC Case 0 test is a very general test which, in addition to 
its conventional application with multiple quantitative IVs, subsumes a great 
variety of other test procedures as special cases. Some examples: 
1. The u variables of set B may represent group membership in u + 1 = 
k groups, so the one-way analysis of variance F test for equal (Chapter 8, 
Case 0) or unequal (Chapter 8, Case 1) sample sizes are special cases. As

Table 9.3.1 ~ 
.... 
Power of the F Test as a Function of ~. u, and v 01 
a= .01 
>. 
u v 2 4 6 8 10 12 14 16 18 20 24 28 32 36 40 
1 20 10 23 37 51 63 73 80 86 90 94 97 99 
60 12 26 42 57 69 79 86 91 94 96 99 * 
120 12 27 44 58 71 80 87 92 95 97 99 ID 
00 12 28 45 60 72 81 88 92 95 97 99 * 
3: 
2 20 06 15 26 37 48 58 67 75 81 86 93 96 98 99 * c: t"" 
60 08 18 30 45 57 68 76 83 88 92 97 99 99 * -1 
-120 08 19 33 47 59 70 78 85 90 93 97 99 * ., 
t"" 
00 08 20 35 49 61 72 80 87 91 94 98 99 * trl 
~ 
3 20 05 11 20 29 39 48 57 65 72 78 87 93 96 98 99 trl 
0 
60 06 14 25 37 49 60 69 77 83 88 94 97 99 * ~ 
trl 
120 06 15 27 39 51 62 72 79 85 90 95 98 99 * Cll Cll 
00 07 16 29 42 54 65 74 82 87 91 96 98 * 0 z 
4 20 04 09 16 23 32 41 49 57 64 71 81 89 93 96 98 > 
60 05 12 21 31 42 53 62 71 78 83 91 96 98 99 * z 0 
120 05 13 23 34 45 58 66 74 81 86 93 97 98 * 
8 00 06 14 25 37 49 60 69 77 84 89 95 98 99 * ~ 
5 20 03 07 13 20 27 35 43 50 58 64 76 84 90 93 96 ~ 
60 04 10 18 28 37 48 57 66 73 79 88 94 97 98 99 E 120 04 11 20 30 41 51 61 70 77 83 91 95 98 99 * 0 
00 05 12 22 33 44 55 65 74 80 86 93 97 99 99 * z 
37 70 79 95 > 6 20 03 06 11 17 23 30 45 52 58 86 91 z 
60 04 09 16 24 34 43 52 61 69 75 85 92 96 98 99 > t"" 
120 04 10 17 27 37 47 57 66 73 79 89 94 97 99 * -< Cll 
05 11 19 30 41 51 61 70 77 83 91 96 98 99 * -00 Cll

7 20 03 05 09 15 20 26 33 40 46 53 65 74 82 88 92 ~ 60 04 08 14 22 30 39 48 57 64 71 82 90 94 97 99 IN 
120 04 09 16 24 34 43 53 62 69 76 86 93 96 96 99 
04 10 18 27 37 46 58 67 74 81 90 95 98 99 * 
~ 
CD 0 
8 20 02 05 08 13 18 23 29 36 42 48 60 70 78 84 89 ~ 
60 03 07 13 20 27 36 44 53 61 67 79 87 93 96 98 
)Ill 
120 03 08 14 22 31 40 49 58 66 73 84 91 95 98 99 ;;! 
04 09 16 25 35 45 55 64 72 78 88 94 97 99 99 = CD r-' 
ttl 
9 20 02 04 07 11 16 21 26 32 38 44 55 65 74 81 86 
Cll 
60 03 06 11 18 25 33 41 49 57 64 76 85 91 95 97 
120 03 07 13 20 29 37 46 55 63 70 81 89 94 97 98 
CD 04 08 15 23 33 42 52 61 69 76 86 93 96 98 99 
10 20 02 04 06 10 14 19 24 29 34 40 51 61 70 77 83 
60 02 06 10 16 23 30 38 46 54 61 73 83 89 94 96 
120 02 07 12 19 27 35 44 52 60 67 79 87 93 96 98 
CD 03 08 14 22 31 40 49 58 66 74 84 91 96 98 99 
11 20 02 04 07 10 13 17 22 26 31 37 47 57 86 74 80 
60 03 05 10 15 21 29 36 44 51 58 71 80 87 92 95 
120 03 06 11 17 25 33 41 50 58 65 77 86 92 95 97 
CD 03 07 13 20 29 38 47 56 64 71 83 90 95 97 99 
12 20 02 03 05 08 12 15 20 24 29 34 44 53 62 70 77 
60 02 05 09 14 20 26 33 41 48 55 68 78 85 91 94 
120 02 06 11 17 24 31 38 47 55 62 75 84 90 95 97 
CD 03 07 12 19 27 36 45 54 62 69 81 89 94 97 99 
13 20 02 04 06 08 11 14 18 22 26 31 40 50 59 67 74 
60 02 05 08 13 18 25 32 39 46 52 65 76 84 89 93 
120 02 05 10 15 22 29 37 45 53 60 72 82 89 93 96 
CD 03 06 11 18 26 35 44 52 60 68 80 88 93 96 98 
.. 
(Continued) .... .....

... .... 
Table 9.3.1 (Continued) 00 
). 
u v 2 4 6 8 10 12 14 16 18 20 24 28 32 36 40 
14 20 02 04 05 08 10 13 17 20 24 29 38 47 55 63 70 
60 02 05 08 12 17 23 30 36 43 50 62 73 82 88 92 
120 02 05 09 14 21 28 35 43 50 58 70 80 88 92 96 
00 03 06 11 17 25 33 42 50 59 66 78 87 92 96 98 ID 
15 20 02 03 05 07 09 12 15 19 23 27 35 44 52 60 67 :: 
60 02 04 07 11 16 22 28 34 41 47 60 71 80 86 91 c:: r 
120 02 05 09 13 19 26 33 41 48 55 68 78 86 90 95 -l 
00 02 06 10 16 24 32 40 49 57 64 77 86 92 95 98 :a r ttl 
18 20 02 03 04 06 08 10 13 15 18 22 29 36 44 51 59 ~ 
60 02 04 06 10 14 18 23 29 35 41 53 64 74 81 87 ttl 
0 
120 02 04 07 11 17 22 29 36 43 49 62 73 82 88 93 ~ 
00 02 05 09 14 21 28 36 44 52 59 72 82 89 94 96 Cl.l 
Cl.l 
20 20 02 03 04 05 07 09 11 14 16 19 25 32 39 46 53 0 z 
60 02 04 06 09 12 16 21 26 32 37 49 60 70 78 84 > 
120 02 04 07 10 15 20 26 32 39 46 59 70 79 86 91 z 
0 
00 02 05 08 13 19 26 33 41 49 56 69 80 87 92 96 (') 
0 
24 20 02 03 04 05 06 07 09 11 13 15 20 26 32 38 44 ~ 
~ 
60 02 03 05 07 10 14 17 22 26 31 42 52 62 71 78 ttl r 
120 02 03 06 09 13 17 22 28 34 40 52 63 73 81 87 ~ 00 02 04 07 12 17 23 29 37 44 51 64 75 84 90 94 0 
30 20 02 02 03 04 05 06 07 08 10 12 15 19 24 29 34 z 
> 60 02 03 04 06 08 11 14 17 21 25 34 43 52 61 69 z 
120 02 03 05 07 10 14 18 22 27 33 44 55 65 73 80 > r 
00 02 04 06 10 14 19 25 31 37 44 57 69 79 86 91 -< Cl.l 
(ii

40 20 02 02 03 03 04 05 05 06 
60 02 02 03 05 06 08 10 12 
120 02 03 04 06 08 10 13 17 
00 02 03 05 08 11 15 20 25 
48 20 02 02 02 03 03 04 04 05 
60 02 02 03 04 05 06 08 10 
120 02 02 03 04 06 08 11 14 
00 02 03 05 07 10 13 17 21 
60 20 01 02 02 03 03 03 04 04 
60 01 02 03 03 04 05 06 08 
120 01 02 03 04 05 07 08 11 
00 01 02 04 06 08 11 14 18 
120 20 01 02 02 02 02 02 02 03 
60 01 02 02 02 02 03 03 04 
120 01 02 02 02 03 04 04 05 
00 01 02 03 04 05 06 08 10 
*Power values here and to the right are > .995. 
07 08 11 13 
15 18 24 32 
20 24 33 41 
31 37 49 60 
06 07 08 11 
12 14 19 25 
17 20 28 36 
26 32 43 54 
05 05 07 08 
09 11 14 19 
13 15 21 28 
22 27 37 47 
03 03 03 04 
04 05 06 08 
06 07 09 12 
12 15 20 27 
16 20 
39 47 
52 61 
71 79 
13 15 
32 39 
45 53 
65 74 
10 11 
24 29 
35 43 
58 67 
04 05 
09 11 
15 18 
35 43 
23 
55 
70 
86 
18 
45 
62 
81 
13 
35 
51 
75 
06 
13 
22 
51 
\0 
w 
"C 
0 
~ tn 
:;1::1 
;! 
t:l:l 
t""' tn Cll 
~ 
.... 
\0

Table 9.3.2 
~ Power of the F Test as a Function of A, u, and v 
a= .05 
A 
u v 2 4 6 8 10 12 14 16 18 20 24 28 32 36 40 
1 20 27 48 64 77 85 91 95 97 98 99 
60 29 50 67 79 88 92 96 98 99 99 
120 29 51 68 60 88 93 96 98 99 99 \0 
00 29 52 69 81 89 93 96 98 99 99 * 
~ 
* 2 20 20 36 52 65 75 83 88 92 95 97 99 c:: 
60 22 40 56 69 79 87 91 95 97 98 * ~ 
120 22 41 57 71 80 87 92 95 97 98 * ::a 
t"" 
00 23 42 58 72 82 88 93 96 97 99 * m 
:;1::1 
3 20 17 30 44 56 67 75 82 87 91 94 97 99 * m 0 
60 19 34 49 62 73 81 87 92 95 97 98 * :;1::1 
120 19 35 50 64 75 83 89 93 95 97 99. * m 
Cll Cll 
00 19 36 52 65 76 84 90 93 96 98 99 * 0 
4 20 15 26 38 49 60 69 76 83 87 91 95 98 z 99 * > 60 17 30 44 57 68 77 83 89 92 95 98 99 * z 0 120 17 31 46 58 70 78 85 90 93 96 98 99 * 
8 00 17 32 47 60 72 80 87 91 94 96 99 * :;1::1 
5 20 13 23 34 44 54 63 71 78 83 87 93 96 98 99 . :;1::1 
m 
60 15 27 40 52 63 72 80 86 90 93 97 99 * 
t"" 
120 16 29 41 54 65 75 82 87 91 94 98 99 * ~ 
0 00 16 29 43 56 68 77 84 89 93 95 98 99 * z 
6 20 12 21 30 40 50 59 66 73 79 84 91 95 97 99 . > z 
60 14 25 37 48 59 68 76 83 87 91 96 98 99 . > t"" 
120 14 27 39 50 62 71 79 85 89 93 97 99 99 . -< Cll 
00 15 27 40 53 64 74 81 87 91 94 97 99 . -Cll

7 20 11 19 28 37 46 54 62 69 75 80 88 93 96 98 99 ~ 
60 17 24 35 45 56 65 73 80 85 89 94 97 99 99 . I.H 
120 13 25 37 47 59 68 76 82 87 91 96 98 99 . 
'1:1 
CD 14 25 38 50 61 71 79 85 89 93 97 99 99 . 0 
8 20 10 18 26 34 42 50 58 65 71 76 85 91 94 97 98 ~ 
:11:1 
60 12 23 33 43 52 62 70 77 83 87 93 97 98 99 . '"'I 
120 12 24 35 45 55 65 73 80 85 89 95 98 99 . > til 
CD 13 24 36 48 59 68 77 83 88 92 96 99 99 . t"" m 
til 
9 20 10 17 24 32 39 47 54 61 68 73 82 88 93 96 97 
60 11 21 31 41 50 58 67 74 80 85 92 96 98 99 
120 11 22 33 44 53 62 71 78 83 88 94 97 99 
CD 13 23 34 45 56 66 74 81 86 90 95 98 99 
10 20 09 16 23 30 37 44 51 58 64 70 79 86 91 94 96 
60 10 20 30 39 48 56 65 72 78 83 90 95 97 99 99 
120 11 21 31 42 51 60 69 75 81 86 93 96 98 99 
CD 12 21 32 43 54 64 72 79 85 89 94 98 99 
11 20 09 15 21 27 34 41 48 55 61 67 76 84 89 93 96 
60 11 18 27 36 45 54 62 70 76 81 89 94 97 98 99 
120 11 19 29 39 49 58 67 74 80 85 91 96 98 99 
CD 12 21 31 42 52 62 70 78 83 89 94 97 99 99 
12 20 08 14 20 27 33 39 45 52 58 64 74 81 87 91 94 
60 09 18 28 36 44 52 59 67 73 79 87 93 96 98 99 
120 10 20 30 40 48 56 63 72 78 83 90 95 97 99 99 
CD 11 20 30 40 50 60 69 76 82 87 93 97 98 99 
13 20 09 13 19 24 30 37 43 49 55 61 71 79 85 90 93 
60 10 16 24 33 41 50 58 65 71 77 86 92 95 97 99 
120 10 18 26 36 45 54 62 70 76 81 89 94 97 98 99 
CD 11 19 29 40 50 59 67 75 81 85 92 96 98 99 
~ 
(Continued) 
N 
'""

Table 9.3.2 (Continued) t w 
).. 
u v 2 4 6 8 10 12 14 16 18 20 24 28 32 36 40 
14 20 09 13 18 23 29 35 41 47 52 58 68 76 83 88 92 
60 10 16 23 31 40 48 56 63 69 75 84 90 94 97 98 
120 10 17 25 34 43 52 61 68 74 80 88 93 97 98 99 
00 11 19 28 38 48 58 65 73 79 84 91 96 98 99 . 
\C) 
15 20 08 12 17 22 27 33 39 44 50 55 65 74 81 86 90 =:: 60 09 15 22 30 38 46 54 61 67 73 83 89 94 96 98 c: 
120 10 16 24 33 42 51 59 66 73 78 87 92 96 98 99 ~ 
10 18 27 37 47 56 64 72 78 83 91 95 97 99 99 -00 ., 
t"" 
18 20 08 11 15 19 24 29 34 39 44 49 58 67 74 80 85 1:!1 ,., 
60 09 14 20 27 34 41 48 55 62 68 78 85 91 94 97 1:!1 
120 09 15 22 30 38 46 54 61 68 74 83 90 94 97 98 0 
~ 00 10 17 25 34 43 52 60 68 76 80 88 93 97 98 99 Cl) 
Cl) 
20 20 08 11 14 18 22 26 31 38 40 45 54 63 70 77 82 0 
60 08 13 19 25 31 38 45 52 58 64 75 83 89 93 96 z > 120 09 14 21 28 36 43 51 58 65 71 81 88 93 96 98 z 
09 16 24 32 41 50 58 65 72 78 87 92 96 98 99 1::1 00 
8 24 20 07 10 13 16 19 23 27 31 35 39 47 55 62 69 75 ,., 
60 08 12 17 22 28 34 40 46 52 58 69 78 84 89 93 ~ 
120 08 13 19 25 32 39 46 53 60 66 76 84 90 94 96 
~ 00 09 15 21 29 37 46 54 61 68 74 83 90 94 97 98 
0 
30 20 07 09 11 14 16 19 22 25 29 32 39 45 53 59 65 z 
60 08 11 15 19 24 29 34 40 45 51 61 70 78 84 89 > 
120 08 12 16 22 28 34 40 46 53 59 69 78 85 90 94 ~ t"" 
00 08 13 19 26 33 41 48 56 62 69 79 87 92 95 97 -< Cl) 
-Cl)

\0 
iN 
"1:1 
0 
~ 
)Ill 
~ 40 20 07 08 10 11 13 15 18 20 22 25 30 35 41 47 52 = t""' 
60 07 10 12 16 19 23 27 32 36 41 50 59 67 74 80 ~ 120 07 10 14 18 23 28 33 38 44 49 60 69 77 83 88 
00 08 12 17 22 29 35 42 49 55 61 72 81 87 92 95 
48 20 07 08 09 10 12 14 15 17 19 21 25 30 35 39 44 
60 07 09 11 14 17 20 24 28 31 35 44 52 59 67 73 
120 07 10 13 16 20 24 29 34 39 44 54 63 71 78 83 
00 08 11 15 21 26 32 38 45 51 57 68 76 84 89 93 
60 20 07 08 09 10 12 13 14 16 18 19 23 26 30 34 38 
60 07 08 10 12 15 17 20 23 26 29 36 43 50 57 63 
120 07 09 11 14 17 21 25 28 33 37 46 54 62 70 76 
00 07 10 14 18 23 28 34 39 45 51 62 71 79 85 90 
120 20 06 07 08 08 09 10 10 11 12 12 14 15 17 19 20 
60 06 07 08 09 10 11 12 13 15 16 19 23 26 30 34 
120 06 07 08 10 11 13 15 17 19 21 26 31 36 41 47 
00 06 08 11 13 16 19 23 24 31 35 43 52 60 68 74 
• Power values here and to the right are > .995. 
e

424 9 MULTIPLE REGRESSION AND CORRELATION ANALYSIS 
already noted, the 712 of Chapter 8 equals the R~. 8 when group membership 
has been coded as IVs, by any of several methods, to yield set B (Cohen & 
Cohen, 1983, Chapter 5). The MRC approach will produce exactly the same 
power-analytic results since it is not a different method, but rather a general
ization. See examples 9.3-9.5 for a demonstration of this point. 
2. When Y is related to some quantitative variable W, several methods 
are available for representing W in such a way as to allow for possible 
nonlinearity of the relationship. Among these are methods that represent W 
as a set of variables (Cohen & Cohen, 1983, Chapter 6). The method of 
"power polynomials," for example, may represent the construct W as the set 
of IVs: X, X2, and X3• These 3 (= u) variables, then, comprise set B, and 
R~.a is the proportion of Y variance accounted for by the construct W, not 
constrained by the presumption that the relationship is straight-line ("lin
ear"). See example 9.2. 
In Case 0 applications, the power of the F test is determined by entering 
the table for the given a significance criterion at the block u for the number 
of variables in set B, in the row v for the denominator df and with). as com
puted from (9.3.3), linearly interpolating, as necessary. 
Illustrative Examples 
9.1 Consider a conventional application of MRC, in which a personnel 
psychologist seeks to determine the efficacy of the prediction of sales success 
in a sample of 95 ( = N) applicants for sales positions using as IVs age, edu
cation, amount of prior sales experience, and scores on a verbal aptitude test 
and extraversion questionnaire. These 5 ( = u) variables comprise set B. 
What is the power of the F test at a = .05 if the population R~. 8 is .10? 
When R~.a = .10, 12 = .10/(1 - .10) = .1111. For N =95 and u = 5, 
the error df, v = (N - u - 1 = 95 - 5 - 1 =) 89. Thus, from (9.3.1) or 
(9.3.3), A= .1111 X 95 = 10.6. 
The specification summary thus is 
a= .05, u = 5, v = 89, A= 10.6. 
Entering Table 9.3.2 (for a = .05) at block u = 5 for v = 60, power at A = 
10 is .62 and at). = 12 is . 72. Linear interpolation finds the power at v = 60 
for). = 10.6 to be .66. Similarly, linear interpolation at v = 120 between A 
= 10 (.65) and). = 12 (. 75) finds power for A = 10.6 to be .68. Finally, using 
equation (9.3.2) for inverse linear interpolation of our v = 89 between .66 
(for v = 60) and .68 (for v = 120) gives: 
. 66 + 1160- 1189 
1160- 11120 (.68 - .66) = .67 .

9.3 POWER TABLES 425 
As is frequently the case, we could just as well have done this double interpo
lation by eye and estimated the interpolated power value within .01 of the 
computed value. Such "guestimated" interpolated power values are usually 
of quite sufficient accuracy. Thus, if these five IVs together account for lODJo 
of the variance in sales success in the population, the odds are only two to 
one that a sample of 95 cases will yield a sample R2 that is significant at a = 
.05. 
9.2 A sociologist is investigating the correlates of scores on a scale of 
attitude toward socialized medicine (ASM) in a sample of 90 adult males 
ranging in age from 25 to 75. One such correlate is age. He assumes a me
dium ES, f2 = .15, i.e., he expects that age accounts for some .15/(1 + 
.15) = 13 OJo of the ASM ( = Y) variance in the population sampled, although 
not necessarily linearly. To provide for the possibility of a curvilinear rela
tionship, he generates a polynomial in the first three powers of age (Cohen & 
Cohen, 1983, pp. 224-232), i.e., he represents the construct age as a set of 
variables made up of age (X), age-squared (X2), and age-cubed (X3) and then 
performs an MRC analysis, using these 3 ( = u) IVs as the set B. Since many 
other correlates of ASM are to be studied, in the interests of minimizing the 
rate of spurious rejections of the null hypotheses "investigation wise" (Cohen 
& Cohen, 1983, pp. 166-176), a = .01 is to be used throughout. The param
eters are now completely specified: formula (9.3.2) gives v = 90 - 3 - 1 = 
86,andformula(9.3.1)or(9.3.3)gives). = .15(90) = 13.5. Thus, 
a= .01 u = 3, v = 86, ). = 13.5. 
In block u = 3 of Table 9.3.1 (for a = .01), linear interpolation between 
A = 12 and 14 for v = 60 (.60 and .69) gives .68 and for v = 120 (.62 and. 72) 
gives .70, so interpolation via (9.3.2) between .68 and .70 (or inspection) 
gives power = .69. 
9.3 A laboratory experiment in social psychology is performed in 
which subjects are observed in the presence of 1, 2, 3, or 4 ( = p) peers and 
some quantitative response variable (Y) is noted. A total of N = 90 subjects 
are run in each of the four experimental conditions (note, incidentally, that 
the sample ns cannot be equal). These data may be analyzed by the analysis 
of variance, but also by MRC. Set B may carry the information about the ex
perimental condition in any one of several ways, e.g., by power polynomials 
as in the preceding example (p, p2, p3), or by orthogonal polynomial coding 
into three variables, etc. (Cohen & Cohen, 1983, Chapter 6).With u = 3, 
however represented, the same R~.a and therefore f2 will result. For u = 3, a 
= .01, and selecting f2 = .15 as in example 9.2, the specifications are all the 
same (since v = 90 - 3 - 1 = 86 again, and A = .15[90) = 13.5), so neces
sarily, the same power of .69 is found.

426 9 MULTIPLE REGRESSION AND CORRELATION ANALYSIS 
The primary point of this example is to underscore the fact that the MRC 
system may be applied to the data arising from manipulative experiments as 
readily as to those arising from nonexperimental surveys as in the preceding 
example, in contradiction to the longstanding association of MRC with the 
latter in the culture of the behavioral and biological sciences. 
9.4 This example is offered to demonstrate explicitly the fact that Case 
0 MRC applications subsume, as a special case, the one-way analysis of vari
ance, and therefore yield the same results. Example 8.4 in the preceding 
chapter described a research on the differential effectiveness of 12 ( = k) psy
chiatric hospitals, a phase of which involved a comparison between the 
means of the psychiatric nurses in the hospitals on an attitude scale of Social 
Restrictiveness. The total N = 326, a = .OS, and f was posited as .2S; the 
data were there analyzed as a one-way analysis of variance. 
These data could just as well be analyzed by MRC. Using any of the sim
ple coding techniques for representing group membership (i.e., a nominal 
scale) described in Cohen & Cohen (1983, ChapterS), one would create a set 
(B) of k - 1 = 11 = u artificial variates on which the 326 nurses would be 
"scored." An MRC could then be performed with Y the Social Restrictive
ness score and the 11 variables carrying the information of the hospital from 
which each score came as a set of IVs, and R2 v.a determined and F-tested. 
No special analytic attention need be paid to the inequality of sample sizes 
from hospital to hospital. 
The f used as an ES in the analysis of variance was defined as the stand
ard deviation of standardized means. This again is a special case off as inter
preted in the MRC context. In the context of the analysis of variance, it 
yields 712 as a PV measure, given in formula (8.2.19), by finding 12/(1 + 12). 
But, as we have seen, this too is the formula for R2 as a function of I in Case 
0, given in (9.2.5). Positing f = .25 in example 8.4 is equivalent to positing 712 
= R~. 8 = .252/(1 + .252) + .0588, not quite 60Jo of the attitude score vari
ance accounted for by hospitals. 
Since t = .2S, t2 = .062S. N = 326 and the error df from (9.3.2) is v = 
326 - 11 - 1 = 314. Thus, (9.3.1) gives>.. = .062S(326) = 20.4. The speci
fication summary for the F test of R~. 8 is 
a= .OS, u = 11, v = 314, )., = 20.4. 
Table 9.3.2 (for a = .OS) gives in block u = 11 for v = 120 power = .8S 
and .91 for>.. = 20 and 24, respectively; linear interpolation gives power 
for>.. = 20.4 to be .86. Similarly, at v = oo,linear interpolation between .89 
and .94 gives power = .90. Finally, inverse linear interpolation for v = 314 
between .86 and .90 via Equation (9.3.2) gives power = .88. The power 
found for these specifications in example 8.4 was .87.

9.3 POWER TABLES 427 
In practice, errors in the approximation of noncentral F (Section 10.8.2), 
rounding, and interpolation may lead to discrepancies between the two pro
cedures of one or two units, but they are theoretically identical. 
9.5 As further illustration of the point, we do as a Case 0 MRC power 
analysis example 8.1 of the preceding chapter: an educational experiment in 
which k = 4 teaching methods are each applied to n = 20 randomly assigned 
pupils (so total N = 80) and their means on a criterion achievement test are 
compared at a = .05. By the route described there, f = .28 is posited. 
For an MRC analysis, teaching methods are represented as a nominal 
scale by means of a set (B) of u = k - 1 = 3 IVs. Since t2 = .282 = .0784, 
error df (Case 0) v = 80 - 3 - 1 = 76 and N = 80, the A value from (9.3.1) 
or (9.3.3) is .0784(80) = 6.3. The specification summary: 
a= .05, u = 3, v = 76, A= 6.3. 
Linear interpolation in Table 9.3.2 (for a = .05) in block u = 3 in line v 
= 60 for A = 6.3 between A = 6 and 8 (power = .49 and .62, respectively) 
gives power = .51 and in line v = 120 (power = .50 and .64, respectively) 
gives power = .52: inverse interpolation for v = 76 between .51 and .52 via 
(9.3.2) gives power = .51. Chapter 8 gave power = .53, the discrepancy be
ing due to approximation/rounding/interpolation. 
Note that in this and the two preceding examples, the actual analysis em
ployed may be the analysis of variance; because of their equivalence, the 
MRC power analysis may nevertheless be applied, and will give the correct 
power for the analysis of variance. 
9.6 As another example of the generality of the MRC system of data 
analysis, reconsider the significance test of a simple product moment r be
tween two variables X andY. It may be treated as the special case of a Case 0 
MRC, where set B contains only one IV, X, hence R~. 8 = ~.and u = 1. 
Chapter 3 was devoted to the test of r, and example 3.1 concerned are
search study in personality psychology in which, for N = 50 subjects, scores 
on an extraversion questionnaire and a neurophysiological measure were ob
tained and correlated. The test was a nondirectional t test performed at a2 = 
.05, where the alternate hypothesis was specified as r = .30. The power of 
the test for these specifications was found to be .57. 
Analyzed as a Case 0 MRC test, we note first that F tests are naturally 
nondirectional so the a2 = a = .05. Substituting~ for R~.a in (9.2.2) gives 
(9.3.4) 2 ~ 
f=t="7·

428 9 MULTIPLE REGRESSION AND CORRELATION ANALYSIS 
so t2 = .30Z/(1 - .302) = .09/.91 = .0989. Since u = 1 and N = 50, the er
ror df v = 50 - 1 - I = 48, and A = .0989(50) = 4.9. Thus, the specifica
tions to test H0: r = 0 by Case 0 of MRC are: 
a= .05, u = 1, v = 48 A= 4.9. 
Table 9.3.2 (for a = .05) for u = 1 in row v = 20 gives power of .48 and 
.64 for A = 4 and 6, respectively. Linear interpolation yields power = .55 at 
A = 4.9; similarly, in row v = 60, linear interpolation between .50 and .67 
gives power = .58 at A= 4.9. Inverse linear interpolation (9.3.2) for v = 
48 between .55 at v = 20 and .58 at v = 60 yields power for A = 4.9, u = I, 
and v = 48 equal to .58. (The power value found in example 3.1, analyzed by 
the method of Chapter 3, was .57.) 
9.7 As yet another example of the generality of MRC, return to Chap
ter 2, where the t test for two means was presented. It was shown there that 
the point biserial r between group membership and Y could be written as a 
function of d, the standardized difference between the two means (Section 
2.2.2). Point biserial r is a special case of r and thus also a special case of 
R2 v.a where set B contains a single (dichotomous) IV, sou = I. (An alterna
tive route to the same point proceeds from specializing the one-way analysis 
of variance of the k groups fork = 2, utilizing the relationship between f and 
d, and then invoking point biserial r = 712 = R2v.a·) One can then find the 
point biserial r from d by formula (2.2. 7), and then t2 from formula (9.3.4); 
or, with some algebraic manipulation, one can find t2 for the two-group case 
directly by 
(9.3.5) 
where p is the proportion of the total N in either of the two samples, and q = 
I - p. For sample of the same size, p = q = .5, so (9.3.5) simplifies further 
to 
(9.3.6) 
To illustrate the MRC Case 0 approach to the test of the difference be
tween two independent means, return to example 2.3, where two samples of 
cases in a psychological service center have been treated by a standard (A) 
and innovative (B) psychotherapeutic technique. The t test is performed for 
d = .6, and nA = 90, n8 = 60. We will redo the second version of 2.3, where 
a2 = .05. N = 150, p = 90/150 = .60, q = 1 - .60, = .40. Formula (9.3.5)

9.3 POWER TABLES 429 
then gives f2 = .60(.40)(.6 2) = .0864. With u = 1, the (Case 0) v = 150 - 1 
- 1 = 148. The value on. is thus .0864(150) = 13.0. In summary, 
a = .05, u = 1, v = 148, A= 13.0. 
Table 9.3.2 (for a = .05) gives in block u = 1 for both v = 120 and v = 
oo, power= .93 at A = 12 and .96 at A = 14, and, rounding down, linear in
terpolation for A = 13 gives power = .94. 
This example was used in Chapter 2 to illustrate that chapter's Case 1-
two independent samples of unequal size. Actually all the cases in Chapter 2 
may be analyzed by MRC methods; the one outlined above will apply to 
Cases 0 and 2 in Chapter 2 as well. 
Note that it does not matter whether the data analyst actually performs 
the usual t test in the usual way. Being equivalent, the power analysis as Case 
0 MRC correctly gives the power of the t test. 
9.3.2 CASE 1: TEST OF R~·A,B - R~·A• MODEL 1 ERROR. The source 
of Y variance under test is the proportion accounted by set 8 (comprised of u 
IVs) over and above what is accounted for by set A (comprised of w vari
ables). H0 states that its population value is zero. Recall that this quantity, 
computed as R~·A,a - R~·A• may be symbolized as R~·<B·Al• the squared 
semipartial (or part) multiple correlation, and may be thought of as the pro
portion of theY variance accounted for by B·A, or uniquely by 8 relative to 
A. It constitutes a generalization of the methods used to control statistically 
for ("hold constant," "partial out") a source of Y variance (set A) whose op
eration is undesirable for substantive reasons. When used for this purpose, a 
causal model is implied in which whatever causality exists runs from set A to 
set 8 and not vice versa (Cohen & Cohen, 1983, pp. 423-425). One reason 
for its use then is to remove set A's Y variance to void its spurious attribution 
to set B, or its attenuation of theY, 8 relationship. A quite distinct and im
portant second reason for its use is to reduce the proportion of Y variance 
which makes up the error term by removing from it the variance that can be 
accounted for by set A, thus resulting in an increase in the power of the sta
tistical test. Special cases of this statistical control procedure include simple 
partial correlation with one or more variables partialled and the analysis of 
covariance. 
In Case 1, the error variance has had excluded from it not only the Y vari
ance accounted for by set 8, but also whatever additional variance set A ac
counts for, i.e., it is 1 - R~·A,B• which (to distinguish it from Case 2) is des
ignated as Model I error. Since set 8 contains u variables and set A contains 
w variables, R~·A,a is based on u + w variables, and the Model I error df is 
(9.3.7) v=N-u-w-1.

430 9 MULTIPLE REGRESSION AND CORRELATION ANALYSIS 
Case 1 power analysis proceeds by positing R~·A• R2v.A,a• and their dif
ference, which is the quantity under test. Formula (9.2.3) divides this quan
tity by the Model I error to give 12 for Case 1. Alternatively, 12 can be found 
as a function of R~a-A from formula (9.2.7). Multiplying 12 by u + v + I 
gives A (Eq. 9.3.1); thus 
(9.3.8) 
A= 
R2 - R2 Y•A.B 2 Y·A X (U + V + 1), 
I X Rv.A.a 
or, as a function of the squared multiple partial correlation, 
(9.3.9) R~a-A A = 1 R2 X (u + v + 1). - YB·A 
The table for the a specified (9.3.1 or 9.3.2) is entered in the block u and 
power is found by linear interpolation of A between the columns and inverse 
interpolation of v between the rows using (9.3.2), exactly as in Case 0. 
CASE 1-1. A frequently occurring special case of Case I is the test of 
the null hypothesis that a given single IV makes no unique contribution to 
the population R2, i.e., accounts for no Y variance that is not accounted for 
by the remaining IVs, which comprise set A. Case 1 is then specialized for a 
set B containing only 1 ( = u) IV. 
If we call this variable X, then the numerator for 12 of formula (9.2.3) 
specializes to the squared semipartial (or part) correlation of Y with X•A, 
rv.(X•A)• the increase in R2 that occurs when X is added to the other variables. 
The alternate formula (9.2. 7) for 12 gives it now as a function of the squared 
partial correlation rvx.A· Since it is conceptually and computationally conve
nient to work with such PV measures, it is important to note that the results 
of the significance test using F for the PV are identical with the t test per
formed on the raw score (Bvx.Al or standardized (f3vx.Al partial regression 
coefficient for X, which is the significance test value usually reported in com
puter output. Since the tests of all these alternative ways of expressing Xs 
unique contribution to Y are equivalent, the power analysis of the test of the 
PV for X by means of the specialization of formulas (9.2.3) or (9.2. 7) is at 
the same time a power analysis of the test of X's partial regression coeffi
cient. The latter null hypothesis is that the population's Bvx-A (or f3vx.Al = 
0, i.e., that X makes no contribution to the multiple regression equation that 
estimates Y. 
Illustrative Examples 
9.8 As part of the sociological investigation of correlates of attitudes 
toward socialized medicine (ASM) described in example 9.2, the effect of ed-

9.3 POWER TABLES 431 
ucation (set B) on ASM ( = Y) is also under scrutiny in the sample of 90 adult 
males. It seems clear, however, that since there has been a progressive in
crease in the educational level over the last half century, on the average, 
older subjects have had less education (i.e., age and education are corre
lated), and some of the observed relationship of education to ASM may be 
due to this contaminating effect of age. (Note that the causal direction is 
from age to education, not vice versa.) It would then be desirable to partial 
out the effect of age, i.e., to remove from the ASM variance that portion of 
it for which age can account, so as to hold age constant statistically in relat
ing ASM to education. Age is thus here designated as set A, the set to be 
partialled, and the source of variance of focal interest is B·A. Since error 
variance will be I - R~ ·A,B• we have the conditions of Case I. 
Age as set A is defined and has the same parameters as in example 9.2 
(where it was set B): for the reasons given there, it is represented by three 
variables as a power polynomial, hence it has (w = ) 3 df, and its f2 is .15, so 
R~.A = .13 from (9.2.5). Assume that the sociologist anticipates the possi
bility of curvilinearity in the relationships of years of education and consid
ers it adequate to represent education as two polynomial terms in set B (edu
cation and education-squared), so u = 2. 
To set a value for the Case 1 f2 for B·A, the sociologist may proceed in 
any of the following ways: 
1. By positing the increase in R2 when set B is added to set A, explicitly as 
the semipartial R~·<B·A) ( = R~·A,a - R~.A), or implicitly by positing R~·A,a 
(since the value for R~.A is already set). f2 may then be found by formula 
(9.2.3). For example, he may posit an increase in R~.A.a over R~.A of .12, 
therefore R~·A.a = .25, and t2 for B·A is .12/(1 - .25) = .16. 
2. By estimating the partial R~a-A of formula (9.2.6), and then entering 
it in formula (9.2.8) to find f2• For example, he may decide that he expects 
that .14 of theY variance that is not age-related is accounted for by educa
tion controlled for age, B·A, i.e., R~a-A = .14. Therefore, t2 = .14/(1 -
.14)= .1628. 
3. He may simply select an operationally defined ES, e.g., t2 = .15 
("medium"). 
Assume he selects the first alternative: f2 = .16. With u = 2, w = 3, and 
N = 90, formula (9.3.7) gives v = 90 - 2 - 3 - 1 = 84; then formula 
(9.3.l)givesA = .16(2 + 84 +I)= 13.9. Thespecificationsforthetestof 
the null hypothesis that R~·<B·A) (or R~a-A) equals zero in the population, 
i.e., that any observed relationship of education to ASM can be wholly ac
counted for by the concomitant effects of age, using Model I error (Case 1) 
are:

432 9 MULTIPLE REGRESSION AND CORRELATION ANALYSIS 
a= .01, u = 2, v = 84, >.. = 13.9. 
Table 9.3.1 (for a = .01) in block u = 2 gives at>.. = 12, 14, for row v = 
60, power = .68, . 76, and for row v = 120, power = . 70, . 78. By linear in
terpolation, for>..= 13.9, power= .76 at v = 60 and .78 at v = 120. Equa
tion (9.3.2) (or inspection) then gives power = .77 at v = 84. 
The provision for curvilinearity in the case of both education and age 
should not mislead the reader into the belief that quantitative variables are 
routinely so treated in MRC. Such is not the case. It is appropriate in this ex
ample because of the nature of these variables- variables scored in units of 
time are frequently related curvilinearly to other variables. This tends, inci
dentally, also to be the case for variables measured in monetary units and in 
frequencies and percentages (see Cohen & Cohen, 1983, Chapter 6). 
9.9 Let us return again to the research in instructional methods origi
nally presented in example 8.1 as a one-way analysis of variance, and then 
redone as a Case 0 application of MRC in example 9.5. Set B represented 
membership in one of four methods groups (hence, u = 3), total N = 80, a 
= .05, andY was a postexperiment achievement test score. 
Now, f was set at .28, which in turn implies that R~. 8 = .282/1 + .282) 
= .07 (from formula (9.2.5)), and power was found to be .51. Thus, only 
some 711/o of the postexperiment achievement variance is expected to be ac
counted for by the methods effect, with only a "fifty-fifty" chance of attain
ing a significant F-test result. The reason for the relatively weak effect (and 
poor power) is that many factors which operate to produce variance (indi
vidual differences) in Y are not controlled. Chief among these is the 
preexperiment achievement levels of the pupils. If this source of variance 
were removed from Y, what remains would be that portion of the post vari
ance that is not predictable from prescores, hence the variance of (regressed) 
change. Another way of stating this is that the prescores are being "held con
stant," or that the postscore Y is being "adjusted" for differences in prescore 
both within and between methods groups. The latter is the formulation of 
the analysis of covariance. It is thus proposed that the design be changed 
from a one-way analysis of variance to a one-way analysis of covariance, us
ing the prescore as the covariate. This is a Case 1 application of MRC, with 
set A containing the prescore as a single variate. (It is presumed that the post
on-pre regression is linear, else there would be required some nonlinear rep
resentation of the prescore.) 
One approach to determining the Case l 12 is first to estimate the propor
tion of (within-group) Y variance accounted for by the covariate. Assuming 
that r = .60 is a reasonable estimate of pre-post correlation, r and hence 
R~.A equals .36. Since cases are randomly assigned to method groups, it may 
be assumed that this variance is simply additive with that due to methods,

9.3 POWER TABLES 433 
R~. 8 ; therefore, R~·A,a is posited to be .36 + .07 = .43. The ingredients for 
the Case I f2 for set B are thus all assembled, and can be entered in formula 
(9.2.3): (.43 - .36)/(1 - .43) = .07/.57 = .1228 (compared with .0784 for 
Case 0 f2 in the original). The error df will be somewhat smaller since for 
Case I, formula (9.3.7) also debits w from N: v = N - u - w- I = 80- 3 
- 2 - I = 74 (compared to 76 in the original). The result, by formula 
(9.3.l)isA = .1228(78) = 9.6. Thesummaryofthespecifications: 
a= .05, u = 3, v = 74, A= 9.6. 
Table 9.3.2 (for a = .05) gives in block u = 3 for row v = 60 at A = 8, 
10, power of .62, .73, and for row v = 120, power of .64 and .75. The 
linearly interpolated power values for A = 9.6 are .71 for v = 60 and. 73 for 
v = 120. Equation (9.3.2) then gives power = . 72, a rather substantial im
provement over the .51 found when the total Y (post) variance was analyzed. 
The reason for the improved power is the reduction in the PV E from 1 -
R~.a of Case 0 (the analysis of variance) to 1 - R~·A,a of Case 1 (the analysis 
of covariance). As can be seen from the example, this is a powerful(!) data
analytic device which should be employed when possible. The potential in
crease in power provides sufficient motivation for partialling procedures in 
general and the analysis of covariance in particular, but, interestingly 
enough, receives little emphasis in textbook expositions of the analysis of 
covariance or in its use. Rather the emphasis is on the "adjustment" of the 
groups' Y means to take into account differences in their means of 
covariates, which differences would otherwise leave ambiguous theY differ
ences observed. This type of application, in which an effort is made at statis
tical and post hoc "equation" of groups on relevant concomitant variables, 
will be illustrated in the next example. Note that randomization (as in the 
present example) assures that the population R2s between covariates and 
group membership are zero- there are no expected group differences. In
deed, that is the very purpose of randomization. When the analysis of 
covariance is used in randomized experiments, the adjusted Y means differ 
from the unadjusted means only because of sampling error, hence typically 
only trivially. The purpose here is not to adjust the means but rather tore
duce the error variance, and thereby increase power. 
A detailed exposition of the use of MRC in the analysis of covariance 
and its generalization is beyond the scope of this treatment. For example, the 
analysis of covariance presumes that the regression of Yon set A is the same 
in each of the groups being compared; this hypothesis is tested in MRC by 
creating a new set of IVs which carries the interaction of sets A and Band 
testing the significance of its unique contribution. The reader is referred to 
Chapters 8 and 10 in Cohen & Cohen (1983).

434 9 MULTIPLE REGRESSION AND CORRELATION ANALYSIS 
9.10 Let us return yet again to the sociological survey of attitudes to
ward socialized medicine (ASM) described in examples 9.2 and 9.8. An im
portant hypothesis concerns difference in ASM among the five ethnic 
groups into which the N = 90 cases are classified. Since these groups differ 
with regard to age and education, however, a simple comparison among 
them on ASM may yield differences (or nondifferences) that are a conse
quence of their age and/or educational differences, and hence, on the causal 
model that is being entertained, spurious. An analysis of covariance may be 
undertaken, then, to adjust the ethnic group differences for age and educa
tion. 
As an MRC Case 1 application, set B is now made up of IVs that repre
sent ethnic group membership (with u = 5 - 1 = 4), and age and education 
together comprise the set A to be partialled or adjusted for. Age and educa
tion are represented polynomially to allow for curvilinearity (see examples 
9.2 and 9.8) using three and two IVs respectively, hence set A contains 5 ( = 
w) IVs. In example 9.8, it was posited that they yield a population R2 of .25, 
hence, as set A is redefined here, R~.A = .25. If it is expected that the addi
tion of ethnic group membership (set B) to age and education (set A) results 
in an R~·A.B = .30, then, by formula (9.2.4), 12 = (.30 - .25)/(1 - .30) = 
.05/.70 = .0714. TheerrordfinCase 1 isv = N- u- w- 1 = 90- 4- 5 
- 1 = 80. Formula (9.3.1) or (9.3.8) thus gives}. = .0714(85) = 6.1, and 
the specifications are: 
a= .01, u = 4, v = 80, }. = 6.1. 
Interpolation in Table 9.3.1 in block u = 4 in row v = 60 for}. = 6.1 
gives power = .22 and in row v = 120 gives power = .24; (9.3.2) then gives 
for v = 80, power = .24. Thus, the expected unique contribution of 
ethnicity in accounting for ASM variance, R~·<B·Al = .05, is not likely to be 
detected in this research. Even if theN were twice as large, v = 180 - 4 - 5 
- 1 = 170,}. = .0714(175) = 12.5, and power would still be only .61. 
Note the important distinction between proportion of ASM variance ac
counted for by ethnicity, R~, 8 , and the proportion of ASM variance ac
counted for by ethnicity partialling (holding constant, allowing for differ
ences in) age and education, i.e., the net contribution of ethnicity, R~·<B·Al· 
The former may well be larger than .05 (or smaller when "suppression" is op
erating). It is in any case a different quantity and a different null hypothesis 
is being tested, exactly the difference between the analysis of variance and 
the analysis of covariance. Whatever Y variance is shared by the covariates 
(set A) and ethnic group membership (set B) is attributed to A (or, at least, 
denied to B) in the causal model being employed.

9.3 POWER TABLES 435 
9.11 Three different methods of infant day care are subjected to a com
parative evaluation by means of a longitudinal quasi-experiment, using cog
nitive, affective, and health outcomes over a two-year period as criteria. 
There are available three different centers for the study, and the methods are 
assigned to the centers consistent with the wishes of their respective boards 
of directors. This is indeed a far cry from a randomized experiment, yet it is 
consistent with the realities of much evaluative field research, which must be 
done with dirty test-tubes, or not at all. Such a research can hardly produce 
definitive conclusions, yet, when carefully done, can yield results of limited 
but useful generalizability. 
The largest threat to the validity of the findings lies in the fact that the 
children, not having been randomly assigned from a single population to the 
centers, cannot be assumed to be similar upon entry. Nor is it reasonable to 
suppose that they are like random samples from the same population since 
the social ecology of urban settings will make it very likely that selective fac
tors are operating to make children in any given center representative of an 
at least somewhat different portion of the total child population than chil
dren in another center. Since these differences may bear on the outcome, 
they are a contaminant-the dirt in the test-tubes which, since it cannot be 
removed, should at least be allowed for to the extent possible. This is accom
plished by the device of partialling from the outcome data variables carrying 
relevant ingoing child characteristics in regard to which the groups to be 
compared differ. In the language of the analysis of covariance, the criterion 
means will be "adjusted" to allow for differences in these ingoing character
istics represented as covariates. 
Let us assume that the factors that require control and for which data are 
available are socioeconomic status (defined as family income and mother's 
education), family composition (including head of household and number 
of older siblings), ethnic group membership, and age of entry. These com
prise set A, made up of 8 ( = w) IVs. Set B carries the information of method 
(or center), made up of 2 ( = k - 1 = u) IVs which identify the group mem
bership of each child. Data are available on a total of N = 148 in the three 
centers. Because there will be a relatively large number of outcome criteria, 
each serving successively as Y, a = .01 is used throughout in order to hold 
down the investigationwise Type I error rate (Cohen & Cohen, 1983, pp. 
166-169). 
For one of the criteria, it is expected that methods will account for about 
100Jo of the Y variance remaining after the variance associated with the 
covariates has been removed, i.e., R~a·A = .10. From this parameter, the f2 
for Case 1 can be found from formula (9.2. 7): f2 = .10/(1 - .10) = .1111. 
Since u = 2, and w = 8, from formula (9.3.7) for the Case 1 error df, v = 
148 - 2 - 8 - 1 = 137. Formula (9.3.1) or (9.3.9) then gives A =

436 9 MULTIPLE REGRESSION AND CORRELATION ANALYSIS 
.1111(140) = 15.6. The specification summary for the null hypothesis that, 
after allowing for the Y variance due to the covariates, methods account for 
no Y variance, or, equivalently, that the three covariance-adjusted popula
tion methods means do not differ is: 
a= .01, u = 2, v = 137, ). = 15.6. 
Table 9.3.1 gives in block u = 2 for row v = 120 at). = 14, 16, power = 
.78, .85, and for v = oo, power= .80, .87. Linear interpolation for>.= 15.6 
gives for v = 120, oo, power = .84, .86; Equation (9.3.2) then gives for v = 
137, power = .84. Thus, if 12 = .10, the probability is .84 (or the odds are 
better than 5:1) that the sample data will yield an F ratio for this test that is 
significant at a = .01. 
9.12 Return to the personnel psychologist of example 9.1, who was 
working with five IVs in the development of a selection procedure for sales 
applicants. Data for three of the IVs (age, education, prior experience) are 
readily obtained from the application blank, but the other two (verbal apti
tude, extraversion) are psychological test scores whose acquisition is costly. 
He considers the plan of using as a criterion for omitting these two IVs from 
the selection procedure their failure to yield a significant (a = .05) increase 
in the PV accounted for by the other three IVs in the sample of N = 95 cases. 
He would not, however, wish to do so if, in the population, they add as 
much as 4o/o of theY variance beyond what is accounted for by the three ap
plication blank IVs. 
As a Case 1 MRC application, set A is made up of the 3 ( = w) application 
blank variables, and set B of the 2 ( = u) psychological test variables. It was 
posited in example 9.1 that the PV accounted for by all five IVs was .10 
( = R~·A, 8 ). The null hypothesis here is that R~·A,a - R~.A = R~·<A·B> = 0, 
and the alternate hypothesis posits it as .04. For Case 1, the 12 value from 
formula (9.2.3) is .04/(1 - .10) = .0444, the error df is v = 95 - 2 - 3 - 1 
= 89, and formula (9.3.1) or (9.3.8) gives). = .0444(92) = 4.1. What is the 
probability that, if the two test variables together uniquely account for .04 
of theY variance, the null hypothesis will be rejected at a = .05, and they 
will thus be retained in the selection procedure? 
a= .05, u = 2, v = 89, ). = 4.1. 
Performing the necessary double interpolation in Table 9.3.2 for u = 2, 
v = 89 and ). = 4.1 gives the probability of rejecting that null hypothesis as 
.42. The (Type II error) risk is thus (b = 1 - .42 =).58, much too great to 
use the significance of the sample R~·<B·A> as the basis for excluding the two

9.3 POWER TABLES 437 
psychological tests since that is the risk of losing as much as 40Jo of the Y vari
ance on this basis. Prudence would dictate the rejection of this plan. 
The personnel psychologist may then consider another plan: if either of 
the two psychological test variables fails to have a significant (a = .05) par
tial regression coefficient in the multiple regression equation based on all 
five IVs, exclude it from the selection procedure. He would however not 
wish to do so if it accounted uniquely for 30Jo of theY variance in the popu
lation. This is the special Case 1-1, the test of the unique contribution of a 
single IV, X. Thus, he wishes to guard against the alternative hypothesis that 
rv(x·AI = .03, where set A is made up of the remaining 4 ( = w) IVs, and set B 
contains only X. As before, it is assumed that R~·A,a = .10, so 12 from for
mula (9.2.3) is .03/(1 - .10) = .0333, u = 1, and v from formula (9.3. 7) is 
95 - 1 - 4 - 1 = 89 (again; although sets A and B change in their defini
tion, for all these hypotheses, the PV E remains constant at 1 - .10 = .90 
and its df, v, remains constant at 89). Formula (9.3.1) gives>..= .0333 ( 1 + 
89 + 1) = 3.0. The specifications are thus: 
a= .05, u = 1, v = 89, >.. = 3.0, 
and Table 9.3.2 gives in block u = 1, by linear interpolation and Eq. (9.3.2) 
for>.. = 3.0, the power value for the test of either of the two psychological 
test IVs as .40. The Type II error risk is .60 of accepting the null hypothesis 
for either the verbal aptitude or extraversion tests when it uniquely contrib
utes 30Jo of the population criterion variance. This is even a poorer proce
dure than when the two were considered jointly, using 40Jo as the alternative 
hypothesis. It seems clear that for this sample size (and the other parameters) 
decisions to drop variables from a multiple regression equation on grounds 
of nonsignificance are exceedingly risky. 
This example is intended to sound a strong cautionary note against the 
common practice of regressing a (frequently large) group of IVs simulta
neously on some dependent variable and then excluding those (usually a ma
jority of the group) which make no significant contribution. This strategy is 
heavily exploited in automatic "stepwise" regression procedures. For a de
tailed appraisal of this method and some generally superior strategies, see 
Cohen & Cohen (1983, pp. 120-125, 137-139). 
9.3.3 CASE 2: TEST OF R~·A,B - R~·A• MODEL 2 ERROR. Recall that 
Case 2 differs from Case 1 only in regard to the error term employed in the F 
test. Both test the null hypothesis that set B accounts for no Y variance be
yond what is accounted for by set A, i.e., H 0 :R~·(A·Bl = R~·A,a - R~.A = 0, 
but while Case 1 uses as its PVE the term 1 - Rv.A,B• Case 2 uses 1 -
R~·A,a,c (Model2 error). Set Cis a group of IVs, z in number, whose Yvari
ance is also removed from error.

438 9 MULTIPLE REGRESSION AND CORRELATION ANALYSIS 
Case 2 MRC applies to a wide variety of research designs ranging from 
standard stereotyped factorial analysis of variance and analysis of 
covariance designs to ad hoc designs whose analysis is determined by the de
tails of the causal models which are assumed. What they all have in common 
is that the source of Y variance under test is defined as B·A, while, in addi
tion to sets A and B, other variables that are not involved in the definition of 
the source of interest are used to reduce the PV E; these are designated as set 
C. The data analyst employing this Model2 error is simply taking advantage 
of the opportunity afforded by the availability of the z variables in set C to 
attempt to increase power by reducing error, a centrally important goal of 
research design. This attempt will succeed when the reduction in PV E• 
namely R~·A,a,c - R~·A,B• is large enough to offset the loss of the z addi
tional df from the error term, whose df is now 
(9.3.10) v=N-u-w-z-1. 
A more concise exposition of general MRC analysis would simply offer 
what we call Case 2 as the general case, and derive Cases 0 and 1 (and others) 
as special cases. When set Cis taken as an empty set, R~·A,a,c = R~·A,a• z = 
0, and Case 1 results. If set A is empty as well, Case 0 results. Another possi
bility is for only set A to be empty. 
Another direction of specialization is to instances where sets A and B 
share no variance in Y (i.e., are orthogonal): R;..A,B = R;..A + R;..8 , thus 
R;..A,a - R;..A = R;.. 8 (already illustrated for Case 1 in example 9.9). Such 
instances include orthogonal factorial and Latin square analysis of variance 
and analysis of covariance designs, repeated measurement, split-plot, and 
other complex orthogonal designs. It is important to note that in the MRC 
approach, the orthogonal case is a special case; nonorthogonality requires 
no special contortions in the analysis (Cohen & Cohen, 1983). 
9.13 An investigation is undertaken of the factors associated with 
length of stay (Y) of patients admitted to a large psychiatric hospital. Three 
groups of IVs are to be related to Y:D, five variables carrying demographic 
and socioeconomic information; H, three variables descriptive of features of 
the patient's psychiatric history; and S,scores on four symptom scales on ad
mission. The causal model employed treats the group D as causally prior to 
the other two groups and group H as prior to S. The causal hierarchy dictates 
that Y will be related to D, to H·D,and to S·H,D. Since all of these sources 
are expected to account for nontrivial PVs, the error term should include 
them all, although the null hypothesis for D and H·D do not involve all 
three-thus the conditions for Case 2 are met. Assume N = 200 and a = .01 
throughout. 
The alternate-hypothetical values posited for the three sources are as fol-

9.3 POWER TABLES 439 
lows: of the total Yvariance, D accounts for.10, H·D for .06, and S·D, H for 
.04. These PVs are additive to theY variance accounted for by the three 
groups of variables, R~.o,H,s = .20. They are also the numerators in the ex
pressions of 12 • 
Consider first the test of H ·D. If we let group H = set B (u = 3), group D 
= set A (w = 5), and group S = set C (z = 4),then the Model 2 PV E• 1 -
R~·A,s,c = 1- .20 = .80,anditsdffromformula(9.3.10)isv = 200-3-
5 - 4 - 1 = 187. The 12 for H·D in Case 2 is given by (9.2.4) as .06/.80 
= .075, so X = .075(191) = 14.3 by (9.3.1). The specifications for the F test 
of the null hypothesis on H • D are 
a= .01, u = 3, v = 187, X= 14.3, 
and Table 9.3.1 (for a = .01) in block u = 3 gives power = .74 by interpola
tion at A = 14.3. 
Consider next the test of D, for which R~. 0 was posited to be .10. If this 
were a Case Otest, PVE from formula (9.2.2) would give .10/90 = .1111. To 
treat it as Case 2, we redefine the meaning in the 12 formula for Case 2 (9.2.4) 
of sets A, B, and C. Now let set A be empty (hence w = 0), let set B contain 
group D (u = 5), and let set C contain both groups H and S (hence z = 3 + 4 
= 7). With set A empty, the numerator of (9.2.4), R~·A,s - R 2v.A = R2v. 8 
- 0 = R~. 0 = .10, and the denominator PVE, 1 - R~·A,s,c = 1 - R~.s.c 
= 1 - R2v.o,H,s = .80. The Case 212 is .10/.80 = .125, necessarily larger 
than for Case 0 since Y variance due to H and Shave also been removed from 
thePVE.Formula(9.3.10)givestheCase2errordl,v = 200-5-0-7-
I = 187, as before. >. = .125(193) = 24.1, so for the F test of R~. 0 : 
a= .01, u = 5, v = 187, A= 24.1, 
and Table 9.3 .I, block u = 5, gives power = 92 for A = 24.1 by linear inter
polation and (9.3.2). 
Consider finally the test of S· D, H. This may be used here to illustrate the 
point made above that Case 1 is a special case of Case 2. To treat this as Case 
2, let set A include groups D and H ( so w = 5 + 3 = 8), let set B be group S 
(u =4), and let set C be empty,since no variables in addition to those of sets 
A and Bare used in the error term. The Case 12 formula (9.2.4) for S·D, H 
( = B·A) is .04/(1 - .20) = .05, and v = 200 - 4 - 8 - 1 = 187, both the 
same as for Case 1. X is now .05(192) = 9.6. The summary of the specifica
tions is 
a= .01, u = 4, v = 187, X= 9.6,

440 9 MULTIPLE REGRESSION AND CORRELATION ANALYSIS 
and Table 9.3.1 gives the interpolated power value in block u = 4 as .44, a 
rather disappointing value. If the significance criterion is relaxed to a = .05, 
Table 9.3.2 gives in block u= 4, interpolating for>. = 9.6, power = .69-
still rather lower than one would wish. 
9.14 In examples 8.6 and 8. 7, the power analysis of a 2 x 3 x 4 facto
rial design analysis of variance on persuasibility (Y) in developmental social 
psychology was described. We shall maintain the same conditions, including 
the same N = 120, but now stipulate that the cell sizes are neither constant 
nor proportional, varying from three to seven due to the exigencies of sched
uling and subject availability. It is now a nonorthogona/ factorial design, 
and its analysis as a Case 2 MRC problem will be demonstrated. 
Sex of experimenter (S, at two levels), age of subject (renamed G here to 
avoid confusion, at three levels) and instruction conditions (K here, at four 
levels) are the three factors, and the two-way interactions (S x G, S x K, G 
x K) and three-way interaction (S x G x K) are the sources of Y variance of 
interest. In MRC analysis, the number of IVs required to represent fully the 
information of a nominal scale (factor) is one fewer than the number of vari
ables, so the three factors (main effects) are represented respectively by 1, 2, 
and 3 IVs. To represent interaction, each of the IVs of each factor involved 
is multiplied by each IV of each other factor. The resulting group of product 
IVs, after variance due to their constituent factors had been partialled, rep
resent the interaction (Cohen & Cohen, 1983, Chapter 8). 
For example, the Y variance due to the G x K interaction is determined 
as follows: Construct the product IVs by multiplying each of the two IVs 
that carry the G information by each of the three IVs that carry the K in
formation, column by column in the data matrix; the resulting 6 IVs (GK) 
contain the G x K information, but they carry information from G and K as 
well. The proportion of Y variance due to G x K is then found by partialling 
that due to G and K, literally as R~.o x K = R~.o.K,oK - R~.o,K· Note that 
this satisfies our paradigm for the numerator of f2 for Case 2: let set B be the 
6 ( = u) GK product IVs, and let set A carry both the two IVs for G and the 
three IVs forK (sow = 5); the result is the PV that is due to B·A. 
The Case 2 PV E is the residual when all the available sources Y variance 
has been removed. These are, in addition toG, K, and G x K, the other com
ponents of the three-way factorial design model: they are, each followed 
parenthetically by the number of IVs (hence df) representing them: S (1), S 
x G(2), S x K(3), and S x G x K(6), exactly as in the analysis of variance. 
These latter constitute set C for this analysis of G x K, with its df = 1 + 2 + 
3 + 6 = 12 = z. The error df for Case 2 is thus v = 120 - 6 - 5 - 12 - 1 
= 96, as it was in examples 8.6 and 8. 7. Note that u + w + z = (6 + 5 + 12 
=) 23, one fewer than the total number of cells (2 x 3 x 4 = 24). The full 
complement of IVs to represent all the main effects and interactions of a fac-

9.3 POWER TABLES 441 
torial design is always the number of cells minus one. Each of the IVs carries 
information about a specific aspect of one of the main or interaction effects. 
Now assume that the value posited for R~·A,a,c• based on all23 IVs, is 
.325, so that PVE = 1 - .325 = .675. Assume further that R~·A,a - R~.A 
( = R~.o x K) is posited as .042. Then the Case 2 f2 for G x K from formula 
(9.2.4) is .0625 (approximately). (These values were chosen here so that they 
would agree with f = .25 for the G x K [there called A x C] interaction in 
example 8.7). From formula (9.3.1), A = .0625(103) = 6.4. The specifica
tions for the power of the test of G x K, with 6 df, are thus 
a= .05, u = 6, v = 96, A= 6.4, 
and Table 9.3.2 gives, in block u = 6 for column A = 6.4, power = .42, in 
close agreement with the value .41 found in example 8. 7 for the same specifi
cations (recall that they are theoretically identical). 
Consider now the test for a main effect. In nonorthogona1 designs the 
souces of variance are correlated with each other. When, as here, no causal 
hierarchy is presupposed, a factor's "gross" effect (e.g., RtK) is contami
nated by those of the other factors, and requires "purification," i.e., 
partialling. Thus, the pure K effects is K·S, G. If we now let set B be K (with 
u = 3), and set A be the combined S and G (with w = 1 + 2 = 3), then the 
PV for pure K is given by the numerator of the Case 2 formula for f2 (9.2.4). 
We assign to it the alternate-hypothetical value of .108 (selected in this ex
ample for consistency with example 8.6). Set C now contains the remaining 
sources of Y variance, the four interaction groups (made up, in all, of 17 
IVs). the PV E• 1 - R~·A,a,c• remains the same for all the tests; it was posited 
above to equal .675, based on v = 96. thus, the f2 for K•S, G is .16, and>. = 
.16(100) = 16.0. The specification summary: 
a= .05, u = 3, v = 96, A= 16.0. 
In block u = 3 of Table 9.3.2 at A = 16, for both v = 120 and v = <», 
power is given as .93 (making the use of [9.3.2] unnecessary). This agrees ex
actly with the value found for the same specifications for the conditions ef
fect in example 8.6. 
In complex problems such as this, the specification of the many 
alternate-hypothetical R2s necessary to compute the f2s for the effects can be 
avoided if the researcher is prepared to work directly with f2, using conven
tional or other values. Direct specification of f2 makes the determination of 
the power of the test of a given main effect or interaction a procedure that 
can be completed in a minute or two. Following this procedure, the reader 
may, as an exercise, use the present methods to find the power of the other 
effects in this problem, using the f values specified in examples 8.6 and 8. 7,

442 9 MULTIPLE REGRESSION AND CORRELATION ANALYSIS 
and check the agreement with the results given there. As a somewhat more 
difficult problem, determine the various R2 values implied by the t2 values. 
9.15 Another occasion for the use of Case 2 MRC arises in connection 
with the analysis of the shape of the regression of Y on some quantitative re
search factor by means of power (or orthogonal) polynomials. In example 
9.2, a study of the relationship between attitude toward socialized medicine 
(ASM = Y) and age in a sample of 90 adult male subjects was described. The 
focus there was on age as a construct, with no attention paid to the details of 
the shape of the relationship. To assure that the amount of variance in ASM 
accounted for by age was not to be constrained by the presumption of linear
ity, a third order polynomial was used, i.e., the 3 ( = u) IVs age (X), 
age-squared (X2), and age-cubed (X3) defined the construct age, and were 
used as a set (B) in an MRC Case 0 analysis. It was posited that its f2 = .15 
(hence R~.a = .13). The present focus is on the shape of this relationship, 
components of which are carried by each of the three IVs. Specifically, the 
sociologist believes that the regression of ASM on age has a substantial (neg
ative) linear component such that younger respondents score generally 
higher on ASM than do older ones. Specifically, he posits that of the 13"7o of 
the ASM variance that he assumes is being accounted for by the three IVs, 
8% may be accounted for by a straight line, i.e., by (linear) age (X): r;x = 
.08, and the remainder (.05) jointly by the quadratic and cubic curvilinear 
components of age, X2 and X3' that bend that straight line to improve the fit. 
Although the latter do not figure in defining the source of variance of inter
est, which is X, the .05 of the Y variance for which they presumably account 
should not be included in the PVE. We thus have the conditions for Case 2. 
(Note that in the standard significance test for rvx• which is a Case 0 test, the 
error term, 1 - rvx, would be inflated by the PV due to X2 and X3, .05.) 
Let the single variable X constitute set B (hence u = 1), and X2 and X3 to
gether made up set c (hence z = 2). Since nothing is to be partialled from X, 
let set A be empty (hence w = 0). Substituting in the Case 2 formula for t2 
(9.2.4), the f2 for X is .08/(l - .13) = .0920. The error df is, from (9.3.10), v 
= 90 - 1 - 0 - 2 - 1 = 86 (as in example 9.2). Thus, from (9.3.1), A = 
.0920(88) = 8.1. Using the same a = .01 criterion as before, the specifica
tion summary for the power of the test on the linear component of age, X, is 
a= .01, u = 1, v = 86, A= 8.1. 
Interpolation in block u = 1 in Table 9.3.1 for A= 8.1 gives power = .59. 
This is hardly a satisfactory level of power. It might be prudent to plan in
stead that this test be performed at a = .05, which, upon entering u = 1 and 
A= 8.1 in Table 9.3.2 for a = .05, gives power = 80. 
Now consider the test of the null hypothesis that there is in fact no 
..

9.3 POWER TABLES 443 
curvilinearity in the regression of ASM on age. The curvilinearity is carried 
by X2 and X3, which we now designate as set B, but they also carry variance in 
X, which must be partialled from them (Cohen & Cohen, 1983, pp. 
224-232). Let X constitute the set to be partialled A. Consistent with the PV 
of .13 for all three variables and .08 for X, we are assigning a PV to X2 and X3 
together of .05. Since no further IVs are operating here (but see the further 
evolution of this problem in examples 9.8 and 9.10), there is no set C, so the 
power analysis may proceed as Case 1, or as we have seen as the special case 
of Case 2 where set Cis empty. In either case, the f 2 for the two IVs of set B 
is .05/(1 - .13) = .0575, u = 2, w = 1, and v = 90 - 2 - 1 - 1 = 86 (as 
before). Thus)., = .0575(89) = 5.1. Continuing to use a = .05, the specifica
tion summary of this test of the null hypothesis on curvilinearity is: 
a= .05, u = 2, v = 86, )., = 5.1 
In Table 9.3.2, in block u = 2, linear interpolation on = 5.1 gives power = 
.50. Thus, in the presence in the population of substantial curvilinearity, the 
probability of so concluding is a "fifty-fifty" proposition. Not very good. 
The investigator may now consider the possibility that all of the .05 of 
the Y variance accounted for nonlinearly resides in the quadratic term (X2), 
and none of it in the cubic (X3). This is not at all unreasonable, since the 
nonlinear relationship encountered in the "soft" behavioral sciences fre
quently yield trivially small contributions beyond the quadratic; the cubic 
term has been included here "just in case." Thus, let set B contain only X2 
(hence u = 1). We let set A contain X, which must be partialled from X2 to 
define the unique quadratic contribution (hence, w = 1). Set C carries X3 
(hence z = 1), which we still plan to include in the analysis since it may well 
carry some variance and reduce the error term. This is a Case 2 MRC test: f2 
= .05/(1 - .13) = .0575 (as before), v = 90 - 1 - 1 - 1 - 1 = 86 (as be
fore), so that)., = .0575(88) = 5.1. But u = 1 now, instead of 2, which, all 
other things equal, will yield greater power: 
a= .05, u = 1, v = 86, }.. = 5.1. 
In Table 9.3.2,in block u = I, interpolation of)., = 5.1 gives power = .60. 
Although better than .50, even assigning every shred of the assumed .05 cur
vilinear variance to X2 does not result in a strong test. Apparently, a power
ful test of curvilinearity is not available without increasing N (for this pre
sumedES). 
Because of its high degree of generality, many further examples of Case 2 
MRC analysis may be contrived. The elements are fairly simple: set B is the 
source of Y variance of interest, set A is made up of the IV s to be partialled (if 
any), and set C contains additional variables (if any) used to further reduce

444 9 MULTIPLE REGRESSION AND CORRELATION ANALYSIS 
error variance. This structure includes virtually all the significance tests en
countered in experimental designs of any degree of complexity. Additional 
applications and examples are given in Cohen & Cohen (1983, Chapters 4, 8, 
10, and 11). 
9.4 ), TABLES AND THE DETERMINATION OF SAMPLE SIZE 
The determination of the sample size necessary to attain some desired 
amount of power (given the other parameters) proceeds by inverting the pro
cess of the preceding section, in which power was determined as a function 
of N. Unlike the sample size tables in the other chapters, the tables in this 
section give values of the noncentrality parameter >..; these are then used to 
find the necessary N. 
A problem arises in that the relationship between >.. and power depends 
on v, which in turn is a function of N, which is what we are trying to deter
mine. The problem can be solved by iteration: we select as a trial value of v 
one of those provided in the tables, use its>.. value for the desired power, and 
compute N with one of the formulas provided. Then, if the computed N im
plies v substantially different from our trial value, we repeat the computa
tion using the new v value. 
The basic formula (9.3.1) is rewritten as 
(9.4.1) >.. v=-r-u-1. 
vis the error (or denominator) df, made up of Nand, negatively, the number 
of IV s employed in the determination of the PV E• which varies depending on 
the case. It is then a simple matter to rewrite (9.4.1) to yield the requisite N as 
a function of >../f2 and the number of df "lost" in the determination of PV E· 
In the sections that follow, the N formulas are given for the three cases. 
The two tables that follow yield >.. values necessary to attain a given power 
for the F test of the null hypothesis for set B (made up of v variables) using 
the a significance criterion. The provisions for the parameters a, u, and v are 
the same as for the power tables in Section 9.3, as follows: 
1. Significance criterion, a. Tables 9 .4.1 and 9 .4.2 give>.. values respec
tively for a = .01 and .05. 
2. Degrees of Freedom of the Numerator of the F Ratio, u. This is si
multaneously the number of IVs in set B. Each table gives>.. values over the 
range of power for the following 23 values of u: 1(1), 15, 18, 24, 30, 40, 48, 
60, 120. Since all values of u up to 15 are given, it will only rarely be neces
sary to resort to interpolation (which may be linear). 
3. Degrees of Freedom of the Denominator of the F Ratio, v. For each

9.4 ). TABLES AND THE DETERMINATION OF SAMPLE SIZE 445 
of the values of u, >. values for the desired power are provided for the same 
four values of vas in Section 9.3: 20, 60, 120, and oo. Note that the>. values 
for the four values of v for any given level of desired power do not vary 
greatly, so that for many applications, a trial value of>. for v = 120 will yield 
an N of sufficient accuracy. Interpolation between>. values for a given vis 
linear in the reciprocals of the v's; this would be necessary for "exact" values 
of>.. For the lower and upper tabled v values between which v falls (vL, vu) 
andtheir respective values >. values (>.L, >-u), the interpolated value of>. for 
the given v is 
(9.4.2) >. = >.L _ 1/vL - llv (>. _ >. ) llvL - llvu L u . 
4. Desired Power. The tables provide for the power values: .25, .50, 
.60, 2/3, . 70(.05).95, and .99. Section 2.4.1 for a discussion of the basis for 
the choice of desired power values, and of the proposal that power = .80 
serve as a convention in the absence of another basis for a choice. 
9.4.1 CASE 0: TEST OF R2 . For the simple case where the significance 
test is on R~. 8 , and only the u variables of set Bare employed in defining the 
error variance, the error df, v = N - u - l. Substituting this in (9.4.1) 
above and solving for N gives 
(9.4.3) N = >. ? 
If the Case 0 f2 is spelled out in PV terms (9.2.2) and substituted, 
(9.4.4) N = >.(1 - R~.a) 
R2 
Y•B 
To determine N, enter the table for the a specified in the row for the 
number of IVs, u, and the column for the desired power, and read out>. for a 
trial value ofv. >.is then entered into (9.4.3) when the effect size is expressed 
as f2 or (9.4.4) when the effect size is expressed as a function of R~.a (9.2.2), 
and N for the trial vis computed. Since v = N - u - 1, the computed value 
of N will imply a value for v different from the trial v. If the disparity is 
great, one may repeat the process to obtain a new value of>. by interpolation 
using (9.4.2). One can reiterate this process with the new value of N, al
though this degree of accuracy is rarely needed in practice. The procedure is 
illustrated in the examples.

446 9 MULTIPLE REGRESSION AND CORRELATION ANALYSIS 
Illustrative Examples 
9.16 Recall the personnel psychologist in example 9.1 who was working 
with a selection battery made up of 5 ( = u) variables (set B), which he pos
ited accounted for .10 ( = R~. 8) of the criterion variance in the population. 
Using the significance criterion a = .05 for a sample of 95 ( = N) cases, it 
was found that the power of the F test on the sample R~.a was .66. What 
must N be for the power of the test to be .80? The specifications are thus: 
a= .05, u = 5, R~.a = .10, power= .80. 
Table 9.4.2 (for a = .05) gives in block u = 5, column power = .80, A = 
13.3 for v = 120, which we take as a trial value. Substituting in Equation 
(9.4.4), 
N = 13.3 (1 - .10) = 120 
.10 
which, since v = N - u - 1, implies that v = 120 - 5 - 1 = 114. The dis
parity between the v = 120 value for which he obtained A = 13.3 and the im
plied value of 114 is quite small (i.e., less than lOOJo), and for practical pur
poses the inexact computed N of 120 would generally be adequate. If he 
nevertheless wished the "exact" N, he would reiterate by means of (9.4.2): He 
seeks A for 114. Substituting for vL, vu (60, 120) the values in Table 9.4.2 for 
AL, Au (14.0, 13.3),he obtains 
1160- 11114 A = 14.0 - 1160 _ 11120 (14.0 - 13.3) = 13.3. 
Thus, when rounded to one decimal place, there is no difference between the 
interpolated A value for v = 114 and the tabled A value for v = 120; the orig
inally computed N = 120 value stands. 
9.17 The sociologist investigating correlates of attitude toward social
ized medicine in a sample of 90 cases (example 9.2) found that at a = .01, us
ing a third-order polynomial representation of age (set 8, u = 3), and as
suming that f2 = .15, had power of .69 for the F test of the sample R~. 8 • 
What N would be necessary for power of .80? The specifications are: 
a= .01, u = 3, f2 = .15, power= .80. 
Table 9.4.1 (for a = .01) in block u = 3 for column power = .80 gives 
for the trial value of v = 120, X = 16.1. Substituting in (9.4.3) gives N =

9.4 >.TABLES AND THE DETERMINATION OF SAMPLE SIZE 447 
16.11.15 = 107, which implies v = 107 - 3 - 1 = 103. A more accurate 
value for N requires reiteration by interpolating for A between v = 60 and v 
= 120 with Equation (9.4.2): 
1160- 11103 A= 16.9- 1I60 _ 11120 (16.9- 16.1) = 16.2, 
for which N = 16.2/.15 = 108, barely different from the previous value. 
Obviously no further iteration is necessary. 
9.18 A clinical psychologist is planning a research on the prediction of 
success in psychotherapy from demographic, psychological test and projec
tive technique data routinely gathered at intake. This collection of predictive 
factors (set B) are expressed as 20 ( = u) IVs. She posits that they will ac
count for some .16 ( = R~. 8 ) of the variance in consensus ratings of success 
(Y), and wishes to ascertain the sample size necessary for the F test at a = .05 
to have power = .90. Thus, 
a= .05, u = 20, R~. 8 = .16, power= .90. 
Table 9.4.2, in block v = 20 for power = .90 gives for the trial value ofv 
= 120 (again), A = 29.6. Substituting in (9.4.4) gives N = 29.6 (1 - .16)/ .16 
= 155, which implies v = 155 - 20 - 1 = 134. Reiterating, we find with 
Equation (9.4.2) that for v = 134, interpolating between v = 120 and oo, that 
A = 29.6 - 1112~1~2~1134 (29.6 - 26.1) = 29.2, 
whichvia(9.4.4)yieldsN = 29.2(1- .16)/.16 = 153.Sincethishardlydif
fers from the previous value, no further iteration is necessary. She finds this 
N rather large given the expected rate of case acquisition. 
She then reconsiders the problem. She knows that there is much redun
dancy among the 20 IVs, and that some of them are only marginally relevant 
to Y. She notices that the A. tables clearly show that for any given level of 
power, as u increases, A increases and thus (since A is a positive linear func
tion of N) N increases. She decides to reduce her 20 IVs to four by some com
bination of a priori judgment and factor analysis. She expects that, having 
captured much ofthe criterion relevant variance in the reduced set of IVs,the 
population R~. 8 will only be reduced to .12. The revised specifications are: 
a= .05, u = 4, Rt. 8 = .12, power =.90.

Table 9.4.1 
£ A values of the F Test as a Function of Power, u, and v 
a= .01 
--
Power 
u v .25 .50 .60 2/3 .70 .75 .80 .85 .90 .95 .99 
20 4.3 7.8 9.4 10.7 11.3 12.5 13.8 15.4 17.6 21.1 28.5 
60 3.9 7.0 8.4 9.5 10.0 11.0 12.2 13.6 15.6 18,7 25.2 
120 3.8 6.8 8.1 9.2 9.8 10.7 11.9 13.3 15.1 18.1 24.5 \0 
00 3.6 6.6 8.0 9.0 9.6 10.6 11.7 13.0 14.9 17.8 24.0 
~ 
2 20 5.9 10.3 12.3 13.8 14.6 16.0 17.6 19.5 22.1 26.2 34.9 c: 
t"' 
60 5.0 8.8 10.5 11.7 12.4 13.6 14.9 16.5 18.7 22.2 29.5 ::J 
120 4.9 8.4 10.0 11.2 11.9 13.0 14.3 15.9 18.0 21.3 28.0 ., 
t"' 
00 4.7 8.2 9.8 10.9 11.8 12.6 13.9 15.4 17.4 20.6 27.4 ttl 
~ 
3 20 7.2 12.3 14.6 16.3 17.3 18.8 20.6 22.8 25.7 30.4 40.1 ttl 
0 
60 6.0 10.2 12.0 13.4 14.2 15.4 16.9 18.7 21.1 24.9 32.8 ~ 
ttl 
120 5.7 9.7 11.4 12.8 13.5 14.7 16.1 17.8 20.1 23.7 31.2 en en 
00 5.4 9.3 11.0 12.3 13.0 14.1 15.5 17.1 19.2 22.7 29.8 0 z 
4 20 8.4 14.2 16.7 18.6 19.7 21.4 23.4 25.8 29.0 34.1 44.7 > 
60 6.7 11.3 13.4 14.9 15.7 17.0 18.6 20.6 23.1 27.1 35.6 z 0 
120 6.4 10.7 12.6 14.1 14.8 16.1 17.6 19.4 21.8 25.7 33.6 n 
00 6.1 10.1 12.0 13.4 14.1 15.3 16.7 18.5 20.7 24.3 31.8 0 
~ 
~ 
5 20 9.5 15.9 18.7 20.8 21.9 23.8 25.9 28.6 32.1 37.6 49.1 ttl 
t"' 
60 7.5 12.4 14.6 16.2 17.0 18.5 20.2 22.2 24.9 29.2 38.1 > 
120 7.0 11.7 13.7 15.2 16.0 17.4 18.9 20.9 23.4 27.4 35.7 -! 
0 
00 6.6 11.0 12.9 14.3 15.1 16.4 17.9 19.7 22.0 25.8 33.5 z 
6 20 10.5 17.5 20.5 22.8 24.0 26.1 28.4 31.3 35.0 41.0 53.3 > z 
60 8.1 13.4 15.7 17.4 18.3 19.8 21.6 23.8 26.6 31.1 40.4 > t"' 
120 7.6 12.5 14.6 16.2 17.1 18.5 20.2 22.2 24.8 29.0 37.7 -< en 
00 7.1 11.8 13.7 15.2 16.0 17.3 18.9 20.7 23.2 27.0 35.0 rii

7 20 11.5 19.1 22.4 24.8 26.1 28.3 30.8 33.9 37.9 44.2 57.4 10 
60 8.8 14.3 16.7 18.5 19.5 21.1 23.0 25.2 28.2 32.9 42.5 ~ 
120 8.1 13.3 15.5 17.2 18.1 19.6 21.3 23.4 26.1 30.5 39.4 
7.6 12.4 14.5 16.0 16.8 18.2 19.8 21.7 24.2 28.2 36.4 >' 00 
-l 
> 8 20 12.5 20.7 24.1 26.7 28.1 30.5 33.1 36.4 40.7 47.4 61.3 til 
t"' 60 9.4 15.2 17.7 19.6 20.6 22.3 24.2 26.6 29.7 34.6 44.6 tr1 
120 
Cll 
8.6 14.0 16.4 18.1 19.0 20.6 22.3 24.5 27.4 31.9 41.0 > 
00 8.0 13.0 15.1 16.7 17.6 19.0 20.6 22.6 25.2 29.3 37.7 z 
t::) 
9 20 13.5 22.2 25.9 28.6 30.1 32.6 35.4 38.9 43.4 50.5 65.1 -l 
:I: 60 9.9 16.1 18.7 20.7 21.7 23.5 25.5 27.9 31.1 36.2 46.6 tr1 
120 9.1 14.7 17.1 18.9 19.9 21.5 23.4 25.6 28.5 33.2 42.7 t::) 
00 8.4 13.6 15.8 17.4 18.3 19.8 21.4 23.5 26.1 30.3 38.9 ~ tr1 
10 20 14.5 23.7 27.6 30.5 32.1 34.7 37.7 41.3 46.1 53.6 69.0 
::0 
::::: 
60 10.5 16.9 19.7 21.7 22.8 24.6 26.7 29.2 32.5 37.8 48.5 z 
120 9.6 15.4 17.9 19.8 20.8 22.4 24.3 26.6 29.7 34.4 44.2 ~ 
00 8.8 14.1 16.4 18.1 19.0 20.5 22.2 24.3 27.0 31.3 40.0 0 
11 20 15.4 25.2 29.3 32.4 34.0 z 36.8 39.9 43.7 48.7 56.6 72.8 0 
60 11.0 19.5 22.6 24.9 26.1 28.2 30.6 33.5 37.2 43.2 55.3 'Tl 
Cll 
120 10.0 16.1 18.6 20.5 21.6 23.3 25.2 27.6 30.7 35.6 45.7 > 
00 9.1 14.6 17.0 18.7 19.6 21.1 22.9 25.0 27.8 32.2 41.1 ::::: 
'1:1 
t"' 
12 20 16.4 26.6 31.0 34.2 35.9 38.8 42.1 46.1 51.4 59.6 76.5 tr1 
60 11.6 18.5 21.4 23.6 24.8 26.7 29.0 31.7 35.2 40.8 52.1 
Cll 
N 120 10.5 16.7 19.4 21.3 22.4 24.1 26.2 28.6 31.8 36.8 47.1 tr1 
00 9.5 15.1 17.5 19.3 20.2 21.8 23.6 25.7 28.6 33.0 42.1 
13 20 17.3 28.1 32.7 36.0 37.8 40.8 44.3 48.5 54.0 62.6 80.2 
60 12.1 19.3 22.3 24.5 25.7 27.8 30.1 32.9 36.5 42.2 53.9 
120 10.9 17.3 20.0 22.0 23.1 24.9 27.0 29.5 32.8 37.9 48.4 
00 9.8 15.6 18.0 19.8 20.8 22.4 24.2 26.4 29.3 33.8 43.1 
(Continued) t \C

.Q. 
Table9.4.1 (Continued) ~ 
Power 
u v .25 .50 .60 2/3 .70 .75 .80 .85 .90 .95 .99 
14 20 18.3 29.5 34.3 37.8 39.7 42.9 46.5 50.8 56.6 65.5 83.8 
60 12.6 20.0 23.2 25.5 26.7 28.8 31.2 34.0 37.8 43.7 55.6 
120 11.3 17.9 20.7 22.8 23.9 25.7 27.9 30.4 33.8 39.0 49.8 
00 10.1 16.0 18.5 20.4 21.3 23.0 24.8 27.1 30.3 34.6 44.0 
"' 15 20 19.2 31.0 36.0 39.6 41.6 44.9 48.7 53.2 59.1 68.5 87.5 ~ 
60 13.1 20.8 24.0 26.4 27.7 29.8 32.2 35.2 39.0 45.1 57.4 c: 
120 11.7 18.5 21.4 23.5 24.7 26.5 28.7 31.3 34.8 40.1 51.1 
I""' 
~ 
00 10.4 16.5 19.0 20.9 21.9 23.5 25.4 27.7 30.7 35.4 44.9 ~ 
I""' 
18 20 22.0 35.3 40.9 45.0 47.2 50.9 55.1 60.1 66.8 77.2 98.4 m 
lil' 
60 14.6 22.9 26.4 29.0 30.4 32.7 35.3 38.5 42.7 49.1 62.3 m 0 120 12.8 20.2 23.3 25.5 26.7 28.8 31.1 33.9 37.5 43.2 54.8 lil' 
11.3 17.7 20.4 22.3 23.4 25.1 27.1 29.5 32.7 37.5 47.5 m 
00 Vl Vl 
20 20 23.8 38.1 44.1 48.5 50.9 54.8 59.3 64.8 71.9 83.0 105.6 0 z 60 15.5 24.4 28.1 30.8 32.2 34.6 37.4 40.7 45.1 51.8 65.6 > 120 13.6 21.3 24.5 26.8 28.1 30.2 32.6 35.5 39.3 45.2 57.2 z 
0 
00 11.8 18.5 21.2 23.2 24.3 26.1 28.2 30.6 33.9 38.9 49.0 (') 
0 
24 20 27.4 43.7 50.5 55.5 58.2 62.7 67.8 73.9 81.9 94.4 119.8 lil' 
60 17.4 27.1 31.2 34.1 35.7 38.3 41.3 45.0 49.7 57.0 71.9 lil' m 
120 15.0 23.4 26.8 29.4 30.7 33.0 35.6 38.7 42.7 49.0 61.8 I""' 
> 
00 12.8 19.9 22.8 24.9 26.1 27.9 30.1 32.7 36.1 41.3 51.9 ~ 
-0 
30 20 32.8 52.1 60.1 65.9 69.1 74.3 80.3 87.5 96.8 111.4 141.0 z 
60 20.1 31.1 35.7 39.0 40.8 43.7 47.1 51.1 56.4 64.5 81.0 > z 
120 14.5 23.4 27.1 29.7 31.2 33.6 36.3 39.6 43.9 50.6 64.0 > I""' 
00 14.1 21.8 24.9 27.2 28.4 30.4 32.7 35.5 39.1 44.6 55.9 -< Vl 
r.;;

\C) 
~ 
>" 
....,) 
> = t"" 
ttl 
fl) 
> 
40 20 41.7 65.9 75.9 83.2 87.1 93.6 101.0 109.9 121.5 139.5 176.1 z 
0 
60 24.4 37.5 42.9 46.8 48.9 52.4 56.3 61.0 67.1 76.6 95.7 ....,) 
120 20.0 30.9 35.3 38.5 40.2 43.1 46.3 50.1 55.2 62.9 78.5 ::r: ttl 
QO 16.1 24.5 28.0 30.5 31.8 34.0 36.6 39.6 43.5 49.5 61.6 
~ 48 20 48.8 76.9 88.5 96.9 101.4 108.9 117.5 127.7 141.2 161.9 203.9 
60 27.8 42.5 48.5 52.9 55.2 59.1 63.5 68.7 75.5 88.0 107.0 "' 3::: 120 22.6 34.4 39.2 42.7 44.6 47.7 51.2 55.4 60.9 69.3 86.2 
~ 
QO 17.5 26.5 30.2 32.9 34.3 36.6 39.3 42.5 46.6 52.9 65.6 
60 20 59.4 93.4 107.3 117.4 122.9 131.9 142.2 154.5 170.5 195.4 245.6 -0 
60 32.9 50.0 56.9 62.0 64.7 69.1 74.1 60.2 88.0 100.0 124.0 z 
0 120 26.2 39.6 45.1 49.0 51.1 54.6 58.5 63.3 69.4 78.8 97.5 ..., 
QO 19.4 29.2 33.2 36.0 37.6 40.1 43.0 46.4 50.8 57.6 71.1 
fl) 
> 
120 20 112.3 175.3 201.0 219.6 229.7 246.2 265.0 287.5 316.8 362.0 453.3 3::: 
"a 
60 57.3 86.1 97.7 106.0 110.5 117.7 126.0 135.8 148.4 167.9 206.4 t"" 
ttl 
120 42.9 63.9 72.2 78.2 81.5 86.8 92.7 99.8 109.0 123.0 150.6 ~ 
QO 26.7 39.6 44.7 48.4 50.4 53.7 57.4 61.7 67.4 76.1 93.3 N ttl 
~ 
~""'

Table 9.4.2 ""' Ul 
;>,.Values of the F Test as a Function of Power, u, and v N 
a= .05 
---
Power 
u v .25 .50 .60 213 .70 .75 .80 .85 .90 .95 .99 
20 1.9 4.1 5.3 6.2 6.7 7.5 8.5 9.7 11.4 14.1 20.1 
60 1.7 3.9 4.9 5.8 6.2 7.0 7.9 9.1 10.6 13.2 18.7 
120 1.7 3.8 4.9 5.7 6.2 6.9 7.8 9.0 10.5 13.0 18.4 \0 
00 1.6 3.8 4.9 5.7 6.2 6.9 7.8 9.0 10.5 13.0 18.4 3:: 
2 20 2.6 5.7 7.1 8.2 8.9 9.9 11.1 12.6 14.6 17.9 24.9 c: 
("" 
60 2.3 5.1 6.4 7.4 8.0 8.9 10.0 11.3 13.2 16.1 22.4 ""! 
120 2.3 5.0 6.3 7.2 7.8 8.7 9.7 11.1 12.8 15.7 21.8 :a 
("" 
00 2.2 5.0 6.2 7.2 7.7 8.6 9.6 10.9 12.7 15.4 21.4 m 
)11:1 
3 20 3.2 6.9 8.6 9.9 10.6 11.8 13.2 14.9 17.2 20.9 28.7 m 
Cl 
60 2.8 6.0 7.5 8.6 9.3 10.3 11.5 13.0 15.0 18.3 25.1 )11:1 
m 
120 2.7 5.8 7.3 8.4 9.0 10.0 11.1 12.6 14.5 17.7 24.3 til til 
00 2.7 5.8 7.2 8.2 8.8 9.8 10.9 12.3 14.2 17.2 23.5 0 z 
4 20 3.8 8.0 9.9 11.4 12.2 13.5 15.0 16.9 19.5 23.5 32.1 > 
60 3.3 6.8 8.5 9.7 10.4 11.5 12.8 14.4 16.6 20.1 27.4 z 
I:) 
120 3.1 6.6 8.1 9.3 10.0 11.0 12.3 13.9 16.0 19.3 26.3 ('} 
3.1 6.4 7.9 9.1 9.7 10.7 11.9 13.4 15.4 18.6 25.2 0 
00 )11:1 
)11:1 
5 20 4.4 9.0 11.1 12.7 13.6 15.0 16.7 18.8 21.6 26.0 35.2 tr1 
60 3.7 7.5 9.3 10.6 11.3 12.6 14.0 15.7 18.0 21.7 29.4 [;;: 
120 3.5 7.2 8.9 10.1 10.8 12.0 13.3 15.0 17.2 20.7 28.1 ::l 
0 
00 3.4 7.0 8.6 9.8 10.5 11.6 12.8 14.4 16.5 19.8 26.7 z 
> 
6 20 4.9 10.0 12.3 14.0 15.0 16.5 18.4 20.6 23.6 28.3 38.2 z 
60 4.0 8.2 10.1 11.5 12.2 13.5 15.0 16.9 19.3 23.1 31.2 > ("" 
120 3.8 7.8 9.6 10.9 11.6 12.8 14.3 16.0 18.3 22.0 29.7 -< til 
00 3.6 7.5 9.2 10.4 11.1 12.3 13.6 15.3 17.4 20.9 28.0 Cii

7 20 5.4 11.0 13.4 15.3 16.3 18.0 19.9 22.3 25.5 30.5 41.0 IC 
60 4.4 8.8 10.8 12.3 13.1 14.5 16.0 17.9 20.5 24.5 33.0 :... 
120 4.1 8.3 10.2 11.6 12.4 13.6 15.1 16.9 19.4 23.2 31.2 >' 
00 3.9 8.0 9.7 11.0 11.8 13.0 14.4 16.0 18.3 21.8 29.2 '"'I 
> 
8 20 5.9 11.9 14.5 16.5 17.6 19.4 21.5 24.0 27.4 32.7 43.8 = r" 
60 4.7 9.4 11.5 13.0 13.9 15.3 17.0 19.0 21.6 25.8 34.6 ttl en 
120 4.4 8.8 10.8 12.2 13.1 14.4 15.9 17.8 20.3 24.3 32.6 > 
4.2 8.4 10.2 11.6 12.3 13.6 15.0 16.8 19.1 22.7 30.4 z 
00 t:l 
9 20 6.4 12.8 15.6 17.7 18.9 20.8 23.0 25.7 29.2 34.8 46.6 '"'I 
:c 
60 5.0 10.0 12.2 13.8 14.7 16.2 17.9 20.0 22.7 27.1 36.2 ttl 
0 120 4.7 9.3 11.4 12.9 13.7 15.1 16.7 18.7 21.3 25.4 33.9 ~ 
00 4.2 8.8 10.7 12.1 12.9 14.2 15.6 17.4 19.8 23.6 31.4 ttl ,a 
10 20 6.9 13.7 16.7 18.9 20.1 22.1 24.4 27.3 31.0 37.0 49.2 ::: 
60 5.3 10.5 12.8 14.5 15.4 17.0 18.7 20.9 23.8 28.3 37.7 z > 120 5.0 9.8 11.9 13.5 14.3 15.8 17.4 19.5 22.1 26.4 35.2 :::! 
00 4.4 9.2 11.2 12.6 13.4 14.7 16.8 18.1 20.5 24.4 32.4 0 z 
11 20 7.3 14.6 17.7 20.0 21.3 23.4 25.9 28.9 32.8 39.0 51.9 0 't1 
60 5.6 11.0 13.4 15.2 16.1 17.7 19.6 21.8 24.8 29.5 39.2 en 
120 5.2 10.2 12.4 14.0 14.9 16.4 18.1 20.2 23.0 27.3 36.4 > ::: 
00 4.9 9.6 11.6 13.1 13.9 15.2 17.3 18.7 21.2 25.1 33.3 
"" r" 
12 20 7.8 15.4 18.7 21.2 22.5 24.8 27.3 30.5 34.6 41.1 54.5 ttl 
en 
60 5.9 11.6 14.0 15.9 16.9 18.5 20.4 22.7 25.8 30.6 40.6 N 
120 5.4 10.6 12.9 14.6 15.5 17.1 18.8 21.0 23.8 28.3 37.5 ttl 
00 5.1 9.9 12.0 13.5 14.4 15.7 17.8 19.3 21.8 25.9 34.2 
13 20 8.3 16.3 19.8 22.4 23.7 26.1 28.7 32.0 36.3 43.1 57.1 
60 6.2 12.1 14.6 16.5 17.5 19.2 21.2 23.6 26.8 31.7 42.0 
120 5.7 11.1 13.4 15.1 16.1 17.6 19.5 21.7 24.6 29.2 38.6 
00 5.3 10.2 12.4 13.9 14.8 16.2 17.8 19.8 22.4 26.5 35.0 
A. u. (Continued) ~

Table 9.4.2 (Continued) ~ olio. 
Power 
u v .25 .50 .60 213 .70 .75 .80 .85 .90 .95 .99 
14 20 8.7 17.1 20.8 23.5 24.9 27.4 30.2 33.6 38.0 45.1 59.6 
60 6.5 12.6 15.2 17.2 18.2 20.0 22.0 24.5 27.7 32.8 43.4 
120 5.9 11.5 13.9 15.7 16.6 18.2 20.1 22.4 25.3 30.0 39.7 
CX> 5.5 10.6 12.7 14.3 15.2 16.7 18.3 20.4 23.0 27.2 35.8 
10 
15 20 9.2 18.0 21.8 24.6 26.1 28.7 31.6 35.1 39.8 47.1 62.2 3: 60 6.7 13.1 15.8 17.8 18.9 20.7 22.8 25.3 28.7 33.9 44.7 c: 
120 6.1 11.9 14.3 16.2 17.2 18.8 20.7 23.1 26.1 30.9 40.8 I"" 
:::! 
CX> 5.6 10.9 13.1 14.7 15.6 17.1 18.8 20.9 23.6 27.8 36.6 "'0 
I"" 
18 20 10.5 20.5 24.8 27.9 29.6 32.5 35.7 39.7 44.9 53.0 69.8 I'll 
:;o 
60 7.5 14.5 17.4 19.6 20.8 22.8 25.0 27.8 31.4 37.0 48.6 I'll 
0 120 6.8 13.0 15.7 17.6 18.7 20.5 22.5 25.0 28.2 33.3 43.8 :;o 
CX> 6.1 11.7 14.1 15.8 16.8 18.3 20.1 22.3 25.2 29.6 38.8 I'll 
Vl Vl 
20 20 11.4 22.2 26.8 30.1 32.0 35.0 38.5 42.7 48.3 57.0 74.8 0 
60 8.1 15.4 18.5 20.8 22.1 24.1 26.5 29.4 33.2 39.1 51.2 z > 120 7.2 13.7 16.5 18.6 19.7 21.6 23.7 26.3 29.6 34.9 45.8 z 
6.4 12.3 14.7 16.5 17.5 19.1 21.0 23.2 26.1 30.7 40.1 0 CX> 
8 24 20 13.2 25.5 30.7 34.5 36.6 40.0 43.9 48.7 54.9 64.7 84.7 :;o 
60 9.1 17.2 20.6 23.1 24.5 26.7 29.3 32.5 36.6 43.0 56.0 :;o 
I'll 
120 8.0 15.1 18.2 20.4 21.6 23.6 25.9 28.6 32.3 37.9 49.5 ~ 
CX> 7.0 13.3 15.9 17.8 18.8 20.5 22.5 24.8 27.9 32.8 42.6 o-i 
0 
30 20 15.9 30.4 36.5 41.0 43.4 47.4 52.0 57.6 64.9 76.2 99.4 z 
60 10.5 19.8 23.6 26.6 28.0 30.5 33.4 36.9 41.5 48.6 63.1 > z 
120 9.1 17.1 20.5 22.9 24.3 26.5 29.0 32.0 36.0 42.2 54.7 > I"" 
CX> 7.8 14.6 17.4 19.5 20.6 22.4 24.5 27.1 30.4 35.5 45.9 -< Vl 
Cii

\0 
:.:.. 
>"' 
;! 
til 
t'"' tTl 
til 
> 40 20 20.2 38.5 46.1 51.7 54.7 59.7 65.4 72.3 81.3 95.3 123.7 z 
60 12.9 23.9 28.5 31.9 33.7 36.7 40.1 44.1 49.5 57.8 74.5 0 
--! 
120 10.9 20.2 24.1 26.9 28.4 31.0 33.8 37.3 41.8 48.8 63.0 ::t: tTl 
00 9.0 16.6 19.7 22.5 23.2 25.2 27.6 30.3 33.9 39.5 50.8 g 
48 20 23.7 44.9 53.8 60.2 63.7 69.5 76.0 84.0 94.3 110.4 143.0 --! tTl 
60 14.7 27.1 32.3 36.0 38.1 41.4 45.2 49.7 55.6 64.8 83.3 :;o 
120 12.2 22.5 26.8 29.9 31.6 34.3 37.5 41.3 46.2 53.8 69.1 ~ 
00 9.8 18.0 21.3 23.8 25.1 27.2 29.7 32.6 36.5 42.4 54.3 ~ --! 
60 20 26.6 51.7 62.0 69.6 73.7 80.4 88.2 97.4 109.5 128.3 166.3 0 
60 19.9 35.0 41.1 45.5 47.9 51.9 56.3 61.7 68.7 79.4 101.0 z 
120 14.2 26.0 30.9 34.4 36.3 39.4 42.9 47.1 52.7 61.2 78.2 0 .., 
00 10.9 19.9 23.5 26.2 27.6 29.9 32.6 35.8 39.9 46.3 59.0 til 
> 
120 20 49.9 96.4 115.4 129.3 136.8 156.7 163.1 179.9 201.7 235.5 303.9 ~ "1:1 
60 30.5 55.3 65.2 72.4 76.3 82.6 89.7 98.3 109.3 126.2 159.9 t'"' tTl 
120 23.5 42.2 49.7 55.1 58.0 62.7 68.1 74.5 82.8 95.5 120.7 til 
00 15.2 27.2 32.0 35.5 37.3 40.4 43.9 48.0 53.4 61.6 78.1 N tTl 
a

456 9 MULTIPLE REGRESSION AND CORRELATION ANALYSIS 
Table 9.4.2 gives for block u = 4, power = .90, at a trial value v = 120, 
).. = 16.0. Formula (9.4.4) now gives N = 16.0 (1 - .12)/.12 = 117. Reiter
ating would produce little if any change. This tactic has thus resulted in a re
duction inN demand from 153 to 117, that is, by 240Jo. 
The increase in ).., and therefore with N as u increases, which is apparent 
in the tables, is a statistical expression of the principle of parsimony in the 
philosophy of science. The fact that computers can easily cope with large 
numbers of IVs in MRC should not mislead the researcher into the belief 
that his investigation can. Not only does power suffer (or theN demand in
crease) when u is large, but the rate of spurious rejections of null hypotheses 
(experimentwise a) increases as well (Cohen & Cohen, 1983, pp. 166-169). 
9.19 A behavioral scientist, working in a relatively uncharted area, 
plans to relate a set of 5 IVs to a dependent variable using MRC. With no 
clear idea of what the population R~. 8 is likely to be, he determines the necl 
essary N for a range of possible R~. 8 values. Using power = .80, and a = 
.01 and .05, he consults Tables 9.3.1 and 9.3.2 and using Equations (9.4.2) 
and (9.4.4) generates the following table of N's: 
R~. 8 .02 .05 
a = .01 884 347 
a = .05 632 248 
.10 .15 
166 108 
121 78 
.20 .25 .30 .35 
77 60 50 41 
57 44 36 30 
Let us assume that, upon reviewing this table, he narrows down the prob
lem by deciding to use a = .OS as his criterion. He then may reconsider his 
sense of the likely magnitude of R~. 8 and decide, somewhat uncertainly, to 
posit it to be .1 0 (let us say), and use N = 120. 
A Bayesian-inspired alternative procedure is worth consideration. In
stead of expressing his alternative hypothesis as a point (R~.a = .10), he 
may express it as a distribution of subjective probabilities among the Rta by 
assigning P (probability) values to the alternative R~. 8 possibilities such that 
the P values add up to 1.00. He has enough of an idea of the likely strength 
of the effect to consider some values of R~. 8 to be much more likely than 
others, and even to scale these in this manner. For simplicity, let us assume 
that he rules out completely (assigns P = 0 to) R~. 8 values outside the range 
of .05 to .15, and within that range, assigns P.os = .3, P.10 = .5, and P.1s = 
.2. He then uses the Pi as weights to yield a value of N, e.g., 
(9.4.4) 
which, for these data and subjective Pis, yields N = .3(248) + .5(120) + 
.2(78) = 150. A similar procedure may be used in subjectively weighting 
power values as a function of a fixed N over a range of ESs into a single esti-

9.4 >.TABLES AND THE DETERMINATION OF SAMPLE SIZE 457 
mate of power. Of course, these Bayesian-like procedures may be used for 
any statistical test, not just those of MRC. 
Finally, however one proceeds in the end, the generation of tables of N 
such as the above is recommended for coping with the problem of making 
decisions about N in experimental planning. 
9.20 In example 9.5, a Case 0 MRC power analysis was performed on a 
teaching methods problem, previously analyzed by the analysis of variance 
methods of Chapter 8 in example 8.1. The original specifications yielded 
power = .51 (.52 in example 8.1) for four groups (hence u = 3) of 20 cases 
each (hence N = 80), at a = .OS with f = .28. When redone as an analysis of 
variance problem in determining the sample size necessary for power = .80 
(example 8.10), it was found that then per group would be 35.9 ( = 36), soN 
= 143.6 ( = 144). Redoing this now as a Case 0 MRC problem in determin
ing N, the specifications are: 
a= .OS, u = 3, 12 = .0784, power= .80. 
Table 9.4.2 gives for u = 3, power = .80, at trial v = 120,). = II. I. For
mula (9.4.3) gives N = 11.1/.0784 = 142, which does not change on itera
tion using (9.4.2), and is in good agreement with the value found in example 
8.10. 
9.4.2 CASE 1: TEST OF R~·A,B - R~·A• MODEL I ERROR. In the test of 
the increase in R2 that occurs when set B (containing u IVs) is added to set A 
(containing w IVs), the PVE is I - RtA.a - R~·A• and its df given by for
mula (9.3. 7) as v = N - u - w - 1. Substituting this in formula (9.4.1) and 
solving for N gives 
(9.4.6) ). 
N = f2 + w. 
If 12 is expressed as a function of R~.A and R~·A,a as given for Case I in 
(9.2.3), 
(9.4.7) 
Expressing the Case I 12 as a function of the squared multiple partial correla
tions, R~a-A• as given by formula (9.2.7), gives 
(9.4.8) N = ).(1 - R~a-A) R2 + w. 
YB•A

458 9 MULTIPLE REGRESSION AND CORRELATION ANALYSIS 
As in Case 0, A is found by entering Table 9.4.1 (for a = .01) or Table 
(9.4.2) (for a = .05) in block u (the number of IVs in set B) and the column 
for the specified power. For v we select a trial value, usually v = 120, enter 
the trial A in one of the above three formulas for N, and iterate if necessary 
using Formula (9.4.2), as illustrated in the previous examples. 
For the special Case 1-1, where a single IV, X, makes up set B, N from the 
above formulas gives the necessary sample size for the t (or F) test of any of 
the partial correlation or regression coefficients of X. 
Illustrative Examples 
9.21 The sociological investigation of attitude toward socialized medi
cine addressed itself in example 9.8 to the power of the F test of education 
from which age has been partialled, using a = .01, N = 90, and positing f2 
= .16. Because of anticipated curvilinear relationships, both education and 
age were represented as power polynomials, education (set B) as a quadratic 
(u = 2), and age (set A) as a cubic (w = 3). For those specifications, the 
power for the test of B·A was found to be . 77. What N would be necessary 
for power to be .80? The specification summary is: 
a= .01, u = 2, f2 = .16, power= .80. 
Table 9.4.1 (for a = .01) gives in block u = 2, power = .80, A = 14.2 at 
trial v = 120. Substituting in Equation (9.4.6) gives N = 14.2/.16 + 3 = 92, 
which implies via (9.3.7) that v = 92 - 2 - 3 - 1 = 86. Reiterating with 
(9.4.2) yields A= 14.5 and thus N = 14.5/.16 + 3 = 94, which is four more 
cases than originally planned for the .03 increase in power. 
Now consider that in the same investigation, in example 9.17 for the Case 
0 test on age, the specifications (a = .01, u = 3, f2 = .15, power = .80) re
sulted in N = 108 cases. For this N, the power for the test on education 
partialling age may be found by determining from formula (9.3.8) that A = 
.16 (3 + 102 + 1) = 17 .0, which, from power Table 9.3.1 yields for u = 2, v 
= 102, by interpolation, power = .87. 
9.22 In another phase of the same sociological investigation of ASM 
correlates described in example 9.1 0, the effect of ethnic group membership, 
controlling (adjusting) for age and education (represented polynomially) 
was under scrutiny. This is an analysis of covariance since set B is comprised 
of 4 ( = u) artificial variates carrying information about group membership 
(in one of five groups). Set A now contains the 5 ( = w) covariate IVs carry
ing age and education information. It was posited that the covariates ac
counted for .25 ( = R~.~ of the ASM variance, to which ethnic group mem
bership added another .05, thus R~·A,B - R~.A = .05, R~·A,s = .30, and the 
Case 1 f2 of (9.2.3) is .05/(1- .30) = .0714. When to these specifications are

9.4 ). TABLES AND THE DETERMINATION OF SAMPLE SIZE 459 
added a = .01 and N = 90, it was found that the power of the F test on 
ethnicity partialling age and education (i.e., the overall F test on the adjusted 
ethnic group means of the analysis of covariance) was only .24, far less than 
had been found for age (example 9.2) and for education with age partialled 
(example 9.8). Apparently sample sizes of about 100 are too small to provide 
a good chance of demonstrating unique ("pure") ethnic group differences 
for the ES which is anticipated. Well, how large must N be for this test to 
have power = .80? The specifications are: 
a= .01, u = 4, 12 = .0714, power= .80. 
Table 9.4.1 in block u = 4 for column power = .80 gives A = 17.6 for a 
trial v = 120. Then (9.4.6) gives N = 17.6/.0714 + 5 = 251. This implies 
(9.3. 7) v = 251 - 4 - 5 - 1 = 241. Reiteration with (9.4.2) yields A = 17.1, 
hence (9.4.6) N = 17.1/.0714 + 5 = 244. This is a rather large sample, and 
it helps not a bit to use the alternative formula (9.4.7)-it gives, as it must, 
the same result. This test demands 2& times the N required by the other, and 
if N cannot be so increased, either the investigator must reconcile himself to 
a poor chance of detecting the ethnic group differences in ASM or the speci
fications must be changed. The only feasible possibility is a shift of a = .01 
to .05. In Table 9.4.2 for u = 4, trial v = 120, power = .80, we find A = 
12.3, which yields N = 12.3/.0714 + 5 = 177, which by (9.4.2) iterates toN 
= 176. This is a substantial reduction from 244, but still twice the number 
for .80 power in the other two tests. 
9.23 In the study described in example 9.11, three different methods of 
infant day care assigned to different centers were to be compared on various 
outcome criteria after controlling for socioeconomic status, family composi
tion, ethnic group membership, and age at entry (set A, w = 8). Set 8 con
tains the 2 ( = u) IVs which code group (method, center) membership. For a 
given criterion, the ES for methods was expressed as a squared multiple par
tial correlation: R~B·A = .10, i.e., lOOJo of the set A-adjusted criterion vari
ance was expected to be accounted for by method group membership. As de
scribed there, N was fixed and power then found. Now we assume that the 
planning, including the decision as to N, is done in advance (as it ideally 
should be). Assume that a = .01, and that the power desired is .90. The 
complete specifications are thus: 
a= .01, u = 2, R~B·A = .10, power= .90. 
In Table 9.4.1, for u = 2, power= .90, we find A= 18.0 forthetrialv = 
120. Since ES is expressed as R~. 8 , Equation (9.4.8) is used: N = 18.0 (1 -
.10)/ .10 + 8 = 170, which iterates to 169.

460 9 MULTIPLE REGRESSION AND CORRELATION ANALYSIS 
In investigations involving many dependent variables, hypotheses, and 
significance tests on a single sample, the power analyses of the tests will re
sult in varying N demands. These will need to be reconciled by taking into ac
count the relative importance of the tests, and the available resources in 
terms of subjects, time, and cost. In this process, it may be necessary (as we 
have already seen) to reconsider some of the specifications, particularly a 
and the power desired (see Cohen & Cohen, 1983, p. 162). 
9.24 Return yet once more to the problem in personnel selection of ex
amples 9.1 and 9.12. In the latter, a strategy was considered for dropping 
two of the five IVs in the regression equation in the interests of reducing se
lection costs by testing whether they significantly (a = .05) increase the sam
ple R2 provided by the other three, dropping them if they fail to do so. This is 
a Case 1 MRC test, with set B made up ofthe 2 ( = u) IVs under scrutiny, and 
set A of the other 3 ( = w). It was posited that all five had a population PV of 
.10 (= R~·A, 8 ), and that set B uniquely accounted for .04 (= R~·<B·A)) of 
that amount. It was found that N = 95 resulted in such low power (.42) that 
this planned strategy would be a poor one. 
We now ask what N would be required to make the nonsignificance of 
B·A an effective basis for the decision to omit the two variables. To deter
mine this, we need to decide how large a risk he would be prepared to run of 
dropping the two variables when they, in fact, added .04 to R2• This is a 
Type II error-b is the rate of failing to reject a false null hypothesis. As
sume he decides b = .10, so the power desired is .90. Now the specifications 
are complete: 
a= .05, u = 2, R~·<A·B) = .04 power = .90. 
1 - R~•A,B = .90, 
Table 9.4.2 gives A = 12.8 for u = 2, trial v = 120, power = .90. For
mula (9.4.7) then gives N = 12.8 (.90)/.04 + 3 = 291. Reiterating with v 
= 291 - 2 - 3 - 1 = 285 via (9.4.2) gives A = 12.7 and N = 289. He must 
then do a cost-benefit analysis to decide whether the cost of the research on 
N = 291 cases warrants the saving to be realized by dropping the two vari
ables with that degree of confidence (. 90) that as much as .04 of the criterion 
variance will not be lost. A lesser degree of confidence, say power = .80, 
leads to A = 9. 7, and N = 220. This is more data for his cost-benefit analy
sis: is the saving of 321f/o (relative to N = 291) worth rejection odds of only 
four to one (compared to nine to one)? 
Later in example 9.12, an alternate strategy of dropping either (or both) 
of the two IVs on grounds of nonsignificance (a = .05) was considered, pos
iting that it (X) accounted for .03 ( = r;<X·A)) of the Y variance uniquely 
among the five predictors, while the total PV accounted for was .10 ( =

9.4 >.TABLES AND THE DETERMINATION OF SAMPLE SIZE 461 
R;..A,8), as before. This is Case 1-1, since set B contains only I ( = u) IV, set 
A now containing the other 4 ( = w). It was found that for N = 95, power 
was only .33 for the two t (or F) tests. Again, we invert the problem and ask 
what N would be required for power to be .90. The specifications: 
a= .05, U = 1, r;.(X•A) = .03 power= .90. 
I - R;..A,B = .90, 
In block u = 1 of Table 9.4.2, for both v = 120 and v = oo, A = 10.5 at 
power = .90. Thus, N = 10.5 (.90)/.04 + 3 = 319 (with no iteration neces
sary). Even for power = .80, for both v = 120 and v = oo, A = 7 .8, so N = 
7.8 (.90)/.04 + 3 = 238. 
The strategy described here parallels that which may be used to "prove" 
the null hypothesis (see Section 1.5.5). Of course, H0 cannot literally be 
proved. It is usually a statement that the ES is (exactly) zero, and nothing 
short of a sample of infinite size, hence the population, can prove such a 
statement. But in many circumstances, all that is intended by "proving" the 
null hypothesis is that the ES is not necessarily zero but small enough to be 
negligible, i.e., no larger than I (Section 1.5.5). How large I is will vary with 
the substantive context. Assume, for example, that ES is expressed as 12 , and 
that the context is such as to consider 12 no larger than .02 to be negligible; 
thus I = .02. Then, one sets a large value for power, say .95, hence the Type 
II error probability, b = .05. If one then sets a at some conventionally small 
value, say .05, and specifies the appropriate value for u (say 3), the specifica
tions for the necessary N are complete, i.e.: 
a= .05, u = 3, 12 = .02, power= .95 (b = .05). 
For a trial value of v = oo, Table 9.4.2 gives for v = 3 and power = .95, 
A = 17 .2, hence (for Case 0) N = 860, which iterates toN = 863. If one then 
draws that large a sample, and performs the F test, if it proves to be not sig
nificant, then one can accept as "proven," not the H0:12 = 0, but rather the 
proposition that 12 is negligibly small, i.e., not as large as .02 ( = 1), since if it 
were that large, the probability of rejecting it was .95. Thus, the risk of fail
ing to reject it, the Type II error is b = .05. By such means, we can take as 
"proven" the hypothesis that ES is negligibly small, < i, at the b level of con
fidence (not literally the null hypothesis at the a level of confidence). 
For the somewhat arbitrary specifications used above, the N required 
was at least (depending on wand z) 863. However, for any reasonably small 
value of I and reasonably large power, the necessary N for such a demonstra
tion will always be large by the usual standards of most areas of behavioral 
science. But that is what it takes to "prove" the null hypothesis. The fre
quently encountered statements in research reports that something has "no

462 9 MULTIPLE REGRESSION AND CORRELATION ANALYSIS 
effect on" or is "not related to" something else, on the strength of a nonsig
nificant result with N = 30 or 50, or 100, are clearly unwarranted, even when 
"no" is qualified, as intended, to mean negligible. They are yet further symp
toms of the relative neglect of power analysis in research inference in the be
havioral sciences. 
9.4.3 CASE 2: TEST OF R~·A,B - R~·A• MODEL 2 ERROR. The determi
nation of N proceeds here exactly as in Case 1, except that PV E is now 1 -
R~·A,a,c; set C is recruited to reduce PV E• while not involved in the defini
tion of the source of Y variance being tested. Since Model2 error dl is now v 
= N - u - w - z - 1, substituting in the general formula (9 .4.1) and solv
ing for N gives 
(9.4.9) N = >.. + w + z. f2 
Expressing Case 2 12 as a function of the three R2s involved then gives 
(9.4.10) 
As in Case 0 and 1, >.. is found by entering the table for the specified a in 
block u (the number of IVs in set B) and the column for the specified power. 
For v we select a trial value (usually v = 120, since it is the middle value of 
the span that covers most research). >.. is then entered in either (9.4.9) or 
(9.4.10) to find N, and, if necessary, the process is iterated using (9.4.2). 
Illustrative Examples 
9.25 In the research on factors associated with a length of stay (Y) in a 
psychiatric hospital (example 9 .13), three groups of variables in a causal hi
erarchy were to be considered: five demographic-socioeconomic IVs (D), 
three psychiatric history variables (H), and four symptom scale scores deter
mined at time of admission (S). The tests to be performed were forD, H•D, 
and S·D, H, this pattern reflecting the presumed causal priority of the three 
factors. Since the PVE is 1 - R~.o,H,s• the tests of D and H·D are Case 2 
tests. The significance criterion is a = .01 throughout. 
It was posited that D accounted for .10 of theY variance, H·D for .06, 
and S· D,H for .04. The additivity of semi partial R2s in this type of hierarchi
cal pattern implies that R~.o,H,s = .10 + .06 + .04 = .20, so the Model 2 
PV E = 1 - .20 = .80 throughout. For the test on H • D (letting H = set B, D 
= set A, and S = set C), the 12 from formula (9.2.4) is .06/.80 = .075. When

9.4 >.TABLES AND THE DETERMINATION OF SAMPLE SIZE 463 
N = 200, it was found that the power ofthe test on H • D was . 74. To find the 
N necessary for power to be .80, the specifications are: 
a= .01, u = 3, power= .80. 
For these specifications, Table 9.4.1 gives A = 16.1 for a trial v = 120. 
Equation (9.4.9) then gives N = 16.11.075 + 5 + 4 = 224, which through 
iteration becomes N = 220. 
The test of 0 is also a Case 2 test, since neither H nor S enter in the nu
merator of the F ratio, but are both involved in determining the PVe, i.e., 
the 3 + 4 = 7 ( = z) IVs of these two groups comprise set C, while, since no 
partialling is involved in D (set 8), set A is empty. The Case 2 f2 forD is thus 
.10/.80 = .125. For N = 200, it was found that the power of the test of D 
was .92. What N would be required for power to be .95? 
a= .01, u = 5, f2 = .125, power= .95. 
Table 9.3.1 gives (for u = 5, power= .95) A= 27.4 for v = 120, so 
(9.4.9) then gives N = 27.4/.125 + 0 + 7 = 226; iteration yields A = 26.7 
and N = 221. 
When the power of the test on S·D, H was found in example 9.13, given 
its small ES (f2 = .05), with N = 200, it was found to be only .44 at a = .01 
and .69 at a = .05. Raising N from 200 to 221 increases A from 9.6 to 10.4 
and increases power at a = .01 and .05 respectively to .49 and . 72 (interpo
lating in block u = 4 in Tables 9.3.1 and 9.3.2.) Assume then that the test of 
S·D, His to be performed at a = .05. N = 221 gives power of .72-what N is 
required to raise this to .80? 
a= .05, u = 4, power= .80. 
For these specifications, Table 9.4.2 gives X. = 12.3, which is iterated to 
12.1. This is a Case 1 test: Formula (9.4.6) gives N = 12.1/.05 + 8 = 250. 
(This may also be treated as a special case of Case 2 with set C empty, with 
the same result-see example 9.13.) Thus, if the test on S·D, His important 
to the investigation, and if the circumstances permit this increase in N, it 
would be clearly very desirable to do so. 
9.26 Example 9.14 described the power analysis of a 2 x 3 x 4 (S x G 
x K) factorial design with unequal cell frequencies as a Case 2 MRC prob
lem. It had previously been power-analyzed as an orthogonal factorial de
sign analysis of variance in example 8.6 and 8.7 and the determination of N 
for two of the F tests was demonstrated in example 8.14. We now consider 
for these two tests the determination of N when considered as Case 2 of an

464 9 MULTIPLE REGRESSION AND CORRELATION ANALYSIS 
MRC analysis. Repetition of the details of how interaction IVs are created 
and how the sets are defined is omitted here- the reader is referred to exam
ple 9.14 for these; only the highlights and specifications are given. 
Fixed factorial designs are traditionally analyzed with all main effects 
and interaction sources of Y variance removed from error, so PV E is the 
complement of the PV accounted for by all u + w + z = 23 ( = 2 x 3 x 4 
- 1) IVs which collectively carry the cell membership information. For the 
test on the G x K interaction, whose f2 was posited as .0625 and u = 6, the 
power at a = .05 was found to be .40 when (total) N = 120 was assumed. To 
attain a conventional power of .80 for this test, what N would be required? 
The relevant specifications are: 
a= .05, u = 6, f2 = .0625, power= .80. 
In Table 9.4.2, for u = 6 and power = .80, at trial v = 120, A = 14.3. 
Substitution in (9.4.9) gives N = 14.3/.0625 + 5 + 12 = 246, which upon 
iteration (9.4.2) becomes N = 241 (in close agreement with N = 240 found 
for this test in example 8.14). This large N is partly a consequence of the 
large df for G x K, u = 6. Were u = 1, the necessary N would be 143. (See 
the discussion of the power of tests of interactions in examples 8. 7 and 8.8). 
The K main effect (literally K·S, Gin a nonorthogonal design), with u = 
3 was posited to have f2 = .16 in example 9.14 (as it was in example 8.7). At 
a = .05, with N = 120, its F test was found to have power = .92. If only this 
test were considered, the experiment could be reduced in size if one were 
content to have power= .80. By how much? 
a= .05, u = 3, f2 = .16, power= .80. 
This works out to a A = 11.1 at the trial v = 120, which iterates to A = 
11.4 and, via (9.4.9), N = 11.4/.16 + 5 + 15 = 91, a reduction of 32o/o inN. 
(Unfortunately, this is not the only test to consider-we saw above that the 
G x K test requires 241 cases.) 
9.27 As the final example, we cope with the problem of setting N to 
provide an adequate test of the curvilinearity of a regression. In example 
9.15, we returned to the sociological investigation of the relationship of atti
tude toward socialized medicine (ASM = Y) to age to determine the power 
of tests which would appraise the shape of this relationship. Age was repre
sented polynomially as X, X2 , and X3, and it posited that this group of 3 IVs 
accounted for .13 of the ASM variance (hence PVE = .87). It was also pos
ited that X alone (linear age) could account for .08 of the ASM variance, the 
balance (.05) requiring the curvilinear aspects X2 and X3 • When N was taken

9.4 ). TABLES AND THE DETERMINATION OF SAMPLE SIZE 465 
as 90, at a = .01 it was found that the test of the linear component of age had 
power of only .59, but that at a = .05, it reached a satisfactory power of .80. 
The analysis of the curvilinear components proved to be another matter 
entirely. Treating X2 and X3 as set 8 (u = 2), and X as set A, R~.A.a - R~.A = 
.13 - .08 = .05, and f2 = .0575; at a = .05, u = 2, for N = 90, power was 
only .50. Even when all the .05 curvilinear variance was assigned to X2 (actu
ally X2•X), so that u was reduced from 2 to 1, power for N = 90 at a = .05 
was still only.60. 
What N would be required for the F test of the X2, X3 pair to give power 
= .80? 
a= .05, u = 2, t2 = .0575, power= .80. 
Table 9.4.2 gives for these specifications A = 9.7 which is unchanged by 
iteration, so (9.4.9) yields N = 9.7/.0575 + 1 + 1 = 171, about twice theN 
originally considered. 
Even if all the curvilinearity is assigned to X2 , u becomes 1, and for power 
= .80, N works out to 139. 
The amount of curvilinearity of ASM on age posited here is not negligi
ble-it would be readily perceived, for example, in a scatter diagram. Yet it 
would take an N of 150 - 200 for adequate power to demonstrate it statisti
cally.