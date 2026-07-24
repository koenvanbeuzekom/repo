---
source: "Statistical Power Analysis for the Behavioral Sciences"
author: "Jacob Cohen"
chapter: 3
title: "The Significance of a Product Moment rs"
tags: [cohen, power-analysis, statistics]
---

# Chapter 3: The Significance of a Product Moment rs

CHAPTER 3 
The Significance of a Product Moment rs 
3.1 INTRODUCTION AND USE 
Behavioral scientists generally, and particularly psychologists with sub
stantive interests in individual differences in personality, attitude, and 
ability, frequently take recourse to correlational anlysis as an investigative 
tool in both pure and applied studies. By far the most frequently used statis
tical method of expression of the relationship between two variables is 
the Pearson product-moment correlation coefficient, r. 
r is an index of linear relationship, the slope of the best-fitting straight 
line for a bivariate (X, Y) distribution where the X and Y variables have 
each been standardized to the same variability. Its limits are - 1.00 to 
+ 1.00. The purpose of this handbook precludes the use of space for a 
detailed consideration of the interpretations and assumptions of r. For this, 
the reader is referred to a general textbook, such as Cohen & Cohen (1983). 
Hays (1981), or Blalock (1972). 
When used as a purely descriptive measure of degree of linear relation
ship between two variables, no assumptions need be made with regard to 
the shape of the marginal population distribution of X and Y, nor of the 
distribution of Y for any given value of X (or vice versa), nor of equal varia
bility of Y for different values of X (homoscedasticity). However, when 
significance tests come to be employed, assumptions of normality and 
homoscedasticity are formally invoked. Despite this, it should be noted 
that, as in the case of the t test with means, moderate assumption failure 
here, particularly with large n, will not seriously affect the validity of signifi
cance tests, nor of the power estimates associated with them. 
75

76 3 THE SIGNIFICANCE OF A PRODUCT MOMENT r 5 
In this chapter we consider inference from a single correlation coefficient, 
r., obtained from a sample ofn pairs (X, Y) of observations. There is only one 
population parameter involved, namely r, the population correlation co
efficient. It is possible to test the null hypothesis that the population r equals 
any value c (discussed in Chapter 4). In most instances, however, the behav
ioral scientist is interested in whether there is any (linear) relationship 
between two variables, and this translates into the null hypothesis, H0 : 
r = 0. Thus, in common statistical parlance, a significant r. is one which 
leads to a rejection of the null hypothesis that the population r is zero. It 
is around this null hypothesis that this chapter and its tables are oriented. 
(For the test on a difference between two r's, see Chapter 4.) 
The significance test of r. may proceed by means of the t distribution, 
as follows: 
(3.1.1) 
where n is the number of (X, Y) pairs in the sample, and the appropriate 
t distribution is that for n - 2 degrees of freedom. 1 As in tests on means, 
the t criterion for rejection depends on the a (significance) level and the 
directionality of the test: 
I. If either a positive or a negative value of r. is considered (a priori) 
evidence against the null hypothesis, the test is nondirectional, i.e., two 
tailed. 
2. If the sign of r, is specified in advance, that is, if only positive (or 
only negative) correlation is deemed relevant for rejecting the null hypoth
esis, the test is directional, i.e., one tailed. 
A word about regression coefficients. When one variable of the X, Y 
pair, conventionally Y, can be looked upon as dependent upon X, one may 
speak of the regression of Y on X. The slope of the best-fitting line for pre
dicting Y from X, when each is in its original(" raw") unit of measurement, 
is called the regression coefficient, Bvx· Bvx is simply the unstandardized 
slope of Y on X and can be written simply as a function of r and the two 
standard deviations, ax and ay: 
(3.1.2) 
ay 
Bvx= r-; 
ax 
' In the power tables, minimum values of r. necessary for significance, given a and n, 
are provided in the criterion r (r.) column. This obviates the necessity in most instances 
of computing t from formula (3.1.1) and interpolating for df in t tables. See Section 3.5 
which describes this procedure in detail.

3.2 THE EFFECT SIZE: r 
thus 
(3.1.3) ux r=Bvx-. 
O'y 
77 
Bvx. being the slope of the regression line, indicates how many units 
of change in Y are produced by a unit change in X, where the units are the 
"raw" values of the respective variables. In problems where such dependencies 
can be assumed, and where the units in which X and Y are measured are 
inherently meaningful (e.g., dollars, population densities), regression coeffi
cients are often preferred to correlation coefficients. Also, regression coeffi
cients remain constant under changes in the variability of X, while correlation 
coefficients do not. 
A test of the significance of B, i.e., that it departs from zero in the popu
lation, is automatically provided from the test of r. A glance at formula 
(3.1.2) shows that B is zero if and only ifr is zero. 2 The researcher accustomed 
to regression formulations in the two-variable case where X, Y pairs are 
sampled need only translate his problem (including the effect size) into corre
lation terms and proceed. (Tests on partial regression coefficients are discussed 
in Chapter 9.) 
3.2 THE EFFECT SIZE: r 
The ES index offers no difficulty here (but see Section 11.1 ). The require
ments for an ES index include that it be a pure (dimensionless) number, one 
not dependent on the units of the measurement scale(s). The population cor
relation co-efficient, r, serves this purpose. 
Thus, a general formulation of the power estimation problem is: One 
is going to test the significance (H 0 : r = 0) of a sample r, value at the a 
significance criterion with n pairs of observations; if the population r is 
some specified value (thus, the ES), what is the power of the test (the proba
bility of rejecting the null hypothesis)? Tables 3.3 would be used to find the 
power value. 
Similarly, a general formulation of the sample size estimation problem 
is: One plans to test the significance (H 0 : r = 0) of a sampler. value at the 
a significance criterion and wishes to detect some specified population r 
(this being the ES); he then specifies the desired power (probability of 
rejecting the null hypothesis). How many pairs of observations, n, would 
be necessary? Table 3.4 would be used to find the value ofn. 
2 The reader may object that B is zero when ay is zero whatever the value of r. How
ever, when ay is zero, r is indeterminate, that is, it is not meaningful to talk of correlation 
when one of the variables does not vary.

78 3 THE SIGNIFICANCE OF A PRODUCT MOMENT r 5 
3.2.1 r AS PV AND THE SIZE OF CORRELATIONAL EFFECTS. One concept
ually useful way to approach an understanding of r is to consider r 2 (as 
already noted in Chapter 2). 3 The square of the correlation coefficient is 
the proportion of variance (PV) in either of the two variables which may be 
predicted by (or accounted for, or attributed to) the variance of the other, 
using a straight-line relationship (Cohen & Cohen, 1983). Concretely, given 
an r of .50 between IQ and course grades, r 2 = .25, so that 25% of the 
variance in course grades for the members of this population may be attributed 
to differences among them in IQ. (Of course, the attribution of causality is a 
logical or scientific issue, and not one of statistical inference, as such.) Note, 
incidentally, that the descriptive use of r2 (as that of r) is not dependent on 
assumptions of normality or homoscedasticity. 
Measures of proportion of variance are usually more immediately 
comprehensible than other indices in that, being relative amounts, they 
come closer to the behavioral scientist's verbal formulations of relative magni
tude of association. They have the additional virtue of providing a common 
basis for the expression of different measures of relationships, e.g., standar
dized difference between means (d), variation among means (correlation 
ratio), as well as r. 
The only difficulty arising from the use of PV measures lies in the fact that 
in many, perhaps most, of the areas of behavioral science, they turn out to 
be so small! For example, workers in personality-social psychology, both 
pure and applied (i.e., clinical, educational, personnel), normally encounter 
correlation coefficients above the .50-.60 range only when the correlations 
are measurement reliability coefficients. In PV terms, this effective upper 
limit implies something of the order of one-quarter or one-third of variance 
accounted for. The fact is that the state of development of much of behavioral 
science is such that not very much variance in the dependent variable is 
predictable. This is essentially merely another way of stating the obvious: 
that the behavioral sciences collectively are not as far advanced as the 
physical sciences. In the latter, we can frequently account for upwards of 
99% of dependent variable variance, for example, in classical mechanics.4 
Thus, when we consider r =.50 a large ES (see below), the implication that 
.25 of the variance accounted for is a large proportion must be understood 
relatively, not absolutely. 
3 Another possibly useful way to understand r is as a proportion of common elements 
between variables. The implicit model for this interpretation is not compelling for most be
havioral science applications (behavioral genetics may be one exception). See Ozer (1985) for a 
contrary view and "Effect Size" in Chapter II for further discussion of rand r2. 
4 This is one way to understand the reason for the fact that applied statistical analysis 
flourishes in the biological and social sciences and has only limited specialized applications 
in pure physical science.

3.2 THE EFFECT SIZE: r 79 
The question, "relative to what?" is not answerable concretely. The 
frame of reference is the writer's subjective averaging of PVs from his 
reading of the research literature in behavioral science. Since no one reads 
a stratified random probability sample of the behavioral science literature 
(whose definition alone would be no mean task), this average may be biased 
in a "soft" direction, i.e., towards personality-social psychology. sociology, 
and cultural anthropology and away from experimental and physiological 
psychology. 
The preceding serves as an introduction to operational definitions of 
"small," "medium," and "large" ES as expressed in terms ofr, offered as 
a convention. The same diffidence is felt here as in Section 2.2 (and other 
such sections in later chapters). A reader who finds that what is here defined 
as "large" is too small (or too large) to meet what his area of behavioral 
science would consider appropriate standards is urged to make more suit
able operational definitions. What are offered below are definitions for use 
when no others suggest themselves, or as conventions. 
SMALL EFFECT SIZE: r = .I 0. An r of .) 0 in a population is indeed 
small. The implied PV is r 2 = .01, and there seems little question but 
that relationships of that order in X, Y pairs in a population would 
not be perceptible on the basis of casual observation. But is it too 
small? 
It probably is not. First of all, it is comparable to the definition of a 
small ES for a mean difference (Chapter 2), which was d = .2, implying 
point biserial r = .10 (for populations of equal size). More important than 
this, however, is the writer's conviction that many relationships pursued in 
"soft" behavioral science are of this order of magnitude. Thurstone once 
said that in psychology we measure men by their shadows. As the behavioral 
scientist moves from his theoretical constructs, among which there are hypo
thetically strong relationships, to their operational realizations in measure
ment and subject manipulation, very much "noise" (measurement unrelia
bility, lack of fidelity to the construct) is likely to accompany the variables. 
(See Section 11.3 for a discussion of psychometric reliability and power anal
ysis.) This, in turn, will attenuate the correlation in the population between 
the constructs as measured. Thus, if two constructs in theory (hence perfectly 
measured) can be expected to correlate .25, and the actual measurement 
of each is correlated .63 with its respective pure construct, the observed 
correlation between the two fallible measures of the construct would 
be reduced to .25 (.63) (.63) = .10. Since the above values are not un
realistic, it follows that often (perhaps more often than we expect), we are 
indeed seeking to reject null hypotheses about r5 when r is some value 
near .10. 
We can offer no exemplification with known instances of population r's 
of the order of .10, by the very nature of the problem. In fields where

80 3 THE SIGNIFICANCE OF A PRODUCT MOMENT r 1 
correlation coefficients are used, one rarely if ever encounters low r;s on 
samples large enough to yield standard errors small enough to distinguish 
them from r's of zero. 
MEDIUM EFFECT SIZE: r = .30. When r = .30, r 2 = PV = .09, so that 
our definition of a medium effect in linear correlation implies that 9% 
of the variance of the dependent variable is attributable to the independent 
variable. It is shown later that this level of ES is comparable to that of medium 
ES in differences between two means. 
Many of the correlation coefficients encountered in behavioral science 
are of this order of magnitude, and, indeed, this degree of relationship 
would be perceptible to the naked eye of a reasonably sensitive observer. 
If we appeal to fields which use psychological tests, we find, for example, 
that Guilford and Fruchter write that "the validity coefficient (r with criteri
on) of a single test may be expected in the range from .00 to .60, with most 
indices in the lower half of that range [1978, p. 87]." 
When one considers correlations among tests of diverse abilities, average 
r's run rather higher than .30. However, for example, for adolescents, 
correlations among representative tests of creativity average to almost 
exactly .30, and creativity tests have an average r with IQ of just below .30 
(Getzels & Jackson, 1962, p. 20). In another area, scores on the two major 
variables of personality self-description, neuroticism (or trait anxiety) and 
extraversion correlate about - .30 in college students and in psychiatric 
populations (Jensen, 1965). In still another area, about 40% of the correla
tion coefficients among the nine clinical scales of the Minnesota Multiphasic 
Personality Inventory which are reported in the literature are in the .25-.35 
range. Broadly speaking, it seems justifiable to identify as a medium ES in 
correlation, a value at the midpoint of the range of correlations between 
discriminably different psychological variables. 
LARGE EFFECT SIZE: r =.50. The definition of a large correlational ES 
as r = .50 leads to r 2 = .25 of the variance of either variable being asso
ciated linearly with variance in the other. Its comparability with the defini
tion of large ES in mean differences (d = .8) will be demonstrated below. 
Here, we may simply note that it falls around the upper end of the range of 
(nonreliability) r's one encounters in those fields of behavioral science which 
use them extensively, e.g., differential, personality-social, personnel, educa
tional, clinical, and counseling psychology. Thus, Ghiselli writing in an 
applied psychology framework states "the practical upper limit of predic
tive effectiveness ... [is] ... a validity coefficient of the order of .50 [1964, 
p. 61)." Guilford's figure, as noted above, is similar. We appeal to the mental
personality-social measurement field for our criterion because of its very 
heavy use of linear correlation, both historically and contemporaneously. 
One can, of course, find higher values of r in behavioral science. Reliability

3.2 THE EFFECT SIZE: r 81 
coefficients of tests, particularly of the equivalence variety, will generally 
run much higher. Also, if effects in highly controlled "hard" psychology 
(e.g., psychophysics) are studied by means of r's, they would frequently be 
distinctly higher than .50. But they are not generally so studied. It seems 
reasonable that the frame of reference used for conventional definitions of 
correlational ES should arise from the fields which most heavily use corre
lations. 
The example which comes most readily to mind of this .50 level of corre
lation is from educational psychology, which gave birth to many of the 
concepts and technology of correlation methods in behavioral science (e.g., 
Galton, Spearman). Correlations between IQs or total scores from other 
comprehensive aptitude batteries correlate with school grades at values 
which cluster around .50. In contrast, when one looks at near-maximum 
correlation coefficients of personality measures with comparable real-life 
criteria, the values one encounters fall at the order of a medium ES, i.e., 
r= .30. 
Thus, when a investigator anticipates a degree of correlation between 
two different variables "about as high as they come," this would by our 
definition be a large effect, r = .50. 
3.2.2 COMPARABILITY OF ES FOR r WITH d. It is patently desirable that 
effect sizes given a qualitative label, e.g., "medium," when studied by means 
of one design or parameter, be comparable to effects given the same label 
when studied by another. An attempt has been made for the opera
tionally defined small, medium, and large ES to be comparable across the 
different ES parameters necessitated by the variety of tests discussed in this 
book. 
Strict comparability, defined in exact mathematical terms, poses numerous 
difficulties. First, several alternative definitions are possible. Consider PV, 
which seems a likely candidate. When a variable is measured on an ordered 
equal-interval scale, so that the variance concept is meaningful, we can express 
ES in terms of proportion of variance, as was done above and in Chapter 2. 
But when the dependent variable is a nominal scale, we can no longer define 
variance and PV but would need to move to its generalization, multi variance 
or generalized variance, and enter the world of set correlation. (We do, in 
fact, do so in Chapter 10, but the going is rough.) Or, we would need to 
invoke from information theory the even more general (and much less less 
familiar) concept of amount of information or uncertainty. If we decide 
to forego nominal scale comparability and try to use PV as a "strictly" com
parable base for ES for interval scales, we encounter two further difficulties. 
One is that we would need to specify alternate models which would lead to 
varying PV's. For example, in Section 2.2 we defined the populations as dis
tinct "points" and therefore, the relevant r as the point biserial r (rp). So con
ceived, PV = r P 2• But if our model is changed so that the populations are ad-

82 3 THE SIGNIFICANCE OF A PRODUCT MOMENT r • 
jacent along a scale so that when combined they define a normal distribution 
(e.g., an adult male population defined by a median cut into "tall" and 
"short" men), the correlation with height of some dependent variable would 
be given by the biserial r(rb) (Cohen & Cohen, 1983, pp. 66-67), so that PV 
= rb 2• But since rb is greater than r P' their squares and hence their PV s would 
differ. Thus, the "same" difference between means would, depending on the 
nature of the model assumption, lead to different proportions of variance. 
A further problem would arise in that, having somehow defined strictly 
comparable ES in PV terms, when the latter were then translated into more 
familiar measures, awkward values which are not convenient multiples would 
result. Thus, if a medium PV were defined as .I 0, this would lead to d = .667 
(under the conditions defined in Section 2.2) and r = .316. 
We are prepared to be content with less formal bases for comparability 
than purely mathematical ones, utilizing the "state of the science" in relevant 
areas of behavioral science, as we have done above. But we wish to be guided 
in our operational definitions by quantitative considerations, here specifically 
correlational comparability. 
In Section 2.2, the d criteria for small, medium, and large ES were stated 
and translated into point biserial r ( r p) and r /. The use of r P assumes that 
population membership (X) is two-valued and "point" in character. The t test 
for r, which concerns us in this chapter, presumes normal distributions on 
both X andY. Comparability in PV would demand that the biserial r (rb), 
for which a normal distribution is assumed to underlie the X dichotomy, 
should be the basis of comparison. With populations of equal size (i.e., 
forming the dichotomy at the median), 
(3.2.1) 
Thus, if we translate the d criteria to r P (Table 2.2.1) and then, by means 
of formula (3.2.1) to rb, and compare the latter with the ES criteria set 
forth above for r, we find the following: 
ES d rp x 1.253 = rb r 
Small .20 .100 .125 .10 
Medium .so .243 .304 .30 
Large .80 .371 .465 .so 
Comparing the rb equivalent to the r criteria of the present chapter, 
we find what are judged to be reasonably close values for small and large ES 
and almost exact equality at the very important medium ES level. Thus, the 
terms "small," "medium," and "large" mean about the same thing in

3.3 POWER TABLES 83 
correlation terms as we go from consideration of mean differences to con
sideration of r's. 
3.3 POWER TABLES 
The tables in this section yield power values when, in addition to the 
significance criterion and ES = r, the sample size is specified. Thus, these 
power tables will find their greatest use in determining the power of a test 
of the significance of a sample r., after the data are gathered and the test 
is made. They can also be used in experimental planning by varying n, or 
ES ( = r), or a to determine the consequence which such alternatives have 
on power. 
Specifically, the power tables yield power values for the t test of H0 : 
r = 0, i.e., for the test of the significance of a product moment r., determined 
on a sample of n pairs of observations X, Y at the a significance criterion. 
The tables give values for a, r, and n: 
1. Significance Criterion, a. Tables are provided for the following val
ues of a: a1 = .01, a1 = .05, a1 = .10; a2 = .01, a2 = .05, a2 = .10, the 
subscripts referring to one- and two-tailed tests. Since power at a1 is to an 
adequate approximation equal to power at a2 = 2a 1 for power greater than 
.10, one can determine power at a2 = .02 (from the a1 = .01 table), a2 = .20 
(from a1 = .10), a1 = .005 (from a2 = .01), and a1 = .025 (from a2 = .05). 
2. Effect Size, ES. The ES index here is simply r, the population product
moment correlation coefficient. In directional (one-tailed) tests (a 1), r is 
understood as either positive or negative, depending on the direction posited 
in the alternate hypotheses, e.g., H 1 : r = - .30. In nondirectional (two
tailed) tests, r is understood as absolute, e.g., "given a level of population 
r = .30, whether positive or negative .... " 
Provision is made for r = .10 (.10) .90. Conventional definitions of ES 
have been offered above, as follows: 
small: r = .10, 
medium: r = .30, 
large: r =.50. 
3. Sample Size, n. This is the number of pairs of observations X, Y 
in the sample. Provision is made for n = 8 (1) 40 (2) 60 (4) 100 (20) 200 (50) 
500 (I 00) 1000. 
The values in the body of the table are the power of the test times 100, 
i.e., the percentage of tests carried out under the given conditions which 
will result in the rejection of the null hypothesis, H 0 : r = 0. The values are 
rounded to the nearest unit and are accurate to within ± I as tabled (i.e., 
to within .01).

84 3 THE SIGNIFICANCE OF A PRODUCT MOMENT r 1 
Table 3.3.1 
Power oft test of r = 0 at a1 = .01 
,. 
n ,.c .10 .20 .30 .Ito .so .60 .70 .80 .90 
8 789 02 03 OS o8 13 22 37 6o 88 
9 750 02 03 06 10 16 27 ..,. 69 93 
10 715 02 03 06 II 19 32 52 76 96 
II 68S 02 04 07 13 22 37 S8 82 98 
12 6S8 02 04 o8 lit 25 lt2 6lt 86 99 
13 6)1t 02 OS 09 16 28 lt6 69 90 99 
14 612 02 OS 10 18 31 Sl 71t 92 * 
1S 592 02 OS 10 20 31t ss 78 9lt 
16 574 02 06 II 22 38 59 81 96 17 sse 03 06 12 23 ... 63 84 97 18 S43 03 06 13 25 43 66 86 98 
19 529 03 06 ... 27 46 69 89 98 
20 516 03 07 15 29 49 72 91 99 
21 503 03 07 16 31 52 75 92 99 
22 492 03 07 17 32 54 77 94 99 23 482 03 08 18 31t 56 79 95 * 21t lt72 03 o8 18 36 59 81 95 
25 lt62 03 o8 19 37 61 83 96 
26 ltS3 03 09 20 39 63 85 97 
27 lt4S 03 09 21 ... 6S 87 98 28 437 03 09 22 lt3 67 88 98 29 lt30 03 10 23 ..,. 69 89 98 
30 lt23 03 10 21t lt6 71 91 99 
31 lt16 04 II 25 lt7 73 92 99 32 lt09 04 II 26 lt9 75 93 99 
33 ItO) 04 11 27 51 76 93 99 
)It 397 04 12 28 52 78 9lt 99 
35 392 04 12 29 Sit 79 95 * 36 386 04 12 30 ss 80 95 
37 381 04 13 30 S6 82 96 38 376 04 13 31 sa 83 96 
39 371 04 13 32 59 84 97 
Ito 367 04 ,,. 33 61 8S 97 lt2 358 04 IS 35 63 87 98 ..,. 350 OS IS 37 66 89 98 lt6 31t2 OS 16 39 68 90 99 lt8 335 OS 17 ,., 70 92 99

3.3 POWER TABLES 85 
Table 3.3.1 (continued) 
r 
n r .10 .20 .30 c .Ito .so .60 .70 .so .90 
so 328 OS 18 42 72 93 99 * * * S2 322 OS 18 ...,. 74 94 99 
54 316 OS 19 46 76 9S * S6 310 06 20 48 78 96 
sa 30S 06 21 49 80 96 
60 300 06 21 S1 81 97 
64 290 06 23 S4 81+ 98 
68 282 06 2S S7 87 98 
72 274 07 26 60 89 99 
76 266 07 28 63 90 99 
80 260 07 29 66 92 99 
81+ 2S3 o8 31 68 93 * 88 248 08 33 70 94 
92 242 o8 34 73 9S 
96 237 09 36 7S 96 
100 232 09 37 76 97 120 212 11 4S as 99 
140 196 12 S2 90 * 160 181+ 14 S9 94 
180 173 16 6S 96 
200 164 18 70 98 2SO 147 23 81 99 
300 134 28 88 * 3SO 124 32 93 400 116 37 96 
4SO 110 42 98 
soo 104 46 99 
600 09S ss * 700 088 63 
800 082 69 
900 078 7S 1000 074 80 
* Power values below thfs point are greater than .99S.

86 3 THE SIGNIFICANCE OF A PRODUCT MOMENT r 8 
Table3.3.2 
Power oft test of r = 0 at a1 = .05 
r 
n r c .10 .20 .30 .40 .so .60 .70 .eo .90 
8 621 08 12 18 26 37 52 68 8.5 97 
9 582 o8 13 20 29 42 57 74 90 99 
10 549 08 14 22 32 46 62 79 93 99 
11 521 09 15 23 35 so 67 83 95 * 12 497 09 15 25 38 54 71 87 97 
13 476 09 16 26 40 .57 74 89 98 
14 458 10 17 28 43 60 78 91 98 
1.5 441 10 18 30 45 63 81 93 99 
16 lt26 10 19 31 48 66 83 95 99 
17 412 10 19 33 so 69 es 96 * 18 400 11 20 34 52 71 87 97 
19 389 11 21 36 54 73 89 97 
20 378 11 22 37 56 75 90 98 
21 369 11 22 39 58 77 92 98 
22 360 11 23 40 60 79 93 99 
23 3S2 12 24 41 62 81 94 99 
24 344 1"2 24 42 64 83 95 99 
25 337 12 25 44 65 84 95 99 
26 330 12 26 ItS 67 as 97 * 27 323 13 26 46 68 86 96 
28 317 13 27 47 70 88 97 
29 311 13 28 49 71 89 97 
30 306 13 28 so 72 90 98 
31 301 13 29 51 74 90 98 
32 296 14 30 52 75 91 98 
33 291 14 30 53 76 92 99 
34 287 14 31 54 77 93 99 
3.5 283 14 32 ss 78 93 99 
)6 279 14 32 56 79 94 99 
37 275 15 33 57 80 9.5 99 
38 271 15 33 sa 81 95 99 
39 267 1.5 34 59 82 95 * 
ItO 264 15 35 60 83 96 
42 2.57 16 36 62 85 97 
44 251 16 37 64 86 97 
46 246 16 38 66 88 98 
ItS 240 17 39 67 89 98

3.3 POWER TABLES 87 
Table 3.3.2 (continued) 
r 
n r c .10 .20 .30 .Ito .so .60 .70 .eo .90 
so 23S 17 lt1 69 90 98 * * * * S2 231 17 lt2 71 91 99 
Sit 226 1a lt3 72 92 99 
S6 222 1a .... 73 93 99 
sa 21a 19 ItS 7S 9lt 99 
60 211t 19 lt6 76 9lt 99 
6lt 207 20 4a 79 9S * 6a 201 20 so a1 96 
72 19S 21 S2 a3 97 
76 190 22 Sit as 98 
ao 1as 22 S6 a6 98 
8lt lal 23 sa aa 99 
88 176 24 59 a9 99 
92 173 24 61 90 99 
96 169 2S 63 91 99 
100 16S 26 6lt 92 99 
120 151 29 71 96 * 140 140 32 77 98 
160 130 3S a2 99 
1ao 123 3a a6 99 
200 117 41 a9 * 250 10ft 47 94 300 09S 54 97 
350 088 59 98 ltoo 082 6lt 99 
It SO 07a 68 * 
soo 074 72 
600 067 79 700 062 84 
800 058 88 
900 oss 91 1000 052 94 
* Power values below thfs pofnt are greater than .995.

88 3 THE SIGNIFICANCE OF A PRODUCT MOMENT r 1 
Table 3.3.3 
Power oft test of r = 0 at a1 = .10 
,. 
n ,.c .10 .20 .30 .40 .so .60 .70 .80 .90 
8 507 IS 22 30 41 53 67 81 92 99 
9 472 IS 23 32 44 58 72 85 95 99 
10 443 16 24 34 47 61 76 88 97 * 11 419 16 25 36 so 65 79 91 98 
12 398 17 26 38 53 68 83 93 99 
13 380 17 27 40 55 71 as 95 99 
14 365 17 28 42 58 74 87 96 99 
IS 351 18 29 44 60 76 89 97 * 16 338 18 30 45 62 79 90 98 
17 327 19 31 47 64 81 92 98 
18 317 19 32 49 66 82 93 98 
19 3o8 19 33 so 68 84 94 99 
20 299 20 34 52 70 86 95 99 
21 291 20 35 53 72 87 96 99 
22 284 20 36 54 73 88 97 99 
23 277 21 36 56 75 89 97 * 21t 271 21 37 S7 76 90 98 
25 265 21 38 58 78 91 98 
26 260 22 39 59 79 92 98 
27 255 22 40 61 eo 93 99 
28 250 22 40 62 81 94 99 
29 245 23 41 63 82 94 99 
30 241 23 42 64 83 95 99 
31 237 23 43 65 84 95 99 
32 233 23 43 66 as 96 99 
33 229 24 44 67 86 96 99 
34 225 24 45 68 87 97 * 
35 222 24 4S 69 88 97 
36 219 24 46 70 88 97 
37 216 25 47 71 89 98 
38 213 25 48 72 90 98 
39 210 2S 48 73 90 98 
40 207 2S 49 74 91 98 
42 202 26 so 7S 92 99 
44 197 26 S1 77 93 99 
46 192 27 S3 78 94 99 
48 188 27 S4 79 94 99

3.3 POWER TABLES 89 
Table 3.3.3 (continued) 
r 
n rc .10 .20 .30 .40 .so .60 .70 .so .90 
so 184 28 ss 81 95 99 * * * * 52 181 28 56 82 96 * 54 177 29 57 83 96 
56 174 29 sa 84 97 
58 171 30 59 as 97 
60 168 30 60 86 97 
64 162 31 62 88 98 
68 157 32 64 89 98 
72 153 33 66 90 99 
76 149 34 68 92 99 
80 14S 35 70 93 99 
84 141 36 71 94 * 88 138 36 73 95 
92 135 37 74 95 
96 132 38 75 96 
100 129 39 76 96 
120 118 42 82 98 
140 109 46 86 99 
160 102 49 90 * 180 096 52 92 
200 091 ss 94 
2SO o81 62 97 
300 074 67 99 
350 069 72 99 400 064 76 * 450 061 80 
soo 057 83 
600 052 88 
700 048 91 
800 045 94 
900 043 96 1000 041 97 
* Power velues below thfs pofnt ere greeter then .995.

90 3 THE SIGNIFICANCE OF A PRODUCT MOMENT r 1 
Table3.3.4 
Power of t test of r = 0 at a1 = .01 
r 
n r • 10 .20 .30 c .40 .so .60 .70 .so .90 
8 834 01 02 OJ OS 08 14 26 47 80 
9 798 01 02 OJ 06 10 18 J2 S6 88 
10 76S 01 02 04 07 12 22 Ito 6S 93 
11 735 01 02 04 08 IS 27 46 73 96 
12 708 01 02 OS 09 17 Jl S2 79 97 
13 684 01 OJ OS 10 20 JS ss 84 99 
1ft 661 01 OJ 06 12 22 Ito 64 87 99 
IS 641 01 OJ 06 13 25 .... 68 90 * 16 62J 01 OJ 07 14 28 ItS 73 9J 
17 606 01 03 o8 16 JO 52 77 9S 
18 S90 01 04 o8 17 33 S6 80 96 
19 S7S 02 04 09 19 J6 59 8J 97 
20 S61 02 04 09 20 38 62 as 98 
21 549 02 04 10 21 41 66 88 98 
22 SJ7 02 04 11 2J 4J 68 90 99 
2J S26 02 04 12 2S lt6 71 91 99 
24 SIS 02 OS 12 26 49 7ft 9J 99 
25 sos 02 OS 13 28 Sl 76 9ft * 26 496 02 OS 14 JO SJ 78 95 
27 487 02 06 14 Jl ss 80 96 
28 479 02 06 IS J3 57 82 96 
29 471 02 06 16 J4 60 84 97 
JO 46J 02 06 17 36 62 ss 98 
31 4S6 02 07 17 37 64 87 98 
32 449 02 07 18 39 66 88 98 
33 442 02 07 19 40 67 89 99 
34 436 02 07 20 42 69 90 99 
35 430 02 08 20 43 71 91 99 
36 424 02 08 21 4S 72 92 99 
37 417 02 08 22 47 74 93 99 
38 413 02 08 23 48 76 9ft * 39 408 02 09 24 49 77 95 
Ito 403 02 09 2S so 78 95 
42 393 OJ 09 26 53 81 96 
44 J84 03 10 28 S6 83 97 46 376 03 11 29 S8 8S 98 
48 368 03 11 J1 61 87 98

3.3 POWER TABLES 91 
Table 3.3.4 (continued) 
r 
n r c • 10 .20 .30 .40 .so .60 .70 .80 .90 
50 361 03 12 33 63 89 99 * * * 52 354 0) 12 34 66 90 99 
54 348 03 13 36 68 91 99 
56 341 03 14 38 70 93 99 
58 336 03 14 39 72 94 * 
60 330 03 15 41 74 94 
64 320 04 16 44 77 96 
68 310 04 17 47 80 97 
72 302 04 19 so 83 98 
76 294 04 20 53 85 98 
80 286 04 21 56 87 99 
84 280 05 23 59 89 99 
88 273 OS 24 61 91 99 
92 267 05 25 64 92 * 96 262 05 27 66 94 
100 256 06 29 69 95 
120 234 07 35 78 98 
140 217 o8 42 85 99 
160 203 09 49 90 * 180 192 11 55 94 
200 182 12 61 96 
250 163 16 73 99 
300 149 20 82 * 350 138 24 89 
400 129 28 93 
450 121 32 96 
500 115 37 97 600 105 45 99 
700 097 53 * 800 091 60 
900 086 67 
1000 081 72 
* Power values below thfs pofnt are gr~ater than .995.

92 3 THE SIGNIFICANCE OF A PRODUCT MOMENT r 1 
Table 3.3.5 
Power oft test of r = 0 at a2 = .05 
r 
n r ·' 0 .20 .30 .~o .so .60 .70 .so .90 c 
8 707 06 07 11 16 2S 37 s~ 75 94 
9 666 06 08 12 19 29 ~3 62 82 97 
10 632 06 08 13 21 33 ~9 68 87 98 
11 602 06 09 I~ 23 36 s~ 73 91 99 
12 576 06 09 16 26 ~0 sa 7a 93 99 
13 S53 06 10 17 2a 
" 
63 a2 95 * 1~ S32 06 10 18 30 47 66 as 96 
IS 51~ 06 11 19 32 so 70 88 98 
16 497 07 11 21 3S S3 73 90 98 
17 ~82 07 12 22 37 S6 76 92 99 
18 ~68 07 12 23 39 59 79 94 99 
19 ~56 07 13 2~ 41 62 81 95 99 
20 ~ 07 1~ 25 ~3 64 83 96 * 21 433 07 14 27 4S 66 as 96 
22 ~23 07 IS 28 ~7 69 87 97 
23 413 07 IS 29 49 71 89 98 
2~ 401t .07 16 30 51 73 90 98 
2S 396 08 16 31 53 75 91 99 
26 388 08 17 33 54 76 92 99 
27 381 08 17 ~ 56 78 93 99 
28 374 08 18 35 58 80 94 99 
29 367 08 18 36 59 81 95 99 
30 361 08 19 37 61 83 95 * 31 3SS 08 19 38 62 84 96 
32 ~9 08 20 39 64 as 97 
33 3" 09 20 ~0 65 86 97 
34 339 09 21 42 67 a7 97 
3S 334 09 21 43 68 88 98 
36 329 09 22 
" 
69 89 98 
37 325 09 22 4S 70 90 98 
38 320 09 23 46 72 91 99 
39 316 09 23 47 73 91 99 
40 312 09 24 48 74 92 99 
42 30it 10 25 50 76 93 99 
44 297 10 26 S2 78 94 99 
46 291 10 27 S4 80 9S * 48 2as 10 28 55 82 96

3.3 POWER TABLES 93 
Table 3.3.5 (continued) 
r 
n r c .10 .20 .30 .40 .so .60 .70 .so .90 
so 279 11 29 57 83 97 * * * * 52 273 11 30 59 85 97 
54 268 11 31 61 86 98 
56 263 11 32 62 87 98 
58 259 12 33 64 89 98 
60 2S't 12 34 65 90 99 
64 246 12 36 68 91 99 
68 239 13 38 71 93 99 
72 232 13 39 73 94 * 76 226 14 41 76 95 
80 220 14 43 78 96 
8ft 215 15 45 80 97 
88 210 15 47 82 98 
92 205 16 48 83 98 
96 201 16 so 85 98 
100 197 17 52 86 99 
120 179 19 59 92 * litO 166 22 66 95 
160 155 24 72 97 
180 146 27 77 98 
200 139 29 81 99 
250 121t 35 89 * 300 113 lt1 9ft 
350 105 lt6 97 ltoo 098 52 98 
It SO 092 56 99 
500 088 61 99 
600 080 69 * 700 071t 76 
800 069 81 
900 065 85 
1000 062 89 
* Power values below thfs pofnt are greater then .995.

94 3 THE SIGNIFICANCE OF A PRODUCT MOMENT r • 
Table3.3.6 
Power of ttest of r" 0 at a2 = .10 
r 
n rc .10 .20 .30 .Ito .so .60 .70 .80 .90 
a 621 11 14 19 27 3a 52 68 as 97 
9 sa2 11 15 21 30 42 S7 74 90 99 
10 549 11 15 22 33 46 62 79 93 99 
11 521 12 16 24 3S so 67 a3 95 * 12 497 12 17 25 3a Sit 71 a7 97 
13 476 12 17 27 40 57 74 89 98 
14 4S8 12 18 28 43 60 78 91 98 
15 .... , 12 19 30 45 63 81 93 99 
16 lt26 12 19 31 48 66 83 95 99 
17 412 13 20 33 so 69 as 96 * 1a 400 13 21 34 sz 71 a7 97 19 3a9 13 22 36 S4 73 89 97 
20 378 13 22 37 S6 75 90 98 
21 369 13 23 39 sa 77 92 98 22 360 13 2ft ItO 60 79 93 99 
23 352 14 24 41 62 a1 9ft 99 
2ft , .... 14 2S 42 6ft 83 95 99 
zs 337 14 26 .... 65 84 95 99 
26 330 14 26 45 67 85 96 * 27 323 14 27 46 68 86 96 
28 317 11t 27 47 70 88 97 29 311 15 28 .. , 71 89 97 
30 306 1S 29 so 72 90 98 
31 301 15 29 51 71t 90 98 
32 296 15 30 sz 7S 91 98 
33 291 1S 31 53 76 92 99 
3ft 287 1S 31 Sit 77 93 99 
35 283 16 32 55 7a 93 99 
36 279 16 32 S6 79 9ft 99 
37 275 16 33 S7 ao 9S 99 
3a 271 16 34 sa 81 9S 99 
39 267 16 34 59 82 95 * 
ItO 26ft 16 3S 60 a3 96 lt2 257 17 36 62 as 97 .... 251 17 37 6ft 86 97 
lt6 246 17 38 66 88 98 ItS 240 18 39 67 89 98

3.3 POWER TABLES 95 
Table 3.3.6 (continued) 
r 
n r • to .20 .30 c .40 .so .60 .70 .so .90 
50 235 t8 4t 69 90 98 * * * * 52 231 t8 42 71 9t 99 
54 226 t9 43 72 92 99 
56 222 t9 44 73 93 99 
S8 2t8 t9 4S 7S 94 99 
60 2t4 20 46 76 94 99 
64 207 20 48 79 95 * 68 201 2t 50 8t 96 
72 t9S 22 52 83 97 
76 t90 22 54 85 98 
80 t8S 23 S6 86 98 
84 t 81 24 S8 88 99 
88 176 24 59 89 99 
92 173 25 61 90 99 
96 t69 26 63 91 99 
tOO 165 27 64 92 99 
120 1St 29 71 96 * 140 140 32 77 98 
t60 130 3S 82 99 
180 123 38 86 99 
200 117 41 89 * 250 104 47 94 
300 095 54 97 
350 088 59 98 
400 o82 64 99 4SO 078 68 * 
500 074 72 
600 067 79 
700 062 84 
800 osa 88 
900 oss 91 
1000 052 94 
* Power values below thfs pofnt are greater than .995.

96 3 THE SIGNIFICANCE OF A PRODUCT MOMENT r 1 
illustrative Examples 
3.1 A personality psychologist has performed an experiment in which 
he obtained paired meas.ures on a sample of 50 subjects. One of these variables 
is a questionnaire score on extraversion, the other a neurophysiological 
measure which his theory posits should relate to the former. His hypothesis 
is formulated as nondirectional and he selects a 2 = .05 as his significance cri
terion. Although his theory dictates a strong relationship, unreliability and 
lack of high construct validity of his measures (e.g., social desirability 
variance in his questionnaire measure) lead him to expect only a medium ES, 
hence he posits r = .30 (PV = r 2 = .09). What is the power of the test of 
the significance of r, he performs? His specifications are 
a2 = .05, r= .30, n=50. 
In Table 3.3.5 (for a2 = .05), column r = .30, row n =50, power= .57. 
Thus, a significance test with 50 subjects at an a2 = .05 criterion has not much 
more than a 50-50 chance of rejecting the null hypothesis when the popula
tion r = .30. 
It may be argued that a theory which leads to so nonobvious a prediction 
as the correlation of measured electrical events in the nervous system with 
responses to complex social and intrapersonal questionnaire items combined 
in a certain specific way, should cit least predict the direction of the association. 
Indeed it does-it predicts a p1sitive correlation. If the investigator would 
have been prepared to renounce all interest in discovering an unanticipated 
negative correlation (if such, despite his theory, should be the case), he 
would have formulated his null and alternate hypothesis directionally (H 0 : 
r ~ 0, H 1 : r = + .30) and, leaving his other conditions unchanged, may have 
instead used a one-tailed significance criterion, thus: 
a 1 =.05, r=.30, n=50. 
In Table 3.3.2 for a 1 = .05 (instead of Table 3.3.5 for a 2 = .05), column 
r = .30, row n = 50, power = .69. The use of a directional instead of a non
directional test under these conditions (of a, r, and n) would result in his 
chance of rejecting the null hypothesis being improved from .57 to .69. 
Note that the formulation of this illustration is not intended to suggest any 
manipulation of the directionality of the test after the data are gathered. 
This is properly formulated in advance and maintained. However, these 
tables may be used in experimental planning for seeking an optimum strategy. 
This could include the decision as to whether to state the hypothesis direc
tionally or nondirectionally and would lead to such comparisons as the above. 
If we take this to be the case in the above example, the psychologist would 
then need to decide whether, under the given conditions, the gain in power

3.3 POWER TABLES 97 
from .57 to .69 is worth forgoing the possibility of concluding that r is 
negative. This decision will be made, of course, on substantive and not 
statistical grounds. 
3.2 An educational psychologist is consulted by the dean responsible 
for admission at a small college with regard to the desirability of supple
menting their criterion for admission by using a personality questionnaire. 
The plan is to administer the test to entering freshmen and determine whether 
scores on this test (X) correlate with freshman year grade point average (Y). 
Following discussion it is determined that it can be assumed that for enter
ing freshmen, X is not correlated with the selection criterion, so that its 
correlation with Y, if any, represents incremental validity beyond present 
selection practices. The decision is made that if r = . 10, then it is worth 
adding to the selection procedure. Each annual freshmen class numbers 
about 500. The educational psychologist first seeks to determine power under 
these conditions if the decision to proceed is made at the a 2 = .01 and a2 = .05 
criteria. Her specifications are 
a 2 = .01, r = .10, n = 500, 
a 2 = .05, r = .10, n = 500. 
In Table 3.3.4 for a2 = .01, with column r = .10 and row n = 500, power= 
.37. Then in Table 3.3.5 (for a2 = .05) for the same column and row, 
power= .61. 
The educational psychologist finds herself dissatisfied with these results, 
since, even with the 8 2 = .05 risk, she has only a three in five chance of de
tecting r = .10. She checks the consequence of 8 2 = .10 (Table 3.3.6) for 
these conditions and finds power = .72, the same as for 8 1 = .10 (Table 
3.3.2). Thus, even if she were to use an 8 2 = .10 criterion (which she and the 
dean judge to be too large a risk in this situation), or an 8 1 = .05 criterion 
(which would mean eliminating the possibility of a valid conclusion that r is 
of sign opposite from the one anticipated), she would have power of not 
quite three in four. Since even liberalizing conditions which are unacceptable 
in the situation yield power values not as high as desired, she turns to other 
possibilities. 
The psychologist considers an experimental plan which involves combin
ing the data for two successive years, so that n will equal about 1000. The 
conditions now are 
a2 = .01, 
a2 = .05, 
r= .10, 
r=.IO, 
n = 1000, 
n = 1000. 
She uses Table 3.3.4 (for 8 2 = .01), with column r = .10 and row n = 
1000, and finds power = .72. Then, she considers Table 3.3.5 (for 8 2 = .05) 
and finds power = 89. She suggests to the dean that if two successive years'

98 3 THE SIGNIFICANCE OF A PRODUCT MOMENT r 1 
admissions can be used (resulting in an additional year's delay) and that if 
the alpha risk of a2 = .05 is acceptably small, that a population r = .10 
can be detected with probability of almost nine in ten. The dean might well 
find this procedure acceptable. 
It may be noted that if X has a higher correlation with Y in the popu
lation, say r = .20, the various conditions posited above yield power values 
as follows: 
n=500 
(Table 3.3.4) &z = .01 .97 
(Table 3.3.5) &z =.OS .99 
(Table 3.3.6) a1 = .10 (a 1 = .05) >.995 
n= 1000 
>.995 
>.995 
>.995 
It is obvious that if r is as large as .20, it hardly matters what alpha 
criterion is chosen, and, moreover, it would certainly not pay to delay an 
additional year to bring n from 500 to 1000. This illustrates how crucial the 
ES decision may be in experimental planning. 
3.3 An industrial psychologist is asked to perform an investigation of 
the relationship between weekly wages (which vary as a function of training 
and experience) and work output for a given job. The client's purpose is 
to decide on wage and qualification policy in a new venture. The economics 
of the situation are such that if an additional dollar a week in wage (X) 
is accompanied by as much as an additional 4 units (Y) of work output, it 
would be advantageous to hire the best qualified workers who will require the 
maximum salary. The ES is thus formulated in terms of a regression coeffi
cient Bvx = 4. The industrial psychologist can obtain appropriate data on 
n = 120 workers and plans to perform a one-tailed test at the .01 level. The 
one-tailed test is justified on the grounds that the situation does not require 
distinguishing between a zero and a negative relationship in the null hypoth
esis-either will lead to the same decision (see Section 1.2 and Cohen, 
1965, pp. 106-111, and ref.). 
Since the ES is a regression coefficient, in order to use Tables 3.3 and 3.4.1, 
it must be converted into r. For this, values or estimates of the relevant 
population standard deviations of X and Y are needed. Assume these 
values are available, and are ux = 8 and uy = 80. Thus, from formula (3.1.3), 
ux 8 r=Bvx- =(4)- = .40. 
Uy 80 
Thus, the specifications are 
a1 = .01, r=.40, n = 120.

3.4 SAMPLE SIZE TABLES 
In Table 3.3.1 (for a1 = .01), with column r = .40 and row n = 120, 
power= .99. Thus, if the relationship in the population is such that a dollar 
increase in weekly pay is associated with an increase of 4 work units (which, 
given uy and ux, implies r = .40), then, with n = 120, the probability that 
he will reject the null hypothesis at the a 1 = .01 criterion is .99. Note that 
these conditions happen to yield equality of alpha and beta risks at .01, a 
result which can, of course, be directly sought. For this, the sample size 
Tables (3.4. I) are somewhat more convenient. 
3.4 SAMPLE SIZE TABLES 
The tables in this section list values for the significance criterion, the 
r ( = ES) to be detected, and the desired power. The number of paired observa
tions (X, Y) required in the sample, n, is then completely determined. These 
tables are designed primarily for use in the planning of experiments, during 
which the decision on sample size is made. As already noted (Section 2.4), 
a rational decision on sample size requires, after the significance criterion 
and ES are formulated, attention to the question: How much power (or 
how little Type II error risk) is desired? 
The use of these tables is subject to the same assumptions of normality 
and homoscedasticity as those applying to the power tables in the previous 
section (see Section 3.1 ). Tables give values for a, r, and desired power: 
1. Significance Criterion, a. The same values of a are provided as for 
the power tables. Five tables are provided, one for each of the following 
nonparenthetic a levels: a1 = .01 (a2 = .02), a 1 = .05 (a2 = .10), a1 = .10 
(a2 = .20), a2 = .01 (a1 = .005), and a2 = .05 (a1 = .025). 
2. Effect Size, ES. The population r serves as ES. For problems in 
which the effeet size is expressed as a regression coefficient, it is converted to 
r by means of formula (3.1.3). The same provision for r is made as in the 
power tables: .10 (.10) .90. For r values other than the nine provided, the 
following formula, rounding to the nearest integer, provides an excellent 
approximation 5 : 
(3.4.1) (.100)2 
n = n. 10 --;- + 2, 
where n.10 is the necessary sample size for the given a and desired power 
at r = .10 (obtained from the table), and z is the Fisher z transformation for 
sA check on formula (3.4.1) was made by applying it to the 96 values for a 1 = .005, 
.025, .050, and .010, r = .20 (.10) .90 at power levels .50, .80, and .99. The mean discrepancy 
from the rounded values of Tables 3.4 was +.01, with a standard deviation of .46. No 
discrepancy exceeded I. I. Since rounding error alone would result in a standard deviation 
of discrepancies of .29, the approximation is more than adequate.

100 3 THE SIGNIFICANCE OF A PRODUCT MOMENT r 5 
the nontabled r value. The constant .I 00 is the value of the z transformation 
when r = . 10. Discussion of the Fisher z transformation is found in many 
statistics textbooks (e.g., Hays, 1981). The next chapter contains an r to z 
transformation table (4.2.2). 
3. Desired Power. As in Chapter 2, provision is made for desired power 
values of .25, .50, .60, J, .70 (.05), .95, .99. For discussion of the basis for 
selecting these values, the provision for equalizing a and b risks, and the 
rationale of a proposed convention of desired power of .80, see Section 2.4. 
Summarizing the use of then tables which follow, the investigator finds 
(a) the table for the significance criterion (a) he is using, and locates (b) the 
population r along die horizontal stub and (c) the desired power along the 
vertical stub. n, the necessary sample size to detect r at the a significance 
criterion with the desired power, is then determined. If the r value in his 
specifications is not provided in the tables, he (a) finds the table for the 
significance criterion he is using, and (b) enters it in column r = .I 0 and row for 
desired power, and reads out n. 10 • He then finds in Table 4.2.2 of the next 
chapter the Fisher z value for his r, and enters it and n. 10 in formula (3.4.1) 
to compute n. 
It should be noted that these tables are not valid under conditions of 
range restriciton such as may occur in personnel selection. See Schmidt, 
Hunter, and Urry (1976), Raju, Edwards, and LoVerde (1985), Alexander, 
Carson, Alliger, and Barrett (1985), and their references. 
Illustrative Examples 
3.4 Reconsider the conditions of example 3.1, in which a personality 
psychologist is concerned with the relationship between a neurophysiological 
measure and a questionnaire score on extraversion. As originally described, 
he wishes to detect an ES of r = .30 at a2 = .05. His plan to use n = 50 subjects 
resulted in a power estimate of .57. He will almost certainly consider this 
value too low. Assume that he wishes power to be at the conventional .80 
value and wants to know the sample size necessary for this. The specifications 
are 
a2 = .05, r= .30, power= .80. 
In Table 3.4.1 for a2 = .05, column r = .30, row power= .80, he finds 
n = 85. Thus, with these specifications of a and r, he will require 85 subjects 
to achieve power of .80. 
What if this psychologist had instead anticipated a strong relationship 
between the two variables, r =.50 (our operational definition of a large 
ES), using the same a and power: 
a2 = .05, r=.50, power= .80.

3.4 SAMPLE SIZE TABLES 101 
Table3.4.1 
n to detect r by t test 
a, = .01 (a2 = .02) 
Power .10 .20 .30 .40 .50 .60 .70 .80 .90 
.25 274 69 31 18 12 9 7 5 4 
.50 541 135 59 31 20 14 10 7 5 
.60 664 165 72 39 24 16 11 8 6 
213 758 188 82 44 28 18 13 9 6 
.70 810 201 88 48 29 19 13 9 6 
.75 897 222 97 53 32 21 14 10 7 
.80 1000 247 108 59 36 23 16 11 7 
.85 1126 278 121 66 40 26 17 12 8 
.90 1296 320 139 76 45 29 20 13 8 
.95 1570 387 168 91 55 35 23 16 10 
.99 2153 530 229 124 75 47 31 20 13 
a, = .05 (a2 = .10) 
Power .10 .20 .30 .40 .50 .60 .70 .80 .90 
.25 97 24 12 8 6 4 4 3 3 
.50 272 69 30 17 11 8 6 5 4 
.60 361 91 40 22 14 10 7 5 4 
213 431 108 47 26 16 11 8 6 4 
.70 470 117 52 28 18 12 8 6 4 
.75 537 134 59 32 20 13 9 7 5 
.80 617 153 68 37 22 15 10 7 5 
.85 717 178 78 43 26 17 12 8 6 
.90 854 211 92 50 31 20 13 9 6 .95 1078 266 116 63 39 25 16 11 7 
.99 1570 387 168 91 55 35 23 15 10 
a, = .10 (a2 = .20) 
Power .10 .20 .30 .40 .50 .60 .70 .80 .90 
.25 39 11 6 4 3 3 3 3 3 
.50 166 42 19 11 7 5 4 3 3 
.60 237 60 27 15 10 7 5 4 3 
213 294 74 33 18 12 8 6 4 4 
.70 327 82 36 20 13 9 6 5 4 
.75 383 96 42 23 14 10 7 5 4 
.80 451 113 49 27 17 11 8 6 ~ 
.85 537 134 58 32 19 13 9 6 4 
.90 656 163 72 39 24 16 11 7 5 
.95 854 211 92 50 31 20 13 9 6 
.99 1296 320 139 76 45 29 19 13 8

102 3 THE SIGNIFICANCE OF A PRODUCT MOMENT r 1 
Table 3.4.1 (continued) 
a2 = .01 (a, = .005) 
Power .10 .20 .30 .40 .50 .60 .70 .80 .90 
.25 362 91 40 23 15 11 8 6 5 
.50 662 164 72 39 24 16 12 8 6 
.60 797 198 87 47 29 19 13 9 7 
213 901 223 97 53 32 21 15 10 7 
.70 958 237 103 56 34 23 15 11 7 
.75 1052 260 113 62 37 25 17 11 8 
.80 1163 287 125 68 41 27 18 12 8 
.85 1299 320 139 76 45 30 20 13 9 
.90 1481 365 158 86 51 34 22 15 9 
.95 1773 436 189 102 62 40 26 17 11 
.99 2390 588 254 137 82 52 34 23 13 
a2 = .05 (a, = .025) 
Power .10 .20 .30 .40 .50 .60 .70 .80 .90 
.25 167 42 20 12 8 6 5 4 3 
.50 385 96 42 24 15 10 7 6 4 
.60 490 122 53 29 18 12 9 6 5 
213 570 142 63 34 21 14 10 7 5 
.70 616 153 67 37 23 15 10 7 5 
.75 692 172 75 41 25 17 11 8 6 
.80 783 194 85 46 28 18 12 9 6 
.85 895 221 97 52 32 21 14 10 6 
.90 1047 259 113 62 37 24 16 11 7 
.95 1294 319 139 75 46 30 19 13 8 
.99 1828 450 195 105 64 40 27 18 11 
The same table (Table 3.4.1 for a2 = .05) for column r =:50, row power 
= .80 yields n = 28. 
At the other extreme of our operational definitions, suppose he hypothe
sized r = .10 (a small ES), keeping the other specifications constant: 
a2 = .05, r = .10, power= .80. 
In Table 3.4.1 for a2 = .05, for r = .I 0 and power = .80, n = 783. 
Again we see how crucial anticipated ES is to the decision about sample 
size. Over our range from large to medium to small ES, the n's required go 
from 28 to 85 to 783. Reversing the argument, it is apparent that a decision 
about sample size implies some value for r (given a and desired power). 
Many experiments are undertaken as if the experimenter were anticipating a

3.4 SAMPLE SIZE TABLES 103 
very large ES, since presumably he would not bother to do the experiment 
if he thought he had a low probability of rejecting the null hypothesis. 
Another point incidentally illustrated here is the nonlinearity of the 
r scale: At any given desired power level, equal increments in r do not 
produce equal or even proportional decrements in necessary n (as is implicit 
in formula (3.4.1 ), i.e., n varies approximately as the square of the reciprocal 
of the z value). 
Experimental planning may involve preparing tables in which, for alter
native power levels, the n's necessary under varying alternative ES values 
and alternative a criteria are assembled from Table 3.4.1 and scrutinized in 
the light of the substantive issues of the research. A possible table for this 
example is shown in Table 3.4.2. 
Table3.4.2 
An Example of a Sample Size Planning Table 
Power 
.70 .80 .90 
ES = r ES = r ES = r 
.20 .30 .40 .20 .30 .40 .20 .30 .40 
a1 = .01 201 88 48 247 108 59 320 139 76 
a1 = .05 117 52 28 153 68 37 211 92 50 
a1 = .10 82 36 20 113 49 27 163 72 39 
a2 = .01 237 103 56 287 125 68 365 158 86 
a2 = .05 153 67 37 194 85 46 259 113 62 
An experimenter with such a table before him is in a position to make a 
choice of an experimental plan which is consonant both with his knowledge 
and informed hunches of his substantive field and with statistical analytic 
issues. Thus, he might decide after reviewing the table that he is prepared to 
expend the money and effort involved in running 85 or 86 subjects, but 
would prefer the 85 subjects called for when he posits r = .30 at power = .80 
for 8 2 = .05 rather than the 86 called for when, with more stringent 8 2 = .01 
and greater power= .90, he must posit r = .40; he may not consider the risk 
of assuming r so high worth the a and power advantage. He may consider 
least desirable the plan which calls for n = 82, which allows for a distinctly 
smaller ES orr= .20, but at the cost of less power (.70) and a large, one
tailed Type I risk (a1 = .10) or equivalently an even larger two-tailed Type I 
risk (a2 = .20).

104 3 THE SIGNIFICANCE OF A PRODUCT MOMENT r 1 
3.5 A social psychologist is planning an experiment in which college 
students selected with regard to a personality questionnaire measure (Y) 
will be subjected to various alternative communications in a study of atti
tude change. Befor~ this is undertaken, however, he considers it important 
that it be demonstrable that his measure (Y) not be related to a questionnaire 
measure of social desirability (X). He finds himself in the apparent position 
of having to prove the null hypothesis that r = 0, which is formally impossible. 
However, instead of demanding of himself the impossible proof that 
r = 0, he may revise this to an attempt to demonstrate that r is trivially small, 
which is probably all that is ever meant by "no" relationship in behavioral 
science (see Section 1.5.5). He may consider an r no greater absolutely than 
.10 as meeting this criterion in this context. It now becomes possible to 
mount an experiment from which the conclusion that r is trivially small may 
properly be drawn. He sets up as the ES he wishes to detect r = .10. To assure 
himself a good chance of detecting this value if it should obtain, he demands 
relatively high power, say .90. Assume he is prepared to run a large risk that 
he will mistakenly reject r = 0 by setting a2 = .10. He now seeks then which 
will satisfy these specifications, which, summarized, are 
r = .10, power= .90. 
Table 3.4.1 for a1 = .05 (a2 = .10), for column r = .10, row power= .90, 
yields n = 854. (Since both X and Y are obtained by group procedures, this 
large sample may well be within his resources. 6 ) 
Assume that the data are collected and he finds r, = .04, which is not 
significant at a2 = .10. He can conclude that the population r is effectively 
zero. This is because, if the population r is as large as .I 0, it is unlikely 
(b = I -power= I - .90 = .10) that he would have failed to find r. signifi
cant. 
In this way, experiments can be organized which can accomplish what is 
really sought when we attempt to "prove null hypotheses." What we have 
done instead is to mitigate the null hypothesis to mean "trivially small" and 
set up this small value as the ES (alternate hypothesis) in an experiment 
which has enough power to detect it. If we then fail to reject the literal null 
hypothesis, we can conclude that the effect is negligible. 
6 An alternative design for the overall study, which does not depend on this r being 
trivially small (but makes other assumptions), would be a factorial design (Y levels by 
communications) analysis of covariance in which the attitude change measure would be 
the dependent variable and the social desirability control measure (X) would be the 
covariate or "adjusting" variable. See Chapter 9.

3.5 THE USE OF THE TABLES FOR SIGNIFICANCE TESTING OF r lOS 
3.6 A research clinical psychologist is preparing an investigation of 
rate of decay of the orienting reflex (OR) in various psychopathological 
patient groups. An issue arises as to whether the OR is appreciably related to 
amount of confusion as rated by trained observers (C). In the context of the 
study, she decides that if the proportion of variance in OR associated with C 
is as large as .10, she wants to perform a preliminary experiment at the 
8 2 = .1 0 level which will have power of . 90 to detect it. Since PV = r = .1 0, 
ES =r = .../.10 = .32, a value not provided in Table 3.4.1. She thus takes 
recourse to formula (3.4.1), which requiresn. 10 (from Table 3.4.1 for a2 = .10) 
and z, the Fisher z transformation of an r of .32. The latter is found in 
Table 4.2.2 of the next chapter to be z = .332. n. 10 is found in Table 3.4.1 
for a2 = .10 in column r = .10, row power = .90, as 854. Entering these val
ues in formula (3.4.1), 
( 100)2 
n = 854 :332 + 2 = 79.5. 
Thus, if she is to have a .90 probability of detecting r = .32 (PV = r = 
.10) at the 8 2 = .10 level, she will need a sample n of 80 cases. 
If, on reconsideration, she decides she would prefer to use more stringent 
8 2 = .05level and is prepared to operate with .85 power to detect the same PV 
= .1 0, all that changes is then. 10 value. She uses Table 3 .4.1 for 8 2 = .05, r = 
.1 0, power = . 85, and finds n. 10 = 895. Substituting in formula (3 .4.1 ), 
( 100)2 
n = 895 :332 + 2 = 83.1, 
a slightly larger value. 
3.5 THE USE OF THE TABLES FOR SIGNIFICANCE TESTING OF r 
Although the major purpose of this handbook is the exposition and facili
tation of power analysis, the power tables contain criterion values of the 
ES in the sample necessary to reach statistical significance. These values 
facilitate the testing of null hypotheses when the sample results are deter
mined. 
The power tables in .this chapter (Tables 3.3.1-3.3.5) contain, in the rc 
column, the sampler, necessary to attain the significance level of the table for 
the sample size of the row in which it appears. The rc is taken as absolute 
(of either sign) for nondirectional (two-tailed) tests, and as of the appropriate 
sign in directional (one-tailed) tests. These values are of the same kind 
as appear in some statistical texts, but provide many more values, both for 
a and forn.

106 3 THE SIGNIFICANCE OF A PRODUCT MOMENT r 1 
Ulustrative Examples 
3.7 Consider the analysis of the data arising from the experiment relating 
extraversion to a neurophysiological measure given in example 3.1. Assume 
that the data have been collected as planned, and the sample '• is found to 
equal - .241. The specifications for the significance test are 
a2 = .05, n=50, '· =- .241. 
Table 3.3.5 (for a2 = .05) is used for n =50, and the rc value is found to 
equal .279. Since .241 (the sign is ignored because the test is two-tailed) is 
smaller than rc, the null hypothesis is not rejected. 
3.8 Reconsider the condition of example 3.2, where the validity of a 
personality questionnaire to predict freshman grade point average is under 
study. Assume that prior to data collection, the decision is made to test the 
null hypothesis at a2 = .05 and n = 500. When the data are collected, '• is 
found to equal .136. Thus, 
a2 = .05, n = 500, '· = .136. 
In Table 3.3.5 (for a2 = .05) at n = 500, the criterion value rc is found to 
be .088. Since '• exceeds this, the null hypothesis is rejected, and it is con
cluded that there is a (nonzero) relationship between the questionnaire meas
ure and grade point average. 
3.9 The industrial psychologist in example 3.3 designed an experiment 
using 120 paired observations to determine whether a regression coefficient 
of wages on work unit output was significant at a1 = .01. In that example, 
it was demonstrated how the regression coefficient could be converted to an 
r and the tables of this chapter could be applied. In planning, his alternate 
hypothesis was r = .40. When the sample data were analyzed, the '• was 
found to equal + .264. The following specifications, then, are the conditions 
for his test of the null hypothesis that population r = 0: 
a1 = .01, n = 120, '• = + .264. 
He uses Table 3.3.1 (for a 1 = .01) at row n = 120 and finds that rc = .212. 
Since his sample '• exceeds the a 1 = .01 criterion value .212, and is of the 
proper sign (since the test was directional), the null hypothesis is rejected. 
Note that rejecting H0 : r = 0 means rejecting H0 : B = 0, i.e., if the correla
tion is not zero, neither is the regression coefficient (as discussed in Section 
3.1). 
Note, too, that although the sample '• of .264 is much smaller than the 
anticipated population r of .40 which figured in the experimental planning, 
it is nevertheless significantly different from zero. {This comes about because

3.5 THE USE OF THE TABLES FOR SIGNIFICANCE TESTING OF r 107 
the power of the experiment to detect an r = .40 was very high, .99.) The 
rejection of the null hypothesis does not warrant the conclusion that the 
specified alternate hypothesis (anticipated ES) is true, only that the null 
hypothesis is false (subject of course to the Type I risk). See Cohen (1973) in 
this regard.