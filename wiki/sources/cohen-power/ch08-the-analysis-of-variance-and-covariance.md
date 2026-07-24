---
source: "Statistical Power Analysis for the Behavioral Sciences"
author: "Jacob Cohen"
chapter: 8
title: "The Analysis of Variance and Covariance"
tags: [cohen, power-analysis, statistics]
---

# Chapter 8: The Analysis of Variance and Covariance

The Analysis of 
Variance 
8.1 INTRODUCTION AND USE 
CHAPTER 8 
This chapter deals with an entire class of problems in tests of the equality 
of a set of k population means, where k equals two or more. The methods 
of this chapter can also be used for tests of the equality of sets of mean 
d(lferences, as in tests of interactions. The test statistic is the F ratio, and 
the model is that of the test on means of" fixed effect" variates in the analysis 
of variance and covariance (Edwards, 1972; Winer, 1971; Hays, 1981). In its 
simplest form, it is a "one-way" ("randomized groups") design with equal 
n in each sample. The power and sample size tables in this chapter are de
signed for greatest simplicity in these applications (Case 0). More complicated 
designs involving fixed effects can also be power-analyzed with the help of 
these tables, as will be described below. In all cases, however, the null 
hypothesis states that the means or mean difference of specified ("fixed") 
populations are equal, or, equivalently, that "effects" defined as linear 
functions of means are all zero. Section 8.3.5 shows how power analysis 
on various tests of means, which will have been described in the context of 
the analysis of variance, can be performed in analogous analysis of co
variance designs. 
The tests here can be viewed as extensions of the tests of Chapter 2, 
where only two fixed population means are involved. Or, conversely, the 
t test on two means is, in fact, merely a special case of the F test on k means 
where k = 2, as is detailed in most statistics textbooks. As such, the same 
formal model assumptions are made: that the values in the k populations 
are normally distributed and have the same variance, u2 • It is, however, well 
273

274 8 f TESTS ON MEANS IN THE ANALYSIS OF VARIANCE AND COVARIANCE 
established that moderate violations of these assumptions have generally 
negligible effects on the validity of null hypothesis tests and power analyses. 
For evidence on the issue of the "robustness" of F tests with regard to both 
Type I and Type II error in the face of assumption violation, see Scheffe 
(1959, Chapter 10), and for a less technical summary, Cohen (1965, pp. 
114-116).1 Note that no assumption is made about the distribution of the k 
population means for fixed effects. 
The F test on means for fixed effects can occur under a variety of circum
stances for which the tables in this chapter may be used: 
Case 0. One-way analysis of variance with n's equal. This is the simplest 
design, where without other considerations, one compares k means based 
on samples of equal size. 
Case 1. One-way analysis of variance with unequal n's. 
Case 2. Tests of main effects in factorial and other complex designs. 
Case 3. Tests of interactions in factorial designs. 
Analysis of Covariance. Each of the above cases has its analog in the 
analysis of covariance. 
8.2 THE EFFECT SIZE INDEX: f 
Our need for a pure number to index the degree of departure from no 
effect (i.e., k equal population means) is here satisfied in a way related to 
the solution in Chapter 2, where there were only two means. Recall that the 
difference in means was "standardized" by dividing it by the (common) 
within-population standard deviation, i.e., 
(2.2.1) 
Since both numerator and denominator are expressed in the (frequently 
arbitrary) original unit of measurement, their ratio, d, is a pure or dimen
sionless number. 
With k;;::: 2 means such as we deal with here, we represent the spread 
of the means not by their range as above (except secondarily, see below), 
but by a quantity formally like a standard deviation, again dividing by the 
common standard deviation of the populations involved. It is thus 
1 Budescu and Applebaum (1981) have shown that when the F test is applied to samples 
from binomial and Poisson population distributions, the use of variance stabilizing transfor
mations results in little change in significance level or, in most cases, power. Budescu (1982) re
ported that for normally distributed populations with heterogeneous variances, substituting for 
a in the denominator of Equation (8.2.1) the square root of the n;-weighted population variance 
results in good power approximations. 
Also, Koele (1982) shows how to calculate power for random and mixed models, and dem
onstrates that they have much lower power than that for fixed effects. Barcikowski (1973) pro
vides tables for optimum sample size/number of levels for the random effects model.

8.2 THE EFFECT SIZE INDEX: f 
(8.2.1) f -um 
- ' u 
where, for equal n (Cases 0 and 2), 
(8.2.2) 
k 
u m = L< m; - m >2 
i=l 
k 
275 
the standard deviation of the population means expressed in original scale 
units. The values in the parentheses are the departures of the population 
means (m;) from the mean of the combined populations or the mean of 
the means for equal sample sizes (m), and are sometimes called the (fixed) 
"effects"; the a's of formulas (8.2.1) and (2.2.1) are the same, the standard 
deviation within the populations, also expressed in original scale units. f is 
thus also a pure number, the standard deviation of the standardized means. 
That is to say that if all the values in the combined populations were to be 
converted into z "standard" scores (Hays, 1973, p. 250f), using the within
population standard deviation, f is the standard deviation of these k mean z 
scores. 
f can take on values between zero, when the population means are all 
equal (or the effects are all zero), and an indefinitely large number as am 
increases relative to u. 
The structure ofF ratio tests on means, hence the index f, is "naturally" 
nondirectional (as was the index w of the preceding chapter). Only when 
there are two population means are there only two directions in which 
discrepancies between null and alternative hypotheses can occur. With 
k > 2 means, departures can occur in many "directions." The result of all 
these departures from the null are included in the upper tail rejection region, 
and, as normally used, F tests do not discriminate among these and are 
therefore nondirectional. 
f is related to an index cp used in standard treatments of power, 2 nomo
graphs for which are widely reprinted in statistical testbooks (e.g., Winer, 
1971 ; Scheffe, 1959) and books of tables (Owen, 1962). 4> standardizes by the 
standard error of the sample mean and is thus (in part) a function of the size 
of each sample, n, while f is solely a descriptor of the population. Their rela
tionship is given by 
(8.2.3) 
, 
f=--=, 
Vn 
or 
(8.2.4) 4>= fvn 
2 This use of the symbol t/> is not to be confused with its other uses in the text, as the 
fourfold-point product-moment correlation in Chapter 7 or as the arcsine transformation 
of a proportion in Chapter 6.

276 8 f TESTS ON MEANS IN THE ANALYSIS OF VARIANCE AND COVARIANCE 
The above description has, for the sake of simplicity, proceeded on the 
assumption that the sizes of the k samples are all the same. No change in 
the basic conception of f takes place when we use it to index the effect 
size for tests on means of samples of unequal size (Case I) or as an ES 
measure for tests on interactions (Case 3). In these applications, the defini
tion off as the "standard deviation of standardized means" requires some 
further elaboration, which is left to the sections concerned with these cases. 
The remainder of this section provides systems for the translation of 
f into (a) a range measure, d, and (b) correlation ratio and variance propor
tion measures, and offers operational definitions of "small," "medium," 
and "large" ES. Here, too, the exposition proceeds on the assumption of 
equal n per sample and is appropriate to the F test on means (Cases 0 and 2). 
In later discussion of Cases I and 3, qualifications will be offered, as necessary. 
8.2.1 (AND THE STANDARDIZED RANGE OF POPULATION MEANS, d. Al
though our primary ES index is f, the standard deviation of the standardized 
k population means, it may facilitate the use and understanding of this 
index to translate it to and from d, the range of standardized means, i.e., the 
distance between the smallest and largest of the k means: 
(8.2.5) 
where mm .. = the largest of the k means, 
mmin = the smallest of the k means, and 
a= the (common) standard deviation within the populations 
(as before). 
Notice that in the case of k = 2 means (n equal), the d of (8.2.5.) becomes 
the d used as the ES index for the t test of Chapter 2. The relationship be
tween f and d for 2 means is simply 
(8.2.6) f=ld, 
i.e., the standard deviation of two values is simply half their difference, 
and therefore 
(8.2.7) d=2f. 
As the number of means increases beyond two, the relationship between 
their standard deviation (f) and their range (d) depends upon exactly how 
the means are dispersed over their range. With k means, two (the largest and 
smallest) define d, but then the remaining k - 2 may fall variously over the 
d interval; thus, f is not uniquely determined without further specification 
of the pattern of separation of the means. We will identify three patterns

8.2 THE EFFECT SIZE INDEX: f 1.77 
and describe the relationship each one has to f, which is also, in general, a 
function of the number of means. The patterns are: 
I. Minimum variability: one mean at each end of d, the remaining 
k- 2 means all at the midpoint. 
2. Intermediate variability: the k means equally spaced over d. 
3. Maximum variability: the means all at the end points of d. 
For each of these patterns, there is a fixed relationship between f and 
d for any given number of means, k. 
Pattern /. For any given range of means, d, the minimum standard 
deviation, f 1, results when the remaining k - 2 means are concentrated at 
the mean of the means (0 when expressed in standard units), i.e., half-way 
between the largest and smallest. For Pattern I, 
(8.2.8) '· = dJ2~ 
gives the value off for k means when the ranged is specified. For example, 
7 ( = k) means dispersed in Pattern I would have the (standardized) values 
- !d, 0, 0, 0, 0, 0, + !d. Their standard deviation would be 
'· = d J 2<~> = v.o7T4i9 = .267d, 
slightly more than one-quarter of the range. Thus, a set of 7 population 
means spanning half a within-population standard deviation would have 
f= .267(.5) = .13. 
The above gives f as a function of d. The reciprocal relationship is 
required to determine what value of the range is implied by any given (e.g., 
tabled) value off when Pattern 1 holds, and is 
(8.2.9) 
For example, for the 7 ( = k) means dispersed in Pattern 1 above, their range 
would be 
d1 = fv2(7) = fvl4 = 3.74f. 
A value off= .50 for these means would thus imply a standardized range 
of 3.74(.50) = 1.87. 
For the convenience of the user of this handbook, Table 8.2.1 gives the 
constants (c and b) relating f to d for this pattern and the others discussed 
below fork= 2(1) 16, 25, covering the power and sample size tables provided. 
Their use is illustrated later in the chapter.

278 8 F TESTS ON MEANS IN THE ANALYSIS OF VARIANCE AND COVARIANCE 
Table 8.2.1 
Constants for Transforming d to fi and f to di for Patterns j = 1, 2, 3 
fi = cid dj = bjf 
k c. Cz c, bl bz b, 
2 .500 .500 .500 2.00 2.00 2.00 
3 .408 .408 .471 2.45 2.45 2.12 
4 .354 .373 .500 2.83 2.68 2.00 
5 .316 .354 .490 3.16 2.83 2.04 
6 .289 .342 .500 3.46 2.93 2.00 
7 .267 .333 .495 3.74 3.00 2.02 
8 .250 .327 .500 4.00 3.06 2.00 
9 .236 .323 .497 4.24 3.10 2.01 
10 .224 .319 .500 4.47 3.13 2.00 
11 .213 .316 .498 4.69 3.16 2.01 
12 .204 .314 .500 4.90 3.19 2.00 
13 .196 .312 .499 5.10 3.21 2.01 
14 .189 .310 .500 5.29 3.22 2.00 
15 .183 .309 .499 5.48 3.24 2.00 
16 .177 .307 .500 5.66 .325 2.00 
25 .141 .300 .500 7.07 3.01 2.00 
Pattern 2. A pattern of medium variability results when the k means 
are equally spaced over the range, and therefore at intervals of d/(k- 1). 
For Pattern 2, the f which results from any given ranged is 
(8.2.10) f-~jk+l 
2 - 2 3(k- I) . 
For example, fork= 7, 
dJ 7+1 dJ8 
fz = 2 3(7- I} = 2 18 = .JJJd, 
i.e., 7 equally spaced means would have the values - !d, - !d, -ld, 0, + ld, 
+ !d, and + !d, and a standard deviation equal to one-third of their range.

8.2 THE EFFECT SIZE INDEX: f 179 
Note that this value for the same k is larger than f1 = .267d for Pattern I. 
For a range of half a within-population standard deviation, f2 = .333(.5) = 
.17 {while comparably, f1 = .13). 
The reciprocal relationship for determining the range implied by a 
tabled (or any other) value off for Pattern 2 is 
d = 2fJ3(k- I) (8.2.11) 2 k +I . 
For 7 means in Pattern 2, their range would be 
d2 = 2fJ 3(7 - I)= 2fJ 18 = 3f. 7+1 8 
Thus, a value of f = .50 for these equally spaced means would imply a 
standardized range of 3(.50) = 1.50). 
Table 8.2.1 gives the relevant constants {b2 and c2) for varying k, making 
the solution of formulas (8.2.10) and (8.2.11) generally unnecessary. 
Pattern 3. It is demonstrable and intuitively evident that for any given 
range the dispersion which yield~ the maximum standard deviation has the 
k means falling at both extremes of the range. When k is even, !k fall at 
- !d and the other !k fall at + !d; when k is odd, (k + I )/2 of the means 
fall at either end and the (k- 1)/2 remaining means at the other. With this 
pattern, for all even numbers of means, 
(8.2.12) 
When k is odd, and there is thus one more mean at one extreme than at 
the other, 
(8.2.13) f = dvkl=l 
3 2k 
For example, for k = 7 means in Pattern 3 (4 means at either - !d or 
+ !d, 3 means at the other), their standard deviation is 
v72 -l v48 
fJ = d 2{7) = d 14 = .495d. 
Note that f3 is larger (for k = 7) than f2 = .333d and f1 = .267d. If, 
as before, we posit a range of half a within-population standard deviation, 
fJ = .495{.5) = .25. 
The reciprocal relationship used to determine the range implied by a 
given value off when k is even is simply 
(8.2.14)

280 8 f TESTS ON MEANS IN THE ANALYSIS OF VARIANCE AND COVARIANCE 
and when k is odd, 
(8.2.15) d =f 2k 
3 v'k2- 1 . 
For the running example of k = 7 means, in Pattern 3 their range would 
be 
d = f 2(7) = f 14 = 2.02f, 
3 v72 - I v48 
so that if we posit, as before, a value off= .50, for these 7 extremely placed 
means, d3 = 2.02(.5) = 1.01, i.e., slightly more than a within-population 
standard deviation. 
As can be seen from Table 8.2.1, there is not as much variability as a 
function of k in the relationship between f and d for Pattern 3 as for the 
others. f3 is either (fork even) exactly or (for k odd) approximately id, the 
minimum value being f3 = .47ld at k = 3. 
This section has described and tabled the relationship between the 
primary ES index for the F test, f, the standard deviation of standardized 
means, and d, the standardized range of means, for three patterns of dis
tribution of the k means. This makes it possible to use d as an alternate 
index of effect size, or equivalently, to determine the d implied by tabled 
or other values off, and f implied by specified values of d. (The use of d 
will be illustrated in the problems of Sections 8.3 and 8.4) The reader is 
reminded that these relationships hold only for equal sample sizes (Cases 
0 and 2). 
8.2.2 f, THE CORRELATION RATIO, AND PROPORTION OF VARIANCE. 
Expressing f in terms of d provides one useful perspective on the appraisal 
of effect size with multiple means. Another frame of reference in which to 
understand f is described in this section, namely, in terms of correlation 
between population membership and the dependent variable, and in the 
related terms of the proportion of the total variance (PV) of the k populations 
combined which is accounted for by population membership. 
Just as the d of this chapter is a generalization to k populations of the d 
used as an ES index fort tests on two means of Chapter 2, so is 1J (eta), 
the correlation ratio, a similar generalization of the Pearson r, and TJ 2 a 
generalization of r 2, the proportion of variance (PV) accounted for by 
population membership. 
To understand TJ 2 , consider the set of k populations, all of the same 
variance, u 2, but each with its own mean, m; . The variance of the means

8.2 THE EFFECT SIZE INDEX: f lSI 
um 2 is some quantity which differs from zero when the k means are not all 
equal. If we square both sides of formula (8.2.1 ), we note that 
(8.2.16) 
is the ratio of the variance of the means to the variance of the values within 
the populations. 
Now consider that the populations are combined into a single "super
population •• whose mean ism (the mean of the population m1's when the 
populations are considered equally numerous; otherwise, their mean when 
each m 1 is weighted by its population size). The variance of the" superpopula
tion," or total variance (ut 2), is larger than the within-population variance 
because it is augmented by the variance of the constituent population means. 
It is simply the sum of these two variances: 
(8.2.17) 
We now define TJ 2 as the proportion of the total superpopulation variance 
made up by the variance of the population means: 
(8.2.18) 
The combination of this formula with formula (8.2.16) and some simple 
algebraic manipulation yields 
(8.2.19) 
and 
(8.2.20) TJ = J~ :
2
fl. 
Thus, a simple function of f 2 yields TJ 2 , a measure of dispersion ofthe 
m1 and hence of the implication of difference in population membership to 
the overall variability. When the population means are all equal, um 2 and 
hence f 2 is zero, and 7J2 = 0, indicating that none of the total variance is due 
to difference in population membership. As formula (8.2.18) makes clear, 
when all the cases in each population have the same value, u2 = 0, and all 
of the total variance is produced by the variance of the means, so that 
TJ 2 = 1.00. Table 8.2.2 provides 7J2 and TJ values as a function of f. 
Note that 7J 2, like all measures of ES, describes a population state of 
affairs. It can also be computed on samples and its population value esti
mated therefrom. (See examples 8.17 and 8.19.) Depending on the basis

282 8 f TESTS ON MEANS IN THE ANALYSIS OF VARIANCE AND COY ARIANCE 
of the estimation, the estimate is variously called 712, e2 (Peters and Van 
Voorhis, 1940, pp. 312-325, 353-357; Cureton, 1966, pp. 605-607), or esti
mated ui (Hays, 1981, pp. 349-366). In general, 712 is presented in applied 
statistics textbooks only in connection with its use in the appraisal of the 
curvilinear regression of Y on X, where the populations are defined by equal 
segments along the X variable, and am 2 is the variance of the X-segments' Y 
means. Although this is a useful application of r/, it is a rather limited special 
case. For the broader view, see Hays (1973) (under w2), Cohen (1965, pp. 
104-105), Cohen & Cohen (1983, pp. 196-198) and Friedman (1968, 1982). . . 
712 is literally a generalization of the (point-biserial) r 2 of Chapter 2 
which gives the PV for the case where there are k = 2 populations. It is pos
sible to express the relationship between the dependent variable Y and 
population membership X as a simple (i.e., zero-order) product moment r 2 , 
when X is restricted to two possibilities, i.e., membership in A (X = 0) or 
membership in B (X = 1) (see Chapter 2). When we generalize X to represent 
a nominal scale of k possible alternative population memberships, r 2 no 
longer suffices, and the more general 7J 2 is used. It is interesting to note that 
if k-population membership is rendered as a set of independent variables 
(say, as dichotomous "dummy" variables), the simple r 2 generalizes to 
multiple R2, which is demonstrably equal to 1]2 (see Section 9.2.1). 
We have interpreted 71 2 as the PV associated with alternative member
ship in populations. A mathematically equivalent description of 7]2 proceeds 
by the following contrast: Assume that we "predict" all the members of 
our populations as having the same Y value, the m of our superpopulation. 
The gross error of this "prediction" can be appraised by finding for each 
subject the discrepancy between his value and m, squaring this value, and 
adding such squared values over all subjects. Call this Et. Another "predic
tion" can be made by assigning to each subject the mean of his population, 
m1• Again, we determine the discrepancy between his actual value and this 
"prediction" (m1), square and total over all subjects from all populations. 
Call this EP. To the extent to which the k population means are spread, 
EP will be smaller than Et . 
(8.2.21) 
i.e., the proportionate amount by which errors are reduced by using own 
population mean (m1) rather than superpopulation mean (m) as a basis for 
"prediction." Or, we can view these as alternative means of characterizing

8.2 THE EFFECT SIZE INDEX: f l83 
the members of our populations, and 71 2 indexes the degree of increased 
incisiveness that results from using them; rather than m. 
The discussion has thus far proceeded with .,2, the PV measure. For pur-
poses of morale, and to offer a scale which is comparable to that of the fa-
miliar product moment r, we can indexES by means of.,, the correlation ra-
tio, in addition to or instead of the lower value yielded by 712 • As can be seen 
from taking the square root in formula (8.2.18), 71 is the ratio of the stand-
ard deviation of population means to the standard deviation of the values in 
the superpopulation, i.e., the combined populations. Since standard devia-
Table8.2.2 
112 and 11 as a Function off; fas a Function of 112 and 11 
f "2 " 
"2 f 
" 
f 
.00 .0000 .000 .00 .000 .00 .000 
.05 .0025 .050 .01 .101 .05 .050 
.10 .0099 .100 .02 .143 .10 .101 
.15 .0220 .148 .03 .176 .15 .152 
.20 .0385 .196 .04 .204 .20 .204 
.25 .0588 .243 .05 .229 .25 .258 
.30 .0826 .287 .06 .253 .30 .314 
.35 .1091 .330 .07 .274 .35 .374 
.40 .1379 .371 .08 .295 .40 .436 
.45 .1684 .410 .09 .314 .45 .504 
.50 .2000 .447 .10 .333 .50 .577 
.55 .2322 .482 .15 .420 .55 .659 
.60 .2647 .514 .20 .500 .60 .750 
.65 .2970 .545 .25 .577 .65 .855 
.70 .3289 .573 .30 .655 .70 .980 
.75 .3600 .600 .40 .816 .75 1.134 
.80 .3902 .625 .50 1.000 .80 1.333 
.85 .4194 .648 .60 1.225 .85 1.614 
.90 .4475 .669 .70 1.528 .90 2.065 
.95 .4744 .689 .80 2.000 .95 3.042 
1.00 .5000 .707 .90 3.000 1.00

284 8 f TESTS ON MEANS IN THE ANALYSIS OF VARIANCE AND COVARIANCE 
tions are as respectable as variances, no special apology is required in work
ing with ., rather than 712• 
In formulas (8.2.19) and (8.2.20), we have 712 and 7J as functions of f. 
This is useful for assessing the implication of a given value off (in terms 
of which our tables are organized) to PV or correlation. The reciprocal 
relation, f as a function of 7J, is also useful when the investigator, thinking 
in PV or correlational terms, needs to determine the f they imply, e.g., 
in order to use the tables: 
(8.2.22) J7--
f= --1 _7J2 
For the convenience of the user of this handbook, this formula is solved 
for various values of 7J and 71 2 and the results presented in Table 8.2.2. 
Table 8.2.2 deserves a moment's attention. As discussed in the next 
section and in Section 11.1 (and, indeed, as noted in previous chapters, par
ticularly Chapter 3), effect sizes in behavioral science are generally small, 
and, in terms off, will generally be found in the .00-.40 range. With t small, t2 
is smaller, and 1 + f2 , the denominator of 712 [formula (8.2.19)] is only 
slightly greater than one. The result is that for small values of f such as are 
typically encountered,., is approximately equal to f, being only slightly small
er, and therefore 712 is similarly only slightly smaller than f2 . Thus, in the 
range of our primary interest, f provides in itself an approximate correlation 
measure, and 12 an approximate PV measure. For very large effect sizes, say f 
> .40, f and ., diverge too much for this rough and ready approximation, and 
f2 and 712 even more so. 
8.2.3 "SMALL," "MEDIUM," AND "LARGE" f VALUES. It has already 
been suggested that values off as large as .50 are not common in behavioral 
science, thus providing a prelude to the work of this section. Again, as in 
previous chapters, we take on the task of helping the user of this hand
book to achieve a workable frame of reference for the ES index or measure 
of the alternate-hypothetical state of affairs, in this case f. 
The optimal procedure for setting f in a given investigation is that the 
investigator, drawing on previous findings and theory in that area and 
his own scientific judgment, specify the k means and u he expects and com
pute the resulting f from these values by means of formulas (8.2.1) and 
(8.2.2). If this demand for specification is too strong, he may specify the 
range of means, d, from formula (8.2.5), choose one of the patterns of mean 
dispersion of Section 8.2.1, and use Table 8.2.1 to determine the implied 
value of f. On the same footing as this procedure, which may be used instead 
of or in conjunction with it, is positing the expected results in terms of the 
proportion of total variance associated with membership in the k populations,

8.2 THE EFFECT SIZE INDEX: f 285 
i.e., TJ 2 • Formula (8.2.22) and Table 8.2.2 then provide the translation from 
TJ 2 to f. (In the case off for interactions, see Section 8.3.4.) 
All the above procedures are characterized by their use of magnitudes 
selected by the investigator to represent the situation of the specific research 
he is planning. When experience with a given research area or variable 
is insufficient to formulate alternative hypotheses as "strong" as these 
procedures demand, and to serve as a set of conventions or operational 
definitions, we define specific values off for" small,"" medium," and "large" 
effects. The reader is referred to Sections 1.4 and 2.2.3 for review of the 
considerations leading to the setting of ES conventions, and the advantages 
and disadvantages inherent in them. Briefly, we note here that these qualita
tive adjectives are relative, and, being general, may not be reasonably des
criptive in any specific area. Thus, what a sociologist may consider a small 
effect size may well be appraised as medium by a clinical psychologist. 
It must be reiterated here that however problematic the setting of an 
ES, it is a task which simply cannot be shirked. The investigator who insists 
that he has absolutely no way of knowing how large an ES to posit fails to 
appreciate that this necessarily means that he has no rational basis for 
deciding whether he needs to make ten observations or ten thousand. 
Before presenting the operational definitions for f, a word about their 
consistency. They are fully consistent with the definitions of Chapter 2 for 
k = 2 populations in terms of d, which, as noted, is simply 2f. They are 
also generally consistent with the other ES indices which can be translated 
into PV measures (see Sections 3.2.2 and 6.2.1 ). 
We continue, for the present, to conceive of the populations as being 
sampled with equal n's. 
SMALL EFFECT SIZE: f = .10. We define a small effect as a standard 
deviation of k population means one-tenth as large as the standard deviation 
of the observations within the populations. For k = 2 populations, this defi
nition is exactly equivalent to the comparable definition of a small difference, 
d = 2(.10) = .20 of Chapter 2 [formula (8.2.7) and, more generally, Table 
8.2.1 ]. As k increases, a given f implies a greater range for Patterns l and 2. 
Thus, with k = 6 means, one at each end of the range and the remaining 4 
at the middle (Pattern I), an f of .10 implies a range d 1 of 3.46(.10) = .35, 
while equal spacing (Pattern 2) implies a range d2 of 2.93(.10) = .29. (The 
constants 3.46 and 2.93 are respectively the b1 and b2 values at k = 6 in 
Table 8.2.1.) When f = .10 occurs with the extreme Pattern 3, the d3 is at 
(fork even) or slightly above (fork odd) 2f = .20 (Table 8.2.1). Thus, depend
ing on k and the pattern of the means over the range, a small effect implies 
d at least .20, and, with large k disposed in Pattern I, a small effect can 
be expressed in a d1 of the order of .50 or larger (for example, see Table 
8.2.1 in column b1 fork> 12).

286 8 f TESTS ON MEANS IN THE ANALYSIS OF VARIANCE AND COY ARIANCE 
When expressed in correlation and PV terms, the f = .10 definition of 
a small effect is fully consistent with the definitions of Chapters 2, 3, and 6 
(various forms of product moment r). An f = .10 is equivalent to .,., = .100 
and 71 2 = .0099, about I % of the total superpopulation variance accounted 
for by group membership. As already noted (particularly in Section 2.2.3), 
scientifically important (or at least meaningful) effects may be of this modest 
order of magnitude. The investigator who is inclined to disregard ES criteria 
for effects this small on the grounds that he would never be seeking to 
establish such small effects needs to be reminded that he is likely to be think
ing in terms of theoretical constructs, which are implicitly measured without 
error. Any source of irrelevant variance in his measures (psychometric 
unreliability, dirty test tubes, lack of experimental control, or whatever) 
will serve to reduce his effect sizes as measured, so that what would be a 
medium or even large effect if one could use "true" measures may be attenu
ated to a small effect in practice (See Section 11.3 and Cohen, 1962, p. 151). 
MEDIUM EFFECT SIZE: f = .25. A standard deviation of k population 
means one-quarter as large as the standard deviation of the observa
tions within the populations, is the operational definition of a medium effect 
size. With k = 2 populations, this accords with the d = 2(.25) = .50 definition 
of a medium difference between two means of Chapter 2, and this is a 
minimum value for the range over k means. With increasing k for either mini
mum (Pattern 1) or intermediate (Pattern 2) variability, the range implied 
by f = .25 increases from d = .50. For example, with k = 7 population means, 
if k - 2 = 5 of them are at the middle of the range and the remaining two 
at the endpoints of the range (Pattern 1), a medium d1 = 3.74(.25) = .94 
(Table 8.2.1 gives b1 = 3.74 at k = 7). Thus, medium effect size for 7 means 
disposed in Pattern I implies a range of means of almost one standard devia
tion. If the seven means are spaced equally over the range (Pattern 2), a 
medium d2 = 3.00(.25) = .75 (Table 8.2.1 gives b2 = 3.00 for k = 7), i.e., 
a span of means of three-quarters of a within-population standard deviation. 
As a concrete example of this, consider the IQ's of seven populations made 
up of certain occupational groups, e.g., house painters, chauffeurs, auto 
mechanics, carpenters, butchers, riveters, and linemen. Assume a within
population standard deviation for IQ of 12 (=a) and that their IQ means are 
equally spaced. Now, assume a medium ES, hence f = .25. (Expressed in 
IQ units, this would mean that the standard deviation of the seven IQ 
means would be fa= .25(12) = 3.) The range of these means would be 
d2 = .75 of the within-population a. Expressed in units of IQ, this would 
be d2a = .75(12) = 9 IQ points, say from 98 to 107. {These values are about 
right [Berelson & Steiner, 1964, pp. 223-224], but of course any seven equally 
spaced values whose range is 9 would satisfy the criterion of a medium ES 
as defined here.)

8.2 THE EFFECT SIZE INDEX: f 287 
Viewed from the perspective of correlation and proportion of variance 
accounted for, we note that f = .25 implies a correlation ratio (71) of .243 
and a PV (here 71 2) of .0588, i.e., not quite 6% of the total variance of the 
combined populations accounted for by population membership (Table 
8.2.2). Again, note that this is identical with the correlational-PV criterion 
of a medium difference between two means (Section 2.2), necessarily so 
since in this limiting case "1 = r (point biserial). It is also consistent with the 
definition of a medium difference between two proportions, when expressed 
as an r (fourfold point or <P correlation), which equals .238 to .248 when, 
the proportions are in the interval .20 to .80 (Section 6.2). It is, however 
smaller than the criterion for a medium ES in hypotheses concerning the 
Pearson r (Section 3.2), where the medium r is .30 (and r2 = .09). 
LARGE EFFECT SIZE: f = .40. Our operational definition (or proposed 
convention) of a large spread of k means is that the standard deviation of 
the means be .40 of the standard deviation of the observations within 
th1: populations. This is consistent with the criterion of a large difference 
between two means of d = 2(.40) = .80 (Section 2.2.2) and is the minimum 
range (since k = 2) which can be called large by this definition. With the 
means disposed in Pattern 1, a large span for 6 means is d 1 = 3.46(.40) = 1.38, 
fer 7 means d1 = 3.74(.40) = 1.50, for 8 means d1 = 4.00(.40) = 1.60, etc., 
i.e., about 1 i standard deviations (b1 constants from Table 8.2.1 ). For equally 
spaced means (Pattern 2), this implies for 6 means, a range ofd 2 = 2.93(.40) = 
1.17, for 7 means a range ofd 2 = 3.00(.40) = 1.20, and for 8 means a range 
of d2 = 3.06(.40) = 1.22, etc., i.e., about I! standard deviations (b2 constants 
from Table 8.2.1). We use a similar illustration to that given for medium 
effect size, where for k = 7 occupation groups with equally spaced popula
tion mean IQs, we found the range d2 = b2f = 3.00(.25) = .75, or, expressed 
in IQ units, .15a = .75(12) = 9.0. Consider now a new set of 7 occupations: 
house painter, chauffeur, upholsterer, mechanic, lathe operator, machinist, 
laboratory assistant. Their mean IQ's, to have a large range, would need to 
cover uniformly the interval d2 = b2f = 3.00(.40) = 1.20, or expressed in 
IQ units, again assuming that a= 12, l.20a = 1.20(12) = 14.4, say from 98 
to 112 (Berelson & Steiner, 1964, pp. 223-224). Again note that any set of 7 
occupation groups with IQ means spanning the same range would represent 
a large effect as defined here, wherever that range occurs. 
In terms of correlation and proportion of variance accounted for, f = .40 
implies a correlation ratio (71) of .371 and a PV (here 71 2) of .1379, somewhat 
more than twice the PV for a medium effect (712 = .0588). Note the neces
sary consistency with the definition in correlation-PV terms of a large 
difference between two means (71 =point biserial r; see Section 2.2). This 
definition is also fully consistent with the definition of a large difference 
between two proportions, when expressed as an r (fourfold point or <P

288 8 f TESTS ON MEANS IN THE ANALYSIS OF VARIANCE AND COVARIANCE 
correlation), which equals .37-.39 when the proportions fall between .20 and 
.80 (Section 6.2). However, it is smaller than the criterion for a large ES in 
hypotheses concerning the Pearson r, where large r is defined as .50, r2 = 
PV = .25 (Section 3.2). 
8.3 POWER TABLES 
The power tables for this section are given on pages 289-354; the text 
follows on page 3 55.

8.3 POWER TABLES 
Table 8.3.1 
Power ofF test at a= .01, u = 1 
, 
n Fe .os .10 ,IS .20 .2S .30 .3S ,Ito .so .60 .70 .80 
2 98.503 01 01 01 01 02 02 03 Olt Olt OS 06 08 
3 21.198 01 01 01 02 02 02 03 Olt OS 07 09 II 
.. 13.71tS 01 01 01 02 02 03 Olt OS 07 10 lit 19 
s 11.259 01 01 02 02 03 03 OS 06 10 IS 21 29 
6 IO.oltlt 01 01 02 02 03 Olt 06 08 13 20 29 Ito 
7 9.330 01 01 02 03 Olt OS 07 10 17 26 38 so 
8 8,861 01 01 02 03 Olt 06 09 12 21 32 lt6 60 
9 8.531 01 02 02 03 OS 07 10 lit 2S 39 Sit 68 
10 8.285 01 02 02 Olt 06 08 12 17 29 ItS 61 7S 
II 8.096 01 02 03 Olt 06 09 lit 19 )It Sl 67 81 
12 7.946 01 02 03 OS 07 II 16 22 38 S6 73 86 
13 7.823 01 02 03 OS 08 12 18 2S lt2 61 78 89 
lit 7.721 01 02 03 OS 08 13 20 28 lt6 66 82 92 
IS 7.636 01 02 03 06 09 IS 22 30 so 70 as ,. 
16 7.562 01 02 Olt 06 10 16 21t 33 Sit 7lt 88 96 
17 7.1t99 01 02 Olt 07 II 17 26 36 sa 7a 91 97 
Ia 7 ....... 01 02 Olt 07 12 19 28 39 62 at 92 ,a 
19 7.396 OJ 02 Olt oa 13 20 30 .. , 6S 83 ,.. 98 
20 7.353 01 02 Olt 08 , .. 22 32 .... 6a a6 9S 99 
21 ],)lit 01 02 OS o8 IS 21t )It lt7 71 88 96 99 
22 7.2ao 01 03 OS 09 16 2S 37 .. , 73 90 97 99 
23 7.21ta 01 03 OS 09 17 27 39 S2 76 91 98 * 21t 7.220 Cl 03 OS 10 Ja 28 .. , Sit 7a 93 ,a 
2S 7.191t 01 03 06 10 19 30 .. , 57 ao ,.. 99 
26 7.171 01 03 06 II 20 31 ItS 59 a2 9S 99 
27 7,11t9 01 03 06 12 21 33 lt7 61 8lt 96 99 28 7.129 01 03 06 12 22 3S lt9 63 86 96 99 
29 7.110 01 03 07 13 23 36 so 6S a7 97 * 
30 7.093 01 03 07 13 21t 38 S3 67 a, 97 
31 7.077 02 03 07 , .. 2S 39 ss 69 90 98 
32 7,0S2 02 03 07 IS 26 .. , 56 71 91 98 
33 7.01t8 02 Olt 08 IS 27 lt2 sa 73 92 99 )It 7.035 02 Olt 08 16 28 .. ,. 60 75 93 99 
35 7.023 02 Olt 08 17 30 ItS 62 76 ,.. 99 
36 7.011 02 Olt 08 17 31 lt7 63 78 ,.. 99 
37 7.001 02 Olt 09 18 32 lt8 6S 79 9S 99 
38 6.990 02 Olt 09 19 33 so 66 ao 96 99 
39 6,981 02 Olt 09 19 )It Sl 68 82 96 *

290 8 f TESTS ON MEANS IN THE ANALYSIS OF V AlliANCE AND COV AlliANCE 
Table 8.3.1 (continued) 
f 
n F c .os .10 ,IS ,20 .2S .30 .35 ,40 .so .60 .70 .eo 
40 6.971 02 04 10 20 3S 53 69 83 97 * * * 42 6.954 02 04 10 21 37 ss 72 85 97 
.... 6.939 02 OS II 23 39 58 75 87 98 
46 6.925 02 OS II 24 41 60 77 89 98 
48 6.912 02 OS 12 25 .... 63 79 90 99 
so 6.901 02 OS 13 27 46 65 81 92 99 
52 6.890 02 OS 13 28 48 67 83 93 99 
S4 6,880 02 06 14 30 so 70 85 94 99 
56 6.871 02 06 IS 31 52 72 86 95 * 58 6,862 02 06 16 33 54 73 88 95 
60 6.854 02 06 16 34 56 75 89 96 
64 6.840 02 01 18 37 59 79 91 91 
68 6.828 02 07 19 40 63 82 93 98 
72 6.817 02 08 21 42 66 84 95 99 
76 6,807 02 08 22 45 69 87 96 99 
80 6.798 02 09 24 48 72 89 97 99 
84 6.790 03 09 25 !0 74 90 97 * 88 6.783 03 10 27 53 77 92 98 
92 6.776 03 10 29 55 19 93 98 
96 6.770 03 11 30 57 81 94 99 
100 6.764 03 II 32 60 83 95 99 
120 6.742 03 14 40 70 90 98 * litO 6.727 04 17 lt7 78 95 99 
160 6.715 04 21 S4 84 97 * 180 6.706 04 24 61 89 99 
200 6.699 OS 28 67 92 99 
250 6,686 01 37 79 91 * 300 6.677 08 45 87 99 
350 6,671 10 53 92 * 400 6.667 11 60 95 
4SO 6.663 13 67 97 
soo 6,661 IS 73 99 
600 6.656 19 82 * 700 6.653 24 88 
800 6.651 28 93 
900 6.649 32 95 
1000 6,648 37 97 
* Power values below this pofnt are greater tlwln .995.

8.3 POWER TABLES 191 
Teblt 8.3.2 
Power ofF test at a= .01, u • 2 
f 
n Fe .os • 10 • IS .20 .2S .30 .35 .Ito .so .60 .]0 .80 
··------
2 30.817 01 01 01 01 02 02 03 03 03 Olt 06 07 
3 10.92S 01 01 01 02 02 02 03 Olt OS 07 10 13 ,. 8.022 01 01 01 02 02 03 Olt 05 08 12 17 21t 
s 6.927 01 01 02 02 03 Olt OS 07 II 18 27 38 
6 6.3S9 01 01 02 02 03 OS 07 09 16 26 38 Sl 
7 6.013 01 01 02 03 Olt 06 08 II 21 n ItS 6] 
8 5.780 01 01 02 03 OS 07 10 lit 26 It I Sll 73 
9 s.611t 01 02 02 Olt OS 08 12 17 31 lt9 67 81 
10 S.lt88 01 02 03 Olt 06 10 14 21 37 S6 ]It 87 
II s.390 01 02 03 Olt 07 II 17 21t lt2 63 80 91 
12 s.313 01 02 03 OS 08 13 19 27 48 69 es ,. 
13 5.249 01 02 03 OS 09 lit 22 31 53 74 89 96 
lit S.I9S 01 02 03 06 10 16 21t ]It sa 79 92 98 
IS S.ISO 01 02 Olt 06 II 18 27 38 62 82 ,. 99 
16 S.ll 1 01 02 Olt 07 12 20 30 It I 67 86 
" " 17 s.o78 01 02 Olt 07 13 21 32 tts 70 89 97 
" 18 s.a~t8 01 02 04 08 lit 23 3S 48 74 91 ,. * 19 s.o22 01 02 OS 09 15 25 38 S2 77 93 ,. 
20 lt.999 01 02 OS 09 17 27 40 ss 80 ,. " 21 4.977 01 0) OS 10 18 29 43 58 83 9S 
" 22 lt.9S9 01 03 05 10 19 31 4S 61 8S 96 * 23 lt.91t3 01 03 06 
" 
20 33 lt8 6/t 87 97 
21t lt.928 01 0) 06 12 22 3S 51 66 89 98 
2S 4.914 01 03 06 12 23 37 S3 69 91 98 
26 4.901 01 03 07 13 24 39 S6 71 92 
" 27 4.889 01 03 07 14 26 41 58 7'+ 93 99 
28 4.878 01 0) 07 15 27 ,., 60 75 
"' 
99 
29 lt.868 01 03 07 IS 28 45 62 78 95 99 
)0 '+.8S9 02 03 08 16 30 '+7 6S 80 96 * )I lt.Bso 02 04 08 17 31 ,., 67 81 96 
32 4,842 02 04 08 18 33 51 69 83 97 
33 4.8)4 02 04 09 19 34 Sl 70 84 98 
)4 4.827 02 04 09 19 35 54 72 86 98 
3S 4.820 02 04 09 20 37 56 74 87 98 
36 4.811+ 02 04 10 21 38 58 76 88 99 
37 4.808 02 04 10 22 40 59 77 89 99 
)8 4.802 02 04 10 23 41 61 79 90 99 
39 4.797 02 04 II 24 42 6) 80 91 99

192 8 f TESTS ON MEANS IN THE ANALYSIS OF VARIANCE AND COVARIANCE 
Table 8.3.2 (continued/ 
n Fe ,05 ,10 .IS .20 .25 .30 .35 ,Ito .so .60 .70 .eo 
ItO ... 791 02 OS II 25 .... 6lo 81 92 99 * * * lo2 ... 782 02 05 12 26 lo6 67 81o 94 * .... ... 77 .. 02 OS 13 28 lo9 70 86 95 
lo6 ... 766 02 OS lit 30 51 73 88 96 
loB ... 760 02 OS lit 32 Sit 75 90 97 
50 ... 753 02 06 15 33 56 77 91 97 
52 ... 7lo7 02 06 16 35 59 79 92 98 
Sit lt,7lo2 02 06 17 37 61 81 93 98 
56 ... 737 02 06 18 39 63 83 94 99 
S8 4.732 02 07 19 40 65 85 95 99 
60 4.728 02 07 20 lo2 67 86 96 99 
6lo 4.720 02 08 22 lo6 71 89 97 99 
68 4.713 02 08 24 49 75 91 98 * 72 ... 707 02 09 26 52 78 93 99 
76 4.702 02 09 28 55 81 95 99 
80 4,697 03 10 30 58 83 96 99 
8lo ... 693 03 10 32 61 85 97 * 88 4.689 03 II 3lo 6lo 88 97 
92 ... 685 03 12 36 67 89 98 
96 lo,682 03 13 38 69 91 98 
100 4.678 03 13 ItO 72 92 99 
120 4.666 Olo 17 49 82 97 * litO lo.6S7 Olo 21 58 89 99 
160 lt,651 OS 26 66 93 99 
180 lo,61oS OS 30 n 96 * 
200 lo.61o2 06 )It 79 98 
250 lo,6)1t 07 loS 89 99 
300 ... 629 09 S6 95 * 350 ... 626 II 6S 97 
loOO lo,623 13 72 99 
1t5o ... 621 16 79 * 
soo lt,620 18 8lo 
600 ... 617 zit 91 
700 ... 616 29 95 
800 lo.611o 35 98 
900 ... 613 ItO 99 
1000 ... 612 lo6 99 
* Power values below this point ere greeter than .995.

8.3 POWER TABLES 293 
Table 8.3.3 
Power ofF test at a= .01, u = 3 
n Fe .os .10 .IS .20 .2S .30 .)S .40 .so .60 .70 .eo 
2 16.694 01 01 01 01 02 02 02 03 04 OS 06 07 
3 7.S91 01 01 01 02 02 03 03 04 06 08 12 16 
4 s.9S3 01 01 01 02 02 03 04 06 09 I S• 22 31 
5 s.292 01 01 02 02 03 04 06 08 14 23 34 48 
6 4.938 01 01 02 03 04 OS 08 11 20 32 47 63 
7 4.718 01 01 02 03 04 06 10 14 26 42 S9 75 
8 4.S68 01 02 02 03 OS 08 12 17 32 51 69 84 
9 4.460 01 02 02 04 06 10 IS 21 39 59 7B 90 
10 4.378 01 02 03 04 07 11 17 2S 4S 67 84 94 
11 4.313 01 02 03 OS 08 13 20 29 52 74 89 97 
12 4.262 01 02 03 OS 09 IS 23 34 s8 79 92 98 
13 4.219 01 02 03 06 10 17 27 38 63 84 95 99 
14 4.183 01 02 04 07 12 19 30 42 68 88 97 99 
IS 4.1S3 01 02 04 07 13 22 33 46 n 91 98 * 16 4.126 01 02 04 08 14 24 36 so 77 93 99 
17 4.104 01 02 04 09 16 26 40 54 81 9S 99 
18 4.084 01 02 OS 09 17 29 43 s8 84 96 99 
19 4.067 01 02 OS 10 19 31 46 62 86 97 * 
20 4.051 01 03 OS II 20 33 49 65 89 98 
21 4.038 01 03 06 II 22 36 S2 68 91 99 
22 4.025 01 03 06 12 23 38 ss 71 92 99 
23 4.013 01 03 06 13 25 40 58 74 94 99 
24 4.003 01 03 07 14 26 43 61 77 95 99 
25 3.993 01 03 07 IS 28 45 63 79 96 * 26 3.984 01 03 07 16 30 48 66 81 97 
27 3.976 01 03 08 17 31 so 68 83 97 28 3.969 02 03 08 18 33 52 71 85 98 
29 3.962 02 04 08 19 35 S4 73 87 98 
30 3.955 02 04 09 20 36 56 75 88 99 
31 3.949 02 04 09 21 38 sa 77 90 99 
32 3.944 02 04 10 22 40 60 79 91 99 
33 3.939 02 04 10 23 41 62 ao 92 99 
34 3.934 02 04 10 24 43 64 82 93 99 
35 3.929 02 04 II 25 45 66 a3 94 * 36 3.925 02 04 II 26 46 68 as 94 
37 3.921 02 OS 12 27 48 70 86 95 
3a 3.917 02 OS 12 2a 49 71 a7 96 
39 3.914 02 OS 13 29 Sl 73 a a 96

294 8 f TESTS ON MEANS IN THE ANALYSIS OF V AlliANCE AND COV AlliANCE 
Teble 8.3.3 (continued} 
f 
n 'c .os .10 .IS .20 .2S .30 .3S .Ito .so .60 .70 .80 
ItO 3.910 02 OS 13 30 53 7ft 89 97 • • • • lt2 3.9011 02 OS lit 32 S6 77 91 98 .... 3.898 02 06 IS 3ft sa 80 93 98 
"' 
3.893 02 06 16 36 
" 
82 ,.. 99 
lt8 3.889 02 06 17 38 
"' 
8ft 95 99 
so 3.881t 02 06 18 It I 
" 
86 96 99 
52 3.880 02 07 19 It) 69 88 97 99 
Sit ).876 02 07 21 ItS 71 90 97 • S6 ).873 02 07 22 lt7 73 91 98 
sa 3.870 02 08 23 .. , 7S 92 98 
60 3.867 02 08 2ft Sl 77 93 99 
"' 
3.862 02 09 26 ss 81 95 99 
68 3.857 02 09 29 59 8ft 96 99 
72 3.853 03 10 31 62 87 97 • 76 3.81t9 03 11 3ft 6S 89 98 
80 J.Bits 03 11 36 69 91 99 
8ft ).81t2 03 12 38 72 93 99 
88 3.839 03 13 It I 74 ,.. 99 
92 3.837 03 , .. 43 77 95 99 
96 ).83ft 03 15 45 79 96 • 
100 3.832 03 16 lt8 81 97 120 ).82ft Oft 21 59 90 99 
litO 3.818 Oft 26 68 9S • 160 3.813 OS 31 76 97 180 3.810 06 36 82 99 
200 3.807 07 42 87 99 
2SO ).802 09 Sit 95 • 300 3.798 11 
" 98 3SO 3.796 13 7S 99 
400 3.791t 16 82 • 4SO 3.793 19 87 
500 3.792 22 91 
600 3.790 29 96 
700 3.789 3S 98 
800 3.788 42 99 
900 3.787 49 • 1000 3.787 55 
* P-r values below thfs pofnt ere gr .. ter then .995.

8.3 POWER TABLES 195 
Table 8.3.4 
Power of F test at a = .01 . u = 4 
f 
n F c .os .10 .IS .20 .25 .JO .JS .Ito .so .60 .70 .80 
2 11.J92 01 01 01 01 02 02 02 OJ Olt OS o6 08 
J 5.994 01 01 01 02 02 02 OJ Olt o6 10 
'" 
20 
" 
4.893 f;l 01 01 02 OJ 03 Olt 06 II 18 27 J9 
5 lt.lt31 01 01 02 02 03 OS 06 09 17 28 lt2 57 
6 4.177 01 01 02 OJ Olt o6 09 12 2J J9 56 73 
7 ... 018 01 01 02 OJ OS 08 II 16 31 so 69 8lt 
8 3.910 OJ 02 02 Olt o6 09 lit 21 J9 60 78 91 
9 3.828 01 02 03 Olt 07 11 17 25 46 69 86 95 
10 3.769 01 02 03 OS 08 13 21 30 54 76 91 97 
II 3.721 01 02 03 OS 09 15 24 35 60 82 94 99 
l2 3.682 01 02 03 06 II 18 28 r.o 67 87 96 99 
IJ 3 .61+9 01 02 Olt 07 12 20 32 45 72 90 98 * lit 3.623 01 02 Olt 07 13 23 35 50 77 93 99 
IS 3.601 01 02 Olt 08 15 26 39 54 81 95 99 
16 3.581 01 02 OS 09 17 28 It) 59 as 97 * 17 J.561+ 01 02 05 10 18 31 47 63 88 98 
18 3. Slt9 01 03 05 II 20 31o 50 67 90 98 
19 3.536 01 03 06 II 22 37 54 70 92 99 
20 3.524 01 03 06 12 24 39 57 74 94 99 
21 3.514 01 03 06 13 26 42 60 77 95 * 22 3. SOit 01 03 07 14 27 45 61+ 80 96 
23 3.495 01 03 07 IS 29 48 67 82 97 
24 3.487 01 03 07 16 31 50 69 8lt 98 
25 3.480 01 OJ 08 17 3J 53 72 86 98 
26 3.473 01 03 08 19 35 55 71t 88 99 27 ).lt67 02 Olt 09 20 37 ss 77 90 99 
28 ).462 02 Olt 09 21 39 60 79 91 99 
29 3.lo57 02 Olt 10 22 
"' 
63 81 92 99 
30 ).452 02 Olt 10 23 43 65 83 93 * Jl 3.448 02 Olt II 21o loS 67 8lt 94 
32 3.443 02 04 II 25 47 69 86 95 
33 ).lo39 02 Olt 12 27 lo9 71 87 96 
34 3.436 02 05 12 28 so 73 89 97 
35 ).432 02 05 13 29 52 75 90 97 
36 3.429 02 05 13 30 Sit 76 91 98 
37 3.426 02 OS 14 32 56 78 92 98 
38 3.423 02 05 14 33 57 79 93 98 
39 3.420 02 OS IS 34 59 81 94 99

296 8 f TESTS ON MEANS IN THE ANALYSIS OF VARIANCE AND COY ARIANCE 
Table 8.3.4 (continued) 
f 
n , 
c .os .10 .IS .20 .25 .30 .35 .Ito .so .60 .70 .eo 
ItO ].lt18 02 05 IS 3S 61 82 
"' 
99 * * * * lt2 3.413 02 06 17 38 6ft 85 96 99 .... 3.409 02 06 18 Ito 67 87 97 99 
"' 
3.1tos 02 06 19 It] 70 89 97 * lt8 ].ltOI 02 07 20 ItS 72 91 98 
so 3.398 02 07 22 lj8 75 92 98 
52 3.395 02 07 23 so 77 93 99 
Sit 3.392 02 08 2ft 52 79 
"' 
99 
56 3.389 02 08 26 55 81 95 99 
58 3.386 02 09 27 57 83 96 99 
60 3.384 02 09 28 59 85 97 * 6ft 3.380 02 10 31 63 88 98 
68 3.376 03 11 ]lj 67 90 98 
72 3.373 03 11 )7 71 92 99 
76 1.:m 03 12 39 7" 
"' 
99 
8o 3.368 03 13 lt2 77 95 * 8lj ].366 03 1 .. "5 80 96 
88 3 .36ft 03 IS lj8 82 97 
92 3.361 03 16 so 8lj 98 
96 3.360 03 17 53 86 98 
100 3.358 03 19 ss 88 99 
120 3.352 Oft 2ft 67 
"' * 1"0 3-3"7 OS 30 76 98 
160 ].3"'- o6 37 8lj 99 
180 3.3 .. 1 06 
"' 
89 * 
200 3.339 07 
"' 
93 
250 3.33S 10 63 98 
300 3.332 12 7" 99 
3SO 3.330 IS 82 * ljOO 3.329 19 89 ljSO 3.328 22 93 
soo 3.327 26 96 600 3.326 
'" 
98 
700 3.325 lt2 * Boo ).]2ft .. , 
900 3.323 S6 
1000 3.323 63 
* Power velues below thfs pofnt ere gr .. ter then .995.

8.3 POWER TABLES 297 
Table8.3.5 
Power of F test at a = .01, u = 5 
n F .os c .10 ,IS .20 .25 .30 .3S ,40 .so .60 .70 .8o 
2 8.746 01 01 01 01 02 02 02 03 Olt OS 07 09 
3 s.061t 01 01 01 02 02 03 03 Olt 07 11 17 24 
4 4.248 01 01 02 02 03 Olt 05 07 12 21 32 46 
s 3.895 01 01 02 02 03 05 07 10 19 33 49 66 
6 3.699 01 01 02 03 Olt 07 10 14 28 4S 64 8o 
7 3.576 01 01 02 03 OS 08 13 19 36 57 76 90 
8 3.489 01 02 02 Olt 07 10 16 24 45 67 8s 95 
9 3.426 01 02 03 05 08 13 20 30 S3 76 91 98 
10 3.388 01 02 03 05 09 1S 24 35 61 83 95 99 
11 3.339 01 02 03 o6 10 18 28 lt1 68 88. 97 * 12 3.309 01 02 Oft 07 12 21 32 lt6 71t 92 98 
13 3.284 01 02 Oft 07 , .. 21t 37 52 79 95 99 , .. 3.263 01 02 Oft 08 IS 27 41 57 84 97 * 
IS 3.244 01 02 OS 09 17 30 4S 62 87 98 
16 3.229 01 02 05 10 19 n lt9 66 90 99 
17 3.215 01 03 OS 11 21 36 53 70 92 99 
18 3.203 01 03 06 12 23 39 57 71t 911 99 
19 3.192 01 03 06 13 25 lt2 61 77 96 * 
20 3.182 01 03 07 14 27 ItS 64 81 97 
21 3.171t 01 03 07 IS 30 lt8 68 83 98 
22 3.166 01 03 07 16 32 51 71 86 98 
23 3.159 01 03 08 18 )It 54 71t 88 99 
24 3.153 01 03 08 19 36 57 76 90 99 
25 3.147 01 Oft 09 20 38 60 79 91 99 
26 3.142 02 Oft 09 21 40 63 81 93 * 27 3.137 02 Oft 10 23 43 6S 83 911 28 3.133 02 Oft 10 24 4S 67 8s 9S 
29 3.129 02 Oft 11 25 47 70 87 96 
30 3.125 02 04 11 27 49 72 88 97 
31 3.121 02 Oft 12 28 51 74 90 97 
32 3.118 02 OS 12 29 53 76 91 98 
33 3.115 02 OS 13 31 ss 78 92 98 
34 3.112 02 OS 14 32 57 eo 93 98 
35 3.109 02 OS ... 31t 59 81 911 99 
36 3.107 02 OS IS 35 61 83 95 99 
37 3.104 02 05 16 36 63 84 95 99 
38 3.102 02 06 16 38 64 86 96 99 
39 3.100 02 06 17 39 66 87 97 99 ···--------------------·---·

198 8 f TESTS ON MEANS IN THE ANALYSIS OF VARIANCE AND COVARIANCE 
Tlble 8.3.5 (continued) 
f 
n Fe .os ,10 .IS ,20 .25 .)0 ,)5 ,Ito .so ,60 .70 .eo 
ItO ).097 02 06 18 It I 68 88 97 * * * * * lt2 3.093 02 06 19 lt3 71 90 98 .... ).090 02 07 20 lt6 71t 92 98 
lt6 3.087 02 07 22 lt9 77 93 99 
lt8 ),OBit 02 07 23 52 79 ,.. 99 
50 3.081 02 08 25 Sit 81 96 99 
52 3.079 02 08 26 57 Bit 96 * Sit 3.076 02 09 28 59 8S 97 
56 3.071t 02 09 30 61 87 98 
S8 3.072 02 10 31 6lt 89 98 
60 3.070 02 10 33 66 90 99 
611 3.067 03 
" 
36 70 92 99 
68 3.o61t 03 12 39 71t ,.. 99 
72 3.061 03 13 lt2 77 96 * 76 3.059 03 , .. ItS 80 97 
80 ).057 03 IS lt8 83 98 
Bit 3.055 03 16 Sl 86 98 
88 ),053 03 18 Sit 88 99 
92 3.052 03 19 57 90 99 
96 3.oso 04 20 60 91 99 
100 3.049 04 21 62 93 * 120 3.0itlt 04 28 71t 97 
lito 3.040 OS 35 83 99 160 3.037 06 lt2 89 * 180 3.035 07 lt9 93 
200 3.033 08 55 96 
250 3.030 11 70 99 
300 3.028 , .. 80 * 350 3.026 18 88 
ltOO 3.025 22 93 
It 50 3.021t 26 96 
500 3.023 30 98 
600 ).022 39 99 
700 3.022 lt7 * 800 3.021 56 
900 ).021 63 
1000 3.020 70 
* Power velues below this point ere gr .. ter then .995,

8.3 POWER TABLES Z99 
Table8.3.6 
Power ofF test at a • .01. u = 6 
, 
n Fe .os .10 .IS .20 .2S .30 .3S .Ito .so .60 .70 .eo 
2 7.191 01 01 01 01 02 02 02 03 Oft 06 07 10 
3 lt.lts6 01 01 01 02 02 03 03 OS 08 13 19 28 
.. ).812 01 01 02 02 03 Oft 06 08 lit 2ft 37 S3 
s ).528 01 01 02 03 Oft 06 08 12 22 38 56 73 
6 3.369 01 01 02 03 OS 07 II 16 32 51 71 86 
7 3.266 01 02 02 Oft 06 09 IS 22 .. , 64 83 94 
8 3.196 01 02 03 Oft 07 12 19 28 Sl 7ft 90 97 
9 3.143 01 02 03 OS 09 , .. 23 34 60 82 9S 99 
10 3.103 01 02 03 06 10 17 27 ItO 68 88 97 * II 3.072 01 02 03 06 12 20 32 46 7ft 92 99 12 3.047 01 02 Oft 07 13 23 37 S2 80 9S 99 
13 3.026 01 02 Oft 08 IS 27 .. , s8 8s 97 * 
'" 
3.008 01 02 OS 09 17 30 lt6 63 89 98 
IS 2.992 01 02 05 10 20 )It Sl 68 92 99 16 2.979 01 02 OS II 22 37 ss 72 94 99 
17 2.968 01 03 06 12 2ft .. , S9 76 9S * 18 2.957 01 03 06 13 26 .... 63 80 97 
19 2.949 01 03 07 IS 29 48 67 83 98 
20 2.941 01 03 07 16 31 Sl 71 86 98 
21 2.934 01 03 08 17 34 Sit 7ft 88 99 22 2.928 01 03 08 19 36 57 77 90 99 
23 2.922 01 03 09 20 38 60 80 92 99 
2ft 2.917 02 Oft 09 21 It I 63 82 93 * 
25 2.912 02 oft 10 23 43 66 8ft 95 
26 2.908 02 oft 10 24 46 69 86 96 
27 2.904 02 Oft II 26 48 71 88 96 28 2.900 02 Oft II 27 so 7ft 90 97 
29 2.896 02 Oft 12 29 S3 76 91 98 
30 2.893 02 OS ,, 30 ss 78 92 98 31 2.890 02 OS 13 32 57 80 93 99 
32 2.887 02 OS lit 33 59 82 94 99 
33 2.884 02 OS IS 35 61 83 95 99 ,.. 2.882 02 05 15 36 63 as 96 99 
35 2.88o 02 OS 16 38 65 86 97 99 36 2.877 02 06 17 ItO 67 88 97 * 37 2.875 02 06 18 .. , 69 89 98 
38 2.873 02 06 18 .. , 71 90 98 
39 2.871 02 06 19 .... 72 91 98

300 8 f TESTS ON MEANS IN THE ANALYSIS OF VARIANCE AND COVARIANCE 
Table 8.3.6 (continued} 
f 
n F c .os .10 .IS .20 .2S .30 .n .Ito .so .60 .70 .80 
ItO 2.870 02 06 20 lt6 74 92 99 * * * * * 42 2.866 02 07 22 49 77 ,.. " " 
2.863 02 07 23 52 80 9S 99 
lt6 2.861 02 08 2S ss 82 96 * ItS 2.858 02 08 27 57 as 97 
so 2.856 02 09 za 60 a7 9a 
S2 2.8S't 02 09 30 63 88 9a 
Sit 2.as2 02 10 32 6S 90 99 
S6 2.8so 02 10 33 68 91 99 
sa 2.84a 02 II 3S 70 93 99 
60 2.847 02 II 37 72 ,.. 99 
64 2.81tlt 03 12 Ito 76 95 * 68 2.841 03 13 
" 
80 97 
72 2.8)9 03 lit 47 83 98 
76 2.837 03 16 Sl 86 98 
80 z.a35 03 17 Sit 88 99 
lilt 2.a34 03 18 57 90 99 
88 2.832 03 20 60 92 99 
92 2.831 04 21 63 93 * 96 2.830 04 23 66 9S 
100 2.a29 OS 24 69 96 
120 2.a25 OS 32 ao 99 
litO 2.a21 06 39 88 * 160 2.819 07 '-7 t3 
180 2.817 08 Sit 
" 200 2.81S 09 61 98 
2SO 2.al3 12 76 * 300 2.all 16 86 
3SO 2.a1o 20 92 
ltoo 2.a09 24 96 
It SO 2.808 29 9a 
soo 2.ao7 31t 99 
600 2.a06 
" * 700 2.a06 S3 
800 2.805 62 
900 2.80S 69 
1000 2.80S 76 
* ,_ ,.lues belw this point ere tr•ter then .995.

8.3 POWER TABLES 301 
Table 8.3.7 
Power ofF test at a= .01, u = 8 
f 
n F .os ,10 .IS ,20 .25 .30 .35 .Ito .so ,60 .70 .80 c 
2 s.lt67 01 01 01 01 02 02 02 03 OS 06 09 12 
3 3.70S 01 01 01 02 02 03 Olt 06 10 
" 
2S 37 
" 
3.256 01 01 02 02 03 OS 07 09 18 31 lt7 65 
5 ),OS) 01 01 02 03 Olt 06 10 lit 28 lt7 67 8lt 
' 
2.936 01 01 02 03 OS 09 lit 20 ItO 63 82 93 
7 2.861 01 02 02 Olt 07 11 18 27 Sl 75 91 98 
8 2.808 01 02 03 OS 08 lit 23 31t 61 8lt 96 99 
9 2.770 01 02 03 06 10 18 28 lt2 71 90 98 * 
10 2.71t0 01 02 03 07 12 21 31t lt9 78 9lt 99 
11 2.716 01 02 Olt 08 lit 2S ItO 56 8lt 97 * 12 2.697 01 02 Olt 09 17 29 ItS 62 89 98 
13 2.681 01 02 OS 10 19 33 Sl 68 92 99 lit 2,667 01 02 OS 11 22 37 S6 71t 9S * 
IS 2.6S6 01 03 06 12 21t lt2 61 78 96 
" 
2.61t6 01 03 o6 13 27 lt6 66 82 98 
17 2.638 01 03 07 IS 30 so 70 86 98 
18 2.630 01 03 07 16 33 Sit 71t 88 99 
19 2.621t 01 03 08 18 3S 57 77 91 99 
20 2,618 01 03 08 20 38 61 81 93 * 21 2.612 01 03 09 21 It I 6lt 83 9lt 
22 2.608 01 Olt 10 23 ..,. 68 86 96 
23 2.603 02 Olt 10 2S lt7 71 88 97 
21t 2.599 02 Olt 11 26 so 71t 90 97 
2S 2.S96 02 Olt 12 28 S2 76 92 98 
26 2.592 02 Olt 12 30 ss 79 93 98 
27 2.S89 02 OS 13 32 58 81 9lt 99 28 2.$86 02 OS , .. , .. 60 83 9S 
" 29 2.S83 02 OS IS 35 63 85 96 99 
30 2.581 02 OS IS 37 6S 87 97 * 31 2.S79 02 OS 16 39 67 88 97 
32 2.S76 02 06 17 lt1 70 90 98 
33 2,S71t 02 06 18 .. , 72 91 98 , .. 2.sn 02 06 19 ItS 7ft 92 
" 3S 2.571 02 06 20 lt6 7S 93 
" 36 2.S69 02 06 21 lt8 77 ,. " 37 2,S67 02 07 22 so 79 9S 
" 38 2.566 02 07 23 52 80 9S 99 
39 2.S61t 02 07 2lt Sit 82 96 *

302 8 f TESTS ON MEANS IN THE ANALYSIS OF VARIANCE AND COVARIANCE 
Tmle 8.3.7 (continued) 
, 
n F'c .OS .to .ts .20 .2S .30 .3S .Ito .so .60 .70 .80 
40 2.S63 02 07 2S ss 83 97 * * * * * * lt2 2.S61 02 08 27 sa 86 97 
.... 2.SS8 02 08 29 62 88 98 
lt6 2.SS6 02 09 31 65 90 
" 48 2.SSit 02 10 33 68 92 
" so 2.SS3 02 10 3S 70 
" " 52 2.SS1 02 11 37 73 ,.. " Sit 2.550 02 11 39 75 95 * 56 2.548 03 12 Itt 78 96 
sa 2.Sit7 03 13 lt3 80 97 
60 2.Sit6 03 13 ItS 82 97 
64 2.543 0) IS 49 as 98 
68 2.541 03 16 53 88 
" 72 2.540 03 18 57 90 
" 76 2.538 03 20 61 92 * 
80 2.537 03 21 64 ,.. 
Bit 2.536 04 23 67 95 
88 2.535 04 24 70 96 
92 2.534 04 26 73 97 
96 2.533 04 28 76 98 
100 2.532 04 30 78 98 
120 2.529 OS 39 88 * 140 2.526 06 ltB ,.. 
160 z.szlt 07 S7 97 
180 2.523 09 65 
" 
200 2.521 10 72 
" 250 2.519 , .. as * )00 2.518 19 92 
350 2.517 25 97 
ltOO 2.St6 30 
" It SO 2.S16 36 
" 
500 2.515 lt2 * 600 2.515 53 
700 2.Stlt 63 
800 2.514 72 
900 2.Stlt 79 
1000 2.513 as 
* P-r vetuea below thfl point ere gr•t•r thlln .995.

8.3 POWER TABLES 303 
Teble8.3.8 
.._ofF testata • .01, u • 10· 
, 
n Fe .os .10 .15 .20 .25 .30 .35 .40 .so .60 .70 .80 
2 4.539 01 01 01 01 02 02 03 03 OS 07 10 15 
3 3.258 01 01 02 02 02 03 04 06 11 20 31 ~ 
4 2.914 01 01 02 02 03 OS 08 11 22 38 57 7lt 
s 2.752 01 01 02 03 OS 07 11 17 34 56 77 91 
6 2.662 01 01 02 04 06 10 16 25 47 72 89 97 
7 2.603 01 02 03 OS 08 13 22 33 60 83 95 99 8 2.561 01 03 03 06 10 17 28 41 70 91 98 * 9 2.530 01 03 03 07 12 21 34 49 79 95 99 
10 2.$06 01 03 04 08 14 25 40 57 86 97 • 11 2.487 01 03 04 09 17 30 47 6S 97 99 12 2.471 01 03 OS 10 20 :JS 53 71 ,.. 99 13 2.458 01 03 OS 11 23 40 59 77 96 * 14 2.448 01 0) o6 13 26 .... 65 82 98 
IS 2.4)9 01 0) 06 14 29 49 70 86 99 16 2.431 01 03 07 16 32 53 74 89 99 17 2.424 01 03 08 18 35 58 78 91 * 18 2.418 01 03 08 19 39 62 82 ,.. 
19 2.41) 01 03 09 21 42 66 as 95 
20 2.408 01 04 10 23 45 69 88 96 21 2.403 02 04 10 25 49 73 90 97 
22 2.399 02 04 11 27 52 76 92 98 
23 2.396 02 04 12 29 ss 79 93 99 24 2.393 02 04 13 31 58 81 95 99 
25 2.)90 02 OS 13 33 61 84 96 99 
26 2.387 02 OS 14 3S 6) 86 97 * 27 2.384 02 OS IS 38 66 88 97 28 2.)82 02 OS 16 40 69 90 98 
29 2.310 02 OS 17 42 71 91 98 
30 2.378 02 06 18 .... 73 92 
" 31 2.376 02 06 19 lt6 76 93 
" 32 2.371t 02 06 20 lt8 78 ,.. 99 
33 2.372 02 06 21 so 80 95 
" 31t 2.371 02 07 22 52 81 96 * 
3S 2.369 02 07 21t S4 83 97 )6 2.368 02 07 25 S6 8S 97 
37 2.367 02 08 26 sa 86 98 
38 2.365 02 08 27 60 87 98 
39 2.364 02 08 28 62 89 98

304 8 f TESTS ON MEANS IN THE ANALYSIS OF VARIANCE AND COVARIANCI 
Table 8.3.8 (continued} 
f 
·-·---
n Fe .os .10 .IS .20 .25 .)0 .35 ... o .so .60 .70 .eo 
lfO 2.363 02 08 29 63 90 99 • • • • • • .. 2 2.361 02 09 32 67 92 99 
.... 2.359 02 10 3 .. 70 93 99 
.. 6 2.358 02 10 )6 73 9S • 
48 2.)56 02 11 39 76 96 
so 2.3SS 02 12 .. I 78 97 
52 2.353 03 12 "3 81 97 
S" 2.352 03 13 .. 6 83 98 
S6 2.351 03 1 .. .. a as 98 
sa 2.350 03 IS so 87 99 
60 2.3 .. 9 03 16 53 88 99 
"' 
2.3 .. 7 03 17 57 91 99 
68 2.3 .. 6 03 19 61 93 • 72 2.3 .... 03 21 6S 9S 
76 2.3 .. 3 Olf 23 69 96 
80 2.3 .. 2 Olf 25 72 97 
&If 2.3 .. 1 Olf 27 7S 98 
88 2.3 .. 0 Olf 29 78 99 
92 2.339 Olf 31 81 99 
96 2.338 OS 33 83 99 
100 2.338 OS 35 86 99 
120 2.335 06 .. 6 93 • ... o 2.333 07 S6 97 
160 2.)31 08 6S 99 
180 2.330 10 73 • 
200 2.329 12 79 
250 2.327 17 91 
300 2.326 23 96 
3SO 2.326 29 99 
.. 00 2.325 36 • 
"SO 2.325 .. 2 
soo 2.32 .. 51 
600 2.32 .. 61 
700 2.323 71 
800 2.323 80 
900 2.323 86 
1000 2.323 91 
• Power v•lues below this point •re gr .. ter t~n .995 •

8.3 POWER TABLES 305 
Table 8.3.9 
Power ofF test at a= .01, u = 12 
f 
n Fe .os .10 ·' s .20 .2S .30 .35 .40 .so .60 .70 .eo 
2 3.960 01 01 01 01 02 02 03 04 OS 08 12 18 
3 2.9S8 01 01 01 02 03 04 OS 07 13 23 37 S4 
4 2.679 01 01 02 03 04 06 09 13 26 44 6S 82 
s 2.S48 01 01 02 03 OS 08 13 20 40 64 84 9S 
6 2.472 01 02 02 04 07 12 19 29 S4 79 94 99 
7 2.422 01 02 OJ OS 09 IS 2S 38 67 89 98 * 8 2.387 01 02 03 06 II 20 32 48 78 9S 99 
9 2.361 01 02 04 07 14 2S 39 S7 as 98 * 
10 2.340 01 02 04 08 17 30 47 6S 91 99 
11 2.325 01 02 OS 10 20 3S S4 72 94 * 12 2.312 01 02 OS 11 23 40 60 7e 97 
13 2.301 01 03 06 13 26 4S 66 e3 9e 
14 2.292 01 03 06 IS 30 Sl 72 e7 99 
IS 2.2es 01 03 07 16 33 S6 77 91 99 
16 2.278 01 03 oe 18 37 60 81 93 * 17 2.272 01 03 oe 20 41 6S 84 9S 
te 2.267 01 03 09 23 4S 69 87 97 
19 2.262 01 04 10 2S 48 73 90 9e 
20 2.2se 02 04 11 27 S2 76 92 9e 
21 2.2SS 02 04 12 29 ss eo 94 99 
22 2.2S1 02 04 13 32 S9 e) 9S 99 
23 2.248 02 OS 14 34 62 es 96 99 
24 2.246 02 OS IS 36 6S e7 97 * 
2S 2.243 02 OS 16 39 68 e9 9e 
26 2.241 02 OS 17 41 71 91 9e 
27 2.239 02 OS 1e 43 73 92 99 
28 2.237 02 06 19 46 76 94 99 
29 2.23S 02 06 20 4e 78 9S 99 
30 2.233 02 06 21 so eo 96 * 31 2.231 02 07 22 53 e2 96 
32 2.230 02 07 24 ss 84 97 
33 2.22e 02 07 2S S7 e6 9e 
34 2.227 02 07 26 S9 e7 98 
3S 2.226 02 08 27 61 ee 98 
36 2.225 02 08 29 63 90 99 
37 2.224 02 08 30 6S 91 99 
38 2.223 02 09 31 67 92 99 
39 2.222 02 09 32 69 93 99

306 8 f TESTS ON MEANS IN THE ANALYSIS OF VARIANCE AND COVARIANCE 
Table 8.3.9 (conrinued) 
f 
n Fe .os .10 .IS .20 .25 .30 .35 .Ito .so .60 .70 .eo 
40 2.221 02 09 34 71 94 99 • • • • • • 
42 2.219 02 10 36 74 95 • .... 2.217 02 II 39 77 96 
46 2.216 02 12 42 80 97 
48 2.215 02 12 .... 82 98 
so 2.213 03 13 lt7 as 98 
52 2.212 03 14 so 87 99 
Sit 2.211 03 IS 52 88 99 
S6 2.210 03 16 ss 90 99 
sa 2.209 03 17 57 91 • 
60 2.209 03 18 59 93 
64 2.207 03 20 64 95 
68 2.206 03 22 68 96 
72 2.204 04 2lt 72 97 
76 2.203 04 26 76 98 
80 2.202 04 29 79 99 
84 2.202 04 31 82 99 
88 2.201 04 33 84 99 
92 2.200 05 36 87 • 96 2.199 05 38 89 
100 2.199 OS 40 91 
120 2.197 07 52 96 
140 2.195 08 63 99 
160 2.194 10 72 • 180 2.193 12 79 
200 2.192 14 as 
250 2.191 20 94 
300 2.190 26 98 
)SO 2.189 34 99 
ltOO 2.188 lt1 • 450 2.188 ItS 
soo 2.188 ss 
600 2.187 68 
700 2.187 78 
800 2.187 86 
900 2.186 91 
1000 2.186 ,.. 
• P-r values below thfs point are greater than .995 •

8.3 POWER TABLES 307 
Table 8.3.10 
Power of F test at a= .01, u = 15 
f 
n Fe .os .10 .IS .20 .2S .30 .3S .Ito .so .60 .70 .eo 
2 3.lt09 01 01 01 01 02 02 03 Olt 06 10 IS 23 
3 2.6S6 01 01 02 02 03 Olt 06 08 16 29 lt6 6lt 
.. 2.1t)7 01 01 02 03 Olt 07 10 IS 31 S3 7S ~ 
s 2.332 01 01 02 Olt 06 10 16 2S lt8 71t 91 ,a 
6 2.272 01 02 03 OS 08 lit 23 3S 6lt 87 97 • 7 2.232 01 02 03 06 10 19 31 lt6 77 ,.. " 8 2.203 01 02 03 07 13 2lt 
" 
S6 86 ,a • 
9 2.182 01 02 Olt 08 16 30 lt7 66 92 
" 10 2.166 01 02 OS 10 20 36 ss 71t 9S • 11 2.1S3 01 02 OS 11 2lt lt2 63 81 98 
12 2.11t3 01 03 06 13 28 lt8 69 86 
" 13 2.13/t 01 03 07 IS 32 Sit 7S 90 
" 1lt 2.127 01 03 07 17 36 59 80 93 • 
IS 2.120 01 03 08 20 ItO 6S as 9S 
16 2.11S 01 03 09 22 .... 69 88 97 
17 2.110 01 Olt 10 2S .. , 71t ,, 98 
18 2.106 01 Olt 11 27 S3 78 93 
" 19 2.102 02 Olt 12 30 S7 81 95 
" 20 2.0, 02 Olt 13 32 60 8lt 
" " 21 2.096 02 Olt lit 3S 6lt 87 97 • 22 2.093 02 OS IS 38 68 89 98 
23 2.091 02 OS 16 ... 71 ,, " 2lt 2.088 02 OS 17 lt3 71t 93 
" 25 2.086 02 06 19 lt6 77 ,.. " 26 2.08lt 02 06 20 .. , 79 9S • 27 2.08) 02 06 21 Sl 81 96 
28 2.081 02 07 23 Sit 8lt 97 
29 2.079 02 07 2lt S6 86 98 
30 2.078 02 07 2S S9 87 98 
31 2.077 02 08 27 61 89 
" 32 2.076 02 08 28 63 90 
" 33 2.07/t 02 08 30 66 92 
" 3lt 2.on 02 09 31 68 93 
" 
3S 2.072 02 09 33 70 ,.. " 36 2.071 02 09 3lt 72 9S • 37 2.070 02 10 36 7lt 9S 
38 2.070 02 10 37 76 
" 39 2.069 02 11 39 77 97

308 8 F TFSTS ON MEANS IN THE ANALYSIS OF VARIANCE AND COVARIANCE 
Table 8.3.10 (continued/ 
f 
n Fe .os .10 .IS .20 .2S .30 .3S .40 .so .60 .70 .80 
40 2.068 02 11 40 79 97 * * * * * * * 42 2.066 02 12 43 82 98 .... 2.06S 02 13 46 BS 99 
46 2.064 03 14 49 87 99 
48 2.063 03 IS S2 89 99 
so 2.062 03 16 ss 91 99 
S2 2.061 03 17 S8 92 * S4 2.060 03 18 61 9'+ 
S6 2.0S9 03 19 63 9S 
S8 2.0S9 03 20 66 96 
60 2.osB 03 22 68 96 
6lt 2.0S7 03 24 73 98 
68 2.0S6 04 26 77 98 
72 z.oss 04 29 80 99 
76 2.054 04 32 84 99 
80 2.0S3 04 )It 86 * 84 2.0S2 OS 37 89 
88 2.0S2 OS ItO 91 
92 2.0SI OS 43 92 
96 2.0SI 06 Its 9'+ 
100 2.0SO 06 48 9S 
120 2.048 07 61 98 
litO 2.047 09 71 * 160 2.046 II 80 
180 2.04s lit 87 
200 2.0itlt 16 91 
2SO 2.043 24 97 
300 2.042 32 99 350 2.042 40 * 400 2.041 48 
4SO 2.041 57 
soo 2.041 6lt 
600 2.040 76 
700 2.040 86 
BOO 2.040 92 
900 2.040 9S 
1000 2.040 98 
* "-r ve1ues below thfs point ere gr .. ter then .99S.

8.3 POWER TABLES 309 
Table 8.3.11 
Power ofF test at a= .01, u • 24 
f 
n Fe .os .10 .15 .20 .25 .JO .35 .40 .so .60 .70 .80 
2 2.620 01 01 01 02 02 03 04 OS 09 15 25 38 
3 2.184 01 01 02 02 04 OS 08 12 26 46 68 as 
4 2.049 01 01 02 03 06 09 IS 24 48 75 92 98 
s 1.983 01 02 03 05 08 15 24 38 69 91 99 * 6 1.944 01 02 03 06 II 21 35 52 84 97 * 7 1.918 01 02 04 08 15 29 46 66 92 99 
8 1.900 01 02 04 10 20 37 57 76 97 * 9 1.886 01 02 OS 12 25 45 67 85 99 
10 1.876 01 03 06 14 30 53 75 90 * II 1.867 02 03 07 17 36 60 82 94 
12 1.860 02 03 08 20 41 67 87 96 
13 1.854 02 03 09 23 47 73 91 98 
14 1.850 02 04 10 26 53 79 94 99 
15 1.846 02 04 II 30 58 83 96 99 
16 1.842 02 04 13 33 63 87 97 * 17 1.839 02 04 14 37 68 90 98 
18 1.836 02 OS 16 41 72 93 99 
19 1.833 02 OS 17 44 76 9S 99 
20 1.831 02 OS 19 48 80 96 * 21 1.829 02 06 20 51 83 97 
22 1.827 02 06 22 ss 86 98 
23 1.826 02 07 24 58 88 99 
24 1.824 02 07 26 62 90 99 
2S 1.823 02 07 28 65 92 99 
26 1.821 02 08 30 68 93 99 
27 1.820 02 08 32 71 95 * 28 1.819 02 09 34 73 96 
29 1.818 02 09 36 76 96 
30 1.817 02 10 JB 78 97 
31 1.816 02 10 40 80 98 
32 1.815 02 11 42 82 98 
J3 1.815 02 12 .... 84 99 
34 1.814 02 12 46 86 99 
35 1.813 02 13 48 87 99 
36 1.813 02 13 50 89 99 
37 1.812 03 14 52 90 99 
38 1.811 OJ 15 54 91 * 39 1.811 03 15 S6 92

310 8 f TESTS ON MEANS IN THE ANALYSIS OF VARIANCE AND COVARIANCE 
Table 8.3.11 (contiiWed) 
f 
n r .os c .10 .IS .20 .25 .30 .35 .Ito .so .60 .70 .eo 
Ito 1.810 03 16 58 93 * * * * * * * * lt2 1.809 03 17 62 95 
.... 1.809 03 19 65 96 
lt6 1.808 03 20 68 
" lt8 1.807 03 22 72 98 
so 1.806 03 21t 71t 
" 52 1.806 03 25 77 99 
Sit 1.80S Olt 27 80 99 
S6 t.eos Olt 29 82 99 
58 1.801t Olt 30 Bit * 
60 I.BOit Olt 32 86 
6lt 1.803 Olt )6 89 
68 1.802 OS 39 92 
72 1.802 OS It) ,.. 
76 1.801 OS lt7 9S 
80 1.800 06 so 97 
Bit 1.800 06 Sit 98 
88 1.800 06 57 
" 92 1.799 07 60 99 
96 1.799 07 6lt 99 
100 1.799 08 67 99 
120 1.797 10 79 * litO 1.796 13 88 
160 1.796 16 ,.. 
180 1.79S 20 97 
200 1.795 2lt 98 
250 1.791t 3S * 300 1.793 lt6 
3SO 1.793 57 
ltOO 1.793 67 
r.so 1.793 7S 
500 1.792 82 
600 1.792 92 
700 1.792 
" 800 1.792 99 
900 1.792 99 
1000 1.792 * 
* ,_ .,.,_ belaw thia point ara greatw than .99S.

8.3 POWER TABLES 311 
Table 8.3. 12 
Power of F test at a = .05, u = 1 
f 
" 
Fe .os .10 .15 ,20 .25 .30 .35 ,40 .so .60 .70 .eo 
2 1B.S13 05 05 06 06 07 07 08 09 10 12 14 16 
3 7.709 05 05 06 07 08 09 10 12 16 20 26 32 
4 5.987 OS 06 06 07 09 11 13 16 23 30 39 48 
s 5.318 OS 06 07 08 11 13 16 20 29 39 so 61 
6 4.965 OS 06 07 09 12 15 20 24 35 47 60 71 
7 4.747 OS 06 08 10 14 18 23 28 41 ss 68 79 
8 4.600 OS 06 08 II 15 20 26 32 47 62 75 as 
9 4.494 OS 07 09 12 17 22 29 36 52 68 80 89 
10 4.414 OS 07 09 13 18 25 32 40 57 73 as 93 
11 4.351 OS 07 10 14 20 27 35 44 62 77 88 9S 
12 4.301 OS 07 10 IS 22 29 38 47 66 81 91 97 
13 4,260 OS 07 11 16 23 32 41 51 70 84 93 98 14 4.225 05 08 11 17 25 34 .... 54 73 87 95 98 
15 4.196 06 08 12 18 26 36 47 57 76 89 96 99 
16 4.171 06 08 12 19 28 38 49 60 79 91 97 99 
17 4.149 06 08 13 20 30 40 52 63 82 93 98 ... 
18 4,130 06 08 14 21 31 42 54 66 84 ,.. 98 
19 4,113 06 09 14 22 33 .... 57 68 86 9S 99 
20 4.098 06 09 15 23 34 46 59 70 88 96 99 
21 4.085 06 09 15 24 36 48 61 73 89 97 99 
22 4.073 06 09 16 26 37 so 63 75 91 97 ... 
23 4,062 06 10 16 27 39 52 65 17 92 98 
2ft 4.052 06 10 17 28 40 54 67 78 93 98 
25 4.043 06 10 18 29 42 56 69 80 ,.. 99 
26 4.034 06 10 18 30 43 58 71 82 95 99 27 4.026 o6 10 19 31 4S 59 72 83 95 99 
28 4.020 06 11 19 32 46 61 74 84 96 99 
29 4.013 06 11 20 33 47 62 76 86 97 99 
30 4.007 06 11 21 34 49 64 77 87 97 ... 
31 4.001 o6 11 21 35 so 65 78 88 97 
32 3.996 06 12 22 36 51 67 eo 89 98 
33 3.991 06 12 22 37 53 68 81 90 98 
34 3.986 07 12 23 38 54 69 82 91 98 
35 ).982 07 12 24 39 55 71 83 92 99 
36 3.978 07 13 24 40 56 72 84 92 99 
37 3.974 07 13 25 40 58 73 es 93 99 38 3.970 07 13 25 41 59 74 86 ,.. 99 
39 3.967 07 13 26 42 60 75 87 ,.. 99

312 8 f TESTS ON MEANS IN THE ANALYSIS OF VARIANCE AND COVARIANCE 
Table 8.3.12 (continuedl 
f 
n Fe .os .10 .IS .20 .25 .30 .35 .Ito .so .60 .70 .so 
- --- ---·· -----
Ito 3.963 07 lit 27 It) 61 77 88 95 99 * * * lt2 3.957 07 lit 28 ItS 63 79 89 96 * 
"" 
).952 07 IS 29 47 65 80 91 96 
46 ).91t7 07 IS 30 49 67 82 92 97 
lt8 3.91t2 07 16 31 so 69 Sit 93 97 
so 3.938 07 16 32 52 71 as 9lt 98 
52 3.934 08 17 33 53 73 87 95 98 
Sit 3.931 08 17 )It 55 74 88 95 99 
56 ).928 08 18 )6 57 76 89 96 99 
S8 3.924 08 18 37 58 77 90 97 99 
60 ).922 08 19 )8 60 79 91 97 99 
6lt 3.916 08 20 Ito 62 81 93 98 * 68 ).912 08 21 42 65 83 9lt 98 
72 ).908 09 22 .... 68 85 95 99 
76 3.901t 09 23 46 70 87 96 99 
80 ).901 09 24 48 72 89 97 99 
Sit ).898 09 25 so 74 90 97 * 88 3.895 09 26 52 76 92 98 
92 3.893 10 27 Sit 78 93 98 
96 3.891 10 28 55 80 9lt 99 
100 ).889 10 29 57 81 9lt 99 
120 3.881 11 )It 65 88 97 * litO 3.875 13 39 72 92 99 
160 3.871 lit .... 77 95 99 
ISO 3.868 IS ItS 82 97 * 
200 3.865 16 52 86 98 
250 3.860 20 62 92 99 
300 3.857 23 70 96 * 350 3.sss 26 76 98 
ltoo 3.853 30 82 99 
450 3.852 33 86 * 
soo 3.851 36 89 
600 3.81t9 42 9lt 
700 ).SitS 47 97 
BOO ).81t7 53 98 
900 3.8lt7 58 99 
1000 3.81t6 62 99 
* P-r v•lues below this point •re grNter t~n .995.

8.3 POWER TABLES 313 
Table 8.3. 13 
Power of F test at a = .05, u = 2 
f 
n F .os c .10 .IS .20 .zs .30 .35 ,40 .so ,60 .70 ,80 
2 9.SS2 OS OS 06 06 07 07 08 08 10 12 15 18 
3 5.143 OS OS 06 07 08 09 10 12 17 22 29 37 
4 4.256 OS 06 06 08 09 11 14 17 24 33 44 S4 
s 3.BBs OS 06 07 09 11 14 17 22 32 44 S6 69 
6 3.682 OS 06 07 10 13 16 21 26 39 S3 67 79 
7 3.sss OS 06 08 11 14 19 25 31 46 62 76 87 
8 3.467 OS 06 08 12 16 22 28 36 53 69 83 92 
9 3.403 OS 07 09 13 18 24 32 40 59 75 88 9S 
10 3.354 OS 07 10 14 20 27 3S 4S 64 81 91 97 11 3.316 OS 07 10 IS 21 30 39 49 69 8S 94 98 
12 3.285 06 07 11 16 23 32 42 53 74 88 96 99 
13 3.260 06 08 11 17 25 35 46 57 77 91 97 99 14 3.238 06 08 12 18 27 38 49 61 81 93 98 * 
15 3.220 06 08 13 20 29 40 52 64 84 95 99 
16 3.205 06 08 13 21 31 43 ss 67 86 96 99 17 3.191 06 09 14 22 33 45 58 70 89 97 99 
18 3.179 06 09 14 23 34 48 61 73 90 98 * 19 3.168 06 09 15 24 36 so 64 76 92 99 
20 3.159 06 09 16 26 38 52 66 78 93 99 
21 3.150 06 09 16 27 40 S4 69 80 95 99 
22 3.143 06 10 17 28 42 57 71 82 96 99 
23 3.136 06 10 18 29 43 59 73 84 96 * 24 3.130 06 10 18 30 4S 61 7S 86 97 
2S 3.124 06 10 19 32 47 63 77 87 98 26 3.119 06 11 20 33 48 6S 79 89 98 
27 3.114 06 11 20 34 so 66 80 90 98 28 3.110 06 11 21 35 52 68 82 91 99 
29 3.105 06 12 22 36 53 70 83 92 99 
30 3.102 06 12 22 37 ss 71 es 93 99 31 3.098 07 12 23 39 56 73 86 94 99 32 3.095 07 12 24 40 58 75 87 94 99 
33 3.091 07 13 24 41 59 76 88 9S * 34 3.088 07 13 25 42 61 77 89 96 
3S 3.086 07 13 26 43 62 79 90 96 36 3.083 07 13 26 44 63 80 91 97 
37 3.081 07 14 27 45 65 81 92 97 
38 3.078 07 14 28 46 66 82 92 97 
39 3.076 07 14 28 47 67 83 93 98

314 8 f TESTS ON MEANS IN THE ANALYSIS OF VARIANCE AND COVARIANCE 
Table 8.3.13 (continued} 
f 
n 'c .os .10 .IS .20 .:zs .30 .3S .Ito .so .60 .70 .80 
Ito 3.071t 07 IS 29 lt8 68 8ft ,.. 98 * * * * lt2 3.070 07 IS 30 51 71 86 9S 98 
.... 3.066 07 16 32 S3 73 88 96 
" lt6 3.063 07 16 33 ss ·7s 89 96 
" lt8 3.060 08 17 34 57 77 90 97 , 
so 3.058 08 18 36 s8 79 92 98 
" S2 3.0SS 08 18 37 60 80 93 98 * Sit 3.053 08 19 38 62 82 ,.. 98 
S6 3.0SI 08 19 Ito 6ft 83 ,.. " 58 3.049 08 20 It I 6S 85 95 
" 60 3.047 08 21 lt2 67 86 96 
" 6ft 3.01tft 08 22 ItS 70 88 97 
" 68 3.041 09 23 It] 73 90 98 * 72 3.039 09 2ft lt9 75 92 98 
76 3.036 09 2S 52 78 93 
" 80 3.031t 09 27 S4 80 ,.. " 8ft 3.032 10 28 S6 82 9S 
" 88 3.031 10 29 s8 8ft 96 , 
92 3.029 10 30 60 8s 97 * 96 3.028 10 31 62 87 97 
100 3.026 II 32 6ft 88 98 120 3.021 12 38 73 ,.. " 140 3.018 lit .... 79 97 * 160 3.0IS IS .. , es 98 
180 3.013 16 Sit 89 
" 200 3.011 18 S9 92 * 2SO 3.008 22 69 97 
300 3.006 2S 78 
" 350 3.004 29 8ft * ltoo 3.003 33 89 
It SO 3.002 36 92 
500 3.002 40 9S 
600 3.001 lt7 98 
700 3.000 53 
" 800 3.000 59 * 900 2.999 6S 
1000 2.999 70 
* P-r values below thh pofnt are gr81ter than .99S.

8.3 POWER TABLES 315 
T1ble 8.3.14 
Power of F test at a = .05, u z 3 
f 
n Fe .os .10 .IS .20 .2S .30 .3s .40 .so .60 .70 .eo 
2 6.S91 OS OS 06 06 07 07 08 09 II 13 17 20 
3 4.066 OS OS 06 07 08 09 II 13 18 2S 33 42 
4 3.490 OS 06 07 08 10 12 IS 18 27 38 so 62 
s 3.239 OS 06 07 09 12 IS 19 24 36 so 64 76 6 3.098 OS 06 08 10 13 18 23 29 ..,. 60 7S 86 
7 3.009 OS 06 08 II IS 21 27 3S S2 69 83 92 
8 2.947 OS 07 09 12 17 24 31 40 59 77 89 96 
9 2.901 OS 07 09 14 19 27 36 46 66 82 93 98 
10 2.867 OS 07 10 IS 21 30 40 Sl 71 87 96 99 
II 2.839 06 07 II 16 Zit 33 ..,. ss 76 91 97 99 12 2.817 06 08 II 17 26 36 48 60 81 93 98 .. 
13 2.798 06 08 12 19 28 39 S2 64 8lt 9S 99 14 2.783 06 08 13 20 30 42 ss 68 87 97 99 
IS 2.770 06 08 13 21 32 4S 59 71 90 98 .. 
16 2.7S8 06 09 14 23 34 48 62 7S 92 98 
17 2.748 06 09 IS 24 37 Sl 6S 78 ,. 99 
18 2.740 06 09 16 26 39 S3 68 80 9S 99 19 2.732 06 09 16 27 41 S6 71 83 96 99 
20 2.72S 06 10 17 28 43 S9 73 as 97 .. 
21 2.719 06 10 18 30 4S 61 76 87 98 22 2.714 06 10 18 31 47 63 78 88 98 23 2.709 06 10 19 32 49 66 80 90 99 
24 2.704 06 II 20 34 Sl 68 82 91 99 
2S 2.700 06 II 21 3S S3 70 8lt 93 99 26 2.696 06 II 22 37 S4 72 8S ,. 99 27 2.692 07 12 22 38 S6 74 87 ,. 99 28 2.689 07 12 23 39 ~8 7S 88 9S * 29 2.686 07 12 24 It I 60 77 89 96 
30 2.683 07 13 2S 42 61 79 90 96 31 2.680 07 13 2S 43 63 80 91 97 32 2.678 07 13 26 ItS 6S 81 92 97 
33 2.675 07 14 27 46 66 83 93 98 ,. 2.673 07 lit 28 47 68 S4 ,. 98 
35 2.671 07 14 29 48 69 8S ,. 98 36 2.669 07 14 29 so 70 86 95 99 37 2.668 07 IS 30 51 72 87 96 99 38 2.666 07 IS 31 S2 73 88 96 99 
39 2.664 07 IS 32 S3 74 89 97 99

316 8 f TESTS ON MEANS IN THE ANALYSIS OF VARIANCE AND COVARIANCE 
Table 8.3.14 (continued} 
f 
n Fe .os .10 .IS .20 .2S .30 .3S .Ito .so .60 .70 .so 
ItO 2.663 07 16 32 54 76 90 97 99 ... ... ... ... 
lt2 2.660 07 16 34 57 78 91 98 ... .... 2.657 o8 17 35 59 80 93 98 
46 2.6SS o8 18 37 61 82 9lt 99 
ItS 2.653 o8 18 39 63 84 95 99 
50 2.651 o8 19 40 65 85 96 99 
52 2.6lt9 o8 20 lt2 67 87 96 99 
Sit 2.61t8 o8 20 lt3 69 88 97 99 
56 2.61t6 o8 21 45 71 89 97 ... 
58 2.61ts o8 22 46 72 90 98 
60 2.61t3 09 22 47 71t 91 98 
6lt 2.61tl 09 24 so 77 93 99 
68 2.639 09 25 53 80 95 99 
72 2.637 09 27 56 82 96 99 
76 2.635 10 28 58 84 97 ... 
80 2.633 10 29 61 86 97 
84 2.632 10 31 63 88 98 
88 2.631 10 32 65 90 98 
92 2.630 11 34 67 91 99 
96 2.629 11 3S 69 92 99 
100 2.628 11 36 71 93 99 
120 2.624 13 43 80 97 ... 
litO 2.621 lit 49 86 99 
160 2.619 16 ss 91 99 180 2.618 18 61 9lt ... 
200 2.616 19 66 96 
250 2.614 24 77 99 
300 2.612 28 84 ... 
)50 2.611 32 90 
ltoo 2.611 37 93 
It so 2.610 41 96 
500 2.609 45 98 
600 2.609 53 99 
700 2.6o8 60 ... 
800 2.6o8 66 
900 2.607 72 
1000 2.607 77 
* ,_ values belaw this point ere gr•ter then .995.

8.3 POWER TABLES 317 
Table 8.3.15 
Power of F test at a = .05, u = 4 
n Fe .os .10 .IS .20 .2S .)0 .)S .Ito .so .60 .70 .Bo 
2 S.l92 OS OS 06 07 08 08 09 10 13 IS 19 24 
3 3.478 OS OS 06 07 09 10 12 lit 20 28 38 48 
" 
).OS6 OS 06 07 08 10 13 16 20 30 lt2 S6 69 
s 2.866 OS 06 07 09 12 16 21 26 Ito ss 70 83 
6 2.759 OS 06 08 10 
'" 
19 25 32 lo9 66 81 91 
7 2.690 05 06 09 12 16 22 30 39 sa 76 88 96 8 2.642 OS 07 09 13 19 26 35 ItS 65 83 93 98 
9 2.606 OS 07 10 lit 21 29 Ito Sl 72 88 96 99 
10 2.579 06 07 10 16 23 33 ltlt S6 78 92 98 * II 2.SS8 06 08 II 17 26 37 49 61 82 94 99 
12 2.s1to 06 08 12 19 28 ItO S3 66 86 96 99 
13 2.S2S 06 08 13 20 31 It) 57 70 89 98 * lit 2.513 06 08 13 22 33 47 61 7/o 92 98 
IS 2.503 06 09 lit 23 36 so 65 78 94 99 
16 2.494 06 09 IS 25 38 S3 68 81 95 99 
17 2.486 06 09 16 26 Ito 56 71 83 96 * 18 2.479 06 09 17 28 It) 59 74 86 97 
19 2.473 06 10 17 30 ItS 62 77 88 98 
20 2.468 06 10 18 31 47 6S 79 90 99 
21 2.463 06 10 19 33 so 67 82 91 99 
22 2.458 06 11 20 )It 52 69 Sit 93 99 
23 2.1ts1t 06 11 21 )6 Sit 72 as 94 99 
24 2.451 06 11 22 37 56 74 87 95 * 
25 2.1t1t7 06 12 23 39 58 76 89 96 
26 2.ltltlt 07 12 23 Ito 60 78 90 96 
27 2.ltlt1 07 12 2/o lt2 62 80 91 97 28 z.lt39 07 13 25 It) 6lt 81 92 98 
29 2.1t)6 07 13 26 Its 66 8) 93 98 
30 2.434 07 13 27 46 67 8lt 9lt 98 
31 2.432 07 lit 28 48 69 86 95 99 
32 2.430 07 lit 29 49 71 87 96 99 
33 2.428 07 lit 30 51 72 88 96 99 
)It 2.427 07 IS 30 52 74 89 97 99 
35 2.lt25 07 IS 31 Sit 75 90 97 99 
36 2.424 07 15 32 55 76 91 97 * 37 2.422 07 16 33 56 78 92 98 
38 2.421 07 16 )It 57 79 92 98 
39 2.419 07 16 35 59 Bo 93 98

318 8 f TESTS ON MEANS IN THE ANALYSIS OF VARIANCE AND COVARIANCE 
Tlble 8.3. 15 (continu«JJ 
f 
n Fe .os .10 .IS .20 .2S .30 .35 .Ito .so .60 .70 .80 
ItO 2.418 07 17 36 60 81 ,.. 99 * * * * * lt2 2.1t16 o8 18 37 62 83 9S 99 
.... 2 ...... o8 18 39 65 8s 96 99 
lt6 2.lt12 08 19 ... 67 87 97 99 
lt8 2.1t10 08 20 lt3 69 89 97 * 
so 2.409 08 21 .... 71 90 98 
52 z.lt07 o8 21 lt6 n 91 98 
Sit 2.406 08 22 ItS 75 92 99 
56 2.405 09 23 lt9 77 93 99 
S8 2.1t01t 09 Zit 51 78 ,.. 99 
60 2.403 09 Zit 52 80 95 99 
6lt 2.1t01 09 26 ss 83 96 * 68 2.399 09 28 58 ss 97 
72 2.397 10 29 61 87 98 
76 2.396 10 31 6lt 89 98 
80 2.395 '10 32 66 91 99 
8lt 2.3,.. 11 )It 69 92 99 
88 2.393 11 35 71 ,.. 99 
92 2.392 11 37 73 95 * 96 2.391 11 39 75 96 
100 2.390 12 ItO 77 96 
120 2.387 13 lt7 8S 99 
litO 2.385 IS Sit 91 99 160 2.)8) 17 61 ,.. * 180 2.)82 18 67 97 
200 2.)81 20 72 98 250 2.379 25 82 * 300 2.378 29 89 
350 2.377 ,.. ,.. 
ltOO 2.376 39 96 It SO 2.376 .... 98 
soo 2.376 .. , 99 
600 2.375 57 * 700 2.371t 65 
800 2.371t 72 
900 2.371t 78 
1000 2.371t 82 
* ,_ wlues Mlow this pofnt oro greater than .995,

8.3 POWER TABLES 319 
Tmle8.3.16 
Power of F test at a • .05. u = 5 
f 
n Fe .os .10 • 15 .20 .25 .30 .35 .40 .so .60 .70 .80 
2 4.387 OS OS 06 07 08 08 09 10 13 17 21 26 
3 3.106 05 06 06 07 09 
" 
13 IS 22 31 42 53 
4 2.773 05 06 07 08 
" 
14 17 22 33 47 61 75 
5 2.621 05 06 07 10 13 17 22 29 44 61 76 88 
6 2.534 OS 06 08 
" 
IS 21 27 35 S4 72 86 94 
7 2.478 OS 07 09 12 18 24 33 42 63 81 92 98 
8 2.438 OS 07 09 14 20 28 38 49 71 87 96 99 
9 2.409 OS 07 10 15 23 32 43 ss 77 92 98 * 
10 2.391 06 07 II 17 2S 36 48 61 83 95 99 
II 2.368 06 08 12 19 28 40 53 66 87 97 99 
12 2.354 06 08 13 20 31 44 58 71 90 98 * 13 2.342 06 08 13 22 33 47 62 75 93 99 
14 2.332 06 09 14 24 36 51 66 79 95 
" 
IS 2.324 06 09 15 25 39 55 70 82 96 * 16 2.316 06 09 16 27 42 s8 n 8s 97 
17 2.310 06 10 17 29 44 61 76 88 98 18 2.304 06 10 18 30 47 64 79 90 
" 19 2.299 06 10 19 32 49 67 82 92 
" 
20 2.294 06 II 20 34 52 70 84 93 
" 21 2.290 06 II 21 36 S4 72 86 94 * 22 2.286 06 
" 
22 )7 57 75 88 95 
23 2.283 06 II 22 39 59 77 90 96 
24 2.280 06 12 23 41 61 79 91 97 
25 2.277 07 12 24 43 63 81 92 98 
26 2.275 07 13 25 44 65 83 93 98 
27 2.272 07 13 26 46 67 84 ,. 98 28 2.270 07 13 27 lt7 69 86 95 
" 29 2.268 07 14 28 49 71 87 96 
" 
30 2.266 07 14 29 51 73 88 96 
" 31 2.265 07 14 30 52 7lo 90 97 
" 32 2.263 07 IS 31 S4 76 91 97 * 33 2.262 07 15 32 ss 77 92 98 34 2.260 07 16 33 57 
" 
93 98 
3S 2.259 07 16 )It 58 8o 93 98 
36 2.257 07 16 3S 6o 81 ,. " )7 2.256 07 17 ,, 61 83 95 
" 38 2.255 07 17 37 62 Bit 95 99 
39 2.2S4 08 18 38 64 85 96 99

320 8 f TESTS ON MEANS IN THE ANALYSIS OF VARIANCE AND COVARIANCE 
Tillie 8.3. 16 fcontinutld) 
, 
n F c .os .10 .1S .20 .2S .30 .3S .Ito .so .60 .70 .80 
ItO 2.253 08 18 39 6S 86 96 
" * * * * * lt2 2.2S1 08 19 41 68 88 97 * .... 2.249 08 20 lt3 70 89 98 
"' 
2.248 08 21 4S 72 91 98 
lt8 2.2116 08 21 47 74 92 
" so 2.245 08 22 48 76 93 99 
52 2.244 09 23 so 78 94 
" S4 2.243 09 24 52 80 95 
" 56 2.242 09 25 S4 82 96 * 58 2.241 09 26 55 83 96 
60 2.240 09 26 57 85 97 
64 2.238 09 28 60 87 98 
68 2.237 10 30 63 89 
" 72 2.235 10 32 66 91 
" 76 2.234 10 33 69 93 
" 80 2.233 11 35 72 94 
" 84 2.232 11 37 74 95 * 88 2.232 11 , 76 96 
92 2.231 12 40 78 97 
96 2.230 12 42 80 97 
100 2.229 12 44 82 98 
120 2.227 14 52 89 
" 11t0 2.22S 16 59 94 * 160 2.224 18 66 97 
180 2.223 20 72 98 
200 2.222 23 77 
" 250 2,220 28 87 * 300 2.219 33 93 
350 2.218 , 96 400 2.218 44 98 
4SO 2.217 49 
" soo 2.217 54 * 600 2.217 63 
700 2.216 71 
800 2.216 77 
900 2.216 83 
1000 2.216 87 
* ,_ velues below thh point ere grMter then .995,

8.3 POWER TABLES 311 
Table 8.3.17 
Power of F test at a = .05. u = 6 
f 
n Fe .os .to ,IS .zo .zs .30 .3S ,Ito .so ,60 ,]0 .eo 
2 3.866 OS OS 06 07 08 08 09 II 
'" 
18 23 29 
3 z.BitB OS 06 06 08 09 II 13 16 24 34 46 51 
" 
2.5n OS 06 07 09 II lit 18 23 36 51 66 80 
5 z.lt45 OS 06 08 10 13 18 zit 31 48 66 81 91 
6 2.372 OS 06 08 II 16 22 30 38 58 77 90 96 
7 2.324 OS 07 09 13 19 26 35 46 68 85 95 99 8 2.291 OS 07 10 IS 21 30 41 53 76 91 98 * 9 2.266 06 07 II 16 zit 35 47 60 82 9lt 99 
10 2.246 06 08 II 18 27 39 52 66 87 97 * II 2.231 06 08 12 20 30 43 57 71 90 98 12 2.219 06 08 13 22 33 47 62 76 93 99 13 2.209 06 09 14 23 36 51 67 eo 95 99 14 2.200 06 09 IS 25 39 55 71 83 97 * 
IS 2.193 06 09 16 27 42 59 74 86 98 16 2.186 06 10 17 29 Its 62 78 89 98 
17 2.181 06 10 18 31 48 66 81 91 99 18 2.176 06 10 19 33 St 69 83 93 99 19 2.171 06 II 20 3S 53 72 86 9lt * 
20 2.168 06 II 21 37 56 74 88 9S 21 2, I 6lt 06 II 22 39 58 77 90 96 
22 2.161 06 12 23 Ito 61 79 91 97 
23 2.158 07 12 24 ltz 63 81 93 98 
24 2.156 07 12 zs .... 6S 83 9lt 98 
zs 2,153 07 13 26 46 68 es 9S 99 26 2. lSI 07 13 27 48 70 87 96 99 27 2,149 07 14 28 so 72 88 96 99 
28 2.147 07 14 29 Sl 74 89 97 99 
29 2.145 07 14 30 S3 7S 91 97 * 
30 Z,lltlt 07 IS 31 ,ss 77 92 98 
31 2,142 07 IS 33 56 79 93 98 32 2.141 07 16 34 se 80 93 99 
33 2.140 07 16 3S 60 82 9lt 
" 34 2.138 07 17 36 61 83 9S 99 
3S 2.137 07 17 37 63 8ft 96 99 
36 2.136 07 17 38 6lt es 96 99 
37 2.135 08 18 39 66 87 97 99 
38 2.134 08 18 ItO 67 88 97 * 39 2.133 08 19 Itt 68 89 97

311 8 f TESTS ON MEANS IN THE ANALYSIS OF VARIANCE AND COY AlliANCE 
Tlble 8.3.17 (continued} 
f 
II Fe .os .10 .IS .zo .2S .30 .35 .Ito .so .60 .70 .80 
Ito 2.132 08 19 lt2 70 89 98 * * * * * * lt2 2.1)1 08 20 .... 72 91 98 
.... 2.129 08 21 lt6 75 92 
" lt6 2.128 08 22 lt8 77 ,.. " ... 2.126 08 23 so 79 95 
" 
so 2.125 09 21t 52 81 
" " 52 2.12 .. 09 25 511 82 
" * 511 2.123 09 26 56 8lt 97 
S6 2.122 09 27 58 86 97 
S8 2.122 09 27 60 87 98 
60 2.121 09 28 61 88 98 
611 2.119 10 30 65 91 
" 68 2.118 10 32 68 92 , 
72 2.117 10 , .. 71 ,.. , 
76 2.116 II 36 711 95 * 
80 2.115 II 38 76 
" 8lt 2.lllt 12 ItO 78 97 
88 2.11 .. 12 lt2 81 98 
92 2.113 12 .... 83 98 
" 
2.112 13 ItS 8lt 
" 
100 2.112 13 lt7 86 
" 120 2.110 IS 56 92 * litO 2.108 17 611 
" 160 2.107 19 71 98 
180 2.106 21 76 
" 
200 2.105 23 81 * 250 2.1011 29 90 
)00 2.103 3S 9S 
350 2.102 Ito 98 
ltoo 2.102 116 
" It so 2.102 52 * 
soo 2.101 57 
600 2.101 67 
700 2.100 75 
800 2.100 82 
900 2.100 87 
1000 2.100 91 
* ,_r ,.luea belaw thla point ere gr•t•r thlln .995.

8.3 POWER TABLES 313 
Table 1.3.18 
Power of F test at a • .05. u z 8 
f 
ft Fe .os .to .IS .20 .2S .30 .)S .40 .so .60 .70 .so 
2 3.230 OS OS 06 07 08 09 10 II IS 20 26 34 
3 2.510 OS 06 06 08 10 12 IS 18 28 40 53 67 
4 2.305 OS 06 07 09 12 16 21 27 42 59 7S 87 
s 2.208 OS 06 08 II IS 20 27 3S ss 74 Ill 
" 6 2.1S2 OS 07 09 12 18 25 34 44 66 84 9S 99 
7 2.115 OS 07 10 14 21 30 ,., 53 76 91 
" * 8 2.089 06 07 10 16 24 3S 47 60 83 9S 
" 9 2.070 06 08 II 18 27 110 Sit 67 18 ,a • 
10 2.055 06 08 12 20 31 ItS 60 73 92 99 
II 2.043 06 08 n 22 34 49 65 79 95 
" 12 2.033 06 09 ... 24 38 54 70 83 97 * n 2.025 06 09 IS 26 ,., 58 74 87 98 tit 2.018 06 09 17 29 ItS 62 78 90 
" IS 2.013 06 10 18 31 48 66 82 92 99 16 2.008 06 10 19 33 St 70 8S ,.. * 17 2.004 06 10 20 3S Sit 73 87 9S 18 2.000 06 II 21 37 57 76 90 97 19 1.996 06 II 22 40 60 79 91 f7 
20 1.993 06 12 23 42 63 82 93 98 21 1.990 07 12 2S 44 66 84 ,.. " 22 1.988 07 I) 26 46 68 86 95 
" 23 1.986 07 13 27 48 71 88 96 
" 2lt 1.984 07 13 28 so 73 ., 97 
" 2S 1.982 07 
'" 
29 S2 75 91 98 * 26 1.98o 07 14 31 Sit 77 92 98 27 1.978 07 IS 32 56 79 93 
" 28 1.977 07 IS 33 sa 81 ,.. 99 
29 1.976 07 16 34 60 83 9S 99 
30 1.974 07 16 36 62 Bit 96 
" 31 1.973 07 17 37 64 86 96 
" 32 1.972 07 17 38 6S 87 97 * 33 1.971 08 18 39 67 88 97 34 1.970 08 18 41 69 89 98 
35 1.969 08 19 42 70 90 98 36 1.968 08 19 43 72 91 98 37 1.967 08 20 
"" 
73 92 
" 38 1.967 08 20 46 7S 93 
" n 1.966 08 21 lt7 76 ,.. "

324 8 F TESTS ON MEANS IN THE ANALYSIS OF VARIANCE AND COVARIANCE 
Tlble 8.3.18 (continued} 
, 
n Fe .os .10 .IS .20 .2S .)0 .3S .Ito .so .60 .70 .80 
Ito 1.96s 08 21 lt8 77 ,.. 99 * * * * * * lt2 1.961t 08 22 so 80 9S 99 .... 1.963 08 23 53 82 96 * lt6 1.962 09 25 ss Bit 97 
lt8 1.961 09 26 S7 86 'J8 
so 1.960 09 27 S9 87 'J8 
S2 1.959 09 28 61 89 99 
Sit 1.958 09 29 63 90 99 
56 1.957 09 30 6S 91 99 
S8 1.957 10 31 67 92 99 
60 1.956 10 32 69 93 99 
6lt I .95S 10 )It 72 95 * 68 1.9Sit 11 37 7S 96 
72 1.953 11 39 78 97 
76 1.952 12 It I 81 'J8 
80 1.9S2 12 It) 83 'J8 
Bit 1.951 12 ItS as 99 
88 1.950 13 It& 87 99 
92 1.9SO 13 so 89 99 
96 1.91t9 lit 52 90 * 
100 1.91t9 lit Sit 92 
120 1.91t7 17 63 96 
lito 1.91t6 19 71 98 
160 1.91ts 22 78 99 
180 .. ,.... Zit 83 * 
200 .. ,.... 27 88 
2SO 1.91t3 , .. 95 
300 1.91tz It I 'J8 
3SO 1.91tl 48 99 
400 1.91t1 Sit * It SO 1.91t1 60 
soo I. 'Jito 66 
600 1.91to 7S 
700 1.91to 82 
800 1.91to 88 
900 1.91to 92 
1000 1.939 9S 
* P-r ,., .. , below thfa pofnt ere grMter then .995.

8.3 POWER TABLES 325 
Table 8.3. 19 
Power of F test at a = .05, u • 10 
f 
n F .os c .10 .IS .20 .zs .30 .3S .40 .so .60 .70 .eo 
2 2.854 OS OS o6 07 08 09 10 12 16 23 30 39 
3 2.2S8 OS o6 07 09 II 13 17 21 32 46 62 76 4 2.133 OS o6 07 10 13 17 23 30 47 65 81 92 
s 2.053 OS 06 08 II 16 22 30 40 61 80 92 98 6 2.008 OS 07 09 13 19 28 38 so 73 90 97 * 7 1.978 OS 07 10 IS 23 33 4S 59 82 95 99 8 1.956 o6 07 II 17 27 39 53 67 88 98 * 9 1.940 06 08 12 20 31 44 60 74 93 99 
10 1.928 06 08 13 22 34 so 66 80 96 * II 1.91·~ o6 09 14 24 38 55 71 84 97 12 1.910 06 09 IS 27 42 60 76 88 98 13 1.903 o6 09 17 29 46 65 81 91 99 14 1.898 06 10 18 32 so 69 84 94 * 
15 1.893 06 10 19 34 53 73 87 95 16 1.889 06 II 20 37 57 76 90 97 
17 1.885 06 II 22 39 60 79 92 98 18 1.882 06 12 23 42 64 82 94 98 
19 1.879 06 12 24 44 67 es 95 99 
20 1.877 07 12 26 47 69 87 96 99 21 1.874 07 13 27 49 72 89 97 99 22 1.872 07 13 29 51 75 91 98 * 23 1.870 07 14 30 S4 77 92 98 24 1.869 07 14 31 S6 79 93 99 
2S 1.867 07 15 33 58 81 94 99 
26 1.866 07 15 34 60 83 95 99 
27 1.864 07 16 36 62 8S 96 99 28 1.863 07 17 37 64 86 97 * 29 1.862 07 17 38 66 88 97 
30 1.861 07 18 40 68 89 98 
31 1.860 08 18 41 70 90 98 
32 1.8S9 08 19 43 72 91 99 
33 1.858 08 19 44 73 92 99 34 1.857 08 20 45 7S 93 99 
35 1.8S6 08 21 47 76 94 99 
36 1.8S6 08 21 48 78 9S 99 
37 1.855 08 22 49 79 95 99 
38 1.8$4 08 22 51 81 96 * 39 1.854 08 23 52 82 96

316 8 f TESTS ON MEANS IN THE ANALYSIS OF VARIANCE AND COVARIANCE 
Table 8.3. 19 (continu«<) 
, 
n Fe .os .10 .IS .20 .25 .30 .35 .Ito .so .60 .70 .80 
ItO l.as3 08 23 53 83 97 * * * * * * * lt2 l.as2 09 25 56 as 98 ..,. l.asl 09 26 sa a7 98 
"' 
l.aso 09 27 61 89 
" lt8 1.849 09 28 63 90 
" so I .81t8 09 30 6S 92 
" 52 I .81t8 10 31 6"7 93 
" Sit 1.847 10 32 69 tit * S6 I .846 10 33 71 95 
sa I .846 10 35 73 96 
60 1 .Sits 10 36 75 96 
6lt 1.81ts 
" 
38 78 97 
68 I .Sijft 
" 
It I 81 98 
72 I .843 12 .. , 84 
" 76 I .842 12 
"' 
86 
" 
80 I .842 13 lt8 88 
" 84 I .lilt I 13 51 90 * 88 I .lilt I lit 53 92 
92 I .840 lit 55 93 
96 I .840 15 57 ,. 
100 1.839 IS 60 95 
120 1.838 18 69 98 
litO l.a37 21 77 
" 160 1.836 24 Bit * 180 1.836 27 88 
200 1.835 30 92 
250 1.831t 38 97 
300 1.831t lt6 
" 350 1.833 S3 * ltoo 1.833 60 
ltSO 1.833 66 
500 1.832 72 
600 1.832 81 
700 1.832 88 
800 1.832 92 
900 1.832 95 
1000 1.832 97 
* P-r ¥111ues bel• thfs potnt are gr•ter tNn .995.

8.3 POWER TABLES 327 
Table 8.3.20 
Power of F test at a • .05, u ~ 12 
n Fe .os .10 .IS .20 .25 .)0 .35 .Ito .so .60 .70 .80 
2 2.604 OS OS 06 07 08 09 II I) 18 25 )It 
" 3 2.148 OS 06 07 08 10 I) 17 22 34 so 66 80 
.. 2.010 OS 06 08 10 14 18 25 33 52 71 86 95 
s '·'" 
OS 06 09 12 17 24 33 
" 
67 as 9S 99 
6 1.905 05 07 10 , .. 21 )0 42 Sit 78 93 99 * 7 1.879 06 07 II 16 25 36 so 6lt 87 97 * 8 1.860 06 08 12 19 29 43 58 72 92 99 
9 1.847 06 08 13 21 33 lt9 6S 79 95 * 
10 1.8)6 06 08 14 24 38 ss 71 as 98 
11 1.827 06 09 15 26 lt2 60 77 89 99 
12 1.821 06 09 17 29 lt6 65 81 92 99 
13 1.815 06 10 18 32 51 70 as 94 * lit 1.810 06 10 19 35 55 71t 88 96 
IS 1.806 06 11 21 37 sa 78 91 97 
16 1.802 06 II 22 40 62 81 93 98 
17 1.799 06 12 21t lt3 66 84 95 99 
18 1.796 07 12 25 46 69 87 96 99 
19 1.794 07 13 27 48 72 89 97 99 
20 1.792 07 13 28 Sl 75 91 98 * 21 1.790 07 , .. )0 Sit 77 92 98 
22 1.788 07 lit )I 56 80 94 99 
23 1.786 07 15 33 59 82 95 99 24 1.785 07 IS )It 61 84 96 99 
25 I .784 07 16 36 63 86 97 * 26 1.782 07 17 37 65 88 97 
27 1.781 07 17 39 68 89 98 28 1.780 07 18 41 70 90 98 
29 1.779 08 18 42 72 92 99 
30 1.778 08 19 
" 
73 93 99 
31 1.777 08 20 45 75 94 99 32 1.776 08 20 47 77 94 99 
33 1.776 08 21 48 78 95 99 )4 1.775 08 22 so 80 96 * 
35 1.77 .. 08 22 Sl 81 96 36 1.774 08 23 53 83 97 37 1.773 08 24 54 84 97 )8 1.773 08 24 ss as 98 
39 1.772 09 25 57 86 98

328 8 f TESTS ON MEANS IN THE ANALYSIS OF V ARIANCB AND COY ARIANCB 
Table 8.3.20 I continued} 
f 
n , .os c .10 .15 .20 .25 .30 .)S .Ito .so .60 .70 .80 
Ito 1.771 09 26 58 87 98 * * * * * * * lt2 I .771 09 27 61 89 99 
ltlt 1.770 09 28 63 91 99 
lt6 1.769 09 30 66 92 99 
lt8 1.768 10 31 68 9lt * 
so 1.768 10 32 71 95 
52 1.767 10 31t 73 96 
Sit 1.766 10 3S 7~ 96 
56 1.766 11 36 77 97 
58 1.766 11 38 78 97 
60 1.765 11 39 eo 98 
6lt 1. 76lt 11 lt2 83 99 
68 1.763 12 ItS 8~ 99 
72 I .763 12 117 88 99 
76 1. 762 13 so 90 * 
80 I .762 111 53 92 
811 1.761 Ill 55 93 
88 I. 761 IS 58 95 
92 1.760 15 60 96 
96 1.760 16 62 96 
100 I. 760 16 65 97 
120 1.759 19 7'+ 99 
140 1.758 23 82 * 160 1.7S7 26 88 
180 1.756 29 92 
200 1.756 33 95 
250 I .755 ltl 98 
300 I. 755 so * )SO 1. 7511 58 
1100 1.75'+ 65 
1150 I. 75'+ 71 
500 1.7511 77 
600 1.753 86 
700 1. 753 91 
800 1.753 95 
900 I .753 91 
1000 1. 753 98 
* Power values below this pofnt ere greeter then .995.

8.3 POWER TABLES 329 
Table 8.3.21 
Power ofF test at a= .05. u = 15 
f 
n Fe: .05 ,10 ,IS ,20 .25 ,30 .3s .40 .so ,60 .70 .eo 
2 2.352 OS OS 06 07 08 10 12 14 20 28 39 51 
3 1.992 OS 06 07 09 II IS 19 25 39 57 74 87 
4 1.880 OS 06 08 II IS 20 28 37 51! 78 92 98 
s 1.826 OS 07 09 13 19 27 38 so 74 91 98 * 6 1.794 OS 07 10 IS 23 34 47 61 as 96 * 7 1.772 06 07 II 18 28 41 56 71 92 99 
8 1,7S7 06 08 12 21 33 48 6S 79 96 * 9 1.745 06 08 14 24 38 ss 72 as 98 
10 1.736 06 09 IS 27 43 61 78 90 99 
II 1,729 06 09 17 30 47 67 83 93 * 12 1.724 06 10 18 33 52 72 87 96 
13 I, 719 06 10 20 36 57 77 90 97 
14 1.715 06 II 21 39 61 81 93 98 
IS 1.711 06 II 23 42 6S 84 95 99 
16 1,708 06 12 25 45 69 87 96 99 
17 1.706 07 12 26 48 72 90 97 * 18 1.704 07 13 28 51 76 92 98 
19 1,702 07 14 30 54 78 93 99 
20 1,700 07 14 31 57 81 95 99 
21 1.698 07 IS 3J 60 84 96 99 
22 1,696 07 16 35 63 86 97 * 23 1.695 07 16 37 65 88 97 
24 1.694 07 17 39 68 89 98 
25 1,693 07 17 40 70 91 98 
26 1.692 07 18 42 72 92 99 
27 1.691 08 19 44 74 93 99 28 1.690 08 20 46 75 94 99 
29 1.689 08 20 47 78 95 * 
30 1.688 08 21 49 80 96 
31 1.687 08 22 51 82 97 
32 1.687 08 22 52 83 97 
33 1,686 08 23 S4 84 98 
34 1.686 08 24 56 86 98 
35 1.685 09 25 57 87 98 36 1.684 09 25 59 88 99 
37 1,684 09 26 60 89 99 
38 1.683 09 27 62 90 99 
39 1.683 09 28 63 91 99

330 8 f TESTS ON MEANS IN THE ANALYSIS OF V AltiANCE AND COY AltiANCE 
Tlble 8.3.21 (continued} 
f 
n Fe .os .to .IS .20 .25 .30 .35 ,Ito .so ,60 .70 .80 
ItO 1,683 09 28 65 92 99 * * * * * * * lt2 1,682 09 30 68 93 * 
"" 
1,681 10 )2 70 9S 
lt6 1,680 10 )3 73 96 
lt8 1,680 10 35 75 97 
so 1.679 10 )6 77 97 
52 1,679 II 38 79 98 
Sit 1.678 II 39 81 98 
56 1.678 II Itt 83 99 
58 1.677 II It) 84 99 
60 1,677 12 .... 86 99 
64 1.676 12 47 89 99 
68 1.676 13 so 91 * 72 1,675 13 S3 93 
76 1,675 , .. 56 ,.. 
80 1.674 IS 59 95 
84 1,674 IS 62 96 
88 1.674 16 64 97 
92 1.673 17 67 98 
96 1.67) 17 69 98 
100 1,673 18 71 99 
120 1.672 21 81 * litO 1.671 25 88 
160 1.670 2!J !J2 
180 1,670 33 96 
200 1.670 37 97 
250 1.669 47 99 
300 1.669 56 * 3SO 1.668 64 
400 1,668 72 
It SO 1,668 78 
soo 1.668 83 
600 1.667 91 
700 1,667 95 
800 1.667 97 
900 1.667 99 
1000 1.667 99 
* P-r Wllues be1- this point are greater than ,995,

8.3 POWER TABLES 331 
Teble 8.3.22 
Power of F test at a = .05, u = 24 
f 
n F .os c ,10 .IS ,20 .2S .30 .3S ·"0 .so .60 .70 .80 
2 I ,9611 OS 06 06 08 09 II 1" 17 26 39 53 69 
3 1.737 OS 06 07 10 13 1a 2" 32 S2 73 aa 96 
" 
1.663 OS 07 09 12 Ia 26 37 "9 7" 91 9a * 
s 1.627 OS 07 10 IS 2" 35 "9 61! aa 9a * 6 1,60S 06 08 12 19 30 "S 61 76 9S * 7 I.S90 06 08 13 22 36 Sli 71 as 9a 
a 1 .sao 06 09 IS 26 "3 62 79 91 99 
9 1 .sn 06 09 17 30 "9 69 a6 9S * 
10 1 .s66 06 10 19 3" ss 76 90 97 
II I .S61 06 II 21 )a 61 al 91! 99 12 I.SS7 06 II 23 "2 66 a6 96 99 
13 I.SSI! 06 12 2S "7 71 89 9a * I" I.SSI 07 13 27 Sl 76 92 9a 
IS I ,5li9 07 13 29 S4 80 94 99 16 I .Sli6 07 14 32 sa a) 96 99 
17 I,Sl!S 07 IS 34 62 86 97 * 18 1.543 07 16 36 6S 89 98 
19 I .Sli2 07 16 )a 69 91 99 
20 l,Sl!O 07 17 "I 72 92 99 21 1.539 07 18 43 75 91! 99 
22 I,S3a 08 19 "S 77 9S * 23 1.S37 oa 20 "a 80 96 24 1.536 08 21 so 82 97 
2S I.S36 oa 22 S2 84 98 
26 I.S3S 08 23 S4 86 98 27 I.S34 o8 2 .. 57 87 99 28 1.533 08 25 59 89 ~ 
29 1.533 09 25 61 90 99 
30 1.532 09 26 63 92 99 31 1.532 09 27 6S 93 * 32 1.531 09 28 66 91! 
33 1,531 09 29 68 91! 34 I .S31 09 30 70 9S 
3S I.S30 09 31 72 96 36 1.530 10 32 73 96 
37 I,S29 10 34 75 97 38 1.529 10 3S 76 97 
39 1,S29 10 36 7a 98

331 8 F TESTS ON MEANS IN THE ANALYSIS OF VARIANCE AND COVARIANCE 
Tmle 8.3.22 (continuedl 
f 
" Fe .05 .10 .IS ,20 .25 .30 .35 .Ito .so .60 .70 .80 
Ito 1.529 10 37 79 98 * * * * * * * * lt2 1.528 11 39 82 99 
.... 1.528 11 .. , 8lt 99 
lt6 1.527 11 lt3 86 99 
lt8 1.527 12 ItS 88 * 
so 1.526 12 lt7 90 
52 1.526 12 49 91 
54 1.526 13 51 92 
56 1.525 13 53 93 
58 1.525 13 55 94 
60 1.525 14 57 95 
6lt 1.524 , .. 60 97 
68 1.524 IS 6lt 98 
72 1.S23 16 67 98 
76 1.523 17 70 99 
80 1.523 18 73 99 
8lt 1.523 18 76 99 
88 1.522 19 79 * 92 1.522 20 81 
96 1.522 21 83 
100 1.522 22 85 
120 1.521 26 92 
litO 1.520 31 96 160 1.520 36 98 
180 1.520 41 99 
200 1,519 47 * 250 1.519 59 
300 1.519 70 
350 1.519 78 
ltoo 1.518 85 
450 1.518 90 
soo 1.518 94 
600 1,518 98 
700 1,518 99 
800 1.518 * 900 1.518 
1000 1.518 
* Power velues below this point ere greeter then ,995,

8.3 POWER TABLES 333 
Table 8.3.23 
Power of F test at a E .10. u = 1 
n F .os c .10 ,IS .20 .25 .30 .35 ,40 .so ,60 .70 ,80 
2 8.526 10 II 12 13 13 14 IS 17 20 23 27 30 
3 4,S4S 10 II 12 13 IS 17 19 22 28 35 42 so .. 3.776 10 II 13 14 17 20 23 27 36 ItS ss 64 
s 3.458 10 II 13 16 19 23 27 32 43 ss 66 76 
6 3.285 10 12 14 17 21 26 )I 37 so 6) 74 83 
7 3.177 10 12 IS 19 23 29 3S 42 56 69 80 89 
8 ),102 10 12 IS 20 25 32 39 47 62 75 85 92 
9 3.048 10 13 16 21 28 35 43 51 66 80 89 95 
10 3.007 10 13 17 23 30 37 46 ss 71 83 92 97 
II 2.975 II 13 18 24 32 40 49 58 75 87 94 98 12 2.949 II 14 19 25 34 43 52 62 78 89 96 99 
13 2,927 II 14 19 27 36 4S ss 65 81 91 97 99 14 2.909 II 14 20 28 37 48 s8 68 83 93 98 99 
IS 2.894 II IS 21 29 39 so 60 70 86 95 98 * 16 2.881 II IS 22 31 41 52 6) 73 88 96 99 
17 2,869 II IS 23 32 4) 54 6S 75 89 97 99 
18 2.859 II 16 23 33 45 56 68 77 91 97 99 
19 2.850 II 16 24 34 46 58 70 79 92 98 * 
20 2.843 II 16 25 36 48 60 72 81 93 98 21 2.836 II 17 26 37 so 62 73 83 94 99 22 2.829 II 17 26 38 51 64 75 84 95 99 23 2.823 II 18 27 39 53 66 77 86 96 99 24 2,818 12 18 28 40 54 67 78 87 96 99 
25 2.813 12 18 29 42 56 69 eo 8& 97 99 26 2.809 12 19 29 43 57 70 81 89 97 * 27 2.805 12 19 30 44 58 72 8) 90 98 28 2.801 12 19 31 45 60 73 84 91 98 
29 2.797 12 20 32 46 61 74 8s 92 98 
30 2.794 12 20 32 47 62 76 86 93 99 
31 2.791 12 20 33 48 63 77 87 93 99 32 2.788 12 21 34 49 65 78 88 94 99 
33 2.786 12 21 34 so 66 79 89 95 99 34 2,783 12 21 35 51 67 80 90 95 99 
35 2.781 13 22 36 52 68 81 90 96 99 
36 2.779 13 22 36 53 69 82 91 96 * 37 2.777 13 22 37 54 70 83 92 96 
)8 2.77S 13 23 38 ss 71 84 92 97 
39 2.773 13 23 38 56 72 es 93 97

334 8 F TESTS ON MEANS IN THE ANALYSIS OF VARIANCE AND COVARIANCE 
Table 8.3.23 (continued} 
f 
n Fe .os .10 .IS .20 .zs .]0 .35 ... o .so .60 .70 .eo 
.. 0 2.771 13 2 .. 39 57 73 85 93 97 * * * * .. 2 2.768 13 2 .. .. 0 59 75 87 94 98 
.... 2.765 13 25 .. 2 60 77 88 95 98 
.. 6 2.762 ... 26 .. 3 62 78 90 96 99 
118 2.760 ... 26 .... 63 80 91 96 99 
so 2.758 ... 27 .. s 65 81 92 97 99 
52 2.756 ... 28 47 66 82 92 97 99 
5I! 2.751! 14 28 .. 8 68 811 93 98 99 
56 2.752 ... 29 .. 9 69 85 94 98 * S8 2.750 IS 30 so 71 86 9S 98 
60 2.7 .. 9 15 30 51 72 87 9S 99 
611 2. 7116 IS 31 53 7 .. 89 96 99 
68 2.7 .. 3 16 33 56 76 90 97 99 
72 2.7 .. 1 16 3 .. 58 78 92 98 99 
76 2.739 16 35 59 80 93 98 * 
80 2.738 17 36 61 82 94 99 
811 2.736 17 38 63 84 95 
" 88 2.735 17 39 6S &5 96 99 
92 2.733 18 40 67 86 96 
" 96 2.732 18 41 68 88 97 
" 
100 2.731 18 42 70 89 97 * 120 2.727 20 .. 8 76 93 99 
lito 2.724 22 53 82 96 99 
160 2.721 24 57 86 98 * 180 2.719 2S 62 89 99 
200 2.718 27 6S 92 99 
250 2.716 31 711 96 * 300 2.71 .. 35 80 98 
350 2.713 39 es 99 
.. 00 2.712 42 89 * .. so 2.711 46 92 
soo 2.711 49 94 
600 2.710 ss 97 
700 2.709 61 98 
800 2.709 66 99 
900 2.708 70 * 1000 2.708 7 .. 
* P-r values below this point are gr•ter then .995.

8.3 POWER TABLES 335 
Table 8.3.24 
Power ofF test at a • .10. u = 2 
f 
n Fe .os .10 .IS .20 .2S .30 .35 .Ito .so .60 .70 .eo 
2 s.lt6z 10 II 12 13 13 lit IS 17 20 23 27 32 
3 3.'+63 10 II 12 lit IS 17 20 22 29 36 ItS 53 It ).Oo6 10 II 13 IS 17 20 zit 28 38 lt8 59 70 
s 2.807 10 IZ 13 16 zo Zit Z9 )It lt6 59 71 81 
6 Z.69S 10 IZ ,,. 18 zz Z7 33 ItO Sit 68 80 89 
7 Z.6Zit 10 IZ IS 19 Zit 30 37 '+s 61 7S 86 93 8 Z.S7S II 13 16 Zl 27 )It ,., so 67 81 90 96 
9 2.538 II 13 17 22 29 37 ItS ss 72 es 9lt 98 
10 2.511 II 13 18 21t 31 Ito lt9 59 76 89 96 99 
II 2.lt89 II lit 18 25 33 It) 53 63 80 92 97 99 12 2.1t71 II lit 19 27 36 lt6 S6 67 8lt 9lt 98 * 13 2.1tS6 II lit 20 28 38 '+9 60 70 86 9S 99 lit 2.ltltlt II IS 21 30 ItO Sl 63 73 89 97 99 
IS 2.1t31t II IS 22 31 lt2 Sit 66 76 91 97 * 16 2.1t2S II 16 23 32 ..,. S6 68 79 92 98 
17 2.1t17 II 16 21t )It lt6 59 71 81 9lt 99 18 2.lt10 II 16 2lt 35 lt8 61 73 8) 95 99 
19 2.1t01t II 17 2S 37 so 63 75 85 96 99 
20 2.398 12 17 26 38 52 6S 77 87 97 * 21 2.393 12 17 27 39 53 67 79 88 97 22 2.389 12 18 Z8 It I ss 69 81 90 98 
23 2.385 12 18 29 lt2 57 71 83 91 98 2lt 2.381 12 19 Z9 4) 59 73 8lt 92 99 
2S 2.378 12 19 30 4S 60 74 86 93 99 26 2.375 12 19 31 46 62 76 87 9lt 99 27 2.372 12 20 32 47 63 78 88 95 99 Z8 Z.369 IZ zo 33 48 6S 79 89 9S 99 
29 2.367 12 20 33 so 66 80 90 96 * 
30 2.365 12 21 34 Sl 68 82 91 96 31 2.363 13 21 3S 52 69 83 92 97 32 2.361 13 22 36 S3 70 8lt 93 97 33 2.359 13 22 37 Sit 71 8S 93 98 34 2.357 13 22 37 ss 73 86 9lt 98 
35 2.3SS 13 23 38 S6 74 87 9S 98 36 2.3Sit 13 23 39 S7 75 88 95 98 37 2.352 13 24 Ito 59 76 89 96 99 38 2.351 13 21t Ito 60 77 89 96 99 
39 2.350 13 2lt It I 61 78 90 96 99

336 8 f TESTS ON MEANS IN THE ANALYSIS OF VARIANCE AND COVARIANCE 
Tlble 8.3.24 (continued} 
f 
n 'c .os .to .IS .20 .25 .)0 .:JS .Ito .so .60 .70 .80 
Ito 2.)118 13 25 lt2 62 79 91 97 , * * * * lt2 2.:Jit6 ... 25 .. , 6ft 81 92 
" , .... 2.:Jitlt 
'" 
26 ItS 6S 82 , ,a * 
"' 
2.31t2 
'" 
27 lt6 67 8ft ,.. 
-
ItS 2.:Jitt ... 28 lt8 
" 
as 95 , 
so 2.,, 
'" 
2a lt9 71 a7 
" , 
52 2.33a IS 29 so 72 88 
" , 
Sit 2.336 IS 30 52 7ft a9 
" , 
56 2.335 IS 31 53 75 ~ 
" , 
sa 2.:J31t IS 31 Sit 76 91 ,a * 
60 2.m IS )2 ss 78 n 
-"' 
2.331 16 , 58 80 , -
68 2.:JU 16 35 60 82 
" , 
72 2.32a 17 36 62 8ft 
" " 76 2.326 17 3a 6S 86 
" " 
80 2.325 17 , 67 88 
" * 8ft 2.)21t ta ItO 69 a9 
-
88 2.323 18 lt2 70 ~ 
-
92 2.322 18 lt3 72 92 
" " 
2.321 19 .... 7ft , " 100 2.321 
" 
ItS 75 , " 120 2.3ta 21 52 82 
" * litO 2.315 23 57 87 98 16o 2,311t 25 62 91 
" 180 2.313 27 67 ,.. * 
200 2.312 29 7i 
" 250 2.310 33 80 
-
300 2.309 37 86 
" 350 2.308 lt2 90 * ltoo 2.307 lt6 ,.. 
It SO 2.307 lt9 
" soo 2.306 53 97 600 2.)06 60 
" 700 2.305 66 * 800 2.305 71 
900 2.305 76 
1000 2.301t 80 
* ,_ values below this point are gr .. ter then ,995,

8.3 POWER TABLES 337 
Table 8.3.25 
Power ofF test at a • .10, u = 3 
, 
n Fe .os • 10 .IS .20 .25 .30 .35 .Ito .so .60 .70 .eo 
2 ... 191 10 II 12 12 13 IS 16 17 20 25 29 35 
3 2.921t 10 II 12 lit IS 18 20 23 31 39 lt9 59 .. 2.606 10 II 13 15 18 21 25 30 It I 53 65 76 
5 2.1t62 10 12 lit 17 20 25 30 37 50 6lt 77 87 
6 2.381 10 12 IS 18 23 29 35 43 59 73 8S 93 
7 2.327 II 12 IS 20 26 32 40 49 66 81 91 96 s 2.291 II 13 16 22 28 36 45 Sit 72 86 91! 98 
9 2.26'+ II 13 17 23 31 ItO lt9 59 78 90 97 99 
10 2.21t3 II lit 18 25 33 It) Sit 6lt 82 93 98 * II 2.226 II 14 19 27 36 lt6 58 68 86 95 99 
12 2.213 II 14 20 28 38 so 61 72 89 97 99 
13 2.202 II IS 21 30 41 53 65 76 91 98 * 14 2.192 II IS 22 31 43 56 68 79 93 98 
IS 2.184 II 16 23 33 45 59 71 82 95 99 
6 2.177 II 16 21t 35 48 61 74 84 96 99 
7 2.171 II 16 25 36 so 6lt 77 86 97 * 18 2.166 II 17 26 38 52 66 79 88 98 
19 2.162 12 17 27 39 54 69 81 90 98 
20 2.157 12 18 28 41 56 71 83 91 99 21 2.154 12 18 29 43 s8 73 8S 93 99 22 2.150 12 18 29 .... 60 75 86 91! 99 
23 2.147 12 19 30 46 62 77 88 95 99 24 2.14'+ 12 19 31 47 6lt 79 89 95 * 
25 2.142 12 20 32 48 66 80 90 96 
26 2.139 12 20 33 so 67 82 91 97 27 2.137 12 21 34 Sl 69 83 91 97 28 2.135 12 21 35 53 70 84 93 98 29 2.133 13 21 36 Sit 72 86 91! 98 
30 2.132 13 22 37 ss 73 87 95 98 
31 2.130 13 22 38 57 75 88 95 99 32 2.129 13 23 39 58 76 89 96 99 33 2.127 13 23 39 59 77 90 96 99 
34 2.126 13 23 ItO 60 78 91 97 99 
35 2.121t 13 24 41 61 79 91 97 99 36 2.123 13 24 42 63 81 92 98 99 
37 2.122 13 25 43 6lt 82 93 98 * 38 2.121 14 25 
"" 
6S 83 93 98 
39 2.120 14 26 45 66 84 91! 98

338 8 f TESTS ON MEANS IN THE ANALYSIS OF VARIANCE AND COVARIANCE 
T•bl• 8.3.25 (continued} 
f 
n F c .os .10 .IS .20 .zs .30 .3S .Ito .so .60 .70 .eo 
ItO 2.119 14 26 45 67 84 ,.. 99 * * * * * 42 2.118 14 27 47 69 86 95 
" .... 2.116 14 28 49 71 88 96 
" 46 2.115 14 28 so 73 89 97 99 
48 2.113 IS 29 S2 75 90 97 * 
so 2.112 IS 30 53 76 91 98 
52 2.111 IS 31 ss 78 92 98 
Sit 2.110 IS 32 S6 79 93 
" S6 2.109 IS 33 S8 81 ,.. 99 
S8 2.108 16 33 59 112 9S 99 
60 2.107 16 34 60 83 95 99 
64 2.106 16 36 63 8S 96 99 
68 2.104 17 37 66 88 97 * 72 2.103 17 39 68 89 98 
76 2.102 17 41 70 91 98 
80 2.101 18 lt2 72 92 99 
8ft 2.101 18 .... 74 93 
" 88 2.100 19 Its 76 ,.. " 92 2.099 19 lt6 78 95 
" 96 2.098 20 lt8 80 96 * 
100 2.098 20 49 81 96 
120 2.096 22 S6 87 
" 140 2.094 Zit 62 92 
" 160 2.093 26 68 'JS * 180 2.092 28 72 97 
200 2.091 30 77 98 250 2.089 3S es 
" 300 2.088 ItO 91 * 350 2.088 Its ,.. 
ltOO 2.087 so 97 
It so 2.087 S4 98 
soo 2.087 S8 
" 600 2.086 6S * 700 2.086 71 
800 2.086 77 
900 2.085 81 
1000 2.08s 85 
* P-r qluu below this point •r• gr•ter then .995.

8.3 POWER TABLES 339 
Table 8.3.26 
Power ofF test at a= .10, u = 4 
f 
n F .os ,10 ,IS ,20 .25 .30 .35 ,40 .so .60 .70 .80 c 
2 ).520 10 11 11 12 13 IS 16 18 21 26 32 38 
3 2.605 10 11 12 14 16 18 21 25 33 4) S3 64 
4 2.361 10 11 13 IS 18 22 27 '32 44 57 70 81 
s 2.249 10 12 14 17 21 26 32 
~l 
54 69 82 91 6 2.184 10 12 15 19 24 31 )8 63 79 89 96 
7 2.142 11 13 16 21 27 35 4) 53 71 8S 94 98 8 2.113 11 I) 17 23 )0 39 48 59 77 90 97 99 
9 2.091 11 13 18 24 33 43 53 64 82 94 98 * 
10 2.074 11 14 19 26 )6 47 58 69 87 96 99 11 2.061 11 14 20 28 )8 so 62 73 90 97 * 12 2.050 11 IS 21 30 41 54 66 77 92 98 
13 2.041 11 IS 22 32 44 57 70 81 94 99 
14 2.034 11 16 23 34 46 60 73 84 96 99 
IS 2.027 11 16 24 35 49 6) 76 86 97 * 16 2.022 11 16 25 37 51 66 79 88 98 
17 2.017 11 17 26 39 54 69 81 90 98 
18 2.012 12 17 27 
"' 
56 71 84 92 99 
19 2.009 12 18 28 42 58 74 86 93 99 
20 2.005 12 18 29 44 61 75 87 94 99 21 2.002 12 19 30 46 63 78 89 95 * 22 1.999 12 19 )I 47 65 80 90 96 
23 1.997 12 20 32 49 67 82 92 97 24 1.994 12 20 33 51 69 8) 93 97 
25 1.992 12 21 34 52 70 85 94 98 26 1.990 12 21 35 54 72 86 95 98 27 1.989 I) 21 36 ss 74 87 95 99 28 1.987 13 22 37 57 7S 89 96 99 
29 1.986 13 22 38 sa 77 90 97 99 
30 1.984 13 23 39 60 78 91 97 99 
31 1.983 13 23 40 61 79 92 97 99 32 1.982 13 24 41 62 81 92 98 * 33 1.980 13 24 42 64 82 93 98 34 1.979 13 2S 43 65 83 94 98 
35 1.978 •3 25 44 66 84 94 99 36 1.977 
'" 
26 4S 67 85 95 99 
37 1.977 
'" 
26 46 69 86 96 99 
38 1.976 14 26 47 70 87 96 99 
39 1.975 14 27 48 71 88 96 99

340 8 f TESTS ON MEANS IN THE ANALYSIS OF VARIANCE AND COVARIANCE 
Table 8.3.26 (continued) 
f 
n Fe .os .10 .IS .20 .zs .30 .35 .40 .so .60 .70 .so 
40 1.974 14 27 49 72 89 97 99 * * * * * 42 1.973 lit 28 51 74 90 97 * 44 1.971 lit 29 52 76 91 98 
46 1.970 IS 30 S4 78 93 98 
48 1.969 IS 31 S6 79 9lt 99 
so 1.968 IS 32 57 81 9lt 99 
52 1.967 IS 33 59 83 9S 99 
54 1.966 16 34 61 84 96 99 
56 1.966 16 3S 62 as 96 * sa 1.965 16 36 64 86 97 
60 1.964 16 37 6S 88 97 
64 1.963 17 38 68 90 98 
68 1.962 17 40 70 91 99 
72 1.961 18 42 73 93 99 
76 1.960 18 44 75 9lt 99 
80 1.9S9 19 4S 77 9S * 84 1.9S9 19 47 79 96 
88 1.9S8 19 48 81 97 
92 1.9S7 20 so 83 97 
96 1.9S7 20 52 84 98 
100 1.9S6 21 S3 86 98 
120 1.954 23 60 91 99 
140 1.953 2S 67 9S * 160 1.952 28 73 97 
180 1.951 30 77 98 
200 1.951 32 82 99 
250 1.9SO 38 89 * 300 1.9"9 43 9lt 
350 1.91t8 49 97 
400 1.91t8 53 98 
4SO 1.9"7 sa 99 
soo 1.9"7 62 * 600 1.91t7 70 
700 1.9"7 76 
800 1.91t6 al 
900 1.91t6 86 
1000 I. 91t6 89 
* P-r values below this point are greater than· .99S.

8.3 POWER TABLES 341 
Table 8.3.27 
Power ofF test at a= .10. u = 5 
n Fe .os • 10 .IS .20 .25 .30 .3S ,40 .so ,60 .70 .80 
2 3.108 10 II II 12 13 IS 16 18 22 21J 34 41 
3 2.394 10 II 12 14 16 19 22 26 35 46 58 69 4 2.196 10 II 13 16 19 23 28 34 47 62 75 8S 
s 2.103 10 12 lit 18 22 28 34 lt2 S8 74 86 94 6 2.049 10 12 IS 20 25 32 r.o 49 68 83 93 97 7 2.011t II 13 16 22 28 37 46 56 75 89 96 99 8 1.990 II 13 17 23 32 It I 52 63 81 93 98 * 9 1.971 II lit 18 26 35 46 57 68 86 96 99 
10 1.957 II 14 19 28 38 so 62 73 90 97 * II 1.946 II 14 21 30 It I Sit 66 78 93 99 12 1.937 II IS 22 32 .... 57 70 81 95 99 13 1.929 II IS 23 34 lt7 61 74 8lt 96 * 14 1.923 II 16 24 36 so 64 77 87 97 
IS 1.917 II 16 25 38 52 67 80 90 98 16 1.912 II 17 26 Ito ss 70 83 92 99 17 1,908 12 17 27 41 58 73 8S 93 99 18 1.905 12 18 29 It) 60 76 87 95 99 19 1.902 12 18 30 4S 62 78 89 96 * 
20 1.899 12 19 31 47 65 so 91 96 21 1,896 12 19 32 49 67 82 92 97 22 1,894 12 20 33 51 69 8lt 93 98 23 1.891 12 20 34 52 71 86 94 98 24 1,890 12 21 35 54 73 87 95 99 
25 1.888 12 21 36 56 75 88 96 99 26 1.886 13 22 38 57 76 90 97 99 27 1.885 13 22 39 59 78 91 97 99 28 1.883 13 23 40 61 79 92 98 99 29 1.882 13 23 41 62 81 93 98 * 
30 1.881 13 21t lt2 64 82 94 98 31 1,880 13 24 It) 6S 83 94 99 32 1.879 13 25 44 66 85 95 99 33 1.878 13 25 4S 68 86 96 99 34 1.877 lit 26 46 69 87 96 99 
35 1.876 11t 26 47 70 88 97 99 36 1.875 14 27 48 72 89 97 99 37 1.874 14 27 49 73 90 97 * 38 1.874 14 28 so 74 90 98 
39 1.873 , .. 28 Sl 75 91 98

342 8 f TESTS ON MEANS IN THE ANALYSIS OF VARIANCE AND COVARIANCE 
Table 8.3.27 (continued) 
, 
n Fe .os ,10 ,IS ,20 ,2S .30 .3S .Ito .so .60 .70 .eo 
40 1,872 14 29 S2 76 92 98 * * * * * * lt2 1.871 14 30 Sit 78 93 99 
.... 1,870 IS 31 S6 80 9lt 99 
lt6 1,869 IS 32 sa 82 9S 99 
48 1.868 IS 33 60 83 96 99 
so 1.867 IS 34 61 as 96 * 52 1.866 16 3S 63 86 97 
54 1.866 16 36 6S 88 98 
S6 1.86S 16 37 66 89 98 
58 1.864 16 38 68 90 98 
60 1.864 17 39 69 91 99 
64 1,863 17 41 72 93 99 
68 1,862 18 43 7S 9lt 99 
72 1,861 18 4S 77 95 * 76 1.860 19 46 79 96 
80 1,860 19 48 81 97 
84 1.8S9 20 so 83 98 
88 1.8S8 20 S2 8S 98 
92 1.8S8 21 Sit 86 98 
96 1.858 21 ss 88 99 
100 I,BS7 22 57 89 99 
120 I.BSS 24 64 9lt * 140 1.854 27 71 97 
160 1,8S3 29 77 98 
ISO 1,8S3 32 81 99 
200 1.852 34 as * 2SO 1.851 40 92 
300 I.BSI 46 96 
3SO 1.8so 52 98 
400 1.8so 57 99 
4SO 1.849 62 * 
soo 1.849 66 
600 1.849 71t 
700 1.849 8o 
800 1.849 84 
900 1.848 89 
1000 1,848 92 
* 
P~ values below this point are gr .. ter thin .995.

8.3 POWER TABLES 343 
Table 8.3.28 
Power ofF test at a= .10, u = 6 
n Fe .os .10 .15 .20 .25 .30 .35 .Ito .so .60 .70 .so 
2 2.a27 10 11 11 12 13 14 17 19 23 29 36 
"" 3 2.243 10 11 12 14 16 19 23 27 37 49 61 73 
" 
2.075 10 11 13 16 20 24 30 )6 50 66 79 a9 
5 1.996 10 12 14 18 23 29 36 ~os 62 78 89 96 
6 1.950 II 12 15 20 26 34 4) 53 71 a6 95 99 
7 1.919 11 13 17 22 30 39 49 60 79 92 98 * a l.a9a II 13 18 24 33 
"" 
55 66 as 95 99 
9 1.aa2 11 14 19 27 37 48 61 72 89 97 * 
10 l.a70 II 14 20 29 40 53 66 74 93 99 
II 1.860 II IS 21 31 43 57 70 al 95 99 
12 l.as2 11 IS 23 33 46 61 74 as 97 * 13 1.846 II 16 24 35 so 64 78 a8 9a 
'" 
1.840 11 16 25 38 53 68 81 90 98 
IS 1.835 II 17 26 40 56 71 84 92 99 16 1.831 12 17 27 42 sa 74 86 94 99 
17 1.827 12 Ja 29 
"" 
61 77 a8 95 * 18 J.a24 12 18 30 46 64 79 90 96 
19 J.a21 12 19 31 48 66 82 92 97 
20 1.819 12 19 32 so 68 84 93 98 
21 l,al7 12 20 )It 52 71 as 94 98 
22 1.815 12 20 35 54 73 87 95 99 
23 1,813 12 21 36 56 75 a9 96 99 24 1.811 13 21 37 57 77 90 97 99 
25 t.ato 13 22 38 59 78 91 97 99 
26 1.ao8 13 23 40 61 80 92 98 * 27 1.807 I) 23 41 6) 82 9) 98 
2a l.a06 I) 24 42 64 83 94 99 29 l.aos 13 24 43 66 84 95 99 
30 1.803 13 25 
"" 
67 86 96 99 31 l.ao2 13 25 46 69 87 96 99 32 1.802 14 26 47 70 88 97 99 
33 l.aol 14 26 48 71 a9 97 * )4 1.800 14 27 49 73 90 97 
35 1.799 14 27 so 74 91 98 
36 1.798 
'" 
2a 51 75 91 98 
37 1.798 14 29 52 76 92 98 
38 1.797 
'" 
29 53 78 93 99 
39 1.797 14 30 54 79 94 99

344 8 f TESTS ON MEANS IN THE ANALYSIS OF VARIANCE AND COVARIANCE 
Table 8.3.28 (continued} 
f 
n Fe .os .10 ,IS ,20 .25 .30 .)S .Ito .so ,60 .70 .so 
Ito 1.796 IS 30 ss 80 9lt 99 * * * * * * lt2 1.795 IS 31 57 82 95 99 
.... I. 79'+ IS 32 59 Bit 96 99 
lt6 1.793 IS 33 61 as 97 * ItS 1.792 16 35 63 87 97 
so 1.791 16 36 65 88 98 
52 1.791 16 37 67 89 98 
Sit 1.790 16 38 68 91 99 
56 1.790 17 39 70 92 99 
S8 1.789 17 Ito 71 92 99 
60 1.789 17 lt1 73 93 99 
6lt 1.788 18 lt3 76 95 * 68 1.787 18 ItS 78 96 
72 1.786 19 lt7 81 97 
76 1.785 19 lt9 83 98 
8o 1.785 20 S1 as 98 
Bit 1. 78lt 20 53 86 99 
88 I, 78lt 21 ss 88 99 
92 1.783 21 57 89 99 
96 1,783 22 sa 91 99 
100 1.783 22 60 92 * 120 1.781 25 68 96 
140 1.780 28 7S 98 
160 1.779 31 80 99 
180 1.779 33 as * 
200 1.778 36 89 
250 1.778 It) 9lt 
300 1.777 lt9 97 
350 1.777 ss 99 
ltOO 1.776 60 * 450 1.776 66 
soo 1.776 70 
600 1.776 78 
700 1.775 Bit 
800 1.775 89 
900 1.775 92 
1000 1.77S 9lt 
* P-r values below this point ere greeter then .995.

8.3 POWER TABLES 345 
Table8.3.29 
Power ofF test at a= .10. u = 8 
f 
n Fe .os .to • 1 s .20 ,25 .30 .35 ,40 .so ,60 .70 .80 
2 2.469 10 
" " 
12 14 15 17 20 2S 33 41 so 
3 2.038 10 
" 
13 IS 17 21 2S 30 41 ss 68 80 
4 1.909 10 12 14 17 21 26 32 40 S6 72 8s 93 
s 1.847 10 12 IS 19 2S 32 40 49 68 84 94 98 6 1.811 
" 
13 16 21 29 37 48 58 78 91 98 * 7 1.787 
" 
13 17 24 33 43 ss 66 8s 9S 99 
8 1.770 
" 
14 19 26 36 48 61 73 90 98 * 9 1.757 
" 
14 20 29 40 53 67 79 94 99 
10 1.747 
" 
IS 21 )I 44 S8 72 83 96 99 
" 
1.740 
" 
15 23 34 48 63 76 87 98 * 12 1.733 
" 
16 24 36 St 67 80 90 99 
13 1.728 
" 
16 26 39 55 71 84 93 99 
14 1.723 
" 
17 27 41 58 74 87 94 99 
IS 1.720 12 18 28 44 61 77 89 96 * 16 1.716 12 18 30 46 64 80 91 97 
17 1.713 12 19 31 48 67 83 93 98 
18 1. 711 12 19 33 51 70 85 94 98 
19 1.709 12 20 34 53 72 87 95 99 
20 1.707 12 20 3S 55 75 89 96 99 21 1.705 12 21 37 57 77 91 97 99 
22 1.703 13 22 38 59 79 92 98 * 23 1.702 13 22 loO 61 81 93 98 
24 1.700 13 23 41 63 8) 94 99 
25 1,699 13 2lo lo2 6S 8lo 95 99 
26 1,698 13 2lo 44 67 86 96 99 
27 1.697 13 25 loS 69 87 96 99 28 1.696 13 25 lo6 70 88 97 * 29 1.695 13 26 loS 72 90 97 
30 1.694 llo 27 49 74 91 98 
31 1.693 tlo 27 so 75 92 98 
32 1.692 14 28 52 76 92 99 
33 1,692 llo 29 53 78 93 99 )lo 1,691 14 29 Slo 79 94 99 
35 1.691 llo 30 55 80 95 99 
36 1,690 14 30 S6 81 95 99 
37 1.689 IS 31 S8 83 9b 99 
38 1,689 IS 32 59 84 96 * 39 1.688 IS 32 60 85 97

346 8 f TESTS ON MEANS IN THE ANALYSIS OF VARIANCE AND COVARIANCE 
Table 8.3.29 (conrinued) 
f 
n Fe .os .10 .IS .20 .2S .)0 .35 .Ito .so .60 .70 .eo 
Ito 1.68a IS 33 61 a6 97 * * * * * * * lt2 1.6a7 IS )It 63 a7 98 .... 1.6a6 16 3S 6S a9 98 
lt6 1.6a6 16 37 67 90 99 
Ita 1.68S 16 )a 69 92 99 
so 1.681t 16 39 71 93 99 
S2 1.681t 17 ItO 73 94 99 
Sit 1.683 17 42 7S 94 99 
S6 1.683 17 It) 76 9S * sa 1.6a2 Ia lt4 7a 96 
60 1.6a2 Ia ItS 79 96 
6lt 1.681 Ia Ita a2 97 
6a 1.681 19 so 84 9a 
72 1.6ao 20 S2 a6 99 
76 1.679 20 Sit 88 99 
ao 1.679 21 S6 90 99 
84 1.679 21 sa 91 99 
88 1.67a 22 60 93 * 92 1.67a 23 62 94 
96 1.677 23 6lt 9S 
100 1.677 21t 66 9S 
120 1.676 27 74 9a 
140 1.67S 30 81 99 
160 1.67S 33 86 * lao 1.674 36 90 
200 1.674 39 93 
2SO 1.673 47 97 
300 1.673 S4 99 
)SO 1.672 61 * ltoo 1.672 66 
4SO 1.672 72 
soo 1.672 76 
600 1.671 84 
700 1.671 a9 
800 1.671 9) 
900 1.671 96 
1000 1.671 97 
* Power values below thh point are !lreater than .99S.

8.3 POWEll TABLES 347 
Table 8.3.30 
Power ofF test at a= .10, u = 10 
f 
n Fe .os ,I 0 .IS ,20 ,2S .30 .3S ·"0 .so ,60 .70 .eo 
2 2,2,.8 10 11 12 13 I" 16 18 21 27 36 "S Sl 
3 I, 90't 10 II 13 IS 18 22 26 32 "S 60 7" 8S 
" 
1.799 10 12 I" 17 22 28 3S "3 61 78 90 96 
s 1,7,.7 II 12 IS 20 26 3" 
"" 
S" 7" 89 96 99 6 1,717 II 13 17 23 31 "I S2 63 83 9S 99 * 7 1.697 II 13 18 2S 3S "7 S9 71 90 98 * 8 1,683 II I" 20 28 39 S3 66 78 
"' 
99 
9 1.672 II IS 21 31 
"" se 72 Ll+ 96 * 
10 1,661! II IS 23 3" lj8 63 77 88 98 
II 1.6S7 II 16 2" 37 S2 68 82 91 99 
12 1,6S2 II 16 26 39 S6 72 8S 93 99 
13 1,61!8 II 17 27 "2 59 76 88 95 * I" I ,&ljlj 12 18 29 "S 63 79 91 97 
IS 1,61!1 12 18 30 lj] 66 82 93 98 
16 1,638 12 19 32 so 69 85 
"' 
98 
17 1,63S 12 20 33 S3 72 87 96 99 
18 1,633 12 20 3S ss 75 89 97 99 
19 1.631 12 21 37 S7 78 91 98 * 
20 1.630 12 22 38 60 80 93 98 
21 1.628 13 22 ljO 62 82 
"' 
99 22 1.627 13 23 "I 61! 81! 9S 99 
23 1,62S 13 2" "3 66 86 96 99 
2" 1.62" 13 2" 
"" 
68 87 97 99 
2S 1.623 13 2S "6 70 89 97 * 26 1.622 13 26 "7 72 90 98 
27 1.621 I" 26 "9 7" 91 98 28 1,620 14 27 so 76 92 98 
29 1.620 I" 28 52 77 93 99 
30 1.619 I" 28 S3 79 
"' 
99 31 1,618 I" 29 ss 80 95 99 
32 1.618 I" 30 56 81 9S 99 
33 1.617 I" 31 57 83 96 99 
3" 1.616 IS 31 S9 81! 96 * 
35 1,615 IS 32 60 85 97 36 1,615 IS 33 61 86 97 37 1,61S IS 33 62 87 98 38 1,61S IS 34 61! 88 98 
39 1.61" IS 3S 65 89 98

348 8 f TESTS ON MEANS IN THE ANALYSIS OF VARIANCE AND COY ARIANCE 
Teble 8.3.30 (conrinutldJ 
, 
n Fe .os .10 .IS .20 .2S .30 .3S .Ito .so .60 .70 .eo 
ItO 1.614 15 35 66 90 98 * * * * * * • lt2 1.613 16 37 68 91 
" 44 1.612 16 38 70 93 
" lt6 1.612 16 Ito 72 ,. " lt8 1.611 17 lt1 74 95 * 
so 1.611 17 lt2 76 95 
52 1.610 17 44 78 96 
Sit 1.610 18 ItS 80 97 
S6 1.609 18 lt6 81 97 
S8 1.609 18 48 83 98 
60 1.609 19 lt9 84 98 
64 1.608 19 52 86 
" 68 1.607 20 Sit 89 
" 72 1.607 21 S6 90 
" 76 1.607 21 S9 92 • 
80 1.606 22 61 93 
84 1.606 23 63 ,. 
88 1.605 23 66 9S 
92 1.605 24 68 96 
96 1.605 2S 70 97 
100 !.60S 2S 71 97 
120 1.604 29 79 
" 140 1.603 32 86 * 160 1.603 36 90 
180 1.602 
" " 
200 1.602 43 96 
2SO 1.601 S1 
" 300 1.601 S9 * 350 1.600 66 
400 1.600 72 
It SO 1.600 77 
soo 1.600 81 
600 1.600 88 
700 1.600 93 
800 I.S99 96 
900 I.S99 98 
1000 I.S99 
" 
• P-r values below thfl potnt ara gr•ter than .995 •

8.3 POWER TABLES 349 
Table 8.3.31 
Power ofF test at a= .10. u = 12 
f 
" 'c .os ,10 ,IS ,20 .2S .30 .35 .40 .so .60 .70 .80 
2 2.097 10 11 11 13 IS 17 19 22 29 39 49 61 
3 1.809 10 11 13 IS 19 23 28 34 49 6S 79 89 
4 1.719 10 12 14 18 23 30 38 47 66 82 93 98 
s 1.67S 11 12 16 21 28 37 47 S8 78 92 98 • 6 1.649 11 13 17 24 33 .... 56 68 87 97 99 
7 1.631 11 14 19 27 37 50 64 76 93 99 • 8 1.619 11 14 20 30 42 S6 70 82 96 * 9 1.610 II 15 22 33 47 62 76 87 98 
10 1,60) II 16 24 )6 51 68 81 91 99 
11 1.597 II 16 25 39 56 72 86 ,.. 99 
12 1.592 II 17 27 42 60 77 89 96 * 13 1.588 12 18 29 4S 64 80 92 97 
14 1.585 12 18 31 48 67 84 ,.. 98 
IS 1.582 12 19 32 51 71 86 95 99 
16 1,580 12 20 34 S4 74 89 96 99 
17 I.S78 12 20 36 56 77 91 97 * 18 1.576 12 21 37 59 79 92 98 
19 1.574 13 22 39 62 82 ,.. 99 
20 1.573 I) 2) 41 64 84 95 99 
21 1.571 I) 23 43 66 86 96 99 
22 1.570 I) 24 .... 69 88 97 * 2) 1.569 I) 2S 46 71 89 97 
24 I.S68 I) 26 48 73 91 98 
25 1.567 13 26 49 75 92 98 26 1.566 14 27 Sl 77 93 99 
27 1.565 14 28 52 78 ,.. 99 28 l.S6S lit 29 54 80 95 99 
29 I.S64 lit 29 ss 81 95 99 
)0 1.563 14 30 57 8) 96 * 31 1.56) 14 31 S8 84 97 )2 1.562 IS )2 60 85 97 
33 1.562 IS 32 61 87 98 ,.. 1.561 IS 33 6) 88 98 
35 1.561 IS )4 611 89 98 36 1.560 IS 35• 65 90 99 
37 1.560 15 35 67 90 99 
38 1.560 16 36 68 91 99 
39 1.559 16 37 69 92 99

350 8 f TESTS ON MEANS IN THE ANALYSIS OF VARIANCE AND COVARIANCE 
Tlblto 8.3.31 (continu«J} 
f 
n Fe .os .10 .IS .20 .2S .)0 .)S .Ito .so .60 .70 .eo 
Ito 1.SS9 16 ,a 70 93 99 * * * * * * * lt2 1.ssa 16 , 73 ,.. 99 
.... 1.s5a 17 It I 7S 9S * lt6 I.SS7 17 lt2 77 96 
Ita I.SS7 17 .... 79 97 
so 1.SS6 Ia ItS 81 97 
S2 1.SS6 Ia lt7 a2 98 
Sit I.SSS Ia Ita 8ft 98 
S6 1.SS5 19 so as 99 
sa I.SSS 19 Sl 86 99 
60 I.SSit 19 53 88 99 
6lt I.SSit 20 ss 90 99 
68 1.553 21 sa 92 * 72 1.SS3 22 60 93 
76 1.553 22 63 95 
80 1.552 23 65 96 
811 1.SS2 24 68 96 
88 1.552 24 70 97 
92 1.551 2S 72 98 
96 1.551 26 71t 98 
100 1.551 27 76 99 
120 1.550 31 8ft * litO 1.549 31t a9 
160 1.549 38 93 
180 I.Sit9 42 96 
200 1.548 lt6 97 
250 1.Sita 55 99 
300 1.548 63 * 350 1.547 70 
ltOO 1.547 76 
ltSO I.Sit7 81 
500 I.Sit7 as 
600 1.Sit7 91 
700 1.547 95 
800 1.546 97 
900 1.546 99 
1000 1.5'6 99 
* P-r velues below thfl pofnt are greater thlln .995.

8.3 POWER TABLES 351 
T•ble 8.3.32 
Power ofF test at a= .10, u = 15 
, 
n Fe .os .10 .15 .20 .2S .30 .35 .40 .so .60 .70 .eo 
2 1.940 10 II 12 13 IS 17 20 24 32 lt3 ss 67 
3 1.707 10 II 13 16 20 24 30 38 54 71 es 93 
4 1.633 10 12 IS 19 2S 32 41 Sl 72 87 96 
" s 1.S96 II 13 16 22 30 40 52 63 8ft 95 
" * 6 I.S74 II 13 18 25 35 48 61 7ft 91 98 * 7 1.S60 II 
'" 
20 29 41 ss 69 81 96 
" 8 1.549 II IS 22 32 lt6 62 76 87 98 * 9 1.541 11 IS 23 36 51 68 82 92 
" 10 1.S3S 11 16 2S 39 S6 73 86 95 * 11 1.531 12 17 27 lt3 61 78 90 97 
12 1.527 12 18 29 lt6 6S 82 93 98 
13 1.523 12 18 31 lt9 69 es 9S 99 , .. I.S21 12 19 33 52 73 88 96 
" 
IS I.S18 12 20 3S S6 76 91 97 * 16 1.S16 12 21 37 S9 79 93 98 
17 1.S14 12 22 39 62 82 94 
" 18 1.SI3 13 22 41 6lt as 96 
" 19 I.SII 13 23 43 67 87 97 
" 
20 I.SIO 13 24 4S 70 89 97 * 21 I.S09 13 2S lt6 72 90 98 
22 1.S08 13 26 48 74 92 98 
23 1.S07 13 26 so 76 93 
" 24 1.506 14 27 52 78 94 
" 
2S 1.sos lit 28 54 eo 9S 
" 26 I.SOit lit 29 56 82 96 * 27 1.SOit , .. 30 57 83 97 28 1.503 , .. 31 S9 es 97 
29 1.503 IS 32 61 86 98 
·30 1.502 IS 32 62 88 98 31 1.502 IS 33 6lt 89 98 32 I.SOI IS )It 6S 90 
" 33 I.SOI IS 35 67 91 
" 34 1.500 IS 36 68 92 
" 
35 I.SOO 16 37 70 93 
" )6 I.SOO 16 38 71 93 
" 37 1.499 16 39 !2 94 * 38 1.499 16 39 7ft 95 
39 1.499 16 ItO 7S 9S

352 8 f TESTS ON MEANS IN THE ANALYSIS OF VARIANCE AND COVARIANCE 
Table 8.3.32 (continued) 
f 
n Fe .os • to • tS .20 .25 .30 .35 .Ito .so .60 .70 .eo 
40 t.lt98 t7 4t 76 96 * * * * * * * * lt2 t.498 t7 43 78 97 
.... t.497 17 ItS 80 97 
46 t.lt97 t8 46 82 98 
48 t.496 t8 48 84 98 
so t.496 18 49 86 99 
52 1.496 19 Sl 87 99 
S4 1.495 t9 53 88 99 
S6 t.49S 20 S4 90 99 
S8 t.49S 20 S6 9t * 
60 t.494 20 57 92 
64 1.494 21 60 94 
68 t.494 22 63 95 
72 t.493 23 66 96 
76 t.493 24 68 97 
80 1.493 24 7t 98 
84 t.492 zs 73 98 
88 t.492 26 75 99 
92 t.492 27 77 99 
96 1.492 28 79 99 
tOO 1.491 29 81 99 
t20 t.491 33 88 * t40 t.490 37 93 
t60 1.490 42 96 180 l.lt'JO lt6 98 
200 t.489 so 99 
250 1.489 60 * 300 t.489 68 
350 t.488 7S 
ltOO t.488 81 
4SO t.488 86 
soo 1.488 90 
600 t.488 95 
700 1.488 97 
800 t.488 99 
900 1.488 99 
tooo t.488 * 
* p_,. values below thfs pofnt .,.. g,.•te,. then .995.

8.3 POWER TABLES 353 
Table 8.3.33 
Power of F test at a = . 10, u = 24 
f 
n Fe .os .10 .IS .20 .2S .30 .35 .Ito .so .60 .70 .80 
2 1.689 10 II 12 tit 16 19 23 28 ItO 54 69 81 
3 1.536 10 12 ... 17 22 29 37 46 66 84 94 99 
.. 1.48S II 12 16 21 29 39 Sl 63 84 96 99 * 
s 1.460 II 13 18 26 36 49 63 76 93 99 * 6 1.1t1t5 II lit 20 30 43 sa 73 as 98 * 7 1.431t II 15 22 31t so 67 82 92 99 
8 1.427 II 16 2S 39 S6 74 88 95 * 9 l.lt22 II 17 27 43 62 ao 92 98 
10 1.417 12 Ia 29 Ita 68 a5 9S 99 
II 1.414 ·u 19 32 52 73 a9 97 99 
12 1.411 12 20 3S 56 78 92 98 * 13 1.409 12 21 37 60 al 94 99 ... 1.407 12 22 ItO 64 8s 96 99 
15 .... os 13 23 42 67 88 97 * 16 1.1t04 13 21t ItS 71 90 9a 
17 .... 02 13 25 47 74 92 99 
18 1.1t01 13 26 50 77 94 99 
19 1.400 13 27 52 79 9S 99 
20 1.399 , .. 2a 54 82 96 * 21 1.399 , .. 29 57 84 97 
22 1.398 , .. 30 59 86 98 
23 1.397 , .. 31 61 88 98 
2lt 1.397 15 32 63 a9 99 
25 1.396 15 33 6S 91 99 
26 1.395 IS 3S 67 92 99 
27 1.395 15 36 S9 93 99 
28 1.395 IS 37 71 94 * 29 1.394 16 3a 73 95 
30 1.394 16 39 74 9S 
31 1.393 16 Ito 76 96 
32 1.393 16 41 77 97 
33 1.393 17 lt2 79 97 
31t 1.393 17 43 ao 98 
35 1.392 17 ItS a2 98 
36 1.392 17 46 a3 98 
37 1.392 17 lt7 84 99 
3a 1.392 18 Ita as 99 
39 1.391 18 49 86 99

354 8 f TESTS ON MEANS IN THE ANALYSIS OF VARIANCE AND COY ARIANCE 
Tlble 8.3.33 (continued} 
f 
n Fe .os .to .IS .20 .2S .30 .3S .Ito .so .60 .70 .eo 
ItO 1.391 18 50 87 99 * * * * * * * * 42 1.391 19 S2 89 99 
.... 1.391 19 Sit 91 * 
"' 
1.390 20 S6 92 
48 1.390 20 S8 93 
so 1.389 21 60 ,.. 
52 1.389 21 62 9S 
54 1.389 22 64 96 
S6 1.389 22 66 97 
S8 1.389 23 67 97 
60 1.388 23 
" 
98 
64 1.388 24 72 98 
68 1.388 2S 7S 99 
72 1.388 26 78 99 
76 1.387 27 80 * 
80 1.387 29 83 
8lt 1.387 30 8S 
88 1.387 31 87 
92 1.387 32 88 
96 1.)86 33 90 
100 1.386 34 91 
120 1.386 ItO 96 
140 1.38S ItS 98 
160 1.385 Sl 
" 180 1.385 56 * 
200 1.385 61 
250 1.381t 72 
300 1.381t 80 
350 1.384 87 
ltoo 1.384 91 
It so 1.384 ,.. 
500 1.3811 97 
600 1.384 99 
700 1.384 * 800 1.384 
900 1.3811 
1000 1.)811 
* P-r ¥111uea lle1GW thh point are gr•ter than .995.

8.3 POWER TABLES 355 
The 33 tables in this section yield power values for the F test when, 
in addition to the significance criterion (a) and ES (f), the degrees of free
dom for the numerator of the F ratio (u) and sample size (n) are specified. 
They are most directly used to appraise the power of F tests in a completed 
research post hoc, but can, of course, be similarly used for a research plan, 
the details of which (e.g., significance criterion, sample size) can be varied 
to study consequences to power. 
The tables give values for a, u, f, and n: 
1. Significance Criterion, a. Since F is naturally nondirectional (see 
above, Section 8.1 ), II tables (for varying u) are provided at each of the a 
levels, .01, .05, and .10. 
2. Degrees of Freedom of the Numerator of the F Ratio, u. At each signi
ficance criterion, a table is provided for each of the following II values 
ofu: I (I) 6 (2) 12, 15, 24. For cases 0, I, and 2, all of which involve a com
parison of k = u + I means, the number of means which can be compared 
using the tables is thus k = 2 (I) 7 (2) 13, 16, and 25. For tests on interactions 
(Case 3}, u is the interaction df, and equals (k- l)(r- 1), or (k- l)(r- I) 
(p- 1), etc., where k, r, pare the number of levels of interacting main effects. 
Thus, u = 12 for the interaction of a 4 x 5 or a 3 x 7 or a 2 x 13 factorial 
design or the three-way interaction of a 2 x 4 x 5, a 2 x 3 x 7, or a 3 x 3 x 4 
factorial design. 
For missing values ofu (7, 9, II, etc.), linear interpolation between tables 
will yield quite adequate approximations. 
3. Effect Size, f. Provision is made for 12 values off: .05 (.05) .40 (.10) 
.80. For Cases 0 and 2, f is simply defined as the standard deviation of stan
dardized means [formula (8.2.1)]. Its definition is generalized for unequal 
n (Case I) and for interactions (Case 3), and the relevant formulas are given 
in the sections dealing with those cases. For all applications, conventional 
levels have been proposed (Section 8.2.3), as follows: 
small: f = . 10, 
medium: f = .25, 
large: f = .40. 
4. Sample Size, n. This is, for Cases 0 and 2, then for each of the k 
sample means being compared. For the other cases, n is a function of the 
sizes of the samples or "cells" involved; see Sections 8.3.2, 8.3.4. The power 
tables provide for n = 2 (I) 40 (2) 60 (4) 100 (20) 200 (50) 500 (100) 1000. 
Here, too, linear interpolation is quite adequate.

356 8 f TESTS ON MEANS IN THE ANALYSIS OF VARIANCE AND COY ARIANCE 
The values in the body of the tables are power times 100, i.e., the percent 
of tests carried out under the specified conditions which will result in rejec
tion of the null hypothesis. They are rounded to the nearest unit and are 
generally accurate to within one unit as tabled. 
8.3.1 CASE 0: k MEANS WITH EQUAL n. The simplest case is the one-way 
analysis of variance of k samples, each with the same number of observations, 
n (Case 0). The F test is based on u = k- I numerator df, and k(n- I) 
denominator df. The power tables were designed for Case 0 conditions, 
and this section describes and illustrates their use under these conditions. 
Later sections describe their application with unequal n's (Case 1), in fac
torial and other designs (Case 2), and for tests of interactions (Case 3). 
In Case 0, the investigator posits an alternate hypothesis or ES in terms 
of f, the standard deviation of standardized means, by one or more of the 
following procedures: 
I. By hypothesizing the k varying population means expressed in the 
raw unit of measurement, finding the standard deviation of these means, 
and dividing this by the estimated within-population standard deviation. 
This is a literal application of formula (8.2.1). (See example 8.8 in Section 
8.3.4.) 
2. By hypothesizing the range of the k means (d) and their pattern, and 
using the formulas of Section 8.2.1. or the c1 values of Table 8.2.1 to convert 
d to f. 
3. By hypothesizing the ES as a proportion of the total variance for 
which population membership accounts (712) or as a correlation ratio (71), 
and using the formulas of Section 8.2.2 [particularly formula (8.2.22)] or 
Table 8.2.2 to convert 71 or 712 to f. 
4. With experience, or perhaps by using the proposed operational defi
nitions of small, medium, and large f values as a framework, he can work 
directly with f, i.e., simply directly specify his alternate hypothesis or ES 
by selecting an appropriate value of f. 
Since the specification of a value of f which correctly reflects the investi
gator's ES expectations is crucial, cross-checking among the above routes is 
recommended. Thus, for example, having reached an f by specifying an 
712, it would be worthwhile to determine what range of means (d) for a given 
anticipated pattern that value of f implies, and to ascertain whether this d 
is consistent with expectation. 
Once f is selected, the rest is simple in Case 0 applications. Find the 
table for the a and u ( = k - I) of the problem and locate n, the common 
sample size, and f. This determines their power ( x 100). For nontabulated 
f or u, linear interpolation is reasonably accurate.

8.3 POWER TABLES 357 
Dlustrative Examples 
8.1 An educational psychologist performs an experiment in which 
k = 4 different teaching methods are to be contrasted. A total of N = 80 
pupils are randomly assigned to samples ofn = 20 pupils per methods group 
and are tested on an achievement criterion test following instruction. The 
resulting data are tested by an overall F test of a one-way analysis of variance 
design, using an a = .05 significance criterion. 
In setting the ES which she expects in the population (i.e., the alternate hy
pothesis), she believes that the 4 means should span a range d of three
quarters of a within-population standard deviation. This judgment is based 
on past experience and knowledge of the characteristics of the teaching 
methods. On this basis, she further expects that the four means will be about 
equally spaced along this range, thus in Pattern 2 (Section 8.2.1). From Table 
8.2.1, she reads that fork = 4 in Pattern 2, f = .373d, so that, given an an
ticipated d = . 75, f = .373(. 75) = .280. Having reached this value, she 
cross-checks by noting [from formula (8.2.19)] that this implies an 712 = f2 /(I 
+ f2) = .2802 /(I + .2802) = .0727, i.e., about 7~0'/o of the measure's total 
variance is accounted for by group membership, or in correlation ratio terms, 
71 = .../.0727 = .270. She observes further that f = .280 is just slightly above 
the operational definition of a medium ES (f = .25). She accepts the results 
of this cross-checking as consonant with her expectations. The necessary 
specifications for determining the power of the F test are complete. Note 
that in a one-way analysis of variance on k "levels," the numerator df are 
u = k - I = 3. Thus, 
•=.05, u=3, f= .28, n=20. 
In Table 8.3.14 for a = .05 and u = 3, at row n = 20, she finds power for 
column f = .25 to be .43 and for f = .30 to be .59. Linear interpolation yields 
(approximate) power of 
(.28- .25) 
.43 + (.30- .25) (.59- .43) = .43 + .10 =.53. 
Thus, if the standard deviation of the 4 standardized population means, 
f, is .28 of a within-population standard deviation, with n = 20 cases per 
sample, the F test has had only a .53 probability of rejecting the null hypoth
esis at the .05 level. Note that the operative condition is the value of f 
of .28, whether the range and pattern of population means was as predicted 
or whether another range and pattern, which would yield the same f, applied. 
An experiment whose power is as low as .53 for detecting its anticipated 
ES is relatively inconclusive when it fails to reject the null hypothesis. Given 
a population f = .28, rather than f = 0 as posited by the null hypothesis, it is

358 8 f TESTS ON MEANS IN THE ANALYSIS OF VARIANCE AND COVARIANCE 
a "toss-up" whether his results will be significant at the a and n conditions 
which obtain. Note that even if the a criterion were liberalized to .10, linear 
interpolation in Table 8.3.25 (for a = .10, u = 3) between f = .25 and .30 
gives approximate power at n = 20 of only .56 + .09 = .65. 
This problem has been presented as if the experiment were already 
completed (or at least committed), with a post hoc determination of power 
under the given conditions. See problem 8.9 below for a consideration o( 
this problem as one of experimental planning, where, under stated conditions, 
the purpose is the determination of sample size to attain a specified power. 
8.2 A large scale research on mental hospital treatment programs of 
chronic schizophrenics is undertaken by a psychiatric research team. A 
pool of N = 600 suitable patients is randomly divided into 3 ( = k) equal 
samples, each assigned to a different building, and in each building a differ
ent microsocial system of roles, functions, responsibilities, and rewards of 
staff and patients is instituted following training. After a suitable interval, 
patients are assessed by the research team by means of behavior rating scales. 
The social-scientific "cost" of mistakenly rejecting the null hypothesis 
leads the team to decide on a= .01. The team is split, however, on the ques
tion of how large an effect the difference in the three systems will have, 
some expecting that 5% of behavior rating variance will be accounted for 
by system membership, the others expecting 10%. Hence 7]2 = .05 or .10. 
In their discussion, they agree in their expectation that the population 
means are at equal intervals, hence in Pattern 2 (but note that for k = 3, 
Pattern 2 and Pattern 1 are the same). From Table 8.2.2, they note that at 
7J2 = .05, f = .229, and at 7J2 = .1 0, f = .333. They determine, using the con
stants of Table 8.2.1, that the span of means for Pattern 2 for f = .229 is 
d2 = 2.45(.229) = .56, and for f = .333, d2 = 2.45(.333) = .82. Thus the 
proponents of 7]2 = .05 expect a spread of the three means of a little more 
than half a within-population standard deviation, while the 7J2 = .10 faction 
expect a spread of almost five-sixths of a u. This translation brings them no 
closer to agreement. What is the power of the eventual F test under each 
of these two alternative hypotheses? 
a=.Ol, U=k-1=2, f ={·23 200 .33' n= · 
In Table 8.3.2 (for a= .01, u = 2) at row n = 200, they find that at f = .20, 
power is .98, and at f = .25, power is greater than .995. This means they need 
have no dispute-if the f = .23 (7]2 = .05) faction is right, power is about 
.99; if the f = .33 (7J2 = .10) faction is right, power is greater than .995. If 
either is correct, they are virtually certain to reject the null hypothesis at 
a= .01 with the F test.

8.3 POWER. TABLES 359 
In a circumstance like this, where there is "power to spare" (and assum
ing that the .,.,2 = .OS "pessimists" are not substantially overestimating the 
ES), there may be an opportunity to capitalize on these riches by enlarging 
on the experimental issues. For example, assume that there was a fourth 
microsocial system that had been a candidate for inclusion in the experi
ment and that adequate physical and staff resources are available for its 
inclusion. It might then be worth exploring the statistical power consequences 
of dividing the available 600 chronic patients into k = 4 equal groups. 
Assuming no change in the conditions, and for the same f values, interpola
tion in Table 8.3.3 (for a= .01, k- I =U = 3) shows that at n = 140 (ISO 
is not tabulated), power at f = .23 is about .97 and at f = .33, power again 
exceeds .99S. Thus, this experiment could be enlarged at no substantial loss 
in power, assuming f is not materially lower than .23. But note that iff is 
really .IS, the original k = 3, n = 200 experiment has still creditable power of 
.79 (Table 8.3.2), but the power of the revised k = 4, n = ISO experiment is 
only about .72 (interpolating between n = 140 and 160 in Table 8.3.3). 
8.3.2 CASE I : k MEANS WITH UNEQUAL n. When the sample sizes 
(n1) drawn up from the k populations whose means (m1) are being compared 
are not all the same, no fundamental conceptual change occurs, but further 
attention to the definition off is required and procedures for power analysis 
require accommodation from those of Case 0. 
f was defined as the standard deviation of standardized means, umfu 
[formula (8.2.1}], where um was given for equal n in formula (8.2.2) as 
When n's are not equal, it is no longer true that the reference point from 
which the "effects" are calculated, m, is a simple mean of the k population 
means, i.e., m = Im1/k, but rather a weighted mean of these means, the weight 
of each m1 being p1, the proportion of the total N = ~) 1 which its sample 
n1 comprises. Thus, for Case I 
(8.3.1) 
The m for equal n is a special case of this formula, where all the p1 = 
n/N = nJkn = 1/k. 
Similarly, in computing the standard deviations of the means, um, the

360 8 F TESTS ON MEANS IN THE ANALYSIS OF VARIANCE AND COVARIANCE 
separate effects of the k populations, m1 -m, must be weighted by their 
proportionate sample sizes: 
(8.3.2) 
Here, too, the formula given for am for equal n in the previous section 
(8.2.2) is a special case of formula (8.3.2), where all p1 = 1/k. 
Thus, with the understanding that for unequal n each population mean 
"counts" to the extent of the relative proportion of its sample size, no 
change in the definition off is required; it is the standard deviation of the 
(weighted) standardized means. 
The implication of this weighting requires comment. If the populations 
whose means are extreme, i.e., have large (m1 -m)2, also have large n's 
relative to the others, f will be larger than with equal n; conversely, if ex
treme populations have small n's, f will be smaller, This suggests that in 
circumstances where the researcher has reason to believe that certain of the 
k populations will provide particularly discrepant means, dividing the 
total N unequally with larger sample n's drawn from these populations will 
increase f (over equal n), and thereby increase power. 
This statistical fact, however, cannot necessarily be taken as a mandate 
to so design experiments. Its utilization depends on whether the purpose 
of the research is solely to (a) test with a view to reject the null hypothesis 
of equal population means, or whether it (b) seeks to reflect a "natural" 
population state of affairs. When there is no "natural" population, as 
when the populations are of different experimental manipulations of ran
domly assigned subjects, as in a true experiment, we are perforce in situation 
(a). When a natural population exists, our purpose may be either (a) or 
(b). 
An illustration should clarify the distinction. In an experiment where 
the effect on a dependent variable of three different experimental condi
tions is under scrutiny, each condition is a systematic artificial creation 
of the experimenter. The populations are hypothetical collections of results 
of a given condition being applied to all subjects. Consider, by way of con
trast, a survey research designed to inquire into differences among Protes
tants, Catholics, and Jews in scores on a scale of attitude toward the United 
Nations (AUN). Here there are also three populations, but population 
membership is not an artificial creation of the manipulative efforts of the 
investigator. These are natural populations, and their properties as popula
tions include their relative sizes in their combined superpopulation. There 
is now a choice with regard to how sampling is to proceed. The investigator

8.3 POWER TABLES 361 
can draw a random sample ofN cases of the total population and administer 
the AUN scale to all N cases, then sort them into religious groups. The pro
portions in each religious group will then not be equal, but reflect (within 
sampling error) the relative sizes of the religious affiliation populations. 
Alternatively, having decided to study a total ofN cases, he can draw equal 
samples from each religion. 
Now, assume that the Jews yield a small p, and that their AUN population 
mean is quite extreme. In the former sampling plan, the f, based on the 
small weight given the Jews, would be smaller than the f obtained with 
equal sample sizes, where the mean of the Jews would be weighted equally 
with the others. The larger f would have associated with it a larger TJ 2 (as 
well as greater power). But if TJ 2 is to be interpreted as giving the proportion 
of AUN variance associated with religion in the general population, i.e., 
in the natural population, where there are relatively few Jews, it is the first 
sampling plan and the smaller TJ 2 which is appropriate. The TJ 2 from equal 
sampling would have to be interpreted as the proportion of AUN variance 
associated with (artificially) equiprobable religious group membership. The 
equal-sampling TJ 2 is not objectionable if the investigator wishes to consider 
membership in a given religious group as an abstract effect quite apart 
from the relative frequency with which that effect (i.e., that religious group) 
occurs in the population, but it clearly cannot be referred to the natural 
population with its varying group frequencies. 
On the other hand, assume that the purpose of the investigator is solely 
to determine whether religious population means differ on AUN, i.e., to 
determine the status of the overall null hypothesis. Thus, no issue as to the 
interpretation of 772 need arise. On this assumption, if his alternate hypoth
esis gives him confidence that the population mean of the Jews will be 
discrepant, he may advantageously oversample Jews by having their n 
equal (or even draw a larger sample of Jews than of the other groups) in 
order to make f larger (if his alternate hypothesis is valid), and thus increase 
his power. 
As has already been implied, the weighting of the population means 
does not change the meaning of 77 2 nor disturb its relationship to f. Thus, 
formulas (8.2.16)-(8.2.22) and Table 8.2.2 all obtain for Case I. This is not 
the case for the translation between f and d measures of range in the vari
ous patterns detailed in Section 8.2.1 [formulas (8.2.5)-(8.2.15) and Table 
8.2.1]. The assumption throughout that material is one of equal sample sizes, 
and it is clear that any given d value for some pattern of k means will lead 
to differing f's depending upon how the varying p; are assigned to the m;. 
The proposed conventions in regard to small, medium, and large f values 
continue to be applicable for Case I (except, of course, for their explication 
in terms of d values).

362 8 f TESTS ON MEANS IN THE ANALYSIS OF VARIANCE AND COVARIANCE 
Finally, in Case I, where there is no common n value to use in the power 
tables, one enters with their arithmetic mean: 
(8.3.3) 
Aside from the use of the mean sample size, the procedure for the use 
of Table 8.3 is identical with that of Case 0. 
Illustrative Examples 
8.3 A university political science class has designed a poll to inquire 
into student opinion about the relative responsibilities and rights of local, 
state, and federal governments. An index score on centralism (CI) is derived 
and its relationship to various respondent characteristics is studied. One 
such characteristic is academic area, i.e., science, humanities, social science, 
etc., of which there are k = 6 in all. Data are available on a random sample 
of 300 respondents drawn from the university student roster. In considering 
the ES that they anticipate, they note that since they intend to generalize to 
the natural population of the college and are sampling accordingly, they will 
have unequal sample sizes and their conception off must take into account 
the differential weighting of effects in the am of formula (8.3.2). So computed, 
they posit f at .15. They note ruefully that they expect the greatest effects 
[departures from the grand weighted mean of formula (8.3.1)] to come 
from the smallest academic area samples, and that if they had sampled the 
academic areas equally, they could anticipate an f of .20. However, sampling 
academic areas equally would result in inequalities on the "breaks" of the 
data which are to be studied, e.g., sex, political party affiliation, ethnic 
background. In any case, their interest lies in the correlates of CI in the 
"natural" university population. 
What is the power at a = .05 under the conditions which obtain, namely 
a=.05, u =k-1 = 5, f= .15, n =N/k= 50. 
Note that n is entered at the average sample size, 300/6 = 50. Table 
8.3.16 (for a = .05, u = 5) for row n = 50, column f = .15, indicates that 
power= .48. Clearly, the a priori probability of the F test's rejecting the null 
hypothesis given under these conditions is not very high. 
Assume that it is undesirable to increase a to .10 (which would increase 
power to .61-see Table 8.3.27) or to draw a larger sample; is there some other 
possible strategem to improve the prognosis for this significance test? The 
following might be acceptable: The division of the cases into as many as six

8.3 POWER TABLES 
academic areas niigbt be reconsidered, given the partially arbitrary nature 
of such a partitioning. The class might discover that a somewhat less fine 
discrimination into three more broadly defined academic areas such as 
science, humanities-arts, and engineering might be acceptable. Assume 
that under these conditions f [still based on the am of formula (8.3.1 )] is 
again computed to be about .15. The revised plan has the conditions 
a=.05, U=3-1=2, f= .15, n = 300/3 = 100. 
In Table 8.3.13 for a = .05 and u = 2, n = I 00, and f = .15, power = .64, 
a distinct improvement over the .48 value of the previous plan. If this pro
cess can, without doing violence to the issue, be carried a step further to a 
partitioning into two areas, and if the same f can be assumed, Table 8.3.12 
(for a = .05, u = 1) gives power at n = 300/2 = 150 for f = .15 of about . 74 
(by linear interpolation). It must again be stressed that all this reasoning 
takes place without recourse to the data which are to be analyzed, i.e., we 
are in the area of planning the data analysis. 
Thus, when there is some freedom available in the partitioning of a 
sample into groups, power considerations may advantageously enter into the 
decision. With f (and total N) constant, fewer groups and hence smaller 
u with larger n will result in increased power. Although f will not in general 
remain constant over changes in partitioning, this too may become a useful 
lever in planning analyses, since some partitions of the total sample will lead 
to larger anticipated f values, and hence greater power, than others. There
fore, when alternative partitions are possible, the investigator should seek 
the one whose combined effect on u and expected f is such as to maximize 
power. See problems 8.13 and 8.14 for further discussion. 
8.4 As part of an inquiry into the differential effectiveness of psychiatric 
hospitals in a national system, an analysis is to be performed on the issue 
as to whether the psychiatric nurses in the various hospitals differ from 
hospital to hospital with regard to scores on an attitude scale of Social 
Restrictiveness (Cohen & Struening, 1963; 1964). There are k = 12 psychiatric 
hospitals of wide geographic distribution which have supplied quasi-random 
samples of their nursing personnel of varying sizes, depending upon adminis
trative considerations and the size of their nursing staffs. The total N = 326, 
so that the average n per hospital is 326/12 = 27.2. The investigators antici
pate that the ES of hospital on attitude is of medium size, i.e., that f = .25. 
They note that the f in question includes the differential weighting of the 
um of formula (8.2.3), but since they have no reason to expect any relation
ship between the size of a hospital mean's discrepancy from the grand mean 
(i.e., the hospital's "effect") and the size of its sample, there is no need to 
modify the conception of a medium ES being operationalized by f = .25.

364 8 f TESTS ON MEANS IN THE ANALYSIS OF VARIANCE AND COVARIANCE 
What is the power of the F test on means at a= .05? The conditions of the 
test, in summary, are 
a=.05, U=k-J=JI, f= .25, n=27. 
There are no tables for u =II, so that interpolation between Tables 
8.3.19 (for a= .05, u = 10) and 8.3.20 (for a= .05, u = 12) is necessary. 
Table 8.3.19 for row n = 27 and column f = .25 yields power of .85. Table 
8.3.20 for the same n and f gives power of .89. Linear interpolation between 
these values yields a power estimate of .87. Thus, given that the (weighted) 
standard deviation of the standardized means of the populations of nurses 
in these 12 hospitals is .25, the probability that F will meet the a= .05 cri
terion is .87, a value that would probably be deemed quite satisfactory. 
8.3.3 CASE 2: FIXED MAIN EFFECTS IN FACTORIAL AND COMPLEX DESIGNS. 
In any experimental design of whatever structural complexity, a "fixed main 
effect" can be subjected to approximate power analysis with the aid of 
the tables of this chapter. In factorial, randomized blocks, split-plot, Latin 
square (etc.) designs, the F test on a fixed main effect involving k levels is 
a test of the equality of the k population means, whatever other fixed or 
random main or interaction effects may be included in the design (Winer, 
1971; Hays, 1973; Edwards, 1972). We will illustrate the principles involved 
in this extension by examining power analysis of a main effect in a fixed 
factorial design. Except for a minor complication due to denominator df, and 
some qualification in the interpretation of 7J2, this test proceeds as in Cases 0 
and 1 above. 
Consider, for example, an I x J factorial design, where there are i = 3 
levels of I, j = 4 levels of J, and each of the ij = 12 cells contains nc = 10 
observations. The structure of the analysis in the usual model which includes 
interaction is: 
Effect 
I 
J 
I X J 
Within cell (error) 
Total 
df 
u, =1-1 =2 
UJ =J -1 =3 
UlxJ =(i -1)(j -1) =6 
ij(n.- 1) = 12(9) = 108 
ijn.-1=119

8.3 POWER TABLES 365 
Now, consider the null hypothesis for the J effect, i.e., that the 4 popu
lation means of J 1 through J4 are equal. The 4 sample means for J are each 
computed on n; = inc=3(10) = 30 observations. (Similarly, each of the 3 
means for I is computed on n1 =inc= 4(10) = 40 observations.) The minor 
complication arises at the point where one wants to determine the power 
of the test on J by applying the appropriate uJ = 3 table at n = nJ = 30. 
This procedure is equivalent to ignoring the fact that the I main effect and 
I x J interaction exist in the design, i.e., a Case 0 test of 4 means, each 
of n = 30. But the latter test has for its F-ratio denominator (within cell, or 
error) df, 4(30- I) = 116. More generally, the denominator df presumed 
in the calculation of the table entries is, fork means each ofn cases, k(n- I) 
= (u + I)(n- 1). Thus, in this case, the table's value is based on 3 and 116 
df, while the F test to be performed is for 3 and l08df. 
To cope with this problem of the discrepancy in denominator (error) df 
between the presumption of a single source of nonerror variance of one-way 
design on which the tables are based and the varying numbers of sources of 
nonerror variance (main effects, interactions) of factorial and other complex 
designs, for all tests of effects in the latter, we adjust the n used for table 
entry to 
, denominator df 
n = +I. u+l (8.3.4) 
The denominator df for a factorial design is the total N minus the total 
number of cells, and u is the df of the effect in question, as exemplified above 
for the I x J factorial design. Concretely, the J effect is tested as if it were 
based on samples of size 
n'=~ +I =28 3 +I ' 
which together with the f value posited for the J effect, is used for entry 
into the appropriate table (for a and u) to determine power. 
What happens to the interpretation of f when the basis of classification 
K into k levels is present together with others, as it is in factorial design? 
However complicated the factorial design, i.e., no matter how many other 
factors (1, J, etc.) and interactions (K x I, K x J, K x I x J, etc.) may be 
involved, the definition of f for the k means of K remains the same-the 
standard deviation of the k standardized means, where the standardization 
is by the common within (cell) population standard deviation [formulas 
(8.2.1) and (8.2.2)]. Thus, there is no need to adjust one's conception of f 
for a set of k means when one moves from the one-way analysis of variance 
(Cases 0 and I) to the case where additional bases of partitioning of the 
data exist. Furthermore, the translation between f and the d measures con-

J66 8 f TESTS ON MEANS IN THE ANALYSIS OF VARIANCE AND COVARIANCE 
sidered in 7.2.1 is also not affected. It is, however, necessary to consider the 
interpretation of 712 in Case 2. 
In Section 8.2.2, 712 was defined as the proportion of the total variance 
made up by the variance of the means [formula 8.2.18)]. The total variance, 
in turn, was simply the sum of the within-population variance and the 
variance of the means [formula (8.2.17)]. The framework of that exposition 
was the analysis of variance into two components, between-populations 
and within-populations. In factorial design, the total variance is made up 
not only of the within (cell) population variance and the variance of the 
means of the levels of the factor under study, but also the variances of the 
means of the other factor(s) and also of the interactions. Therefore, the 
variance base of 712 of formula (8.2.18), namely a2 + am 2, is no longer the 
total variance, and the formulas involving "1 and 71 2 [(8.2.19), (8.2.20), 
(8.2.22)] and Table 8.2.2 require the reinterpretation of 71 as a partial corre
lation ratio, and 712 as a proportion, not of the total variance, but of the 
total from which there has been excluded (partialled out) the variance due 
to the other factor(s) and interactions. 
This can be made concrete by reference to the I x J (3 x 4) factorial 
illustration. Consider the four population means of the levels of J and 
assume their fJ is .30. Assume further that f1 is .50 and f~xJ is .20. When 71 2 
for J is computed from formula (8.2.19) (or looked up in Table 8.2.2): 
f2 .302 
"12 = I + f2 = I + .302 = .0826, 
the results for J clearly are not in the slightest affected by the size of the 
I or I x J effects. The 712 for J in this design might be written in the con
ventional notation of partial correlation, with Y as the dependent variable 
under study, as 712YJoJ,IxJ• i.e., the proportion of the Y variance associated 
with J population membership, when variance due to I and to I x J is 
excluded from consideration. Thus, given fJ = .30, the variance of the J 
means accounts for .0826 of the quantity made up of itself plus the within
cell population variance. 
In higher order factorial designs, the 1J 2 computed from an f for a given 
source J might be represented as 71 2 y J· au othen the "all other" meaning all 
the other sources of total variance, main effects, and interactions. Each 
source's "size" may be assessed by such a partial PV. Because of their 
construction, however, they do not cumulate to a meaningful total. 
The proposed operational definitions of small, medium, and large ES 
in terms of f have their usual meaning. When assessing power in testing 
the effects of the above I x J factorial, f1 and fJ (and also f~xJ-see Section 
8.3.4) can each be set quite independently of the others (because of their 
partial nature), by using the operational definitions or by whatever other

8.3 POWER TABLES 367 
means suit the investigator. They can, for example, be set by stating the 
alternative-hypothetical cell means and a, and computing the resulting f 
values for all effects (illustrated in example 8.9 of the next section). 
The scope of the present treatment precludes a detailed discussion of 
the power analysis of fixed effects in complex designs other than the fac
torial. Such analyses can be accomplished using the tables of this chapter if 
the following principles are kept in mind: 
1. The basic ES index, f, represents the standard deviation of standardized 
means, the standardization being accomplished by division by the appro
priate a. We have seen that for fixed factorial designs, a is the square root 
of the within cell population variance. In other designs, and more generally, 
a is the square root of the variance being estimated by the denominator 
("error") mean square of the F test which is to be performed. For example, 
in repeated measurements designs using multiple groups of subjects ("split 
plot" designs), there are at least two error terms, (a) a "subjects within 
groups" or between-subjects error, and (b) an interaction term involving 
subjects, or within-subject error. In the definition of f for any source (i.e., 
set of means), the standardization or scaling of the am will come from either 
(a) or (b), depending on whether the source is a between or a within source, 
just as wilftheir F ratio denominators (Winer, 1971). 
2. The adjustment to n' of formula (8.3.4) calls for the denominator df, 
i.e., the df for the actual error term of the F ratio that is appropriate for the 
test of that source of variance in that design. For example, consider the test 
of the treatment effect in an unreplicated 6 x 6 Latin square (Edwards, 1972, 
pp. 285-317). Six treatment means, each based on n = 6 observations, are to 
be compared, so u = 5. Since the Latin square residual (error) mean square, 
which is the denominator of the F ratio, is based on (n - l)(n - 2) = 20 df, 
then' for table entry is, from (8.3.4), 20/(6 + 1) + 1 = 3.86. Power would then 
be found by linear interpolation between n = 3 and 4 at the f value posited 
in the power table for u = 5 for the specified a level. 
lllustrative Examples 
8.5 An experimental psychologist has designed an experiment to 
investigate the effect of genetic strain (I) at i = 3 levels and conditions 
of irradiation (J) at j = 4 levels on maze learning in rats. He draws 24 
animals randomly from a supply of each genetic strain and apportions each 
strain sample randomly and equally to the four conditions, so that his 
3 x 4 = 12 cells each contain a maze score for each of nc = 6 animals for a 
total N of 12(6) = 72 animals. The denominator df for the F tests in this 
analysis is therefore 72- 12 = 60. He expects a medium ES for I and a large

368 8 f TESTS ON MEANS IN THE ANALYSIS OF VARIANCE AND COVARIANCE 
ES for J, and following the operational definitions of Section 8.2.3, sets 
f1 = .25 and fJ = .40. Note that these values are standardized by the within 
cell population and each of the main effects is independent of the other. (The 
question of the I x J interaction is considered in the next section under Case 
3.) What is the power of these two main effect F tests at the a = .05 criterion? 
For the test on the equality of the mean maze scores for the 3 strains 
(I), u = i = 2, and each mean is taken over 24 animals. However, for table 
entry, we require the n' of formula (8.3.4): 60/(2 + 1) + I = 21. Thus, the 
specifications are: 
a=.05, u =2, f= .25, n' = 21. 
Table 8.3.13 (a= .05, u = 2) at row n = 21 and column f = .25 indicates 
power of .40. The chances of detecting a medium effect in strain differences 
for these specifications are only two in five. 
For a test of equality of means of the four irradiation conditions (J), 
u = j- 1 = 3, and each mean is taken over 18 animals. Again it is n' of 
formula (8.3.4) that is required, and it is 60/(3 + 1) + 1 = 16. The specification 
summary for the test on J is thus: 
a= .05, u =3, f = .40, n' = 16. 
In Table 8.3.14 (a= 05, u = 3), at row n = 16 and column f = .40, he 
finds power = .75. The power of the test on irradiation conditions (J), given 
the large effect anticipated, is distinctly better than that for genetic strains (I); 
a probability of. 75 of rejecting the null hypothesis means . 75/.25, or three to 
one odds for rejection under these specifications. 
8.6 An experiment in developmental social psychology is designed to 
study the effect of sex of experimenter (S at s = 2 levels}, age of subject 
(A at a = 3 levels), instruction conditions (C; at c = 4), and their interactions 
(which are considered in the next section) on the persuasibility of elementary 
school boys. A total N of 120 subjects is assigned randomly (within age 
groups and equally) to the 2 x 3 x 4 = 24 cells of the design; thus, there are 
5 cases in each cell. Expectations from theory and previous research lead 
the experimenter to posit, for each effect, the following ES for the three 
effects: f5 = .I 0, fA = .25, and fc = .40. (Note that these f values imply partial 
r/, respectively, of .01, .06, and .14.) Using as a significance criterion a= .05, 
what is the power of each of the main effects F tests? 
This is a 2 x 3 x 4 fixed factorial design, and although we will not here 
consider the power testing of the four interaction effects (S x A, S x C, 
A x C, and S x A x C), they are part of the model (see Illustrative Example 
8.7 in Section 8.3.4). The correct df for the denominator (within cell mean 
square) of all the F tests is 120- 24 = 96.

8.3 POWER TABLES 369 
For the test of the S effect, u = 2- I = I, and although each mean is 
based on 60 cases, the n' for table entry is 96/(1 + I)+ I = 49. Thus, the 
specifications are 
a= .05, u =I, f= .10, n' =49. 
In Table 8.3.12 for a = .05 and u = I, at column f = .I 0, for both rows 
n = 48 and 50, power is given as .16. The probability of detecting f = .10 (a 
conventionally small effect) is very poor. 
For the three age groups (hence u = 2), the n' obtained by formula (8.3.4) 
is 96/(2 + 1) + I = 33. The specifications for the determination of the power 
of the F test on the A main effect are thus: 
a= .05, u =2, f= .25, n' = 33. 
In Table 8.3.13 (a= .05, u = 2), at row n = 33 and column f = .25, 
power = .59. Note that f = .25 is our conventional definition of a medium 
effect. 
Finally, the test of the means of the four instruction conditions (hence 
u = 3) has for its n' 96/(3 + I)+ I = 25. The specification summary: 
a= .05, u = 3, f = .40, n' = 25. 
Table 8.3.14 at row n = 25, column f = .40 yields power of .93. Under 
these conditions, the b (Type II) error (I - power) is about the same as the 
a (Type I) error, but note that a large effect has been posited. 
In summary, the experimenter has a very poor (.16) expectation of detect
ing the small S effect, a no better than fair (.59) chance of detecting the 
medium A effect, and an excellent (.93) chance of finding a significant C effect, 
assuming the validity of his alternate hypotheses (i.e., his f values), a= .05, 
and N = 120. As an exercise, the reader may determine that changing the 
specifications to 6 cases per cell (N = 144), and leaving the other specifications 
unchanged, the tabled power values become .19 for S, . 70 for A, and .97 for C. 
Note the inconsequential improvement this 20% increase in the size of the 
experiment has for the S and C effects, although bringing A from power of 
.59 to . 70 might be worthwhile. Reaching significant power for S seems hope
Jess, but we have repeated!y seen that very large samples are required to obtain 
good power to detect small effects. 
8.3.4 CASE 3: TESTS OF INTERACTIONS. A detailed exposition of inter-

370 8 F TESTS ON MEANS IN THE ANALYSIS OF VARIANCE AND COVARIANCE 
action effects in experimental design is beyond the scope of this handbook; 
the reader is referred to one of the standard treatments (e.g., Hays, 1981; 
Winer, 1971; Edwards, 1972). We assume throughout equal nc in the cells of 
the factorial. 
For our present purposes, we note that an R x C interaction can be 
understood in the following ways: 
1. Differences in effects between two levels of R, say R; anc\ Rk (i, k = 
1, 2, 3, ... , r; i < k) with regard to differences in pairs of C, say C;- c, 
(j, p = 1, 2, 3, ... , c; j < p). More simply, a contribution to an R x C inter
action would be a difference between two levels of R with regard to a 
difference between two levels of C. Thus, if in the population, the sex differ
ence (males minus females) in conditioning to sound (C;) is algebraically 
larger than the sex difference in conditioning to electric shock (C,), a sex 
by conditioning stimulus (R x C) interaction would be said to exist. A first
order interaction (R x C) is equivalent to differences between differences; 
a second-order interaction (R x C x H) equivalent to differences between 
differences of differences; etc. (see example 8.8 below). 
2. Equivalently, a first-order interaction (R x C) can be thought of 
as a residual effect after the separate main effects of R and C have 
been taken out or allowed for. Thus, after any systematic (averaged over 
stimulus) sex difference in conditioning is allowed for, and any systematic 
(averaged over sex) difference in conditioning stimulus is also allowed 
for, if there remains any variation in the sex-stimulus cells, a sex by con
ditioning stimulus (R x C) interaction would be said to exist. A second
order interaction (R x C x H) would be said to exist if there was residual 
variation after the R, C, H, R x C, R x H, and C x H effects were removed, 
etc. 
3. A third equivalent conception of an R x C interaction implied by 
either of the above is simply that the effect of R varies from one level of 
C to another (and conversely). Thus, a nonzero sex by conditioning 
stimulus interaction means (and is meant by): The effect of a given stimulus 
(relative to others) varies between sexes or depends upon which sex is 
under consideration. This, in turn, means that there is a joint effect of 
sex and stimulus over and above any separate (main) effect of the two 
variables. Equivalently, the effect of each is conditional on the other. 
To index the size of an interaction, we use f defined in a way which is a 
generalization of the basic definition set forth in equations (8.2.1) and 
(8.2.2). First we return to the second conception of an R x C interaction 
above, where we spoke of a "residual effect" after the main effects of R 
and C have been taken out. Consider the cell defined by the ith level of R 
and the jth level of C, the ijth cell of the table, which contains in all rc

8.3 POWER TABLES 371 
cells. That cell's population mean is m11 • Its value depends on (a) the main 
effect of R;, ~·e:, m1• - m, the departure of the population mean of level 
i of R, (b) the main effect of C1, i.e., m.1 - m, the departure of the popu
lation mean of level j of C, (c) the value ofm, and (d) the interaction effect 
for that cell, x11, the quantity in which we are particularly interested. 
Simple algebra leads to the following definition of X;; in terms of the 
cell mean (m11), the main effect means m1., m1 ), and the total population 
mean (m): 
(8.3.5) 
When a cell has x11 = 0, it has no interaction effect, i.e., its mean is 
accounted for by the R1 and C; main effects and the total population mean. 
When all the rc cells have x values of zero, the R x C interaction is zero. 
Thus, the degree of variability of the x values about their (necessarily) zero 
mean is indicative of the size of the R x C interaction. 
Thus, as a measure of the size of the interaction of the R x C factorial 
design, we use the standard deviation of the x11 values in the rc cells. As an 
exact analogy to our (raw) measure of the size of a main effect, um of formula 
(8.2.2). we find 
(8.3.6) 
the square root of the mean of the squared interaction effect values for the 
rc cells. 
To obtain a standardized ES measure of interaction, we proceed as 
before to divide by u, the within-cell population standard deviation, to obtain 
f: 
(8.3.7) f - u. - . u 
The f for an interaction of formula (8.3.7) can be interpreted in the same 
way as throughout this chapter, as a measure of variability and hence size of 
(interaction) effects, whose mean is zero, standardized by the common within 
(cell) population standard deviation. Because it is the same measure, it can 
be understood: 
I. in the framework which relates it to TJ and the proportion of variance 
of Section 8.2.2, as modified in terms of partial TJ for Case 2 in Section 8.3.3; 
or 
2. By using the operational definitions of small, medium, and large f 
values of Section 8.2.3 (even though the discussion in these sections was

372 8 f TESTS ON MEANS IN THE ANALYSIS OF VARIANCE AND COVARIANCE 
particularized in terms of the variability of means, rather than of interaction 
effects); or 
3. By writing the alternate-hypothetical cell means and computing the 
x values and u. and f by formulas (8.3.5)-(8.3.7). (This latter procedure is 
illustrated in example 8.9 below.) 
For the sake of simplicity of exposition, the above discussion has been of 
f for a two-way (first-order) interaction. The generalization of f for higher
order interactions is fairly straightforward. For example, given a three-way 
interaction, R x C x H, with R at r levels, C at c levels, and H at h levels, 
there are now rch cells. Consider the cell defined by the ith level of R, the 
jth level of C, and the kth level of H. Its interaction effect is 
x11k = m11k -m1 -m1 -mk- x11 - x1k- x1k +2m, 
where the x11, x1k, and X;k are the two-way interaction effects as defined in 
formula (8.3.4). Analogous to formula (8.3.6), the raw variability measure is 
(8.3.8) -JL:x;f~ a.- h ' rc 
i.e., the square root of the mean of the squared interaction effect values for 
the rch cells. It is then standardized by formula (8.3.7) to give f, the ES for a 
three-way interaction. 
The number of degrees of freedom (u) for an interaction is the product of 
the dfs of its constituent factors: (r- 1)(c- 1) for a two-way interaction, 
(r- 1)(c- 1)(h- 1) for a three-way interaction, etc. 
For the reasons discussed in the preceding section on main effects, the test 
on interactions in factorial designs require that n' be used for table entry. 
Formula (8.3.4) is again used with the same denominator df as for the main 
effects and with u the appropriate df for the interaction. 
In summary, power determination for interaction tests proceeds as follows: 
u is the df for the interaction and, together with the significance criterion a, 
determines the relevant power table. The table is then entered with f, which is 
determined by using one or more of the methods detailed above or by using 
the ES conventions, and n', a function of the denominator df and u (8.3.4). 
The power value is then read from the table. Linear interpolation for f, n, 
and u (between tables) is used where necessary and provides a good approxi
mation. 
mustrative Examples 
8.7 Reconsider the experiment described in example 8.6, an inquiry

8.3 POWER TABLES 373 
in developmental social psychology in which the factors were sex of experi
menter (S at s = 2 levels), age of subject (A at a = 3 levels), and instruction 
conditions (C at c = 4 levels), i.e., a 2 x 3 x 4 factorial design, and the 
dependent variable a measure of persuasibility. There are n = 5 subjects 
in each of the 24 cells of the design, a total N of 1 20, and the denominator 
df is 120- 24 = 96. For convenience, we restate the specifications and result
ing tabled power value for each of the main effect F tests: 
5: a= .05, u = 1, f = .10, n' = .49; power= .16 
A: a= .05, u = 2, f = .25, n' = .33; power= .59 
C: a= .05, u = 3, f = .40, n' = .25; power= .93 
Consider first the interaction of sex of experimenter by age of subject 
(S x A), which is posited to be of medium size, i.e., f = .25, and the same 
significance criterion. a = .05, is to be used. Note that this interaction con
cerns the residuals in the 2 x 3 table which results when the 4 levels of C are 
collapsed. The df for this interaction is therefore u = (2- 1)(3- 1) = 2. All 
the effects in this fixed factorial design, including the S x A effect, use as their 
error term the within-cell mean square, hence the denominator df, as noted 
above, is 120 - 24 = 96. This latter value and u are used in formula (8.3.4) 
to determine n' for table entry: n' = 96/(2 + l) + I = 33. The specifications 
for the power of the S x A effect are thus: 
a= .05, u = 2, f= .25, n' = 33. 
In Table 8.3.13 for a= .05 and u = 2, with row n = 33 and column f = .25, 
the power of the test is found as .59, a rather unimpressive value. Note that 
this is exactly the same value as was found for the A main effect, which is 
necessarily the case, since the specifications are the same. For A, we also used 
a = .05 and f = .25. and its u is also 2. Since S x A and A (as well as the 
other effects) also share the same denominator df, their n' values are also 
necessarily the same. 
Let us also specify a = .05 and f = .25 for the S x C interaction. It is based 
on the 2 x 4 table which results when the three levels of A are collapsed, and 
its u is therefore (2- 1)(4- l) = 3. With the same denominator df of96, the 
n' for this effect is 96/(3-+ 1 ) + l = 25. Thus, 
a = .05, u = 3, f = .25, n' = 25, 
and Table 8.3.14 (for a= .05, u = 3) gives at row n = 33 and column f = .25 
the power value .53. For the specifications for a and f the power is even 
poorer than for the S x A interaction. This is because the increase in u results 
in a decrease in n'. 
The A x C interaction is defined by the 3 x 4 table that results when the 
sex of experimenters is ignored, and its u is therefore (3 - 1)(4- 1) = 6. For

374 8 f TESTS ON MEANS IN THE ANALYSIS OF Y ARIANCE AND COY ARIANCE 
this u and denominator df = 96, then' here is 96/(6 + 1) + 1 = 14.7. For the 
sake of comparability, we again posit a = .05 and f = .25. The specifications 
for the test of the A x C interaction, then, are: 
a= .05, u = 6, f= .25, n' = 14.7. 
In Table 8.3.17 (a= .05, u = 6 ), column f = .25 gives power values of .39 
at n = 14 and .42 at n = 15; linear interpolation gives power of .41 for 
n' = 14.7. Note that, although the specifications remain a= .05 and f = .25, 
since u is now 6, the resulting drop in n' has produced a reduction in power 
relative to the other two two-way interactions. 
Finally, the three-way S x A x C interaction has u = (2- 1)(3 - 1) 
(4- 1) = 6, the same as for the A x C interaction, and thus the same n' = 
96/(6 + 1) + 1 = 14. 7. If we posit, as before. a= .05, and f = .25, the speci
fications are exactly the same as for the A x C interaction, 
a= .05, u =6, f= .25, n' = 14.7, 
and necessarily the same power of .41 is found (Table 8.3.17). 
Because the df for interactions are products of the dfs of their constituent 
main effect factors (e.g., for A x C. u = 2 x 3 = 6), the interactions in a fac
torial design will generally have larger u values than do the main effects, and, 
given the structure of the formula for n' (8.3.4), their n' values will generally 
be smaller than those for the main effects. This in turn means that, for any 
given size of effect (f) and significance criterion (a), the power of the inter
action tests in a factorial design will, on the average. be smaller than that of 
main effects (excepting 2K designs, where they will be the same). This principle 
is even more clearly illustrated in the next example. 
8.8 Consider an A x 8 x C fixed factorial design, 3 x 4 x 5 ( = 60 cells), 
with three observations in each cell, so that N = 60 x 3 = 180. The within
cell error term for the denominator of the F tests will thus have 180- 60 = 
120 df. To help the reader get a feel for the power of main effect and inter
action tests in factorial design as a function off, a, u, and the n' of formula 
(8.3.4), tabled power values for the F tests in this experiment are given in 
Table 8.3.34 for the conventional f values for small, medium, and large ES at 
a= .01, .05, and .10. Note that although this is a rather large experiment, for 
many combinations of the parameters, the power values are low. Study of the 
table shows that 
1. Unless a large ES off= .40 is posited, power is generally poor. Even at 
f = .40, when a= .01 governs the test, two of the two-way interactions have 
power less than .80, and for the triple interaction it is only .49. It seems clear 
that unless unusually large experiments are undertaken, tests of small effects 
have abysmally low power, and those for medium interaction effects for u > 4

8.3 POWER TABLES 375 
have poor power even at a = .I 0. 
2. For a medium ES off= .25, only the main effect tests at a= .10 have 
power values that give better than two to one odds for rejecting the null 
hypothesis. At a= .05. power ranges from poor to hopeless, and at .01, not 
even the tests of main effects have power as large as .50. 
TABLE 8.3.34 
POWER AS A FUNCTION OF f, a, u, AND n' IN A 3 X 4 X 5 DESIGN 
WITH nc = 3 AND DENOMINATOR df = 120 
f= .10 f= .25 f= .40 
Effect u n' a= .01 .05 .10 .oi .05 .10 .01 .05 .10 
A 2 41 05 15 25 45 70 80 93 98 99 
B 3 31 04 13 22 38 63 75 90 97 99 
c 4 25 03 12 21 33 58 70 86 96 98 
AxB 6 18.1 03 10 18 26 51 64 80 93 97 
AxC 8 14.3 02 09 17 23 46 59 75 91 95 
B :< C 12 10.2 02 08 16 18 39 52 66 86 92 
AxBxC 24 5.8 02 08 14 10 29 42 49 74 83 
3. For ESs no larger than what is conventionally defined as small (f = .10), 
there is little point in carrying out the experiment: even at the most lenient 
a= .10 criterion, the largest power value is .25. 
4. At the popular a = .05 level, only at f = .40 are the power values high 
(excepting even here the .74 value for the A x B x C effect). 
5. The table clearly exemplifies the principle of lower power values for 
interactions, progressively so as the order of the interaction increases (or, 
more exactly, as u increases). For example, only for f ="' .40 at a= .10 docs 
the power value for A x B 
x C exceed .80. 
The preparation and study of such tables in experimental planning and 
post hoc power analysis is strongly recommended. The reader is invited, as an 
exercise, to compute such a table for a 3 x 4 design with 15 observations per 
cell, and hence the same N = 180 as above. Comparison of this table with 
Table 8.3.34 should help clarify the implications of few cells (hence smaller u, 
larger denominator df, and larger n' values) to power. 
Because of the relative infirmity of tests of interactions due to their often 
large u, the research planner should entertain the possibility of setting, a 
priori, larger a values for the interaction tests than for the tests of main ef
fects, usually .10 rather than .05. The price paid in credibility when the null 
hypothesis for an interaction is rejected may well be worth the increase in

376 8 f TESTS ON MEANS IN THE ANALYSIS OF VARIANCE AND COVARIANCE 
power thus attained. This decision must, of course, be made on the basis not 
only of the design andES parameters which obtain, but also with the substan
tive issues of the research kept in mind. 
8.9 A psychologist designs an experiment in which he will study the 
effects of age (R) at r = 2 levels, nature of contingency of reinforcement (C) 
at c = 4levels, and their interaction (R x C) on a dependent learning variable. 
There are to be 12 subjects in each of the rc = 8 cells, and a = .05 throughout. 
We will use this example to illustrate the direct specification of the 
alternate hypothesis and hence the ES. Assume that the area has been well 
studied and the psychologist has a "strong" theory, so that he can estimate 
the within-cell population standard deviation a= 8, and further, he can 
state as an alternative to the overall null hypothesis specific hypothetical values 
for each of the eight cell's population means, them;;· The latter then imply 
the R means (m;.), the C means (m.1), and the grand mean m. They are as 
follows: 
m.; 
41 
33 
37 
34 
24 
29 
30 
22 
26 
27 
29 
28 
33 
27 
30=m 
These values, in raw form, comprise his ES for the effects of R, C, and 
R x C. Their conversion to f values for the main effects is quite straight
forward. Applying formula (8.2.2) for R and C, 
a =J(33- 30)2 + (27- 30)2 . = v9 = 3, 
mR 2 
and 
a =J(31-30)2 + (29- 30)2 + (26- 30)2 + (28- 30)2 = .y17.5 = 4.l&3. 
me 4 
When these are each standardized by dividing by the within-population 
a= 8 [formula (8.2.1)], he finds 
fR = 3/8 = .375 
and

8.3 POWER TABLES 377 
fc = 4.183/8 = .523. 
For the R x C interaction ES, he finds the interaction effects for each cell 
using formula (8.3.4) 
Thus, 
X;;= m;; -m;. -m. 1 + m. 
x 11 = 41-33-37 + 30 = +I 
x12 = 34-33-29 + 30 = +2 
These X;; values for the 2 x 4 table of means are 
+I 
-I 
+2 
-2 
+I 
-I 
-4 
+4 
Note that they are so defined that they must sum to zero in every row 
and column; these constraints are what result in the df for the R x C inter
action being u = (r- I )(c- I); in this case, u = 3. 
Applying formula (8.3.6) to these values, 
(1 = JI X~= J? + 1)2 + ( +2)2 + ( + 1)2 + ... + ( +4)2 
• rc 2(4) 
= J~ =2.345. 
Standardizing to find f [formula (8.3.7)], 
fRxC = qxfq = 2.345/8 = .293!. 
Thus, his alternative-hypothetical cell population means, together with 
an estimate of a, have provided an f for the R x C effect (as well as for the 
main effects). 
One of the ways in which to understand interactions, described in the 
introduction to this section, was as differences among differences. This is 
readily illustrated for this problem. Return to the cell means and consider

378 8 f TESTS ON MEANS IN THE ANALYSIS OF VARIANCE AND COVARIANCE 
such quantities as m 11 -m 21, i.e., the difference (with sign) between the 
means of A, and A2 for each level of C. They are, respectively, (41 - 33 =) 
+ 8, (34- 24 =) + 10, + 8, and -2. Were these four values ( + 8, + 10, + 8, 
and - 2) all equal, there would be zero interaction. Calling these values D; 
and their mean D (here + 6) for simplicity, a. can be found for a 2 x c table 
by 
a =jJ. (D1 -Di 
• 4c 
J--
88 = - = 2.345 16 ' 
as before. 
Since there are 8 ( = rc) cells with 12 subjects in each for a total N = 96, 
the denominator df for the F tests of the main effects and the interaction is 
96- 8 = 88. For the interaction test, u = (2- 1)(4- 1) = 3; therefore, the 
n' for table entry from formula (8.3.4) is 88/(3 + 1) + l = 23. The specifica
tions for the test on the R x C interaction are thus: 
a= .05, u = 3, f = .293, n' =23. 
In Table 8.3.14 (for a = .05, u = 3) at row n' = 23, we find power at 
f = .25 to be .49 and at f = .30 to be .66. Linear interpolation for f = .293 
gives the approximate power value of .64. The power for the main effects: 
R: a= .05, u = 3, f = .375, n' = 45, power= .94; 
C: a= .05, u = 3, f = .523, n' = 23, power= .99. 
Power under these specifications for Rand C is very good, but is only .64 
for the interaction, despite the fact that its f of .293 is larger than a conven
tionally defined medium effect and that the experiment is fairly large. Since 
the interaction is likely to be the central issue in this experiment, the power of 
.64 is hardly adequate. To increase it, the experimenter should weigh the 
alternatives of increasing the _size of the experiment or using the more modest 
a= .10 for the interaction test. If, for example, he increases the cell size from 
12 to 17, the total N becomes 136, the denominator df = 136- 8 = 128, and 
n' for R x C is 128/(3 + 1) + 1 = 33. The specifications then are 
a = .05, u = 3, f = .293, n' = 33,

8.3 POWER. TABLES 379 
and power is found (by interpolation) to be .81. The size of the experiment 
must be increased by 42 ~~ to raise the power of the interaction test from .64 
to .81. On the other hand, increasing the a to .10 for the experiment as 
originally planned, i.e., for 
a= .10, 
power is found to be .75. 
u = 3, f = .293, n' = 23, 
8.3.5 THE ANALYSIS OF COVARIANCE. With a simple conceptual adjust
ment of frame of reference, all the previous material in this chapter can 
be applied to power analysis in the analysis of covariance. 
In the analysis of covariance (with a single covariate), each member of the 
population has, in addition to a value Y (the variable of interest or dependent 
variable) a value on another variable, X. called the concomitant or adjusting 
variable. or covariate. A covariance design is a procedure for statistically con
trolling for X by means of a regression adjustment so that one can study Y 
freed of that portion of its variance linearly associated with X. In addition to 
the assumptions of the analysis of variance, the method of covariance adjust
ment also assumes that the regression coefficients in the separate populations 
are equal. Detailed discussion of the analysis of covariance is beyond the scope 
of this treatment; the reader is referred to one of the standard texts: Blalock 
(1972), Winer (1971). 
Instead of analyzing Y, the analysis of covariance analyzes Y', a regres
sion-adjusted or statistically controlled value, which is 
(8.3.9) Y' = Y -b(X -X), 
where b is the (common) regression coefficient of Y on X in each of the 
populations and X is the grand population mean of the concomitant variable. 
Y' is also called a residual, since it is the departure of the Y value from the 
YX regression line common to the various populations. 
The analysis of covariance is essentially the analysis of variance of the 
Y' measures. Given this, if one reinterprets the preceding material in this 
chapter as referring to means and variances of the adjusted or residual 
Y' values, it is all applicable to the analysis of covariance. 
For example, the basic formula for f (8.2.1) is um/u. For covariance 
analysis, um is the standard deviation of the k population's adjusted means 
ofY', that is,m', and u is the (common) standard deviation of theY' values 
within the populations. The d measure of Section 8.2.1 is the difference 
between the largest and smallest of the k adjusted means divided by the 
within-population standard deviation of the Y' values. The use and inter
pretation of 71 2 as a proportion of variance and 11 as a correlation ratio

380 8 f TESTS ON MEANS IN THE ANALYSIS OF VARIANCE AND COY ARIANCE 
now refers to Y', the dependent variable Y freed from that portion of its 
variance linearly associated withX. And so on. 
An academic point: In the analysis of covariance, the denominator 
df is reduced by one (due to the estimation of the regression coefficient b). 
This discrepancy from the denominator df on which the tabled power values 
are based is of no practical consequence in most applications, say when 
(u + l)(n- 1) is as large as 15 or 20. 
The analysis of covariance can proceed with multiple covariates X; 
(i = 1, 2, ... , p) as readily, in principle, as with one. The adjustment proceeds 
by multiple linear regression, so that 
(8.3.10) Y' = y- bl(Xl -XI)- bl (Xl -Xl)- ... - bp (Xp- Xp)· 
Whether Y' comes about from one or several adjusting variables, it remains 
conceptually the same. The loss in denominator df is now p instead of I, 
but unless p is large and N is small (say less than 40), the resulting overesti
mation of the tabled power values is not material. 
The procedural emphasis should not be permitted to obscure the fact 
that the analysis of covariance designs when appropriately used yield greater 
power, in general, than analogous analysis of variance designs. This is 
fundamentally because the within-population a of the adjusted Y' variable 
will be smaller than a of the unadjusted Y variable. Specifically, where r is 
the population coefficient between X and Y, a,' =a, VI - r2 . Since a 
is the denominator off [formula (8.2.1)] and since the numerator undergoes 
no such systematic change (it may, indeed, increase), the effective f in an 
analysis of covariance will be larger than f in the analysis of variance of 
Y. This is true, of course, only for the proper use of the analysis of co
variance, for discussion of which the reader is referred to the references cited 
above. 
No illustrative examples are offered here because all of the eight examples 
which precede can be reconsidered in a covariance framework by merely 
assuming for each the existence of one or more relevant covariates. Each 
problem then proceeds with adjusted (Y') values in place of the unadjusted 
(Y) values in which they are couched. 
A very general approach to the analysis of covariance (and also the anal
ysis of variance) is provided by multiple regression/correlation analysis, as 
described by Cohen and Cohen (1983). Some insight into this method and a 
treatment of its power-analytic procedures are given in Chapter 9. 
8.4 SAMPLE SIZE TABLES 
The sample size tables for this section are given on pages 381-389; the 
text follows on page 390.

8.4 SAMPLE SIZE TABLES 381 
Teble 8.4.1 
n to detect f by F test at a • .01 
tor u: 1. 2. 3. 4 
u • 1 
-,-,_ .os .10 .IS .20 .25 .30 .35 .Ito .so .60 .70 .eo 
.10 336 as , 2Z IS II 9 7 5 ft ft 3 
.so 1329 333 llt9 85 55 39 29 22 15 II 9 7 
.70 192ft lt82 215 122 79 55 ftl 32 21 IS 12 9 
.80 2338 sa& 259 lite 95 67 ft9 38 25 18 lit II 
.90 2978 71t6 332 188 120 8lt 62 lt8 31 22 17 13 
.95 3S&It 892 398 22ft lltlt 101 74 57 37 26 20 16 
·" 
lt808 1203 $36 302 194 136 100 n so 35 26 21 
u • 2 -,-,_ .os .10 .1S .20 .2S .30 .35 .r.o .so .60 .70 .80 
.10 307 79 36 21 lit 10 8 6 5 .. 3 3 
.so 1093 275 123 70 r.s 32 24 19 13 9 7 6 
.70 IS't3 387 173 98 63 .... 33 26 17 12 10 8 
.80 1851 lt&lt 207 117 76 
" 
39 30 20 lit 
" ' .90 2325 $82 260 llt7 9S 
" .. , 38 25 18 lit 
" .95 27$6 690 308 17ft 112 78 S8 ItS 29 21 16 12 
·" 
3658 916 lt08 230 1lt8 103 76 59 38 27 20 16 
u•3 -,-,_ .os .10 .15 .20 .2S .30 .)5 .Ito .so .60 .70 .80 
.10 278 71 32 19 13 9 7 6 
" 
3 
' 
2 
.so 933 234 lOS 59 38 27 20 16 
" 
8 6 s 
.70 1299 326 lit& 83 
" 
37 28 22 lit 10 8 7 
.80 I Site 388 175 98 63 .... 33 25 17 12 9 8 
.90 1927 ItS) 215 122 78 55 lt1 31 21 IS 
" ' .95 2270 568 253 11t3 92 6lt ItS 37 2ft 17 13 10 
·" 
298& 7ft7 333 188 121 8lt 62 ItS 31 22 17 13 
u ... -,-,_ .os .10 .1S .20 .2S .30 .)5 .Ito .so .60 .70 .80 
• 10 253 6lt 29 17 12 8 7 s .. 3 3 2 
.so 820 206 92 52 
"' 
2lt 18 lit 10 7 6 s 
.70 1128 283 127 72 
" , Zit 19 13 
' 
7 6 
.80 13ft I 336 ISO as ss 38 29 22 IS 11 8 7 
.90 1661 lt16 186 lOS 68 lt7 35 27 18 13 10 8 
.9$ 191t8 lt88 218 123 79 ss ... 32 21 JS 
" ' ·" 
2$1t6 &ItO 28& 160 103 76 53 It I 27 19 lit 11

382 8 f TESTS ON MEANS IN THE ANALYSIS OF VARIANCE AND COY ARIANCE 
Table 8.4.2 
n to detect I by F test at a = .01 
for u = S, 6. 8, 1 0 
..l!....!J... 
f 
P-r .os .to .IS .20 .2S .30 .35 .Ito .so .60 .70 .ao 
.10 233 59 27 16 11 8 6 5 It 3 2 2 
.so 737 185 82 lt7 30 22 16 13 9 6 5 It 
.70 1009 253 113 6lt Itt 29 22 17 11 8 6 s .eo 1193 299 131t 76 .. , 34 26 20 13 10 7 6 
.90 1469 368 16lt 93 60 42 31 24 16 12 9 7 
.9S 1719 431 192 109 70 .. , 36 28 18 13 10 8 
.99 2235 S60 249 141 91 63 47 36 24 17 13 10 
u • 6 -,-
P-r .os .to .IS .20 .2S .30 .35 .Ito .so .60 .70 .80 
.to 218 ss 25 IS 10 7 6 s 3 3 2 2 
.so 673 169 76 .. , 28 20 IS 12 8 6 s .. 
.70 917 230 103 sa 38 27 20 IS 10 8 6 s 
.eo 1080 271 121 68 .... 31 23 18 12 9 7 6 
.90 1326 332 tlta 84 54 3a 2a 22 , .. 10 8 t 
.9S 1547 388 173 ,a 63 .... 33 25 17 12 9 7 
.99 2003 502 224 126 at 57 42 33 21 IS 11 9 
u. a --,---
P-r .os .to ·' s .20 .2S .30 .JS .Ito .so .60 .70 .80 
.10 194 .. , 23 13 9 6 s .. 3 3 2 2 
.so sao 146 6S 37 24 17 13 10 7 s .. 3 
.70 78S 197 88 so 32 23 17 13 9 7 s .. 
.eo 9ta 230 103 sa 3a 27 20 IS 10 a 6 s 
.90 1122 2at 126 71 46 32 24 19 12 9 7 6 
.9S 1303 327 146 83 S3 37 28 22 ... 10 8 6 
.99 1676 420 187 106 68 48 36 27 18 13 10 8 
u • 10 --,-
P-r .os • 10 • IS .20 .2S .30 .3S .Ito .so .60 .70 .eo 
.to 176 ItS 21 12 8 6 s .. 3 2 2 2 
.so SIS 129 sa 33 21 IS 12 9 6 s .. 3 
.70 691 173 78 .... 29 20 IS 12 8 6 s .. • so 810 203 91 Sl 33 23 ta ... 9 7 s .. 
.90 982 246 110 62 40 28 21 16 11 a 6 s 
.9S 113a 2as 127 72 47 33 24 19 12 9 7 6 
.99 1456 36S 163 92 60 42 31 24 16 11 9 7

8.4 SAMPLE SIZE TABLES 383 
Table8.4.3 
n to detect f by F test at a • .01 
for u ~ 12, 15,24 
u. 12 -,-
P-r .os .10 .IS .20 .2S .30 .35 .40 .so .60 .70 .80 
.10 162 41 19 11 8 s 4 4 3 2 2 2 
.so 467 117 S3 30 20 14 10 8 6 4 3 3 
.70 623 157 70 40 26 18 14 11 7 s 4 3 
.80 726 182 82 46 30 21 16 12 8 6 s 4 
.90 881 221 99 S6 36 2S 19 IS 10 7 6 s 
.9S 1017 2SS 114 6S 42 29 22 17 II 8 6 s 
.99 1297 32S 14S 83 S3 37 28 21 14 10 8 6 
~ 
f 
P-r .os .10 .15 .20 .25 .30 .35 .40 .so .60 .70 .80 
.10 147 37 17 10 7 s .. 3 2 2 2 
.so 413 104 47 27 17 12 9 7 5 
' 
3 3 
.70 548 138 62 3S 23 16 12 10 6 5 4 3 
.eo 632 159 71 41 26 19 14 II 7 s 4 .. 
.90 769 193 86 49 32 22 17 13 9 6 s .. 
.95 885 222 99 56 36 26 19 15 10 7 6 4 
.99 112S 282 126 72 46 32 24 19 12 9 7 s 
u. 24 -,--
P-r .os .10 .IS .20 .25 .30 .35 .40 .so .60 .70 .80 
.10 118 30 14 8 6 4 3 3 2 2 
.so 318 80 36 21 14 10 7 6 4 3 3 2 
.70 417 lOS 47 27 17 12 9 7 5 .. 3 3 .80 48S 121 5S 31 20 IS 11 8 6 4 3 3 
.90 S78 145 65 37 24 17 13 10 7 5 4 3 .95 662 166 74 42 27 19 14 11 8 6 4 4 
·" 
831 209 92 53 34 24 18 14 9 7 s ..

384 8 f TESTS ON MEANS IN THE ANALYSIS OF VARIANCE AND COVARIANCE 
T .aM 8.4.4 
n to detect f by F test at a • .05 
foru•1234 
u • I -,-
Power .os .10 .IS .20 .25 .30 .35 .Ito .so .60 .70 .eo 
.10 84 22 10 6 s .. 3 3 2 
.so 769 193 86 lt9 32 22 17 13 9 7 s .. 
.70 1235 310 138 78 so 35 26 20 13 10 7 6 
.eo 1571 393 175 99 6ft ItS 33 26 17 12 9 7 
.90 2102 526 234 132 as 59 44 34 22 16 12 9 
.9s 2600 6SI 290 163 lOS 73 Sit 42 27 19 14 11 
·" 
3675 920 lt09 231 I ItS 103 76 sa 38 27 20 IS 
u • 2 -,-
P-r .os .10 .IS .20 .25 .30 .n .Ito .so .60 .70 .eo 
.10 8ft 22 10 6 s .. 3 3 2 
.so 662 166 7ft 42 27 19 IS 11 8 6 s .. 
.70 1028 258 liS 6S 42 29 22 17 11 8 6 s .so 1286 322 144 81 52 36 27 21 14 10 8 6 
.90 1682 421 188 106 68 ItS 35 27 18 13 10 8 
.95 2060 SIS 230 130 83 sa lt3 33 22 IS 12 9 .99 2BSS 714 318 179 115 80 59 46 29 21 16 12 
u=3 ----,--
Power .os .10 .IS .20 .2S .30 .35 .Ito .so .60 .70 .eo 
.10 79 21 10 6 .. 3 3 2 2 
.so 577 I ItS 65 37 2ft 16 13 10 7 s .. 3 .70 881 221 
" 
56 36 2S 19 15 10 7 6 s .eo 1096 27ft 123 69 ItS 31 23 18 12 9 7 s 
.90 1415 354 158 89 sa ItO 30 23 15 11 8 7 .95 1718 430 192 108 70 .. , 36 28 18 
" 
10 8 
·" 
2353 SB9 262 11t8 9S 66 .. , 38 24 17 13 10 
u•lt -,-
P-r .os .10 .IS .20 .25 .30 .n .Ito .so .60 .70 .eo 
.10 7ft 19 9 6 .. 3 2 2 
.so Slit 129 58 33 21 15 11 9 6 s 4 3 .70 776 195 87 49 32 22 17 13 9 6 s 4 
.so 956 21t0 107 61 39 27 20 16 10 8 6 s 
.90 1231 309 138 78 so 35 26 20 13 10 7 6 
.95 1486 372 166 9ft 60 42 31 24 16 11 9 7 
·" 
2021 506 22S 127 82 57 lt2 33 21 1S 11 9

8.4 SAMPLE SIZE TABLES 385 
Teble 8.4.5 
n to detect f by F test at a • .05 
for u • 5, 6. 8. 10 
u.s -,-
,_r .os .10 .IS .20 .25 .30 .35 .Ito .so .60 .70 .80 
.10 69 18 9 s .. 3 2 2 
.so lt67 117 53 30 19 lit 10 8 
' .. 3 3 
.70 698 175 78 .... 29 20 IS 12 8 6 s .. 
.80 8$6 215 96 Sit 3S 2S 18 lit 9 7 s .. 
.90 1098 27S 123 69 ItS 31 23 18 12 9 7 s 
.9S 1320 331 11t8 83 Sit 38 28 22 ... 10 8 6 
.99 1783 ltlt7 199 112 72 so 37 29 19 13 10 8 
u•6 -,-
,_r .os .10 .IS .20 .zs .30 .35 .Ito .so .60 .70 .80 
.10 66 17 8 s .. 3 2 z 
.so ltZ9 to8 lt9 28 18 13 10 8 s ft 3 3 .70 638 160 7Z ftt 26 18 , .. " 
7 s .. .. 
.80 780 195 87 so 32 22 17 13 9 6 s .. 
.90 99S 250 112 63 lt1 29 21 16 
" 
8 6 s 
.9S 1192 299 133 7S lt9 ]It zs 20 13 9 7 6 
.99 1601t lt02 179 tot 6S lt6 ]It 26 17 12 9 7 
u. 8 -,-
,_r .os .10 • IS .20 .2S .30 .35 .Ito .so .60 .70 .80 
• 10 60 ,, 7 s 3 z 2 
.so 37ft ,.. ft2 2ft 16 
" 
8 7 s .. 3 2 
.70 SitS 138 61 3S 23 16 12 9 6 s .. 3 .eo 669 168 7S ltz 27 19 1ft 
" 
8 6 ft ft 
.90 BitS 213 9S Sit 3S Zit 18 , .. 9 7 s .. 
.9S 1012 2Sit 113 6ft .. , 29 22 17 
" 
8 6 s .99 13SI 338 lSI 86 ss 39 29 22 1ft 10 8 6 
u • 10 -,-,_ .os .to .IS .20 .zs .30 .3S .Ito .so .60 .70 .80 
.to ss 1ft 7 .. 3 2 2 
.so 33S 8lt 38 21 , .. 10 8 6 .. 3 3 2 
.70 488 123 ss 31 20 , .. " 
8 6 .. 3 3 .eo 591 148 66 38 2ft 17 13 10 7 s .. 3 
• 90 71t7 187 8lt lt8 31 22 16 13 8 6 s .. 
.9S 888 223 99 56 36 26 19 1S 10 7 s .. 
.99 1177 295 132 7S lt8 ]It 2S 19 13 9 7 6

386 8 F TESTS ON MEANS IN THE ANALYSIS OF VARIANCE AND COVARIANCE 
Tllble 8.4.6 
n to detect f by F test at a ~ .05 
for u • 12, 15, 24 
u. 12 -,--
P-r .os .to .IS .20 .2S .30 .3S .Ito .so .60 .70 .80 
.to Sl 13 7 .. 3 2 2 
.so 306 77 3S 20 t3 9 7 6 .. 3 3 2 
.70 .... 3 111 so 28 t8 13 to 8 s .. 3 3 .eo 53ft 131t 60 31t 22 t6 t2 9 6 s .. 3 
.90 673 t69 7S lt3 28 20 IS 11 8 6 .. .. 
.9S 796 200 89 Sl 33 23 t7 13 9 6 s .. 
·" 
tOS2 26ft 118 67 lt3 30 22 t7 11 8 6 s 
.!!....!....!!. f 
P-r .os .10 .IS .20 .2S .30 .3S .Ito .so .60 .70 .eo 
.to lt7 12 6 .. 3 2 
.so 272 69 31 18 12 8 6 s .. 3 2 2 
.70 391 98 .... 2S 16 12 9 7 s .. 3 2 
• eo lt71 118 S3 30 20 , .. 10 8 6 .. 3 3 
.90 see titS 66 38 21t 17 13 10 7 s .. 3 
.9S 697 t7S 78 .... 29 20 tS 12 8 6 .. .. 
·" 
91S 229 102 S8 38 26 20 tS 10 7 6 .. 
u. 21t --..,---
P-r .os .to .IS .20 .2S .30 .3S .Ito .so .60 .70 .so 
.10 38 10 s 3 2 
.so 213 Sit 21t lit 9 7 s .. 3 2 2 
.70 303 76 31t 20 t3 9 7 s .. 3 2 2 
.80 363 91 It I 23 tS 11 8 6 .. 3 3 2 
.90 ltS7 11S Sl 29 19 13 to 8 s It 3 3 
.9S S2S 132 S9 31t 22 IS It 9 6 It It 3 
.99 680 17t 76 .... 28 20 IS 11 8 6 .. It

8.4 SAMPLE SIZE TABLES 387 
Table8.4.7 
n to detect f by F test at a= .10 
for u = 1, 2, 3, 4 
u • 1 -,-
Power .os .to .15 .20 .25 ,)0 .35 ,Ito .so .60 .70 .80 
.so Slt2 136 61 35 22 16 12 9 6 5 4 3 
.70 942 236 105 60 38 27 20 15 10 7 6 5 
.80 1237 310 138 78 50 35 26 20 13 9 7 6 
.90 1713 429 191 to8 69 48 36 27 18 13 10 8 
.95 2165 542 241 136 87 61 45 35 22 16 12 9 
.99 3155 789 351 198 127 88 65 50 32 23 17 13 
u. 2 -,-
Power .05 ,10 .15 .20 .25 .30 .35 .40 .so .60 .70 .eo 
.so 475 119 53 30 20 tit 11 8 6 4 3 3 
.70 797 200 89 so 32 23 17 13 9 6 s 4 
.80 1029 258 115 65 It I 29 22 17 11 8 6 s 
.90 1395 349 156 88 57 40 29 23 15 11 8 6 
.95 1738 435 194 109 70 49 36 28 18 13 10 8 
.99 2475 619 276 155 100 70 51 33 21 15 11 9 
u • 3 --,--
Power .os ,10 .ts .20 .25 .)0 ,)5 .Ito .so .60 .70 .eo 
.so lt19 lOS lt7 27 18 12 9 7 5 .. ) ) 
.70 690 173 77 It) 28 20 IS 11 8 6 .. .. 
,80 883 221 99 56 36 25 19 IS 10 7 5 .. 
.90 1180 296 132 71t 48 )It 25 19 13 9 7 5 
.95 lltSB 365 163 92 59 It I 30 21t IS 11 8 7 
.99 2051 513 229 129 83 sa .. , 33 21 15 11 9 
u = .. -,-
Power .os .to .15 .20 .25 ,)0 .35 .40 .so .60 .70 .eo 
.so 376 95 43 24 16 11 9 7 5 4 3 3 • 70 612 154 68 38 25 18 13 10 7 5 .. 3 .80 773 193 87 49 32 22 17 13 9 6 5 4 
.90 1031 258 115 65 42 29 22 17 11 8 6 s .95 1267 317 141 80 51 36 27 21 13 10 7 6 
.99 1768 443 197 111 71 so 37 28 19 13 10 8

388 8 f TESTS ON MEANS IN THE ANALYSIS OF VARIANCE AND COY ARIANCE 
Tlble8.4.8 
n to detect f by F test at a= .10 
for u = 5, 6, 8, 10 
~ 
f 
Power .os .10 .IS .20 .25 .30 .35 .40 .so .60 .70 .so 
.so 343 86 39 22 14 10 8 6 4 3 3 2 
.70 SS1 139 61 35 23 16 12 9 6 s 4 3 .80 693 174 77 lt4 28 20 15 12 8 6 It 4 
.90 922 231 103. sa 37 26 20 15 10 7 6 It 
.95 1128 283 126 71 46 32 24 18 12 9 7 s 
·" 
1564 392 175 98 63 lt4 33 25 16 12 9 7 
u. 6 -,-
Power .os .10 .1 s .20 .25 .30 .35 .Ito .so .60 .70 .so 
.so 317 80 36 20 13 9 7 6 4 3 3 2 
.70 506 127 57 32 21 15 11 9 6 It 3 3 .so 635 159 71 40 26 18 14 11 7 5 4 3 
.90 838 210 94 53 34 24 18 14 9 7 s .. 
.95 1022 256 .... 65 42 29 22 17 11 8 6 s 
·" 
11to8 353 157 89 57 Ito 30 23 15 11 8 6 
u. 8 -,-
Power .os .10 .1S .20 .2S .30 .3S .40 .so .60 .70 .so 
.so 278 70 32 18 12 9 6 s 4 3 2 2 
• 70 436 110 49 28 18 13 10 8 s .. 3 3 .80 SitS 137 61 35 23 16 12 9 6 s .. 3 
.90 717 180 80 46 29 21 15 12 8 6 .. .. 
.95 870 218 97 55 36 2S 19 14 9 7 s .. 
·" 
1190 298 133 75 49 34 25 19 13 9 7 s 
u • 10 
f 
,_ .os .to .1 s .20 .25 .30 .3$ .40 .so .60 .70 .so 
.so 2SO 63 28 16 11 8 6 s 3 3 2 2 
.70 390 98 lt4 25 16 11 9 7 s 4 3 2 
.so 482 121 54 31 20 14 11 8 6 It 3 3 
.90 633 1S9 71 ItO 26 18 14 11 7 s It 3 
.95 76S 192 86 49 31 22 16 13 8 6 s .. 
.99 1040 261 116 66 42 30 22 17 11 8 6 s

8.4 SAMPLE SIZE TABLES 389 
Table 8.4.9 
n to detect f by F testata= .10 
for u = 12, 15,24 
u. 12 -,-
P-r .os .10 .15 .20 .25 .30 .35 .Ito .so .60 .70 .eo 
.so 229 sa 26 15 10 7 s 4 3 2 2 2 
.70 3SS 89 Ito 23 15 11 8 6 It 3 3 2 .80 437 110 49 28 18 13 10 8 s It 3 3 
.90 571 143 6ft 36 24 17 12 10 6 s It 3 
.95 688 173 77 .... 28 20 15 11 8 s It It 
.99 931 233 104 59 38 27 20 IS 10 7 s It 
.!!...!..!i_ , 
P-r .OS .10 • IS .20 .25 .30 .35 .Ito .so .60 .70 .eo 
.so 205 52 23 13 9 6 s It 3 2 2 2 
.70 315 79 35 20 13 9 7 6 It 3 2 2 
.eo 386 97 43 25 16 12 9 7 s It 3 2 
.90 502 126 S6 32 21 IS 11 9 6 It 3 3 
.95 603 151 68 38 25 17 13 10 7 s It 3 
.99 812 203 91 51 33 23 17 13 9 6 s It 
u = 24 -,-
P-r .os .10 ·' s .20 .25 .30 .35 .Ito .so .60 .70 .80 
.so 161 It I 18 11 7 s 4 3 2 2 
.70 246 62 27 16 10 7 6 s 3 2 2 2 .80 298 75 34 19 12 9 7 s It 3 2 2 
.90 382 96 43 25 16 11 8 7 s 3 3 2 
.95 ltS6 114 52 30 19 13 10 8 s It 3 , 
.99 607 152 68 39 25 17 13 10 7 s It ,

390 8 f TESTS ON MEANS IN THE ANALYSIS OF VARIANCE AND COVARIANCE 
The tables in this section list values for the significance criterion (a), 
the numerator degrees of freedom (u), the ES to be detected (f), and the 
desired power. The required size per sample, n, may then be determined. 
The chief use of these tables is in the planning of experiments where they 
provide a basis for decisions about sample size requirements. 
The 33 tables are laid out generally four to a table number, by a levels 
and successively tabled u values within each a level. The subtable for the 
required a, u combination is found and f and desired power are located. 
The same provisions for a, u, and fare made as for the tables in Section 8 .3, 
as follows: 
1. Significance Criterion, a. Table sets are provided for nondirectional 
a of .01, .05, and .10, each set made up of tables for varying values of u. 
2. Numerator Degrees of Freedom, u. For each a level, tables are provided 
in succession for the I I values of u = I (I) 6 (2) 12, 15, 24. Since the num
ber of means to be compared is k = u + I, the tables can be used directly 
for sets of means numbering k = 2 (I) 7 (2) 13, 16, and 25, and for inter
actions whose df equal the above II values of u. For missing values of u 
(7, 9, II, etc.), linear interpolation between tables will yield adequate approxi
mations to the desired n. 
3. Effect Size, f. f was defined and interpreted for equal n in Sections 
8.2, and generalized for unequal n in Section 8.3.2 and for interactions in 
Section 8.3.4. As in the power tables, provision is made in the sample size 
tables for the 12 values: .05 (.05) .40 (.10) .80. Conventional levels have 
been proposed (Section 8.2.3), as follows: small ES: f = .10, medium ES: 
f = .25, and large ES: f = .40. (No values of n less than 2 are given, since 
there would then be no within-population variance estimate from the data.) 
To find n for a value off not tabled, substitute in 
(8.4.1) "·OS 
n = 400f2 +I, 
where n.os is the necessary sample size for the given a, u, and desired power 
at f = .05 (read from the table), and f is the nontabled ES. Round to the 
nearest integer. 
4. Desired Power. Provision is made for desired power values of .10 
(except at a= .10 where it would be meaningless), .50, .70, .80, .90, .95, .99. 
See 2.4.1 for the rationale for selecting such values for tabling, and particu
larly for a discussion of the proposal that .80 serve as a convention for 
desired power in the absence of another basis for a choice.

8.4 SAMPLE SIZE TABLES 391 
8.4.1 CASE 0: k MEANS WITH EQUAL n. The sample size tables were 
designed for. t~is, the simplest case. Find the subtable for the significance 
criterion (a) and numerator df (k- I = u) which obtain and locate f and 
desired power, to determine n, the necessary size per each sample mean. 
For nontabled f, use the tables to find n.os and substitute in formula (8.4.1). 
Illustrative Examples 
8.10 Reconsider the educational experiment on the differential effective
ness of k = 4 teaching methods to equal sized samples of n = 20 (example 
8.1 ). Using a= .05 as the significance criterion, and f = .28, it was found that 
power was approximately .53. Now we recast this as a problem in experi
mental planning, where we wish to determine the sample size necessary to 
achieve a specified power value, say .80. Initially, to illustrate the simplicity 
of the use of the sample size tables for tabled values of f, we change her 
specification of f to .25, our operational definition of a medium ES. Sum
marizing, the conditions for determining n for this test are 
a=.05, u =k- I= 3, f= .25, power= .80. 
In the third subtable of Table 8.4.4 (for a= .05, u = 3) with column 
f = .25, and row power = .80, we find that we need n = 45 cases in each of 
the 4 method groups. Thus, slightly scaling down herES from .28 to .25, she 
needs 4(45) = 180 = N to have .80 probability of a significant result at a = 
.05. 
Since her f was originally .28, we illustrate the determination of n for this 
non tabled value, leaving the other specifications unchanged: 
a= .05, U=3, f= .28, power= .80. 
For nontabled f, we use formula (8.4.1). For n.05 , the sample size needed 
to detect f = .05 for a = .05, u = 3 with power= .80, we use the same subtable 
as above, the third subtable of Table 8.4.4 (for a = .05, u = 3) with column 
f = .05 and row power= .80 and find n.os = 1096. Sul:stituting in formula 
(8.4.1 ), 
1096 1096 
n = 400(.282) + 1 = 31.36 + 1 = 35.9. 
Thus, she would need 36 cases in each of the 4 groups to have power of 
.80 to detect f = .28 at a = .05. (This value of n is, as it should be, smaller 
than that which resulted when a smaller f of .25 was posited above.) 
8.11 We reconsider the social psychiatric research of example 8.2, 
now as a problem in experimental planning. A pool of suitable in-patients

392 8 f TESTS ON MEANS IN THE ANALYSIS OF VARIANCE AND COVARIANCE 
is to be randomly assigned to k = 3 equal samples, and each subjected to 
a different microsocial system. Following this treatment, ·criterion measures 
will then be F-tested at a= .01. Temporarily, we revise the team's two 
proposed ES measures (the basis for which is described in example 8.2), 
f = .229 and .333, to a range of four tabled values: f = .20, .25, .30,. 35. It 
is desired that power be .90 and we seek the n required for each of these 
specifications, which, in summary, are 
a=.Ol, U=k-1 =2, {
.20 
f= .25 
.30' 
.35 
power= .90. 
We use the second subtable of Table 8.4.1 (for a= .01, u = 2) at row 
power = .90 and columns f = .20, .25, .30, and .35 and find the respective 
per sample n's of 147, 95, 66, and 49. Thus, for these conditions, an f of 
.20 requires three times as large an experiment as an f of .35. Note that in 
terms of proportion of variance, the respective .,2 for these values are .0385 
and .1 091 (Table 8.2.2). 
Having illustrated the direct table look-up afforded by tabled f values, 
we turn to the actual f values posited by the two factions on the research 
team in the original example, .229 and .333. These nontabled values require 
the use of formula (8.4.1). The specifications are 
a= .01, u=2, f= {.229 . 333' power= .90 . 
For n.05 , the sample size needed to detect f = .05 for a= .01, u = 2, 
with power .90, we use the second subtable of Table 8.4.1 (for a = .01, u = 2) 
with column f = .05 and row power = .90 and find n.05 = 2325. Substituting 
it and f = .229 in formula (8.4.1 ), 
2325 
n = 400(.2292) + 1 = 111.8, 
and for f = .333, 
2325 
n = 400(.3332) + 1 = 53.8. 
Thus, if the .. weak effect" faction (f = .229) is correct, samples of 112 
cases are required, while if the .. strong effect" faction (f = .333) is correct, 
only 54, less than half that number, are required per sample. 
If they compromise by splitting the difference in n and use (Ill + 53)/2 =

8.4 SAMPLE SIZE TABLES 
82 cases, we can solve formula (8.4.1) for f, the "detectable effect size,"3 
for given a, desired power, and n: 
(8.4.2) f-J n.os 
- 400(n- I) 
J 2325 
= 400(81) = .268. 
393 
The interpretation of this result is that for an F test at a= .01 of three 
means each based on 82 cases to have power of .90, the population ES 
must be f = .268. Since the relationship involved is not linear, splitting the 
difference in n does not split the difference on f. The latter would be f = 
(.229 + .333)/2 = .281. If the latter was the basis for compromise, the experi
ment would demand, applying formula (8.4.1) to these specifications, 
2325 
n = 400(.2812) + l = 74.6, 
or 75 cases. 
There is yet a third way of splitting the difference, i.e., between the .05 
and . 10 proportion of variance of criterion accounted for by experimental 
group membership, 112• If the compromise is effected on this basis, 11 2 = 
(.05 + . 10)/2 = .075. Then, from formula (8.2.22), 
f =J "015 = 285 I- .075 . . 
Substituting this value of f with the n.05 = 2325 for these conditions in 
formula (8.4.1 ), 
2325 
n = 400(.2852) +I = 72.6, 
or 73 cases, which hardly differs from the n demanded by averaging the f's 
(75). This will generally be the case unless the two f's are very widely separ
ated. 
8.4.2 CASE 2: k MEANS WITH UNEQUAL n. Sample size decisions for re
search planning in Case 2 offer no special problems. One must keep in mind 
3 The concept "detectable effect size" transcends its applications here. It is useful in 
post hoc power analysis, particularly in the assessment of failures to reject the null hypo
thesis and in summarizing the results of a series of experiments bearing on the same issue. 
See Cohen (1965, p. 100; 1970, p.828).

394 8 f TESTS ON MEANS IN THE ANALYSIS OF V AlliANCE AND COVARIANCE 
that with unequal n1 , f is the standard deviation of the p1-weighted standar
dized means, as described in Section 8.3.2. When the sample size tables are 
applied with the usual specifications, the n indicated in Case 2 is the average 
sample size of the k samples, i.e., n = N/k. Similarly, for nontabled f, the n 
found from formula (8.4.1) is the average sample size. 
The unequal n1 case arises in research planning in various circumstances. 
I. In political opinion, market research, or other surveys, where a 
total natural population is sampled and constitutent populations are of 
varying frequency, e.g., religious affiliations (as illustrated in Section 8.3.2), 
socioeconomic categories, etc. (See example 8.12 below.). 
2. In experiments where one or more samples of fixed size are to be used, 
and the size of one or more samples is open to the determination of the 
experimenter. For example, scheduling problems may dictate that a control 
sample is to have 50 cases, but the sample sizes of two experimental groups 
can be determined using considerations of desired power. 
3. In some experiments, it may be desired that a reference or control 
sample have larger n than the other k - I samples. (See example 8.12 
below.) 
In each of these circumstances, the average n which is read from the 
tables [or computed from formula (8.4.1)] is multiplied by k to yield the 
total N. 
Illustrative Examples 
8.12 To illustrate Case I in surveys of natural populations, return 
to example 8.3, where a political science class designs an opinion survey of 
college students on government centralism. A source of variance to be 
studied is the academic areas of respondents of which there are 6 ( = k). 
The f for the anticipated unequal n1 is posited at .15, and a= .05. Now, 
instead of treating this as a completed or committed experiment (where 
total N was set at 300 and power then found to be .48), let us ask what N 
is required to attain power of .80. The specifications are 
a=.05, u = k-1 = 5, f= .15, power= .80. 
In the first subtable of Table 8.4.5 (for a= .05, u = 5) at column f = 15 
and row power= .80, n = 96. This is the average size necessary for the 6 
academic area samples. The quantity we need is the total sample size, N = 
6(96) = 576. 
Example 8.3 went on to consider the effect on power of a reduction of 
k from 6 to 3 more broadly defined academic areas. Paralleling this, we

8.4 SAMPLE SIZE TABLES 395 
determine ~ needed for k = 3, keeping the other specifications unchanged: 
a=.OS, U=k-1 =2, f= .15, power= .80. 
From the second subtable of Table 8.4.4 (for a = .OS, u = 2) for column 
f= .IS, row power= .80, we find n = 144, so that N = 3(144) = 432. Note 
that going from 6 to 3 groups results here in a 25% reduction of the N 
demanded (from 576 to 432). Of course, we assumed f to remain the same, 
which would probably not be the case. 
8.13 A psychophysiologist is. planning an experiment in which he 
will study the effect of two drugs (A and B) on neural regeneration relative 
to a control (C). He plans that nA = n8 (which we call nE) but nc is to be 
40% larger, i.e., nc = 1.4nE. He posits that the three within-population
standardized mean differences will be (mA -m) =- .S, (m8 -m) = + .S, and 
(me -m) =0, that a= .OS, and he wishes power to be .90. To determine 
the necessary sample size, he must first find the f implied by his alternate
hypothetical means. His total sample size is 
so 
N =nE +nE + 1.4nE = 3.4nE, 
nE nE PA=Pa= -= --=.294 N 3.4nE 
and 
_ 1.4nE _ 1.4nE _ 412 Pc- ------. · N 3.4nE 
Combining formulas (8.3.1), (8.3.2), and (8.2.1), 4 
(8.4.3) f = J "f..p{ ml :my 
= v.294( -.s2> + .294( +.5 2)+ .4t2(o2) = -v.--f47o-= .38. 
Collecting the specifications, 
8=.05, U=k-1 =2, f= .38, power= .90. 
4 Although the means are equally spaced, we cannot use the d procedures of Section 
8.2.1, which are predicated on equal n.

396 8 f TESTS ON MEANS IN THE ANALYSIS OF VARIANCE AND COY ARIANCE 
Since f is not tabled, we proceed to find the average n by formula (8.4.1), 
which calls for n.05 , then required for these specifications of a, u, and power 
when f = .05. In the second subtable of Table 8.4.4, a = .05 and u = 2, row 
power= .90, and f = .05, n.05 = 1682. Applying formula (8.4.1), 
1682 
n = 400(.382) +I = 30.1. 
But this n is for Case I, the average n per sample. The total N = 3(30.1) = 
90.3. The sample sizes are unequal portions of this, as specified: The sample 
size of groups A and Bare each .294(90.3) = 27 and of group Cis .412(90.3) = 
37. Thus, with sample sizes respectively for A, B, and C of 27, 27, and 37, 
he will have a .90 probability that his F test on the 3 sample means will meet 
the .05 significance criterion, given that f = .38. 
8.4.3 CASES 2 AND 3: FIXED MAIN AND INTERACTION EFFECTS IN FAC
TORIAL AND CoMPLEX DESIGNS. In factorial design, the power values of tests 
of both main and interaction effects are determined by the design's denomina
tor df, which in turn depends upon a single given cell sample size (nc). It is 
therefore convenient to present sample size determination for all the effects 
together for any given design. (In other complex designs. i.e., those with more 
than one source of nonerror variance, the same methods apply, although there 
may be different denominator dfs for different effects.) The reader is referred 
to Sections 8.3.3 and 8.3.4 for discussions of interaction effects and the 
interpretation of T'J and 7J2 as partial values. 
The procedure for using the tables to determine the sample size required 
by an effect is essentially the same as for Cases 0 and 1. The sample size table 
(for specified a and u) is entered with f and the desired power, and the n is 
read from the table. However, this n must be understood as then' of formula 
(8.3.4), a function of the denominator df and the df for the effect, u. The cell 
sample size implied by the n' value read from the table is then found from 
(n' - l)(u + l) 
nc = + 1, number of cells (8.4.4) 
where u is the df for the effect being analyzed, and "number of cells" is the 
number of (the highest order of) cells in the analysis, e.g., for all main and 
interaction effects in an R x C x H design it is rch. We assume throughout 
that all cells have the same nc. The nc thus computed need not be an integer. 
It is therefore rounded up to the next higher integer (or down, if it is very close 
to the lower integer) to determine the cell sample size that must actually be 
employed. Multiplying this integral nc value by the number of cells in the 
design then gives the actual total N required by the specifications for the effect

8.4 SAMPLE SIZE TABLES 397 
in question. 
When f is not a tabled value, one proceeds as in Cases 0 and I to find n 
by formula (8.4.1). This is again n', and one proceeds as above to determine 
n., and N. 
Since the tests of the various effects in a factorial (or other complex) design 
will demand different Ns. these must then be resolved into a single N which 
will then be used in the experiment. 
IUustrative Examples 
8.14 Reconsider example 8.6, now as a problem in sample size deter
mination to achieve specified power. The experiment is concerned with the 
effects on persuasibility in elementary school boys of sex of experimenter 
(S), age of subject (A), and instruction conditions (C), in respectively a 
2 x 3 x 4 ( = 24 cells) factorial design. The ES posited for the three main 
effects are f5 = . 10, fA = .25 and fc = .40 and for all interaction tests, f = .25; 
all the tests are to be performed at a = .05. Assume that power of .80 is de
sired for all of the tests, subject to reconsideration and reconciliation of the 
differing N's which will result. 
For the S effect, the specifications are thus: 
a = .05, u = 2 - 1 = 1, f = .1 0, power = .80. 
In the first subtable of Table 8.4.4 for a= .05, u = 1, with column f = .10 
and power= .80, we find the value 394. Treating it as n', we then find from 
formula (8.4.4) that the cell sample size implied by n' is 
n = (394 - l)(l + I)+ I = (33.75) = 34 
" 24 ' 
and the actual total N required for the S effect by these specifications is 
24(34) = 816 (!).Although conceivable, it seems unlikely that an experiment 
of this size would be attempted. Note that f = . 10 operationally defines a small 
ES, and we have seen in previous chapters that to have power of .80 to detect 
small ES requires very large sample sizes. This virtually restricts such at
tempts to large scale survey research of the type used in political polling and 
to sociological, market, and economic research. 
Consider now the N demanded by the specifications for the age effect, 
which are 
a=.05, u =3 -I =2, f= .25, power= .80. 
In the second subtable of Table 8.4.4, for a= .05 and u = 2, with column

398 8 f TESTS ON MEANS IN THE ANALYSIS OF VARIANCE AND COVARIANCE 
f = .25, and row power = .80, we find the n ( = n') value of 52. Substituting 
in (8.4.4), nc =(52- 1)(2 + 1)/24 + I = (7.38 =) 8, hence the actual total 
N = 24(8) = 192. This more modest n demand is primarily due to positing 
f = .25 (medium ES). 
Finally, we find n required for the test on C, as specified: 
a= .05, u =4-1 = 3, f = .40, power= .80. 
The third subtable of Table 8.4.4 (for a= .05, u = 3) at f = .40, power= 
.80, yields the value 18 for n ( = n'). nc = (18- 1)(3 + 1)/24 + I = (3.8 =) 4, 
so the total N required is 24(4) = 96. This relatively small required N is 
primarily a consequence of positing f = .40, a large ES. 
Taking stock at this point, the three tests of the main effects, of varying 
specifications, have led to varying N demands of 816 for S, 192 for A, and 
96 for C. 
Turning now to the tests of the interactions, they all share the same 
a = .05, f = .25. and the power desired specified at .80. They differ only in 
their u values, but this means that they will differ in n' and therefore N: 
For S x A, u = (2- 1)(3- I)= 2. The specifications are the same as for 
the A main effect (a = .05, u = 2. f = .25, power = .80), so the results are 
the same: eight cases per cell, hence N = 192. 
For S x C, u = (2- 1)(4- I)= 3. From the third subtable of Table 8.4.4 
(a= .05, u = 3), for power = .80 when f = .25, the value n' = 45 is found. 
Formula (8.4.4) then gives nc = (45- 1)(3 + 1)/24 + I)= (8.33 =) 9, and 
N = 24(9) = 216. 
For Ax C, u = (3- 1)(4- 1) = 6. The second subtable of Table 8.4.5 
(a= .05, u = 6) gives n' = 32 for power= .80, f = .25. Formula (8.4.4) then 
gives nc = (32- 1)(6 + 1)/24 +I= ( 10.04 =) 10 (We round down here 
since 10.04 is only trivially larger than 10.) N is therefore 24(10) = 240. 
Finally, for the test of the S x A x C interaction effect, u = (2 - I) 
(3- 1)(4- 1) = 6. and the specifications are the same as for Ax C, therefore 
nc = I 0 and N = 240. 
We have thus had an array of N values demanded by the three main and 
four interaction effects ranging from 96 to 816, and some choice must be made. 
Table 8.4.10 summarizes the specifications and resulting sample size demands 
for the seven tests of this 2 x 3 x 4 factorial design. Surveying the results of 
this analysis, the researcher planning this experiment may reason as follows: 
The central issues in this research are the interactions, so the fact that 
adequate power for the small S effect is beyond practical reach (816 cases in 
a manipulative experiment is virtually unheard of) is not fatal. If an experi
ment as large as N = 240 can be mounted, power of at least .80 at a = .05 
can be attained for the ES values specified. The actual power values for all

8.4 SAMPLE SIZE TABLES 399 
the tests are then determined by the methods of Sections 8.3.3 and 8.3.4. They 
turn out to be: S .31, A .91, C >.995, S x A .92, S x C .88, Ax C .80, and 
s X A X c .80. 
TABLE 8.4.10 
SAMPLE SIZE DEMANDS FOR THE MAIN AND INTERACTION EFFECTS IN THE 
5 X A XC (2 X 3 X 4) FACTORIAL DESIGN 
Specifications 
Effect a u f Power nc N 
s .05 I .10 .80 34 816 
A .05 2 .25 .80 8 192 
c .05 3 .40 .80 4 96 
SxA .05 2 .25 .80 8 192 
SxC .05 3 .25 .80 9 216 
Axe .05 6 .25 .80 10 240 
SxAxC .05 6 .25 .80 10 240 
Alternatively, it may well be the case that N = 240 exceeds the resources 
of the researcher, but after studying Table 8.4.10 he decides that he can 
(barely) manage eight cases per cell and N = 192; this will provide adequate 
power for A, C, and S x A (Sis hopeless. anyway). The actual power values 
with N = 192 for the tests of the interactions are then determined to be: 
S x A .84, S x C .79, Ax C .68, and S x Ax C .68. The planner may be 
willing to settle for these values and proceed with N = 192. 
On the other hand, we may judge that the two-to-one odds for rejection 
in the F tests of the A x C and S x A x C interactions are not good enough. 
He may be willing to decide, a priori, that he is prepared to test these inter
actions at a = .10. Note that he need not shift to a = .I 0 for the other tests. 
He is simply prepared to offer a somewhat less credible rejection of these two 
null hypotheses if it should turn out that the increase in power is sufficient to 
make it worthwhile. These tests will thus have the same specifications: a = .1 0, 
u = 6, f = .25, and, since N = 192. denominator df = 192 - 24 = 168, and 
n' = 168/(6 + I)+ 1 = 25. Looking up n = 25 at f = .25 in Table 8.3.28 (for 
a= .10, u = 6), he finds power= .78. He may then consider whether he pre
fers power of .68 at a = .05 or power of . 78 at a = .10 for these two tests, a 
not very happy pair of alternatives. (A factor in his decision may be his 
judgment as to whether f = .25 is a possibly overoptimistic estimation of the 
true ES. If so, he had better opt for the a = .10 alternative since, at a = .05, 
power would be Jess than .68). 
There is another device available in research planning to bring sample size

400 8 F TESTS ON MEANS IN THE ANALYSIS OF VARIANCE AND COVARIANCE 
demands into conformity with available resources, already illustrated in prob
lem 8.3. One should consider dropping the number of levels of a research 
factor in order to reduce the size of u, particularly in interactions. In this 
illustration, if only two age groups are used, u = 3 for A x C and S x A x C. 
For N = 192, now in 2 x 2 x 4 = 16 cells (hence, nc = 12), the denominator 
df will be 192- 16 = 176, and n' will be 176/(3 + 1) = 1 = 45. For a= .05 
and u = 3, Table 8.3.14 gives power= .81 at f = .25 for n = 45. This appears 
to be the preferred resolution of the problem in this illustration. In other cir
cumstances an entire research factor may be dropped in the interests of in
creasing power or decreasing sample size demand for the remainder of the 
experiment. 
8.15 We return to example 8.9 which described a learning experiment of 
the effects of age (R) at r = 2 levels and contingency of reinforcement (C) at 
c = 4 levels on a measure of learning, so that there are 2 x 4 = 8 cells. Al
though f may be specified by using the operational definition conventions, 
example 8.9 illustrated how f values for the main effects and interaction are 
arrived at by positing values for the alternate-hypothetical cell means and 
within-population a and computing them from these values. We found there 
that f for R was .375, for C .523, and for R x C .293. The problem is now 
recast into one in which sample size is to be determined, given the desired 
power and the other specifications. Assume initially that all three tests are to 
be performed at a = .05 and that the power desired is at least .80. 
For the test of the R (age) effect, the specification summary is thus: 
a = .05, u = r - 1 = 1. f = .375, power = .80. 
Since f = .375 is not a tabled value. we proceed by means of formulas (8.4.1) 
and (8.4.4). In the first subtable of Table 8.4.4 (a= .05, u = 1), at power= 
.80, the value at f = .05 is 1571. Thus, from (8.4.1), 
n' _ 1571 _ 2 3 
- 400(.3752) + 1 - 8"9 ' 
and then applying formula (8.4.4), 
nc = (28.93 - 81)(1 + 1) + 1 = (7.98 =) 8, 
so that each of the eight cells will have eight cases, and N = 64 cases are 
required for the test of the R effect. 
For the test of the reinforcement contingency (C) effect, the specifications 
are: 
a= .05, u = c- 1 = 3, f = .523, power= .80.

8.4 SAMPLE SIZE TABLES 401 
The third subtable of Table 8.4.4 (a= .05, u = 3), gives n.os = 1096 for 
power= .80. Formula (8.4.1) then gives, for f = .523, 
' 1096 
n = 400(.5232) + 1 = 11.02 
and formula (8.4.4) gives 
nc = (11.02- 81)(3 +I)+ I = (6.01 =) 6, 
so that N = 8 x 6 = 48, a substantially smaller demand for the test of the C 
effect. 
The specifications for the test of the R x C interaction effect are: 
a= .05, u = (r- 1)(c- 1) = 3, f = .293, power= .80, 
and, since a, u, and power are the same as for the R main effect, the n.os = 
1096 is the same. For f = .293, 
' 1096 
n = 400(.2932) + 1 = 32.92, 
and 
nc = (32.92 -81)(3 +I)+ I= (16.96 =) 17 
so N = 8 x 17 = 136 for the R x C test. 
So again, as will so often be the case for interactions. the sample size de
mand is large relative to those for the main effects. If the experimenter is pre
pared to mount that large an experiment, power for testing the interaction 
effect will be .80, and it will be much better than that for the main effects: 
R: a=.05, U=l, f=.375, n'=(l36-8)/(1+1)+1=65. 
From Table 8.3.12, power= .99. 
C: a=.05, u=3, f=.523, n'=(l36-8)/(3+1)+1=33. 
From Table 8.3.14, power> .995. 
If the experimenter finds N = 136 a larger experiment than he can manage, 
he may investigate the consequence to the N required by switching to an 
a= .10 criterion for the R x C test. For this change in the specifications, 
n.os for a= .10, u = 3 (third subtable of Table 8.4.7) is 883, n' = 26.71, 
nc = 14 and N = 112. 
As another possibility, he may retain a= .05, but settle for power= .70 
for the R x C test. From Table 8.4.4 for a = .05, u = 3, n .os is found to be

402 8 F TESTS ON MEANS IN THE ANALYSIS OF VARIANCE AND COVARIANCE 
881, son' is computed as 26.66, n. as 14 and N = 112. Thus, for the reduction 
in N from 136 to 112, he may either use the lenient a= .10 criterion with 
power = .80, or the conventional a = .05 but with power = . 70. 
Finally, as in the preceding problem, he may consider giving up one of the 
reinforcement conditions so that there are only 2 x 3 = 6 cells and the u for 
R x C is reduced to (2- 1)(3 - 1) = 2. If the choice of which condition to 
omit may be made on purely statistical grounds, the table of alternate-hypo
thetical population means presented in problem 8.9 above suggests that C3 is 
the best candidate. Note that the omission of the means for C3 will change all 
three f values. The f for R x C increases to .328 (and is slightly decreased for 
the main effects). For the revised 2 x 3 design, then, the specifications for 
R x Care: 
a = .05, u = 2, f = .328, power = .80, 
and via formulas (8.4.1) and (8.4.4), n. is found to be 16 and N = 6 x 16 = 
96. (The reader may wish to check the above as an exercise.) Thus, by re
moving the condition that makes the least contribution to the interaction, its 
f is increased (from .293 to .328), its u is decreased, and the result is that for 
a= .05 and power= .80, 96 rather than 136 cases are required. The experi
menter might well decide to follow this course. 
This and the preceding problem tell a morality tale about research design. 
The possibility of studying many issues within a single experiment, so well 
described in the standard textbooks on experimental design and the analysis 
of variance, should be accompanied by a warning that the power of the result
ing tests will be inadequate unless N is (usually unrealistically) large or the 
ESs are (also usually unrealistically) large. Recall that this principle is notre-
TABLE 8.4.11 
n PER GROUP AND TOTAL N AS A FUNCTION OF k FOR k GROUPS: 
UNDER THE CONDITIONS a= .05 AND POWER= .80 FOR f = .25 
k u n N 
2 I 64 128 
3 2 52 156 
4 3 45 180 
5 4 39 195 
6 5 35 210 
7 6 32 224 
9 8 27 243 
II lO 24 264 
13 12 22 286 
16 15 20 320 
25 24 15 375

8.5 THE USE OF THE TABLES FOR SIGNIFICANCE TESTING 403 
stricted to factorial or other complex designs; a simple one-way analysis of 
variance on k groups will, unless f is large, require relatively large N (as 
illustrated in problem 8.3). Consider the standard conditions a = .05, f = .25 
(medium ES), and desired power= .80 for a one-way design with k groups. 
Table 8.4.11 shows now the required n per group and total N ( = nk) vary 
ask increases (then values are simply read from Tables 8.4.4-8.4.6). Although 
the required sample size per group decreases as k increases, the total N in
creases with k. Although for a medium ES 150 subjects provide adequate 
power to appraise two or three treatments, that number is not sufficient for 
six or seven. The reader might find it instructive to construct and study tables 
like 8.4.11 for other values off and a. 
8.4.5 THE ANALYSIS OF CovARIANCE. As was discussed in the section 
on the use of the power tables in the analysis of covariance (8.3.5), no special 
procedural change takes place from analogous analysis of variance designs. 
What changes is the conception of the dependent variable, which becomes 
Y', a regression-adjusted or statistically controlled value [defined in formula 
(8.3.9)], whose use may result in a larger ES than the use of the unadjusted 
Y. Population means, variances, ranges, etc., now merely refer to this adjusted 
variable in place of the unadjusted variable of the analysis of variance. For 
more detail, see Section 8.3.5. See also the alternative approach to data
analytic problems of this kind by means of multiple regression/correlation 
analysis in Chapter 9. 
Thus, sample size estimation in the analysis of covariance proceeds in 
exactly the same way as in analogous analysis of variance designs. 
8.5 THE USE OF THE TABLES FOR SIGNifiCANCE TESTING 
8.5.1 INTRODUCTION. As is the case in most of the chapters in this 
handbook, provision for facilitating significance testing has been made in 
the power tables as a convenience to the reader. While power analysis is 
primarily relevant to experimental planning and has as an important para
meter the alternative-hypothetical population ES, once the research data 
are collected, attention turns to the assessment of the null hypothesis in the 
light of the data (Cohen, 1973). (See Section 1.5, and for some of the advan
tages of the corollary approach in t tests, Section 2.5.) 
Because of the discrepancy between the actual denominator df in a fac
torial or other complex design and the one-way design (Cases 0 and I) as
sumed in the construction of the tables, it does not pay to undertake the 
adjustments that would be necessary to use the tabled values of F. for sig
nificance testing in Cases 2 and 3, since F tables are widely available in 
statistical textbooks and specialized collections (e.g., Owen, 1962). Accord
ingly, we do not discuss or exemplify the use of the F. values in the power

404 8 F TESTS ON MEANS IN THE ANALYSIS OF VARIANCE AND COVARIANCE 
tables in this handbook for significance testing of fixed main effects or inter
actions (Cases 2 and 3). 
For significance testing, the function of the data of interest to us in the 
Case 0 and I applications of this chapter is the F ratio for the relevant null 
hypothesis which is found in the sample, F,. 
In each power table (8.3) for a given significance criterion a and numerator 
df, u, the second column contains Fe, the minimum F necessary for signifi
cance at the a level for that u. The Fe values vary with n, the relevant sample 
size. Significance testing proceeds by simply comparing the computed F, 
with the tabled Fe. 
8.5.2 SIGNIFICANCE TESTING IN CASE 0: k MEANS WITH EQUAL n. Find 
the power table for the significance criterion (a) and numerator df, u = k - I, 
which obtain. Enter with n, the size per sample mean, and read out Fe. If 
the computed F. equals or exceeds the tabulated Fe, the null hypothesis is 
rejected. 
IUustrative Examples 
8.16 Assume that the educational experiment described in 8.1 has been 
performed: a comparison (at a = .05) of the differential effectiveness of 
k = 4 teaching methods, for each of which there is a random sample of 
n = 20. Whatever the history of the planning of this experiment, including 
most particularly the anticipated ES (f = .280), what is now relevant is the 
F value (between groups mean square/within groups mean square) com
puted from the 4(20) = 80 achievement scores found in the completed experi
ment, F,. Assume F, is found to equal 2.316. Thus, the specifications for the 
significance test are 
a=.05, u =k -I= 3, n=20, F, = 2.316. 
To determine the significance status of the results, checking column 
Fe of Table 8.3.14 (a= .05, u = 3) for n = 20 gives Fe= 2.725. Since the 
computed F, of 2.316 is smaller than the criterion value, the results are not 
significant at a = .05, i.e., the data do not warrant the conclusion that the 
population achievement means of the four teaching methods differ. 
8.17 In example 8.2, a power analysis of an experiment in social psy
chiatry was described in which k = 3 equal samples of n = 200 each were 
subjected to different microsocial systems. Consider the experiment com
pleted and the data analyzed. In planning ihe experiment, it was found that 
for the population ES values which were posited, at a= .01, power would

8.5 THE USE OF THE TABLES FOR SIGNIFICANCE TESTING 405 
be very large. This is, however, not relevant to the significance-testing proce
dure. Assume that the F. is found to equal 4.912. What is the status of the 
null hypotheses on the three population means? The relevant specifications 
are 
a= .01, u =k-1 =2, n = 200, F.= 4.912. 
Table 8.3.2 (for a= .01 and u = 2) with row n = 200 yields Fe= 4.642. 
Since F. exceeds this value, the null hypothesis is rejected, and it is concluded 
(at a= .01) that the three population means are not all equal. Note that one 
does not conclude that the population ES of the power specifications (in 
this case there were two values, "7 2 = .05 and . 10, or f = .23 and .33) neces
sarily obtains. In fact, the sample "1/ 2 is uF./[uF. + (u + l)(n- I)]= .016 
and the best estimate of the population "f/ 2 is .013 ( =£ 2 ). See section 8.2.2 
above and Cohen (1965, pp. 101-106 and ref.). 
8.5.2 SIGNIFICANCE TESTING IN CASE I: k MEANS WITH UNEQUAL n. 
When the sample n's are not all equal, the significance testing procedure 
is as in Case 0 except that one enters the table with their arithmetic mean, 
i.e., N/k [for'mula (8.3.3)]. This will generally not yield a tabled value of n, 
but then scale is such that on the rare occasions when it is necessary, linear 
interpolation between Fe values is quite adequate. 
Dlustrative Examples 
8.18 Example 8.3 described an opinion poll on government centralism 
on a college campus in which there would be a comparison among means 
of k = 6 academic area groups of unequal size, with a total sample size of 
approximately 300. The F test is to be performed at a = .05. Assume that 
when the survey is concluded, the actual total N = 293, and F. = 2.405. 
Since N = 293, the n needed for entry is N/k = 293/6 = 48.8. What is the 
status of the null hypothesis of equal population means, for these specifi
cations, i.e., 
a=.05, u = k- 1 = 5, n = 48.8, F.= 2.405. 
In Table 8.3.16 (for a= .05, u = 5) see column Fe. There is no need for 
interpolation, since, using the conservative n of 48, Fe= 2.246, which is 
exceeded by F. = 2.405. Therefore, the null hypothesis is rejected, and it 
can be concluded that the academic area population means on the centralism 
index are not all equal. (Note again the irrelevance to conclusions about the 
null hypothesis of the alternate-hypothetical ES of the power analysis 
described in example 8.3. )

406 8 F TESTS ON MEANS IN THE ANALYSIS OF VARIANCE AND COVARIANCE 
8.19 In example 8.4, samples of varying n of psychiatric nurses from 
k = 12 hospitals were to be studied with regard to differences in mean 
scores on an attitude scale of Social Restrictiveness towards psychiatric 
patients. The total N = 326, so the average n per hospital is N/k = 27.2. 
The significance criterion is a = .05. When the data are analyzed, the F. 
of the test of H 0 : m 1 = m 2 = •.• = m 12 equals 3.467. The specifications 
for the significance test, thus, are 
a=.05, U=k-J=II, n = 27.2, F.= 3.467. 
There are no tables for u = 11. Although we can linearly interpolate 
between Fe values for u = 10 and u = 12 to find Fe for u = 11, it would 
only be necessary to do so if F. fell between these two Fe values. The Fe 
value for the smaller u (here 10) will always be larger than that of the larger 
u (here 12). Thus, if F. exceeds the Fe for u = 10, it must be significant, 
and ifF, is smaller than Fe for u = 12, it must be nonsignificant. Accordingly, 
we use Table 8.3.19 (for a = .05, u = I 0) with row n = 27, and find Fe = 1.864. 
Since F. = 3.467 is greater than this value, we conclude that the null hypothe
sis is rejected at a = .05. Again we call to the reader's attention that we do 
not conclude that the population ES used in the power analysis of example 
8.4 necessarily obtains (Cohen, 1973). That value was f = .25, hence (Table 
8.2.2) the population .,2 posited was .0588. For the sample, .,2 is .1083 and 
E2, the best estimate of the population .,2, is .0771 (Section 8.2.2).