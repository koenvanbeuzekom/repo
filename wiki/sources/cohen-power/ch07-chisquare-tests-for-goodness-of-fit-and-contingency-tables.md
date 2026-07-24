---
source: "Statistical Power Analysis for the Behavioral Sciences"
author: "Jacob Cohen"
chapter: 7
title: "Chi-Square Tests for Goodness of Fit and Contingency Tables"
tags: [cohen, power-analysis, statistics]
---

# Chapter 7: Chi-Square Tests for Goodness of Fit and Contingency Tables

CHAPTER 7 
Chi-Square Tests for Goodness of Fit 
and Contingency Tables 
7 .l INTRODUCTION AND UsE 
This chapter is concerned with the most frequent application of the 
chi-square (x2) distribution in behavioral science applications, namely to 
sets of frequencies or proportions. Two types of circumstances may be dis
tinguished: 
I. Case 0: Goodness of Fit Tests. Here a single array of categories of 
sample frequencies or proportions is tested against a prespecified set which 
comprise the null hypothesis (Edwards, 1972, pp. 53-55; Hays, 1981, pp. 
537-544). 
2. Case 1: Contingency Tests. Here observed frequencies. are each classi
fied simultaneously by means of two different variables or principles of 
classification, i.e., in a two-way table. The joint frequencies are tested against 
a null hypothesis which specifies no association between the two bases of 
classification (see the following: Hays, 1981, pp. 544-552; Edwards, 1972, 
pp. 55-65; Blalock, 1972, pp. 275-314). 
The chi-square test on frequencies is quite general in its applicability 
to problems in data analysis in behavioral science, in both manipulative 
experiments and survey analysis. It is particularly appropriate with variables 
215

216 7 CHI-SQUARE TESTS FOR GOODNESS OF FIT AND CONTINGENCY TABLES 
expressed as nominal scales or unordered categories, e.g., religion, marital 
status, experimental condition, etc. 
When used for frequency comparisons, the chi-square test is a non
parametric test, since it compares entire distributions rather than para
meters (means, variances) of distributions. Thus, other than the need to 
avoid very small hypothetical frequencies (see Hays, 1981, pp. 521), the test 
is relatively free of constraining assumptions. 
Milligan (1980) shows how the tables of this chapter can be used for 
determining power for the analysis of multidimensional contingency tables 
using the loglinear model. 
In the following section, the two types of tests will be described in greater 
detail in the context of the ES index. 
7.2 THE EFFECT SIZE INDEX: W 
We require for an ES index a "pure" number which increases with the 
degree of discrepancy between the distribution specified by the alternate 
hypothesis and that which represents the null hypothesis. We achieve" pure
ness" here by working with relative frequencies, i.e., proportions. In both 
cases, there are "cells"; categories in Case 0 and joint categories in Case I. 
For each cell, there are two population proportions, one given by the null 
hypothesis, the other by the alternate. The ES index, w, measures the dis
crepancy between these paired proportions over the cells in the following 
way: 
(7.2.1) 
where Po; = the proportion in cell i posited by the null hypothesis, 
P 1; = the proportion in cell i posited by the alternate hypothesis and 
reflects the effect for that cell, and 
m = the number of cells. 
Thus, for each cell, the difference between the two hypothetical P's 
is squared and divided by the null-specified P0 ; the resulting values are 
then added over the cells, and the square root taken. 
Note the identity in structure of formula (7 .2.1) with that of the standard 
computing formula for x2 with frequencies; in w, proportions are used in 
place of frequencies (for generality), and the population values replace the 
sample values. 1 Indeed, if the sample proportions are used in the formula 
1 The technically oriented reader will note that w is simply the square root of the 
noncentrality parameter, lambda, divided by the total sample size.

7.2 THE EFFECT SIZE INDEX: W 217 
in place of the Pli's, and the resulting w' is squared and multiplied by N, 
the total sample size, the result is the sample x2 value. 
w varies from zero, when the paired P's in all cells are equal and hence 
there is no effect and the null hypothesis is true, to an upper limit which 
depends on the nature of the problem, as is detailed below. 
The structure of x2 tests on distributions (hence w) is "naturally" non
directional. Only when there is u = I degree of freedom in x2 , are there only 
two directions in which discrepancies between null and alternate can occur. 
With more than I df, departures can occur in many directions. The results 
of all these departures from the null are included in the upper tail rejection 
region, and, as normally used, x2 tests do not discriminate among these and 
are therefore nondirectional. The tests will be so treated here. 
7 .2.1 CASE 0: W AND GOODNESS OF FIT. The null hypothesis for goodness 
of fit tests is simply: 
(.I Po;= 1), •= 1 
i.e., a specified distribution of proportions in m cells, summing to unity. A 
population of independent observations is posited as falling into m mutually 
exclusive and exhaustive classes with a specified proportion in each. 
The source of such null-hypothetical distributions varies in different 
behavioral science applications. One common example is a test of the hypoth
esis that a population is normally distributed on a continuous variable 
X. Then, H 0 is the array of proportions in successive step intervals of X 
which would accord with the form of the normal distribution (Hays, 
1981, 542-544). Form = 9 intervals, the successive P01 values might be: 
H 0 : .020, .051, .118, .195, .232, .195, .118, .051, .020. 
In some areas of behavioral science, a strong theory may yield predicted 
distributions of populations over relevant classes, or cells. For example, 
a behavioral geneticist may be enabled by Mendelian theory to predict the 
ratio of four behavior types resulting from cross-breeding to be I: 3: 3:9. 
The theory would be expressed in proportions in the H 0 : .0625, .1875, .1875, 
.5626 (Edwards, 1972, p. 54f). 
Another source of H 0 might be an empirical distribution determined for 
the population in the past, as in census data. A contemporary sample could 
be tested against such an H0 in a study of social or economic change. 
The logical structure of many experiments, e.g., those resulting in deci
sions or the expression of preference among m alternatives, suggests a 
null hypothesis of equiprobability: H0 : P 01 = P o2 = P 03 = · · · = P om = 1/m. 
Thus, a study of consumer preference among m = 4 advertising displays 
would posit H 0 : Po; = .25 for i = 1, 2, 3, 4.

218 7 CHI-SQUARE TESTS FOR GOODNESS OF FIT AND CONTINGENCY TABLES 
The test for equiprobability can be seen as a generalization of the test 
H0 : P = .50 to which Chapter 5 was devoted. In the present context, the 
test of Chapter 5 is the test for equiprobability when m = 2, where g = 1w. 
Furthermore, the Case 0 circumstance for x2 tests of frequencies for 
m = 2 is an alternative procedure to the Chapter 6, Case 2 test that the 
proportion of a population having a given characteristic equals some specified 
value c. In present terms, the same hypothesis is stated as H0 : P01 = c, 
P02 = 1- c. 
By whichever of the above relevant approaches an H 0 set of P0 ;'s is 
established, the alternative hypothesis is expressed by a paired set of P11's 
and the departure or ES defined by w of formula (7 .2.1 ). It is clear that 
with no departure, the numerator of each cell's contribution is zero, hence 
w = 0 when there is no effect, i.e., the null hypothesis is true. In general, 
the maximum value of win Case 0 applications is infinity. This occurs when 
the null hypothesis specifies that for any given cell, P 0 = 0. If zero values 
for the Po; are ruled out as inadmissible, w can become as large as we like by 
defining any P0 value as very small (relative to its fixed paired P1 value). 
For the special circumstances of equiprobability in m cells, the maximum 
value of w is J m - 1. Thus, for the m = 4 advertising displays, the maxi
mum possible value of w, which occurs when all respondents prefer one dis-
play, is J4- 1 = J3 = 1.73. 
Despite the general upper limit of infinity, in practice, for sample sizes 
large enough to yield valid results with the x2 test, it is not generally neces
sary to make provision for w greater than .90 (a long way, indeed, from 
infinity!). 
In Case 0 tests, in general, the degrees of freedom (u) for x2 is simply 
m - 1. An exception to this rule occurs where additional degrees of freedom 
are "lost" because of additional parameter estimation. In the normal 
curve fitting test, for example, where the sample yields estimates of the 
mean and standard deviation, each estimate costs an additional degree of 
freedom, so that u = m - 3. In the other examples given above, u is always 
m-1. 
In a later section, operationally defined values of w for "small," "me
dium," and "large" ES will be offered. 
7.2.2 CASE I: W AND CONTINGENCY TESTS. The most frequent applica
tion of x2 in behavioral science is to what are variously called "contin
gency," "independence," or "association" tests. They can also be viewed 
as tests of the equality of two or more distributions over a set of two or 
more categories. 
Consider a circumstance where there are two variables or classification 
schemes, each made up of mutually exclusive and exhaustive categories.

7.2 THE EFFECT SIZE INDEX: W 219 
Call one of the variables R. made up of r ~ 2 categories. and the other K. 
made up of k ~ 2 categories. If all the members of a population are simul
taneously characterized with regard to their category assignment on R and 
K, the results can be expressed in a two-way table of dimension r x k, with 
rk cells. In each cell. we can write the proportion of observations in the 
population which it contains. From such a table, one can determine whether 
R is associated with (or contingent upon, or not independent of) K in the 
population. or. equivalently. whether the r subpopulations on the R variable 
having differing distributions over the k categories of K. 2 
For concreteness. consider the cross-classification Table (7.2.1) in which 
a sub-population has been jointly characterized with regard to sex= R (r = 2) 
and political preference= K (k = 3). Note that the marginal (i.e., total) 
distribution for sex is .60, .40, and that for political preference .45, .45, .I 0. 
TABLE 7.2.1 
P 1 VA LUES IN A JOINT DISTRIBUTION OF SEX AND 
POLITICAL PREFERENCE 
Sex 
Dem. Rep. Ind. marginal 
Men .22 .35 .03 .60 
Women .23 .10 .07 .40 
Preference 
marginal .45 .45 .10 1.00 
Note that although the marginal ratio of men to women is .60 : .40 or 3: 2. the 
ratio for Republicans is 3.5: I, and the Democrats are made up about equally 
of men and women (i.e .• 1 :I). Similarly, one might note that although there 
are equal marginal proportions of Democrats and Republicans. there are 
more Republicans than Democrats among the men and the preference is 
reversed among the women. This inequality of ratios within a column (or row) 
of the table with the column (or row) marginal ratios constitutes evidence that 
Rand K are not independent of each other. or that they are associated. 
A formal way to describe this association proceeds by asking the question, 
"Given the two marginal distributions in this population. what cell values 
would constitute independence (or no association)?" This is readily found 
for each cell by multiplying its row marginal proportion by its column 
marginal proportion. Consider the proportion of men-Democrats which 
2 R and K can be interchanged; the relationships are symmetrical.

220 7 CHI-SQUARE TESTS FOR GOODNESS OF FIT AND CONTINGENCY TABLES 
would evidence no association: Since .60 of the population are men, and 
.45 of the population are Democrats, the condition of no association would 
lead us to expect (.60)(.45) = .27 of the population being men-Democrats. 
The other no-association cell proportions are similarly computed and are 
given in Table 7.2.2. Note that this operation has resulted in within row (or 
column) ratios being equal to the row (or column) marginal ratios. In the 
circumstance described in Table 7 .2.2, in contrast to that in Table 7 .2.1, 
given the knowledge of a person's sex, one can make no better a guess as to 
political preference than doing so without such knowledge. The converse is 
also true, since the association is symmetric. 
TABLE 7.2.2 
P0 (No ASSOCIATION) VALUES IN A JOINT DISTRIBUTION 
OF SEX AND POLITICAL PREFERENCE 
Sex 
Dem. Rep. Ind. marginal 
Men .27 .27 .06 .60 
Women .18 .18 .04 .40 
Preference 
marginal .45 .45 .10 1.00 
Although the above has been described in terms of association between 
R and K, it could also be understood as an inquiry into whether the different 
R groups (the two sexes) have the same proportional distribution over the 
various categories of K (political preference). In Table 7.2.1, they clearly 
do not, while in the no-association condition described in Table 7.2.2, they 
do. 3 
In the analysis of contingency tables, the null hypothesis conventionally 
tested is that of no association. Thus, for the issue of association between 
sex and political preference, the null hypothesis is represented by the P 0 
values in the cells of Table 7.2.2. Small departures from these values would 
represent weak association (or dependence), large departures strong associa
tion. The degree of departure orES index is given by w, as defined in formula 
(7 .2.1 ). It is applied in r x k contingency tables in the same way as in good
ness of fit tests. Each of the rk = m cells has a null-hypothetical P 0 value 
given by the product of the marginal proportions (such as in Table 7.2.2) 
and an alternate-hypothetical P 1 value reflecting the association posited 
3 Again we note that Rand K can be interchanged.

7.2 THE EFFECT SIZE INDEX : W 221 
(as in Table 7.2.1). For the problem considered, using the values in these 
tables, 
Jr2k=6 {Pii ~ P0 ;) 2 J(.22-.27)2 (.35- .27)2 (.07- .04)2 
W= = + +···+----
pOi .27 .27 .04 
i= 1 
= j.0093 + .0237 + .0150 + .0139 + .0356 + .0225 
= j.I200 = .346. 
Thus w = .346 indexes the amount of departure from no association, or 
the degree of association between sex and political preference in this popula
tion. Equivalently it can be understood as indexing the difference between 
men and women in their distribution over political preference. 
In Case I tests, the number of degrees of freedom associated with the 
x2 for an r x k contingency table is given by 
(7.2.2) u = (r- l)(k- 1). 
For the 2 x 3 table under consideration, u = (2- 1)(3 - 1) = (1)(2) = 2. 
Because the marginals of both rows and columns are fixed, it is not the 
number of cells less one, as in Case 0.4 
In contingency tables, the maximum value of w depends upon r, k, and 
the marginal conditions. If r and k are assigned so that r is not larger than 
k (this will be assumed throughout) and no restriction is put on the marginals, 
maximum w is Jr-=1. Thus, in the example, no P1 values can be written 
which yield w greater than j2- I = I. If for both marginals the classes have 
equal proportions, i.e., 1/r for one set and 1/k for the other, maximum 
w =Jr(r- 1)/k. 
W AND OTHER MEASURES OF ASSOCIATION. Although W is a useful ES 
index in the power analysis of contingency tables, as a measure of association 
it lacks familiarity and convenience. As noted above, its maximum is J r - I ; 
hence w varies with the size of the smaller of the table's two dimensions. 
There are several indices of association for r x k contingency tables 
which are familiar to behavioral scientists and which are simply related 
to w. These will be briefly described, and formulas relating them to w will 
be given. In Table 7.2.3, for the convenience of the reader, the equivalent 
values for these other indices are given for the values of w provided in the 
power and sample size tables in this chapter. The formulas and table make 
possible indexing ES in terms of these other measures. 
4 For example, note that in Table 7 .2.1, after one has specified the 2 ( = u) values .22 
and .35, all the other cell values are determined by the requirement that they sum to the 
row and column totals.

222 7 CHI-SQUARE TESTS FOR GOODNESS OF FIT AND CONTINGENCY TABLES 
TABLE 7.2.3 
EQUIVALENTS OF WIN TERMS OF C, <f>, AND</>' 
4>' 
w c r=2* 3 4 5 6 
.10 .100 .10 .071 .058 .050 .045 
.20 .196 .20 .141 .115 .100 .089 
.30 .287 .30 .212 .173 .150 .134 
.40 .371 .40 .283 .231 .200 .179 
.so .447 .50 .354 .289 .250 .224 
.60 .514 .60 .424 .346 .300 .268 
.70 .573 .70 .495 .404 .350 .313 
.80 .625 .80 .566 .462 .400 .358 
.90 .669 .90 .636 .520 .450 .402 
• This column gives the equivalents in terms of <f>, the 
product-moment correlation coefficient for the fourfold 
(2 x 2) table. 
Contingency Coefficient, C. The most widely used measure of association 
in contingency tables is C, Pearson's coefficient of contingency (Hays, 1981, 
p. 558). The relationship amon5 C, x2, and w is given by 
(7.2.3) 
(The first expression gives the sample C value, the second that of the 
population.) 
For the population data of Table 7.2.1, for example, where w2 = .3462 = 
.12, the C value equals J.12/(.12 + I)= J.l2/1.12 = .33. 
To express win terms of C, 
(7.2.4) J-a-
w = 1- C2' 
C = 0 when w = 0, indicating no association. The maximum value of C 
is not 1, but increases towards I, as maximum w increases. We have seen 
that maximum w equals J r - I. Therefore, substituting in (7 .2.3), maximum 
C = J<r- 1)/r. For example, a 2 x k table (k ~ 2) has a maximum C of 
J(2- 1)/2 = Jf = .71, while a 5 x k table (k ~ 5) has a maximum C of 
j(5- 1)/5 =J4/5 = .89. This varying upper limit dependency on r is 
generally considered a deficiency in the measure, becoming particularly

7.2 THE EFFECT SIZE INDEX: W 223 
awkward when one wishes to compare C values coming from tables of 
different size. 
Note the relationship between w and C in Table 7.2.3. As w increases, 
C increases, but with progressively smaller increments. 
cp, The Fourfold Point Correlation Coefficient. Among contingency tables, 
the most frequently analyzed in behavioral science is the 2 x 2 table. In 2 x 
2 tables, one can conceive of each of the R and K dichotomous dimensions as 
scaled 0 for one category and I for the other (or any other distinct values) and 
compute a product-moment correlation coefficient between the two dimen
sions. In such circumstances the correlation coefficient 5 is called q, (see 
Cohen & Cohen, 1983, pp. 65-66; Guilford & Fruchter, 1981, pp. 316-318). 
Its relationship to w is one of identity: 
(7.2.5) Jx2 
cp = N = w. 
(The first expression is the sample cp value, the second that of the popula
tion.) 
Since cp is a bonafide product moment correlation coefficient, c/>2 is 
interpretable as the proportion of variance (PV) shared by the two variables 
Rand K (see Chapter 3; also Chapters 2, 4, 6, 11). Thus, for the 2 x 2 table, 
w 2 gives directly the PV shared by the two dichotomies. 
Cramer's cp'. A useful generalization of cp for contingency tables of any 
dimensionality is provided by Cramer's statistic cp' (Hays, 1981, p. 557; 
Blalock, 1972, p. 297); 
(7.2.6) , J x2 w 
;fo = N(r- I)= Jr- 1' 
where r is, as before, not greater than k. (Again, the first expression gives 
the sample value and the second the population value.) win terms of cp' and 
r is given by 
(7.2.7) w = cf>'Jr- 1. 
Naturally, cp' cannot be interpreted as a product-moment correlation, 
since neither R nor K is, in general, metric or even ordered. But it does have 
a range between zero and a uniform upper limit of one. The latter is true 
because, as we have seen, the upper limit of w in a contingency table is 
Jr-1. 
s Not to be confused with the same symbol, t/>, to indicate the arcsine transformation of P 
in Chapter 6.

224 7 CHI-SQUARE TESTS FOR GOODNESS OF FIT AND CONTINGENCY TABLES 
That cf>' is a generalization of cf> can be seen when we note that for a 
2 x 2 table, r = 2; formula (7.2.6) then gives cp' = wfj2- l = w ( =c/>). 
This is why the cf> equivalents of Table 7.2.3 are given under cf>' for r = 2. 
The latter is more general, since it applies not only to 2 x 2 tables but to 
2 x k tables. For example, for the association between sex and political 
preference in Table 7.2.1, a 2 x 3 table, cp' = .346/J2- 1 = .346. 
7.2.3 "SMALL," "MEDIUM," AND "LARGE" W VALUES. Since W is not 
a familiar index, it becomes particularly important to have some guide to 
its magnitude for the purpose of power analysis or the estimation of neces
sary sample size or both. The best guide here, as always, is the development 
of some sense of magnitude ad hoc, for a particular problem or a particular 
field. Since it is a function of proportions, the investigator should generally 
be able to express the size of the effect he wishes to be able to detect by 
writing a set of alternate-hypothetical proportions for either Case 0 or Case I, 
and, with the null-hypothetical proportions, compute w. Some experimen
tation along these lines should provide one with a •• feel" for w. 
As in the other chapters, values of w for" small,"" medium," and "large" 
ES are offered to serve as conventions for these qualitative adjectives. Their 
use requires particular caution, since, apart from their possible inaptness 
in any given substantive context, what is subjectively the "same" degree 
of departure (Case 0) or degree;: of association (Case 1) may yield varying 
w as the size of r, k, or u (degrees of freedom) changes, and conversely. 
Note, for example, in Table 7.2.3, that for constant e, cf>' decreases as r 
increases. The investigator is best advised to use the conventional definitions 
as a general frame of reference for ES and not to take them too literally. 
SMALL EFFECT SIZE: w = .10. For Case 0 goodness of fit applications, 
w = .10 for the following H 0 , H 1 pairs, where in each instance H 0 posits 
equiprobability for the m cells, and the H 1 values are placed at equal intervals 
and symmetrically about 1/m: 
m = 2 H 0 : .50 .50 
H 1 : .45 .55 (same as g = .05; see Section 5.2) 
m = 3 H 0 : .333 .333 .333 
H 1 : .293 .333 .374 
m= 4 Ho: .250 .250 .250 .250 
H.: .216 .239 .261 .284 
m= 5 Ho: .200 .200 .200 .200 .200 
H.: .172 .186 .200 .214 .228 
m=IO Ho: .100 .100 .100 .100 .100 .100 .100 .100 .100 .100 
Hl: .084 .088 .091 .095 .098 .102 .105 .109 .112 .116

7.2 THE EFFECT SIZE INDEX: W 2%5 
The illustration of Case 1 instances of w = .1 0 would demand the presen
tation of several cumbersome contingency tables. Instead, attention is called 
to Table 7.2.3, where equivalents ofw = .10 for C, q,, and q,• are given. Note 
that what is defined as a small degree of association implies a C of .100, and 
for a 2 x 2 table, a q, also of .100. For larger tables, Cramer's q,· decreases, 
so that when the smaller dimension (of r categories) is 6, q,• = .045. 
MEDIUM EFFECT SIZE: W = .30. To illustrate a medium ES in Case 0 appli
cations, the following H 0, H 1 pairs are presented in all of which w = .30: 
m = 2 H 0 : .50 .50 
H 1 : .35 .65 (same as g = .15; see Section 5.2) 
m = 3 H0 : .333 .333 .333 
H 1 : .211 .333 .456 
m = 4 H0 : .250 .250 .250 .250 
H 1 : .149 .216 .284 .351 
m = 5 H 0 : .200 .200 .200 .200 .200 
H 1 : .115 .158 .200 .242 .285 
m = 10 H 0 : .100 .100 .100 .100 .100 .100 .100 .100 .100 .100 
H 1 : .053 .063 .074 .084 .095 .105 .116 .126 .137 .147 
For contingency tables (Case 1) we note, as before, the equivalences from 
Table 7.2.3. Equivalent tow= .30 are C = .287 and the fourfold q, = w = .10. 
For q,• in larger tables, constant w = .30 implies diminishing values, e.g., 
q,• = .134 for r = 6. 
The P1 values relating sex to political preference of Table 7.2.1 yielded 
an w = .346, slightly above our operational definition of a medium effect. 
LARGE EFFECT SIZE: w = .50. As before, we here illustrate the large ES for 
Case 0 by a series of H0 , H 1 pairs for each of which w = .50: · 
m = 2 H 0 : .50 .50 
H 1 : .25 . 75 (same as g = .25; see Section 5.2) 
m = 3 H 0 : .333 .333 .333 
H 1 : .129 .333 .537 
m = 4 H0 : .250 .250 .250 .250 
H 1 : .082 .194 .306 .418 
m = 5 H 0 : .200 .200 .200 .200 .200 
H 1 : .059 .129 .200 .271 .341 
m = 10 H0 : .100 .100 .100 .100 .100 .100 .100 .100 .100 . 100 
H 1 : .022 .039 .056 .074 .091 .109 .126 .143 .161 .178

226 7 CHI-SQUARE TESTS FOR GOODNESS OF FIT AND CONTINGENCY TABLES 
For contingency tables, a large degree of association as defined here 
implies C = .447 and for the 2 x 2 table, 4> = w = .50 (Table 7.2.3). For 
larger tables, the 4>' values decrease with constant w = .50 as r increases, e.g., 
for r = 6, 4>' = .224. 
SOME FURTHER COMMENTS ON ES AND W. The Case 0 illustrations above 
were all for H 1 of an equally spaced departure from an H 0 of equiprobability. 
This was done for the sake of simplicity, but should not mislead the reader. 
Any full set of proportions can be tested as an H 0 , and w will index the de
parture of any H 1 from it. Thus, when we define w = .30 as a medium depar
ture of H 1 from H 0 , or ES, any discrepancy yielding w = .30 is so defined. 
For example, for m = 4, the following H 0, H 1 pair also represents an ES 
of w = .30 and their delectability by means of a x2 test is the same as for the 
m = 4 illustration above: 
H 0 : .250 .250 .250 .250 
H 1 : .380 .207 .207 .207 
This is a w = .30 departure from equiprobability in which the effect is 
concentrated in the first category, the remainder being equiprobable. 
The following pair illustrates yet another w = .30 departure from equi
probability for m = 4, one in which the effect is divided equally between the 
first two categories, and between the last two: 
H 0 : .250 .250 .250 .250 
H 1 : .325 .325 .175 .175 
Since the departure from H 0 may occur in many ways, and since H 0 
may itself occasionally represent other than an equiprobable distribution, 
clearly any given value of w may arise from a multiplicity of patterns of dis
crepancies. It is the size of w which is important. An investigator may specify 
an H 0 appropriate to his purpose, and posit an H 1 which he believes to be 
the true state of nature. He then obtains some specific w, say .30. He may 
be wrong about the specific H 1 set of P 1 values he has posited, but the power 
(or sample size) he determines from the tables for w = .30 will hold for any 
H 1 which yields w = .30. Thus, however they may have come about, his 
inference can be viewed as testing H0 : w = 0 against H 1 : w = .30. 
We reiterate a word of caution about the use of constant w values to define 
a given level of departure, such as the operational definitions of "small," 
"medium," and ''large" ES as applied to Case 1 contingency tests. It was 
noted several times above that constant w implies a decreasing value for 4>' 
as table size (specifically r) increases (see Table 7 .2.3). 6 If an investigator 
thinks of amount of association in terms of 4>', then clearly he cannot use the 
6 This is also true for a measure of association not discussed here. Tschuprow's T 
(Blalock, 1972, p. 296). The remarks about if> in this context hold also forT.

7.3 POWER TABLES 227 
operational definitions suggested above, or any other pegged to a constant w. 
Thus, for example, if he is prepared to define a "large" amount of associa
tion as a tfo' = .40, this implies varying w depending on r: it would be 
w = .40 for a 2 x k table, w = .57 for a 3 x k table, · · · w = .89 for a 6 x k 
table [formula (7.2.7) and Table 7.2.3]. 
7.3 POWER TABLES 
The power tables for this section are given on pages 228-248. 
The 42 tables in this section are used when an overall sample size N is 
specified together with the degrees of freedom (u}, the significance criterion a, 
and the ES, w; the tables then yield power values. As throughout this hand
book, power tables find their major use after an experiment has been per
formed. They can also be used in experimental planning by varying N (and/or 
ES, and/or a) to study the consequences to power of such alternatives. 
Tables list values for a, u, w, and N: 
1. Significance Criterion, a. Since x2 is naturally nondirectional (see 
above, Section 7.2), 14 tables (for varying u) are provided at each of the a 
levels .01, .05, and .10. 
2. Degrees of Freedom, u. At each a level, a table is provided for each 
of the following 14 values of u: I (1) 10, 12 (4) 24. They have been selected 
so as to cover most problems involving x2 comparisons of proportions 
(or frequencies) likely to be encountered in practice. In particular, since for 
r x k contingency tables, u = ( r - l )(k - I), the larger values of u (12, 16, 20, 
24) were chosen so as to have many factors. Thus, tables whose r x k are 
2 x 25, 3 x 13, 4 x 9, and 5 x 7 all have u = 24. When necessary, linear 
interpolation between u values in the l 0-24 range will yield quite adequate 
approximations. 
3. Effect Size, w. For either Case 0 or Case 1 applications, was defined 
in formula (7.2.1} provides the ES index. Provision is made for finding nine 
values of w: .10, (.10) .90. As a frame of reference for ES magnitude, con
ventional definitions have been offered above, as follows: 
small: w = .10, 
medium: w = .30, 
large: w =.50. 
4. Sample Size, N. This is the total number of cases in the comparison. 
Provision is made for N = 25 (5) 50 (10) 100 (20) 200 (50) 400 (100) 1000.

Table 7.3 •. 1 Table 7.3.2 
Power of x2 test at a • .01, u • 1 Power of X2 test at a • .01, u • 2 
w w 
.10 .20 . 30 .40 .so .60 • 70 .so .90 N .10 .20 .30 .40 .so .60 • 70 .80 .90 
25 02 06 14 28 47 66 82 92 97 25 02 04 10 20 36 55 73 87 95 
30 02 07 17 36 56 76 90 96 99 30 02 OS 12 27 45 66 83 93 98 
35 02 08 21 42 65 83 94 98 • 35 02 06 14 32 54 75 89 97 99 
40 03 10 25 48 72 89 97 99 40 02 07 18 37 61 82 94 98 * 45 03 11 29 54 78 93 98 • 45 02 07 21 43 68 87 96 99 
50 03 12 32 60 83 95 99 so 02 08 24 49 74 91 98 * 60 04 15 40 70 90 98 * 60 03 11 30 59 84 96 99 
70 04 18 47 78 95 99 70 03 13 37 68 90 98 * N 80 05 21 54 84 97 * 80 03 15 43 76 94 99 
~ 90 OS 25 61 89 98 90 04 18 49 82 97 
100 06 28 66 92 99 100 04 20 55 87 98 
120 07 36 76 96 * 120 05 27 66 93 99 
140 08 42 83 98 140 06 32 75 97 
160 10 48 89 99 160 07 37 82 98 
180 11 54 93 * 180 07 43 87 99 
200 12 60 95 200 08 49 91 • 
250 16 72 98 250 11 61 97 
300 20 81 * 300 14 72 99 
350 24 88 350 17 8o • 
400 28 92 400 20 87 
500 37 97 500 27 94 
600 45 99 600 35 98 
700 53 * 700 42 99 
aoo 60 aoo 49 
900 66 900 55 
1000 72 1000 61

Table 7.3.3 Table 7.).4 
Power of X2 test at a • .01, u = 3 Power of x2 test at a • .01, u • It 
w w 
N .10 .20 .30 .40 .so .60 . 70 .80 .90 N .10 .20 .30 .40 .so .60 . 70 .80 .90 
25 01 03 08 16 30 48 66 82 92 25 01 03 07 14 26 43 61 77 89 
30 02 04 10 22 38 59 77 90 96 30 01 03 08 18 34 53 72 87 95 
35 02 05 12 26 46 68 85 95 99 35 02 04 10 22 41 63 81 93 98 
40 02 05 14 31 54 76 91 97 99 40 02 04 12 27 49 71 88 96 99 
45 02 06 17 36 61 82 94 99 * 45 02 05 14 32 56 78 92 98 * 
50 02 07 19 42 68 87 97 99 50 02 06 16 37 62 84 95 99 
60 02 08 25 52 78 94 99 * 60 02 07 21 46 74 91 98 * 70 02 10 31 61 86 97 * 70 02 09 26 55 82 96 99 
~ 80 03 12 36 69 91 99 80 02 10 32 64 89 98 ,, 
\0 90 03 14 42 76 95 99 90 03 12 37 71 93 99 
100 03 16 48 82 97 -:: 100 03 14 43 77 96 * 120 04 22 59 90 99 120 03 18 53 87 98 
140 05 26 68 95 * 140 04 22 63 93 * 160 05 31 76 97 160 04 27 71 96 
180 06 36 82 99 ISO 05 32 78 98 
200 07 42 87 99 200 06 37 84 99 
250 09 54 95 * 250 07 49 93 ,, 
300 II 65 98 300 09 60 97 
350 14 74 99 350 12 69 99 
400 16 82 * 400 14 77 
500 22 91 500 19 89 
600 29 96 600 25 95 
700 35 98 700 31 98 
aoo 42 99 aoo 37 99 
900 48 * 900 43 * 1000 54 1000 49

Table 7.3.5 Table 7.3.6 
Power of x2 test at a • .01, u • 5 Power of X2 test at a • .01, u • 6 
w w 
N .10 .20 .30 .40 .so .60 . 70 .so .90 N .10 .20 . 30 .40 .so .60 . 70 .so .90 
25 01 03 06 12 23 38 56 74 86 25 01 02 05 11 21 35 53 70 84 
30 01 03 07 16 30 49 68 84 93 30 01 03 07 14 27 45 64 81 92 
35 01 03 09 20 37 58 78 91 97 35 01 03 08 18 34 54 74 89 96 
40 02 04 10 24 44 67 85 95 99 40 01 04 10 21 41 63 82 93 98 
45 02 04 12 28 51 74 90 97 99 45 02 04 II 25 47 71 88 96 99 
50 02 05 14 33 58 80 94 99 * 50 02 05 13 30 54 77 92 98 
60 02 06 19 44 70 89 98 * 60 02 06 17 38 66 87 97 
~ 
70 02 07 23 51 79 94 99 70 02 07 21 47 76 93 99 
so 02 09 28 59 86 97 * 80 02 08 25 55 83 96 * 
90 02 10 33 67 91 99 90 02 10 30 63 89 98 
100 03 12 38 74 94 99 100 02 II 35 70 93 99 
120 03 16 49 84 98 * 120 03 14 45 81 97 • 
140 03 20 58 91 99 140 03 18 54 89 99 
160 04 24 67 95 • 160 04 21 63 93 * ISO 04 28 74 97 180 04 25 71 96 
200 05 33 so 99 200 05 30 77 98 
250 07 44 91 * 250 06 41 89 * 300 08 55 96 300 07 51 95 
350 10 65 98 350 09 61 98 
400 12 74 99 400 II 70 99 
500 17 86 • 500 15 83 
600 22 93 600 19 91 
700 27 97 700 24 96 
800 33 99 8oo 30 98 
900 38 99 900 35 99 
1000 44 • 1000 41 •

Table 7.3.7 Table 7.3.8 
Power of X2 test at a • .01, u • 7 Power of X2 test at a • .01, u • 8 
w w 
N .10 .20 .30 .40 .so .60 . 70 .so .90 N .10 .20 .30 .40 .so .60 .]0 .so .90 
-
25 01 02 05 10 19 32 49 67 81 25 01 02 04 09 17 30 46 64 79 
30 01 03 06 13 25 42 61 78 90 30 01 02 05 12 23 39 58 75 88 
35 01 03 07 16 31 51 71 87 95 35 01 03 07 15 29 48 68 84 94 
40 01 03 08 19 37 60 79 92 98 40 01 03 08 18 35 57 77 91 97 
45 02 04 10 23 44 67 86 95 99 45 01 03 09 21 41 64 84 95 99 
50 02 04 12 27 50 74 90 98 * 50 02 04 II 25 47 72 89 97 99 
60 02 05 15 35 62 85 96 99 60 oz OS 14 33 59 83 95 99 
~ 
70 02 06 19 44 72 91 98 • 70 02 06 17 41 70 90 98 
80 02 07 23 52 81 95 99 80 oz 07 21 49 78 95 99 ... 90 02 08 28 60 87 98 ,, 90 02 08 25 57 85 97 • 
100 02 10 32 67 91 99 100 02 09 30 64 90 99 
120 03 13 42 78 96 • IZO 02 12 39 75 96 • 
140 03 16 51 87 99 140 03 15 48 84 98 
16o 03 19 60 92 • 160 03 18 57 91 99 
ISO 04 23 67 95 180 03 21 64 95 • 
zoo 04 27 74 98 200 04 25 72 97 
250 05 37 87 • 250 05 35 85 99 
300 07 48 94 300 06 45 93 
350 08 58 97 350 07 55 97 
400 10 67 99 400 09 64 99 
500 13 81 ,, 500 12 78 
600 18 90 600 16 88 
700 22 95 700 20 94 
soo 27 98 soo 25 97 
900 32 99 900 30 99 
1000 37 • 1000 35 99

Table 7.3.9 Table 7.).10 
PClWer of x2 testate • .01, u • 9 Power of x2 test at a • .01, u • 10 
w w 
H .10 .20 .)0 .40 .so .60 • 70 .80 .90 H .10 .20 .)0 .40 .so .60 .]0 .80 .90 
25 Of 02 04 08 16 28 44 61 77 25 01 02 04 08 15 26 41 58 74 
30 01 02 05 II 21 36 55 73 87 30 01 02 05 10 20 34 53 71 85 
35 01 03 06 13 27 45 66 82 93 35 01 03 06 13 25 43 63 81 92 
40 01 03 07 16 33 54 74 89 97 40 01 03 07 15 31 51 72 88 96 
45 01 03 08 20 39 62 82 94 98 45 01 03 08 18 36 59 80 92 98 
50 01 04 10 23 45 69 87 96 99 so 01 03 09 22 42 66 85 96 99 
60 02 04 13 31 57 80 94 99 * 60 02 04 12 29 54 78 93 99 • 
70 02 05 16 38 67 88 98 • 70 02 05 15 36 64 87 97 * 
~ 
80 02 06 20 46 76 94 99 80 02 06 18 44 74 93 99 
90 02 07 24 54 83 97 • 90 02 07 22 51 81 96 • 
100 02 08 28 61 88 98 100 02 08 26 58 87 98 
120 02 II 36 73 95 • 120 02 10 34 71 94 99 
140 03 13 45 82 98 140 03 13 43 81 97 • 160 03 16 54 89 99 160 03 15 51 88 99 
180 03 20 62 94 • 180 03 18 59 92 • 
200 04 23 69 96 200 03 22 66 96 
250 05 33 83 99 250 04 31 81 99 
300 06 42 91 * 300 05 40 90 * 350 07 52 96 350 06 49 95 400 08 61 98 400 08 58 98 
500 II 76 • 500 II 74 
600 IS 86 600 14 84 
700 19 93 700 18 91 
800 23 96 800 22 96 
900 28 98 900 26 98 1000 33 99 1000 31 99

Table 7.). II Table 7.3. 12 
Power of x' test at a • .01, u • 12 Power of x' test U a • .01, u • 16 
w w 
N 010 .20 .30 .40 .so .60 .70 .so .90 N .10 .20 .30 .40 .so .60 .70 .so .90 
--
25 01 02 03 07 I 3 23 37 54 70 25 01 02 03 06 II 19 31 46 63 
30 01 02 04 09 17 31 48 66 82 30 01 02 04 07 14 25 41 59 75 
35 01 02 05 II 22 39 59 77 89 35 01 02 04 09 18 32 51 70 85 
40 01 03 06 14 27 47 68 85 94 40 01 02 05 II 22 40 60 79 91 
45 01 03 07 16 33 55 76 90 97 45 01 02 06 13 27 47 69 86 95 
50 01 03 08 19 38 62 82 94 99 50 01 03 07 16 32 54 76 91 97 
60 01 04 10 26 49 74 91 98 * 60 01 03 09 21 42 67 86 96 99 
N 70 02 04 13 32 60 84 96 99 70 01 04 II 27 52 78 93 99 * 
~ 
80 02 OS 16 40 69 90 98 * 80 02 04 13 33 62 86 97 
90 02 06 20 47 77 94 99 90 02 OS 16 40 71 91 99 
100 02 07 23 54 83 97 • 100 02 06 19 46 77 95 99 
120 02 09 31 66 92 99 120 02 07 25 59 88 98 * 140 02 II 39 77 96 * 140 02 09 32 70 94 * 160 03 14 47 85 99 160 02 II 40 79 97 
ISO 03 16 55 90 99 ISO 02 13 47 86 99 
200 03 19 62 94 • 200 03 16 54 91 * 250 04 27 77 99 250 03 22 71 97 
300 OS 36 87 * 300 04 30 82 99 
350 06 45 94 350 05 38 90 * 400 07 54 97 400 06 46 95 
500 09 69 99 500 08 62 99 
600 12 81 • 600 10 75 * 700 16 89 700 13 84 
800 19 94 800 16 91 
900 23 97 900 19 95 
1000 27 99 1000 22 97

T•ble 7.3.13 T•ble 7.3.14 
Pawer of x2 test •t • • .01, u • 20 Pawer of X2 test •t • • .01, u • 24 
w w 
N .10 .20 .30 .40 .so .60 .70 .80 .90 N .10 .20 .30 .40 .so .60 .70 .80 -90 
25 01 02 03 OS 09 16 27 41 57 25 01 02 02 04 08 14 23 36 51 
30 01 02 03 06 12 22 36 53 70 30 01 02 03 06 10 19 32 48 65 
35 01 02 04 08 IS 28 45 64 80 35 01 02 03 07 13 24 4o·· 59 76 
40 01 02 OS 09 19 35 54 74 88 40 01 02 04 08 17 30 49 69 84 
45 01 02 OS II 23 41 63 81 93 45 01 02 04 10 20 37 58 77 92 
so 01 02 06 13 27 48 70 87 96 so 01 02 OS 12 23 43 65 84 !14 
60 01 03 07 18 37 61 83 95 !1!1 60 01 03 06 IS 33 56 78 93 !18 
70 01 03 0!1 23 46 73 !II !18 * 70 01 03 08 20 42 68 88 !17 • 
~ 
80 01 04 II 2!1 56 81 !IS !1!1 80 01 03 10 25 51 77 !13 !1!1 
90 02 OS 13 35 64 88 !18 * 90 01 04 12 30 59 84 !17 * 
100 02 OS 16 41 72 92 99 100 02 04 14 36 67 90 !18 
120 02 06 22 53 84 97 * 120 02 06 19 48 80 96 * 140 02 08 28 64 !II 99 14o 02 07 24 59 89 !1!1 
160 02 09 35 74 !16 • 160 02 08 30 69 !14 • 
180 02 II 41 81 !18 180 02 10 37 77 97 
200 02 13 48 87 !19 200 02 12 43 84 99 
250 03 19 64 96 * 250 03 17 59 !14 • 
300 04 26 77 99 300 03 22 73 98 
350 04 33 85 * 350 04 2!1 83 99 
4oo OS 41 92 4oO 04 36 90 * 
soo 07 56 !18 500 06 51 97 
600 08 69 * 600 07 64 !1!1 
700 II 80 700 09 75 * Boo 13 87 Boo 12 84 
900 16 92 900 14 90 
1000 19 96 1000 17 94

Table 7.3.15 Table 7.3.16 
Power of X2 test et e • .OS, u • I Power of X2 test at a • .05, u • 2 
w w 
N .lo .20 .30 ,I,() .so .60 .70 .80 .90 N .10 .20 .)0 .40 .so .60 .70 .80 .90 
25 08 17 32 52 70 85 94 98 99 25 07 13 25 42 60 77 89 96 99 
30 08 19 38 59 78 91 97 99 * 30 07 IS 29 49 69 as 94 98 * 35 09 22 43 
" 
84 94 99 * 35 08 17 34 55 76 90 97 99 40 10 24 47 71 89 97 99 1,() 08 19 38 61 82 93 98 * 45 10 27 52 76 92 98 * 45 09 21 42 67 86 96 99 
so II 29 56 al 94 99 so 09 23 46 72 90 97 * 60 12 34 64 a7 97 * 60 10 26 Sit 80 94 99 
~ 
70 13 39 71 92 99 70 II 30 61 a6 97 * 80 IS 43 76 95 99 80 12 34 67 90 99 
90 16 47 81 97 * 90 12 38 72 93 99 
100 17 52 as 98 100 13 42 77 96 * 120 19 59 91 99 120 15 49 as 98 II,() 22 66 94 * II,() 17 55 90 99 160 24 71 97 160 19 61 93 * 180 27 76 98 180 21 67 96 
200 29 81 99 200 23 72 97 
250 35 89 * 250 27 82 99 300 "41 93 300 32 88 * 350 46 96 350 37 93 400 52 9a ltOO 42 96 
500 61 99 500 50 99 600 69 * 600 58 * 700 75 700 
" 800 al 800 72 
900 as 900 77 
1000 89 1000 82

Table 7.3.17 Table 7.3.18 
Power of x2 at a • .OS, u • 3 Power of X2 test at a • .05, u • 4 
w w 
N .10 .20 .30 .40 .so .60 • 70 .so .go N .10 .20 .30 .40 .so .60 • 70 .80 .90 
-
25 07 12 21 36 54 71 85 93 98 25 06 II 19 32 so 66 81 91 97 
30 07 13 25 42 62 so 90 97 99 30 07 12 22 38 57 75 88 96 99 
35 07 15 29 49 70 86 95 99 * 35 07 13 26 44 65 82 93 98 * 40 07 16 32 55 76 90 97 99 40 07 14 29 50 72 88 96 99 
45 08 18 36 60 81 94 99 • 45 07 16 32 55 77 92 98 • 
so 08 19 40 65 86 96 99 so 08 17 36 60 82 94 99 
60 09 22 47 74 92 98 • 60 08 20 43 70 89 98 • 
N 70 09 26 54 81 95 99 70 09 23 49 77 94 99 
~ so 10 29 60 86 98 * so 09 26 55 83 96 • 
90 11 32 66 90 99 90 10 29 61 88 98 
100 12 36 71 93 99 100 II 32 66 91 99 
120 13 42 so 97 * 120 12 38 75 96 * 140 15 49 86 99 140 13 44 82 98 
160 16 55 90 99 160 14 so 88 99 
ISO 18 60 94 * ISO 16 55 92 • 
200 19 65 96 200 17 60 94 
250 23 76 99 250 21 72 98 
300 27 84 * 300 24 80 99 
350 32 90 350 28 87 
400 )6 93 400 32 91 
500 44 98 500 40 96 
600 52 99 600 47 99 
700 59 * 700 54 • soo 65 soo 60 
900 71 900 66 
1000 76 1000 72

T•b le 7 .3.19 Teble 7.3.20 
Pca<.r of x2 test et e • .OS, u • 5 Power of x2 test et • • .OS, u • 6 
w w 
N .10 .20 .30 .110 .so .6o .70 .eo .90 N .10 .20 .30 .110 .so .60 .70 .eo .~ 
-
25 06 10 17 29 45 62 78 a, 95 25 06 ~ 16 27 42 59 75 87 
'" 30 06 II 20 35 53 72 86 
'" 
98 30 06 10 19 32 50 68 83 93 98 
35 07 12 23 Ito 61 79 91 97 99 35 06 II 22 38 57 76 89 96 99 
Ito 07 13 26 46 68 85 95 99 • 110 07 12 24 43 64 82 94 98 • 45 07 lit 30 51 ]It a, 97 99 45 07 lit 27 48 70 87 96 99 
50 07 16 33 56 79 93 98 • 50 07 IS 30 53 76 91 98 • 60 08 18 39 66 87 97 99 6o 07 17 36 62 84 96 99 
~ 
70 08 21 ItS 73 92 99 • 70 08 19 42 70 90 98 • 8o 09 24 51 8o 95 99 8o 08 22 lt8 77 
'" 
99 
90 09 26 57 85 97 * 90 09 24 54 82 96 • 
100 10 29 62 89 98 100 09 27 59 87 98 
120 II 35 72 
'" • 120 10 32 68 93 99 1110 12 ItO 79 97 1110 II 38 76 96 • 16o 13 46 85 99 160 12 43 82 98 
18o lit 51 89 99 18o lit lt8 87 99 
200 16 56 93 • 200 15 53 91 • 250 19 68 97 250 18 6/t 96 
300 22 77 99 300 21 ]It 99 
350 26 84 • 350 24 81 • 400 29 89 1100 27 87 
500 36 95 500 34 
'" 600 43 98 6oo ItO 97 
700 so 99 700 47 99 
800 56 * aoo 53 * 900 62 900 59 1000 68 100~ 64

Table 7.3.21 Table 7.3.22 
Pcwer of X2 test at a • .OS, u • 7 Pcwer of x2 test at a • .OS, u • 8 
w w 
N .10 .20 .)0 .ItO .so .60 • 70 .80 .90 N .10 .20 .30 .ItO .so .60 • 70 .80 .90 
25 06 09 IS 25 39 56 72 as 93 25 06 09 lit 24 37 53 70 83 92 
30 06 10 Ia 30 47 65 al 92 97 30 06 09 17 28 ItS 63 79 90 96 
35 06 II 20 35 55 73 88 96 99 3S 06 10 Ia 33 52 71 a6 95 9a 
ItO 06 12 23 ItO 61 80 92 9a * ItO 06 II 21 3a 59 78 91 97 99 ItS 07 13 26 ItS 6a as 95 99 ItS 07 12 24 43 65 83 91t 99 * 
so 07 lit 2a so 73 89 97 99 so 07 13 27 Ita 71 aa 96 99 60 07 16 34 59 82 95 99 * 60 07 IS 32 57 80 94 99 * 70 oa Ia ItO 67 aa 9a * 70 07 17 37 65 a7 97 • 
~ 
80 oa 20 ItS 74 93 99 80 08 19 lt3 72 92 99 
90 09 23 51 80 96 * 90 08 21 Ita 7a 95 99 
100 09 25 56 as 97 100 09 24 53 a3 97 * 120 10 30 65 92 99 120 09 2a 63 90 99 litO II 35 73 96 • litO 10 33 71 95 • 160 12 ItO 80 9a 160 II 3a 7a 97 180 13 ItS as 99 180 12 43 83 99 
200 lit so 89 99 200 13 48 a8 99 250 16 61 96 • 250 16 59 95 • 300 19 71 9a 300 18 68 9a 
350 22 79 99 350 21 77 99 ltOO 25 85 • ltOO 24 83 • 
soo 31 93 soo 30 92 600 3a 97 600 36 96 
700 
"" 
99 700 42 98 
800 so 99 800 48 99 900 56 • 900 53 * 1000 61 1000 59

Table 7.3.23 Table 7.3.24 
Power of X2 test at a • .05, u • 9 Power of x2 test at a • .05, u • 10 
w w 
N .10 .20 .30 .40 .so .60 • 70 .80 .90 N .10 .20 • 30 .40 .so .60 .70 .80 .90 
25 06 08 14 23 35 51 67 81 91 25 06 08 13 21 34 49 65 79 89 
30 06 09 16 27 43 60 77 89 96 30 06 09 15 26 41 58 75 87 95 
35 06 10 18 32 50 69 84 94 98 35 06 10 17 30 48 67 83 93 98 
40 06 II 20 36 56 76 90 97 99 40 06 10 19 35 54 74 88 96 99 
45 06 12 23 41 63 82 93 98 * 45 06 II 22 39 60 80 92 98 * 
50 07 13 25 45 68 86 96 99 50 07 12 24 43 66 85 95 99 
60 07 14 30 54 78 93 98 * 60 07 14 29 52 76 92 98 * 
N 70 07 16 36 62 85 96 99 70 07 16 34 60 83 96 99 
~ 80 08 18 41 70 90 98 • 80 08 18 39 67 89 98 * \Q 90 08 20 46 76 94 99 90 08 19 44 74 93 99 
100 08 23 51 81 96 * 100 08 21 49 79 96 * 120 09 27 60 89 99 120 09 26 58 87 98 
140 10 32 69 94 * 140 10 30 67 93 99 
160 II 36 76 97 160 10 35 74 96 * 180 12 41 82 98 180 II 39 80 98 
200 13 45 86 99 200 12 43 85 99 
250 15 56 94 * 250 14 54 93 * 
300 17 66 97 300 17 64 97 
350 20 74 99 350 19 72 99 
400 23 81 • 400 21 79 • 
500 28 90 500 27 89 
600 34 95 600 32 95 
700 40 98 700 38 98 
800 45 99 800 43 99 
900 51 * 900 49 * 
1000 56 1000 54

Table 7.3.25 Table 7.3.26 
PClWer of x2 test at a • .OS, u • 12 PClWer of X2 test at a • .05, u • 16 
w w 
N • 10 .20 • 30 .40 .so .60 • 70 .80 .90 H .10 .20 .30 .40 .so .60 • 70 .eo .90 
25 06 08 12 20 31 45 61 76 87 25 06 07 
" 
17 27 4o 55 70 82 
30 06 09 14 24 38 54 71 as 93 30 06 08 l3 21 33 48 65 8o 90 
35 06 09 16 28 44 63 79 90 97 35 06 09 14 24 39 56 74 87 95 
4o 06 10 18 32 50 70 86 95 99 4o 06 09 16 28 45 64 81 92 97 
ItS 06 
" 
20 36 57 77 90 97 99 45 06 10 18 31 so 71 86 95 99 
so 06 
" 
22 Ito 62 82 94 98 * so 06 10 19 35 56 76 91 97 
60 07 13 27 48 72 90 97 • 60 06 12 23 43 66 as 96 99 
70 07 14 31 56 8o 94 99 70 07 13 27 50 75 92 98 * 
~ 
8o 07 16 36 64 87 97 * 80 07 14 31 57 82 95 99 
90 08 18 41 70 91 99 90 07 16 36 64 87 97 • 
100 08 20 45 76 94 99 100 07 17 ItO 70 91 99 
120 09 24 54 85 98 • 120 08 21 48 80 96 * l4o 09 28 63 90 99 l4o 09 24 56 87 98 
160 10 32 70 95 • 160 09 28 64 92 99 
180 
" 
36 77 97 180 10 31 71 95 * 
200 
" 
40 82 98 200 lO 35 76 97 
250 l3 50 91 * 250 12 45 87 99 
300 15 60 96 300 
'" 
54 94 * 350 18 69 98 350 IS 62 97 
4oO 20 76 99 4oo 17 70 99 
500 25 87 * 500 21 82 * 600 30 93 600 26 90 
700 35 97 700 30 95 
800 ItO 98 800 3S 97 
900 45 99 900 Ito 99 
1000 so * 1000 ItS 99

Teble 7.3.27 Teble 7.3.28 
Power of X2 test et e • .05, u • 20 P-r of X2 test et e • .05, u • 2~ 
w w 
N .10 .20 .]0 -~ .so .60 ·70 .80 .90 N .10 .20 .30 .Ito .so .60 .70 .80 .90 
25 OS 07 10 16 21t 36 so 65 79 25 OS 07 10 15 22 33 
"' 
60 71t 
30 06 08 12 19 29 44 60 75 87 30 06 07 II 17 27 40 56 71 8lt 
35 06 08 13 22 35 51 69 83 93 35 06 08 12 20 32 47 65 80 91 
~ 06 09 lit 25 ~ 59 78 89 96 ~ 06 08 13 23 37 54 72 86 95 ItS 06 09 16 28 46 66 83 93 98 45 06 09 IS 26 42 61 79 91 97 
50 06 10 18 31 51 n 87 96 99 50 06 09 16 29 47 67 84 
'" 
99 60 06 II 21 38 61 82 94 99 * 60 06 10 19 35 57 78 92 98 * 70 06 12 24 45 70 89 97 * 70 06 II 22 42 66 86 96 99 N 80 07 13 28 52 78 93 99 80 06 12 26 48 74 91 98 * .. .... 90 07 lit 32 59 8lt 96 * 90 07 13 29 54 80 95 99 
100 07 16 36 65 88 98 100 07 15 33 60 85 97 * 120 oa 19 44 75 94 99 120 07 17 40 71 92 99 140 oa 22 51 83 98 * ·~ 
08 20 47 80 96 • 160 09 25 59 89 99 160 08 23 54 86 98 
180 09 28 66 93 * 180 09 26 61 91 99 
200 10 31 72 96 200 09 29 67 91t * 250 11 40 Sit 99 250 10 37 80 98 
300 13 
"' 
91 * 300 12 45 89 * 350 
'" 
57 96 350 13 53 
'" ~0 16 65 98 ~0 IS 60 97 
500 19 78 * 500 18 74 99 600 23 87 600 21 83 * 700 27 92 700 25 90 Boo 31 96 800 29 91t 
900 36 98 900 33 97 1000 Ito 99 1000 37 98

0 
"' ~ "''" 
2 ...... 
"'"''" 
0 ........ G) 0\ 
":" C7\C7\C7\C7\« 
N 
0 &.n-4' ,....co 
"' " 
~ CD 0\G\G\0'\ ..... 
0 
0 0 ~~~£'~ 
4' ...... 0'\G'\ 
.... ]: ~ c:nO'\c:n en« 
"" • 
~ .. • 
.! .. ~ .,.._,....,"",.... _,....Nat\,.._ ...... .. &1\'-'»\.D ........... coaocncncn 
"'"''" ... • {! .. 
N 
)( 
... 0 ~-'4011\ 
~:i::!~~ 
U\-o#' ..... CD 
"' 0 ~ 
,... ...... U\1.1\ COcnO\cncn ..... .. I 
0 N-4'\0CJ\- ~~~~a ,.._,...."",.... - 0\f'I'\..OCD 
"' "! NNNNCW\ U\..0..0,....,... coco cncnc:n ..... 
.2 f"\1"'\4' U\V\ ..o "CD en- N4'..ocn- fi'\C7\-4"C7\4" :;l!te.;M::: ----- ----N HNNN""' fl'\f'll'\4'4' U\ 
z ~~~~~ ~~g2~ 2~~~~ 
goooo 
N~~~~ ggo§gg 
"'"'g "'.2 
0 
~ .. 
2 ~ .. 
g ........ "'"''" 
0 _U\,....CDC7\ 
.. " 
~ cnO\cncncn 
.2 
"' 
0 218;;;:.~ ........... 
N • 
]: ~ C7\C7\C7\« 
"" "' ~ .. • • .. ~ .:r-..a-U\ co f'l'\\0 ..... co 
"' i .. ..,.._,..._G)CIO CDC7\C7\G\O\ ..... .. .. ... 
">< 
... 0 ..:f"OU\04' GO U'\- U\CO _U\,.....CIOO\ 
0 ~ ... &1\U\..0..0 ..0 ,..._COCO CD cnc:nc:ncnG\ .. .. 
X ... 
0 ..00\N&I\CD -..o-..oo ---..o-U\ C:04' "CO 0\ 
"! NNf"'\1'1'\1'\ ...... &1\U\...0 ...., ............ coco cocncnc:ncn .. 
.2 411\\D ........... COQNf'II'\U\ ..0 0\NUUO -oo-4' cn.:r N0'\4'C0-4 
----- -NNNC"oo NNf"\f"\f'l'\ ........ U\ U\'1.0 ,....,....coco enG'\, 
z ~~~~~ a~~ag 2~~~~ 
00000 000000 
2~~~~ ~~g2~~ 
242

Table 7.3.31 Table 7.3.32 
Power of x2 test at a • • 10, u • 3 Power of X2 te5t 11t a • • 10, u • 
w w 
N .10 .20 .30 .40 .so .60 • 70 .eo .go N .10 .20 .)0 .40 .so .60 • 70 .eo .90 
-
25 12 20 32 48 66 81 91 97 99 25 12 18 29 44 61 77 88 95 98 
30 13 22 36 55 73 87 95 99 • 30 12 20 33 51 69 Sit 93 98 99 
35 13 24 41 61 79 92 97 99 35 13 22 37 57 76 89 96 99 
40 14 26 45 67 85 95 99 * 40 13 23 41 62 81 93 98 * 45 14 28 49 72 89 97 99 45 13 25 45 67 86 95 99 
50 15 30 53 76 92 98 • 50 14 27 48 72 89 97 99 
60 16 33 60 83 96 99 60 15 31 55 eo 94 99 
~ 
70 17 37 66 88 98 • 70 16 34 62 85 97 
so 18 41 72 92 99 8o 16 38 67 90 98 
90 19 45 77 95 g~ 90 17 41 72 93 99 
100 20 48 81 97 * 100 18 44 77 95 * 120 22 55 87 99 120 20 51 84 98 
140 24 61 92 99 140 22 57 89 99 
160 26 67 95 * 160 23 62 93 * 18o 28 72 97 180 25 67 95 
200 30 76 98 200 27 72 97 
250 34 85 99 250 31 81 99 
300 39 90 * 300 36 88 * 350 44 94 350 40 92 
400 48 97 400 44 95 
500 57 99 500 52 98 
6oO 64 * 600 60 99 
700 71 700 66 * 800 76 80o 72 
900 81 900 77 
1000 85 1000 81

hble 7.3.33 hble 7.3.31t 
Power of X2 test et a • • 10, u • S Power of x2 test at a • • 10, u • 6 
w w 
N .10 .20 .30 .ItO .so .60 .70 .80 .90 N .'10 .20 .30 .ItO .so .60 • 70 .80 .90 
25 12 17 27 ltl 58 71t 86 91t 98 25 12 17 26 39 55 71 Bit 92 97 
30 12 19 31 It] 66 81 92 97 99 30 12 18 29 ItS 63 79 90 96 99 
35 12 20 35 53 72 87 95 99 * 35 12 19 32 50 70 85 91t 98 * Ito 13 22 38 59 78 91 97 99 ItO 13 21 36 56 75 89 97 99 
ItS I) 21t lt2 61t 83 91t 99 * 45 13 22 39 61 80 93 98 * 
50 lit 25 ItS 69 87 96 99 50 13 Zit 1!3 66 85 95 99 
60 lit 28 52 76 92 98 * 60 14 27 lt9 ]It 91 98 * 
N 70 IS 32 58 83 96 99 70 15 30 55 80 95 99 
:t 
80 16 35 61t 88 98 * 80 15 33 61 85 97 * 90 17 38 69 91 99 90 16 36 66 89 98 
100 17 41 71t 91t 99 100 17 39 71 92 99 
120 19 47 81 97 * 120 18 ItS 79 96 * litO 20 53 87 99 litO 19 50 85 98 
160 22 59 91 99 160 21 56 89 99 
180 24 61t 91t * 180 22 61 93 * 
200 25 69 96 200 24 66 95 
250 29 78 99 250 28 75 98 
300 33 85 * 300 31 83 99 
350 37 90 350 35 89 * ltOO ltl 91t ltOO 39 92 
500 lt9 98 500 lt6 97 600 56 99 600 53 99 
700 63 * 700 60 • 800 69 800 66 
900 71! 900 71 
1000 78 1000 75

T;oble 7.3.35 Table 7.3.36 
Power of x2 test •t • • .10, u • 7 Power of X2 test at a • • 10, u • 8 
w w 
N .10 .20 .30 .ItO .so .60 • 70 .80 .!jO N .10 .20 .30 .40 .so .60 .70 .80 .!jO 
25 II 16 24 37 52 68 82 91 96 25 II 16 23 35 50 66 80 88 96 
30 12 17 28 43 59 76 88 95 99 30 12 17 26 41 sa 74 87 94 98 
35 12 19 31 48 67 83 93 98 99 35 12 18 30 46 65 81 92 97 99 
40 12 20 34 53 73 88 96 99 * ItO 12 19 33 51 71 86 95 99 * 45 13 21 37 sa 78 91 98 * 45 12 21 36 56 76 90 97 99 
so 13 23 40 63 81 94 99 so 13 22 39 61 81 93 98 * 6o 14 26 47 71 89 97 • 60 13 24 45 69 88 97 99 
~ 
70 14 28 53 78 93 99 70 14 27 50 76 92 99 * 80 IS 31 58 83 96 * 80 14 30 56 82 95 99 
90 IS 34 63 88 98 90 IS 33 61 86 97 * 
100 16 37 68 91 99 100 16 35 66 90 98 
120 17 43 76 95 * 120 17 41 74 95 * litO 19 48 83 98 140 18 46 81 97 
160 20 53 88 99 160 19 51 86 99 
180 21 58 91 * 180 21 56 90 99 
200 23 63 94 200 22 61 93 * 250 26 73 98 250 25 71 97 
300 30 81 99 300 28 79 99 
350 33 87 * 350 32 85 * ltOO 37 91 400 35 90 
500 44 96 500 42 95 
600 51 98 600 49 98 
700 57 99 700 55 99 
Boo 63 • Boo 61 * 900 68 900 66 
1000 73 1000 71

Table 7.3.37 Table 7.3.3a 
Power of X2 test at a • .10, u • 9 Power of X2 test at a • • 10, u • 10 
w w 
N .10 .20 .30 ."<l .so .60 • 70 .so .90 N .10 .20 .30 .40 .so .60 • 70 .so .go 
25 II IS 23 34 4a 64 7a a a 95 25 II IS 22 33 46 62 76 a7 94 
30 12 16 25 39 56 72 a5 94 9a 30 II 16 25 38 54 70 a4 93 97 
35 12 18 28 44 62 79 91 97 99 35 12 17 27 42 60 77 90 96 99 
40 12 19 31 49 69 as 94 ga • 40 12 18 30 47 67 a3 92 ga * 
45 12 20 34 54 74 89 97 99 45 12 19 33 52 72 88 96 99 
so 13 21 37 58 79 92 98 • so 12 20 36 57 77 91 98 * 
60 13 24 43 67 86 96 99 60 13 23 41 65 85 96 99 
~ 
70 14 26 48 74 91 98 * 
70 13 25 47 72 90 9a * 
8o 14 29 54 8o 95 99 8o 14 28 52 78 94 99 
90 IS 31 59 85 97 • 90 14 30 57 83 96 * 
100 IS 34 64 88 98 100 15 33 62 87 9a 
120 16 39 72 94 99 120 16 38 70 93 99 
l"<l 18 44 79 97 * 
l"<l 17 42 77 96 * 
160 19 49 as 9a 160 18 47 a) 98 
ISO 20 54 89 99 180 19 52 a8 99 
200 21 58 92 * 
200 20 57 91 * 
250 24 69 97 250 23 67 96 
300 27 77 99 300 26 75 99 
350 31 84 * 
350 29 82 99 
400 34 88 400 33 87 
500 40 95 500 39 94 
600 47 9a 600 45 97 
700 53 99 700 51 99 
aoo 58 * BoO 57 * 
900 54 900 62 
1000 69 1000 67

Table 7.3.39 Table 7. ).ItO 
Power of X2 test U a • .10, u • 12 Power of X2 test at a • • 10, u • 16 
w w 
---
N .10 .zo .30 .ItO .so .60 .70 .80 .90 N .10 .20 .30 .40 .so .60 • 70 .80 .90 
zs II 14 Zl 31 44 sa 73 as 92 zs II 14 19 28 39 53 67 80 90 
30 II IS 23 35 51 67 al 91 97 30 II IS 21 3Z 46 61 76 a a 95 
35 II 16 Z6 40 57 74 a? 95 ga 35 II IS 23 36 52 69 83 93 97 
ItO 12 17 za 44 63 80. 9Z 97 99 ItO II 16 Z6 ItO sa 75 88 96 99 
45 12 18 31 49 69 85 95 99 • 45 12 17 Z8 44 63 al 92 98 99 
so 12 19 33 53 74 89 97 99 so IZ 18 30 48 68 85 95 99 • 60 13 zz 39 61 8Z 94 99 • 60 12 zo 35 56 77 92 9a " 70 13 24 44 69 88 97 * 70 13 zz 39 63 84 95 99 
~ 
80 14 26 49 75 9Z 99 ao 13 Z4 44 70 89 9a • 
90 14 za 54 80 95 99 90 13 Z6 49 75 93 99 
100 14 31 sa as 97 * 100 14 za 53 8o 95 99 
IZO IS 35 67 91 99 IZO IS 3Z 61 a a 9a • litO 16 40 74 95 * litO IS 36 69 93 99 
160 17 44 80 97 160 16 ItO 75 96 • 180 Ia 49 as 99 180 17 44 a! 9a 
zoo 19 53 89 99 zoo 18 4a as 99 
zso zz 63 95 * zso zo sa 93 * 300 25 7Z ga 300 23 
" 
97 
350 28 79 99 350 zs 74 99 
ltOO 31 as • ltOO 2a 80 99 
500 36 92 500 33 a9 * 600 42 96 600 38 94 
700 4a 98 700 43 97 
800 53 99 800 4a 99 
900 sa • 900 53 99 
1000 63 1000 sa *

Teble 7.3.41 Table 7.).42 
P-r of x2 test et e • • 10, u • 20 Power of X2 test et e • • 10, u • 24 
w w 
H .10 .20 .)0 .40 .so .60 .70 .so .90 H .10 .20 ·30 .40 .so .60 .]0 .so .90 
25 II 13 18 26 36 49 63 76 86 25 II 13 17 24 34 46 59 72 84 30 II lit 20 29 ltZ 57 72 84 93 30 II 
'" 
19 27 39 53 68 81 91 35 II IS 22 33 48 64 79 90 96 35 II 14 21 31 ItS 6f 76 88 95 40 II 16 24 37 53 71 85 94 98 ItO II IS 22 34 so 67 82 92 97 ItS II 16 26 Ito 59 77 90 97 99 ItS II 16 Zit 38 ss 73 87 95 99 
so 12 17 28 ltlt 61t 82 93 98 * so II 16 26 41 60 78 91 97 99 60 12 19 32 52 73 89 97 99 60 12 18 30 48 69 86 96 99 • 70 12 20 36 59 8o 94 99 * 70 12 19 34 ss 77 92 98 * 80 13 22 40 65 86 97 99 80 12 20 38 61 83 97 9!1 90 13 24 ItS· 71 90 98 • 90 13 22 42 66 88 !18 • 
100 13 26 49 76 93 99 100 13 24 46 72 92 99 120 14 29 57 84 97 • 120 
'" 
27 53 81 96 • 140 IS 33 64 90 99 140 
'" 
31 61 88 98 160 16 37 71 91t • 160 IS 34 67 !12 99 180 
" 
40 71 97 ISO 16 38 73 95 * 
200 17 
"" 
82 98 200 16 41 78 97 250 19 53 go * 250 18 so 88 99 300 21 62 95 300 20 sa 91t • 350 23 70 98 350 22 
" 
97 ltOO 26 76 99 400 24 72 99 
soo 30 86 * 500 28 83 * 600 35 92 600 32 90 700 40 96 700 37 96 800 
"" 
98 800 
"' 
98 900 49 99 900 
"' 
99 1000 53 * 1000 50 *

7.3 POWER TABLES 249 
Note that although all the tables begin at N = 25, for the Case 0 and Case 1 
application of x2 of this chapter, samples of this size will yield tests of dubious 
validity as u increases. See Section 7.4 for discussion and references on this 
point. 
The values in the body of the tables are the power times 100, i.e., the 
percent of tests carried out under the specified conditions which will result 
in the rejection of the null hypothesis. They are rounded to the nearest unit, 
and they are generally accurate to within ± 1 as tabled. 
7 .3.1 CASE 0: GOODNESS OF FIT TESTS. By the way of review: In Case 0, 
the H0 is a set of proportions (P01) in m categories which reflect no effect 
in a way appropriate to the problem. The H 1 is another set of proportions 
(Pu) in the m categories which collectively reflect the effect. Each category 
contributes a value (P u - P 01) 2 /P 01 to a total, whose square root, w, indexes 
the ES. The u for a given problem is m- 1, unless there are further con
straints due to parameter estimation, as e.g., in fitting a normal distribution, 
where u = m- 3 (see Section 7.2.1 and references). 
mustrative Examples 
7.1 A market researcher is seeking to determine the relative preference 
by consumers among four different package designs for a new product. He 
arranges to have a panel of 100 consumers each select the single design he 
prefers over the rest. He performs a x2 test at a = .05 on the preference 
distribution against a null hypothesis of equal preference, i.e., 
A B C D 
H 0 : .25 .25 .25 .25 
What is the power of this test, if in fact, in the population, the actual distri
bution is 
A B C D 
H 1 : .3750 .2()83 .2083 .2083 ? 
First, one finds w for this alternative [formula (7 .2.1)]: 
w - J(.3750 - .2500)2 3(.2083 - .2500)2 -
- .2500 + .2500 - ·289· 
The degrees of freedom, u, for this application is m - 1 = 3, there being only 
one constraint on the freedom of the category P values to vary, namely the 
requirement that they sum to 1.00. Thus, the summary of his specifications is 
a= .05, U=3, W= .289, N = 100.

250 7 CHI-SQUARE TESTS FOR GOODNESS OF FIT AND CONTINGENCY TABLES 
In Table 7.3.17 for a= .05 and u = 3 at row N = 100, we find power for 
column w = .20 to be .36 and for w = .30 to be .71. Linear interpolation 
yields (approximate) power of 
(.289- .20) 
.36 + (.30- .20) (.71 - .36) = .36 + .31 = .67. 
Thus, if H 1 is true, or for any other H 1 which yields a w = .289, the market 
researcher has about a 2 in 3 chance of rejecting the null hypothesis of equal 
preference in the population among the four designs. 
7.2 A psychometrician needs to determine whether a population dis
tribution of scores on a psychological test under development is normal. 
He secures a random sample of 200 Ss, and by methods described by Hays 
(1981, pp. 542-544) determines that for 9 step intervals of his score distribu
tion, a normal distribution would have the following proportions in succes
sive intervals : 
H0 : .020 .051 .118 .195 .232 .195 .118 .051 .020 
After experimenting with several alternate population distributions, he con
cludes that he wishes to be able to detect a departure from normality of 
w = .20. Since the burden of" proof" of normality is his, he selects a = .10 
as his significance criterion in order to be lenient in his rejection of the null 
hypothesis of normality. Under these conditions, what is the power of his x2 
test for goodness of fit to normality? 
To determine the u, consider that in the fitting of the normal distribution 
to his sample values, in addition to the usual constraint of summation of the 
proportions to .1 00, he has estimated from his sample two population para
meters, the mean and standard deviation. Thus, his degrees of freedom are 
u = m - 3 = 9 - 3 = 6. 
The specifications for the power of the x2 test are: 
a= .10, u =6, W=.20, N = 200. 
In Table 7.3.34 (for a= .10, u = 6) for column w = .20, row N = 200, he 
finds power= .66. Under the circumstances, he might consider that, given a 
departure of w = .20 from normality, a probability of rejection of normality 
of only .66 might not be sufficient. 
7.3.2 CASE 1: CONTINGENCY TESTS. In Case I, we deal with a two-way 
table of variables Rand K which has rk = m cells, each containing a propor
tion of the population. The m null-hypothetical proportions Po; are those 
which reflect no association between R and K and are found as products 
of the marginal proportions, as in Table 7.2.2. The alternate-hypothetical

7.3 POWER TABLES 251 
proportions Po; are another set which then necessarily reflect some associa
tion, of greater or lesser degree. The amount of association or departure 
from H 0 is found as in Case 0, i.e., each of the m cells contributes a value 
(Pu- P0 ;)2/P0 ; to a total whose square root is w. The u for a given problem 
is (r- l)(k- 1). Such problems can be viewed equally as concerning asso
ciation between R and K or as concerning differences among the r subpopula
tions in distributions over the k categories (or k subpopulations over the r 
categories). 
Illustrative Examples 
7.3 A political scientist is studying the relationship between sex and 
political preference (Democrat, Republican, Independent) for a certain popu
lation. Assume that she knows, or can estimate, the marginals, i.e., the pro
portions of men and women voters, and the proportions of each political 
preference in the population. She has available a sample of N = 140 voters 
for the x2 contingency test, which she performs at the a = .01 significance 
level. Her null hypothesis is expressed by the P01 in Table 7 .2.2 above, which 
reflects no association between voter sex and politial preference or, equiva
lently, no sex difference in political preference distribution. The degrees of 
freedom for the test, u = (2- 1)(3 - l) = 2. If the joint proportions in the 
population are the P u of Table 7 .2.1, what is the power of the test? It has 
been shown above (Section 6.2) that the ES of the departure of the Pu from 
the Po; is w = .346. Then, 
a= .01, u =2, w = .346, N = 140. 
Table7.3.2(fora = .Ol)atu = 2, N = 140, powerforw = .30is .75and 
for w = .40, .97. Linear interpolation gives the (approximate) power for w 
= .346as 
(.346- .30) 
.75 + (.40- .30) (.97- .75) = .85. 
Thus, if the population proportions are as in Table 7.2.1, or for any other 
set of values yielding w = .346, the probability of rejecting the hypothesis of 
no association at a= .01 using 140 respondents is .85. 
7.4 A clinical psychologist is studying the predictive validity of a new 
psychodiagnostic procedure administered to patients upon admission to a 
psychiatric hospital, using as a criterion final psychiatric diagnosis. Assume 
that 80 patients are classified into the diagnostic categories "brain damaged," 
"functional psychotic," and" psychoneurotic," both by the psychodiagnostic 
procedure and by the final diagnosis. The contingency table for assessing pre-

252 7 CHI-SQUARE TESTS FOR GOODNESS OF FIT AND CONTINGENCY TABLES 
dictive validity will thus be a 3 x 3 table, with u = (3- 1)(3 - I)= 4. If the 
degree of association in the population is indexed by a Cramer 4>' of .20, what 
is the power of a x2 test using a = .05 as the significance criterion? 
To be used in the power tables, the 4>' must be converted into its w equiva
lent. From formula (7.2.7), noting that r( = k) = 3, we find w = .20j3 - 1 = 
.283. The specifications, then, are: 
a= .05, U=4, w = .283, N =80. 
In Table 7.3.18 (for a= .05, u = 4) for row N = 80, we find power at 
w = .20 to be .26 and at w = .30 to be .55. Interpolating linearly for w = .283, 
power is found to be approximately 
(.283- .20) 
.26 + (.30 - .20) (.55 - .26) = .50. 
Thus, at the level of association of 4>' = .20 posited for the population, it is 
a "toss-up" whether a contingency test significant at a = .05 will result with 
N =80. 
7.5 A community psychiatry research team undertakes an inquiry into 
the association between religious-ethnic group ( r = 5) and type of diagnosis 
given (k = 6) in a statewide population of child clinic referrals. Data are 
available for N = 400 referrals. If the degree of association is small (w = .10; 
C = .100; cfo' = .050 from Table 7.2.3), what is the power of a x2 test per
formed at the 0.1level? For this large table, u is equal to (5- 1)(6- 1) = 20. 
The specifications, in summary form, are 
a= .01, u =20, W= .10, N =400. 
In Table 7.3.13 for a= .01 and u = 20, column w = .10, and row N = 
400, we find power to be .05( !). Note that even if the lenient a = .10 criterion 
is used instead (Table 7.3.41), power is still only .26. If the actual association 
is "medium" w = .30, and from Table 7.2.3, C = .287, 4>' = .150), at a= .01, 
power is .92 and at a= .05, power is .98. 
7.4 SAMPLE SIZE TABLES 
The sample size tables for this section are given on pages 253-267. 
The tables in this section give values for the significance criterion (a), 
the degrees of freedom (u), the ES to be detected (w), and the desired power. 
The necessary total sample size N then may be found. As with the other 
sample size tables in this handbook, they will be used primarily in the plan
ning of experiments where they provide a basis for the decision as to the 
sample size to use.

7.4 SAMPLE SIZE TABLES 253 
TABLE 7.4.1 
N TO DETECT W BY X2 AT&= .01, u = ), 2, 3 
.!!...:..J. w 
Power .10 .20 . 30 .40 .so .60 . 70 .80 .90 
.25 362 90 40 23 14 10 7 6 4 
.so 664 166 74 41 27 18 14 10 8 
.60 BOO 200 89 50 32 22 16 13 10 
2/3 904 226 100 56 36 25 18 14 11 
• 70 961 240 107 60 38 27 20 15 12 
• 75 1056 264 117 66 42 29 22 17 13 
.80 1168 292 130 73 47 32 24 18 14 
.85 1305 326 145 82 52 36 27 20 16 
.90 1488 372 165 93 60 41 30 23 18 
.95 1781 445 198 111 71 49 36 28 22 
-99 2403 601 267 150 96 67 49 38 30 
~ 
w 
Power .10 .20 .30 .40 .so .60 . 70 .80 .90 
.25 467 117 52 29 19 13 10 7 6 
.so 819 205 91 51 33 23 17 13 10 
.60 975 244 108 61 39 27 20 15 12 
2/3 1092 273 121 68 44 30 22 17 13 
-70 1157 289 129 72 46 32 24 18 14 
• 75 1264 316 140 79 51 35 26 20 16 
.80 1388 347 154 87 56 39 28 22 17 
.85 1540 385 171 96 62 43 31 24 19 
.90 1743 436 194 109 70 48 36 27 22 
-95 2065 516 229 129 83 57 42 32 25 
.99 2742 685 305 171 110 76 56 43 34 
.!!....!...l. w 
Power .10 .20 .30 .40 .so .60 • 70 .80 .90 
.25 544 136 60 34 22 15 11 8 7 
.so 931 233 103 58 37 26 19 15 11 
.60 1101 275 122 69 44 31 22 17 14 
2/3 1227 307 136 77 49 34 25 19 15 
.70 1297 324 144 81 52 36 26 20 16 
• 75 1412 353 157 88 56 39 29 22 17 
.80 1546 386 172 97 62 43 32 24 19 
.85 1709 427 190 107 68 47 35 27 21 
.90 1925 481 214 120 77 53 39 30 24 
-95 2267 567 252 142 91 63 46 35 28 
-99 2983 746 331 186 119 83 61 47 37

254 7 CHI-SQUARE TESTS FOR GOODNESS OF FIT AND CONTINGENCY TABLES 
TABLE 7.4.2 
N TO DETECT W BY X2 AT a= .01, U = 4, 5, 6 
~ w 
Power .10 .20 .30 .ItO .so .60 • 70 .so .90 
.zs 607 152 67 38 24 17 12 9 7 
.so 1023 256 114 64 41 28 21 16 13 
.60 1204 301 134 75 48 33 25 19 15 
2/3 1338 335 149 Bit Sit 37 27 21 17 
.70 1412 353 157 88 56 39 29 22 17 
·75 1534 383 170 96 61 43 31 24 19 
.so 1648 412 183 103 66 46 34 26 20 
.as 1847 462 205 115 74 51 38 29 23 
.90 2074 518 230 130 83 58 lt2 32 26 
.95 2433 608 270 152 97 68 50 38 30 
-99 31SO 795 353 199 127 88 65 50 39 
.!!....=J. w 
Power .10 .20 .)0 .ItO .so .60 • 70 .80 .90 
.zs 663 166 71t 41 27 18 11t 10 8 
.so 1103 276 123 59 44 31 23 17 lit 
.60 1294 323 141t 81 52 36 26 20 16 
2/3 llt)lt 359 159 90 57 ItO 29 22 18 
• 70 1512 378 168 91t 60 lt2 31 Zit 19 
• 75 161!0 410 182 102 66 46 33 26 20 
.80 1787 lflt7 199 112 71 50 36 28 22 
.as 1966 492 218 123 79 55 Ito 31 24 
.90 2203 551 245 138 88 61 45 34 27 
-95 2576 61tlt 28, 161 103 72 53 ItO 32 
.99 3350 837 372 209 134 93 68 52 41 
.!L!...! w 
Power .10 .20 .30 .Ito .so .60 .70 .so .go 
.25 713 178 79 ItS 29 20 15 II 9 
.so 1175 291t 131 73 lt7 33 24 18 15 
.60 1371t )It) 153 86 55 38 28 21 17 
2/3 1521 380 169 95 61 lt2 31 21t 19 
.70 1601 ltoo 178 100 61t ltlt 33 25 20 
• 75 1734 lt31t 193 108 69 ItS 35 27 21 
.so 1887 lt72 210 JIB 75 52 39 29 23 
.as 2073 518 230 130 83 58 lt2 32 26 
.90 2318 sao 258 I ItS 93 61t lt7 36 29 
.95 270it 676 300 169 108 75 55 lt2 33 
.99 3502 876 389 219 litO 97 71 55 lt3

7.4 SAMPLE SIZE TABLES 155 
TABLE 7.4.3 
N TO DETECT W BY X2 AT a= .OJ, U = 7, 8, 9 
.!!...=.-I w 
Power .10 .20 .30 .40 .so .60 . 70 .80 .go 
.25 758 190 84 47 30 21 15 12 9 
.so 1241 310 138 78 50 34 25 19 15 
.60 1447 362. 161 90 58 Ito 30 2.3 18 
2/3 1599 ltoo 178 100 64 
"" 
33 25 20 
.70 1683 421 187 105 67 47 34 26 21 
• 75 1820 455 202 lilt 73 51 37 28 22 
.80 1979 495 220 124 79 55 Ito 31 24 
.85 2171 543 241 136 87 60 
"" 
34 27 
.90 2424 606 269 151 97 67 49 38 30 
.95 2821 705 313 176 113 78 58 44 35 
.99 3641 910 405 22.8 146 101 74 57 ItS 
~ w 
Power .to .20 .30 .40 .so .60 . 70 .80 .90 
.25 801 200 89 50 32 22 16 13 10 
.so 1302 325 145 81 52 36 27 20 16 
.60 1515 379 168 95 61 42 31 24 19 
2/3 1673 418 186 105 67 46 34 .2.6 21 
.70 1759 440 195 110 70 49 36 27 22 
.75 1900 475 2.11 119 76 53 39 30 23 
.so 2064 516 229 129 83 57 42 32 25 
.85 2261 565 251 141 90 63 46 35 28 
.90 2521 630 280 158 101 70 51 39 31 
.95 2929 732 325 183 117 81 60 46 36 
.99 3769 942 419 236 151 lOS 77 59 47 
~ w 
Power .10 .20 .30 .40 .so .60 • 70 .80 .90 
.25 840 210 93 53 34 23 17 13 10 
.so 1359 340 151 85 54 38 28 21 17 
.60 1579 395 175 99 63 44 32 2.5 19 
2/3 1741 435 193 109 70 48 36 27 21 
. 70 1830 457 203 lilt 73 51 37 29 23 
• 75 1975 494 219 123 79 55 ItO 31 24 
.80 2143 536 238 134 86 60 
"" 33 26 
.as 2346 586 2.60 147 94 65 48 37 29 
.90 2612. 653 290 163 JOlt 73 53 41 32 
.95 3030 758 337 189 121 84 62 47 37 
.99 3889 972. 432 243 156 108 79 61 48

256 7 CHI-SQUARE TESTS FOR GOODNESS OF FIT AND CONTINGENCY TABLES 
TABLE 7.4.4 
N TO DETECT W BY Xz AT a= .01, u = 10, 12, 16 
~ w 
Power .10 .20 .)0 .Ito .so .60 • 70 .so .go 
.25 877 219 97 55 35 24 18 lit II 
.so lit I) 353 157 88 57 39 29 22 17 
.60 16)9 410 182 102 66 46 )) 26 20 
2/) 1805 451 201 II) 72 50 37 28 22 
.70 1896 474 211 119 76 53 39 )0 2) 
• 75 2046 511 227 128 82 57 42 )2 25 
.so 2218 554 246 1)9 89 62 ItS 35 27 
.85 2425 606 269 152 97 67 49 )8 )0 
.90 2698 675 300 169 108 75 55 42 33 
.95 3126 781 347 195 125 87 64 49 39 
.99 4002 1001 445 250 160 Ill 82 6) 49 
.!!..:.....!! w 
Power .10 .20 .30 .Ito .so .60 • 70 .80 .90 
.25 995 249 Ill 62 ItO 28 20 16 12 
.so 1513 378 168 95 61 42 )I 24 19 
.60 1750 438 194 109 70 49 36 27 22 
2/3 1925 481 214 120 77 53 39 30 Zit 
.70 2020 505 224 126 81 56 41 32 25 
• 75 2177 544 242 136 87 60 44 34 27 
.80 2356 589 262 147 94 65 48 37 29 
.85 2573 64) 286 161 103 71 53 40 32 
.90 2858 714 318 179 114 79 58 45 35 
.95 3302 826 367 206 132 92 67 52 41 
.99 4211 1053 468 263 168 117 86 66 52 
.!!...:...1i w 
Power .10 .20 .30 .40 .so .60 • 70 .80 .90 
.25 1072 268 119 67 43 30 22 17 13 
.so 1690 422 188 106 68 47 34 26 21 
.60 1948 487 216 121 78 54 Ito 30 24 
2/3 2137 534 237 134 85 59 
"" 
33 26 
. 70 2240 560 249 litO 90 62 46 35 28 
. 75 2408 602 268 150 96 67 49 38 30 
.80 2601 650 289 163 JOlt 72 53 41 32 
.as 2834 709 315 177 113 79 58 
"" 
35 
.90 3139 785 349 196 126 87 64 49 39 
.95 3614 903 402 226 145 100 74 56 45 
.99 4580 1145 509 286 183 127 93 72 57

7.4 SAMPLE SIZE TABLES 257 
TABLE 7.4.5 
N TO DETECT W BY X2 AT a= .01, U = 20,24 
.!!....!...1!!. w 
Power .10 .20 .30 .Ito .so .60 • 70 .80 .go 
.25 1181 295 131 71t lt7 33 24 18 15 
.so 1845 461 205 115 71t 51 38 29 23 
.60 2121 530 236 133 85 59 lt3 33 26 
2/3 2322 581 258 llt5 93 65 lt7 36 29 
.70 2lt32 608 270 152 97 68 50 38 30 
.75 2611 653 290 163 10it 73 53 lt1 32 
.so 2816 704 313 176 113 78 57 
"" 
35 
.85 3063 766 31t0 191 123 85 63 ItS 38 
.90 3385 81t6 376 212 135 94 69 53 lt2 
.95 3886 972 432 21t3 155 108 79 61 ItS 
.99 4903 1226 SitS 306 196 136 100 77 61 
~ w 
Power .10 .20 .30 .Ito .so .60 • 70 .so .go 
.25 12SO 320 142 80 51 36 26 20 16 
.so 1986 496 221 124 79 55 lt1 31 25 
.60 2278 569 253 142 91 63 lt6 36 28 
2/3 2490 622 277 156 100 69 51 39 31 
• 70 2606 651 290 163 10it 72 53 It I 32 
• 75 2794 699 310 175 112 78 57 
"" 
31t 
.so 3010 753 331t 188 120 84 61 lt7 37 .as 3269 817 363 20it 131 91 67 51 ItO 
.90 3607 902 ItO I 225 lltlt 100 71t 56 Its 
·95 ltl32 1033 459 258 165 liS 84 65 51 
.99 5193 1298 577 325 208 lltlt 106 81 61t

258 7 CHI-SQUARE TESTS FOR GOODNESS OF FIT AND CONTINGENCY TABLES 
TABLE 7.4.6 
N TO DETECT W BY X2 AT a= .05, U= 1, 2, 3 
.!!...=-1. w 
Power .10 .20 .30 .Ito .so .60 . 70 .80 .90 
.25 165 ltl 18 10 7 5 3 3 2 
.so 381t 96 lt3 21t 15 II 8 6 5 .60 lt90 122 54 31 20 lit 10 8 6 
2/3 571 llt2 63 36 23 16 12 9 7 
.70 617 151t 69 39 25 17 13 10 8 
-75 691t 175 77 lt3 28 19 lit 11 9 .80 785 196 87 lt9 31 22 16 12 10 
.85 898 221t 100 56 36 25 18 lit 11 
.90 1051 263 117 66 lt2 29 21 16 13 
.95 1300 325 Jltlt 81 52 36 27 20 16 
.99 1837 It 59 201t I 15 73 51 37 29 23 
~ 
w 
Power .10 .20 .30 .Ito .so .60 • 70 .80 .90 
.25 226 56 25 lit 9 6 5 It 3 
.so lt96 121t 55 31 20 lit 10 8 6 
.60 621 155 69 39 25 17 13 10 8 
2/3 717 179 80 lt5 29 20 15 II 9 
• 70 770 193 86 ItS 31 21 16 12 10 
-75 859 215 95 54 34 24 18 13 II 
.80 961t 241 107 60 39 27 20 15 12 
.85 1092 273 121 68 44 30 22 17 13 
.90 1265 316 lit I 79 51 35 26 20 16 
-95 1544 386 172 97 62 lt3 32 24 19 
.99 2140 535 238 134 86 59 lt4 33 26 
!!..:...1. w 
Power .10 .20 .30 .Ito .so .60 • 70 .80 .90 
.25 258 65 29 16 10 7 5 4 3 
.so 576 lltlt 61t 36 23 16 12 9 7 .60 715 179 79 Its 29 20 15 11 9 
2/3 820 205 91 51 33 23 17 13 10 
• 70 879 220 98 55 35 24 18 14 II 
• 75 976 21tlt 108 61 39 27 20 15 12 
.80 1090 273 121 68 lt4 30 22 17 13 
.85 1230 308 137 77 lt9 31t 25 19 15 
.90 1417 351t 157 89 57 39 29 22 17 
-95 1717 429 191 107 69 48 35 27 21 
-99 2352 588 261 Jlt7 94 65 48 37 29

7.4 SAMPLE SIZE TABLES 259 
TABLE 7.4.7 
N TO DETECT W BY X2 AT a= .05, U = 4, 5, 6 
.!L!....!!. 
w 
Power .10 .20 .30 .40 .so .60 . 70 .80 .90 
.25 308 n 34 19 12 9 6 5 4 
.50 642 160 71 40 26 18 13 10 8 
.60 792 198 88 50 32 22 16 12 10 
2/3 911 228 101 57 36 25 19 14 11 
. 70 968 242 108 61 39 27 20 15 12 
.75 1072 268 119 67 43 30 22 17 13 
.80 1194 298 133 75 48 33 24 19 15 
.85 1342 336 149 84 54 37 27 21 17 
.90 1540 385 171 96 62 43 31 24 19 
.95 1857 464 206 116 74 52 38 29 23 
.99 2524 631 280 158 101 70 52 39 31 
~ 
w 
Power .10 .20 . 30 .40 .so .60 . 70 .so .90 
.25 341 85 38 21 14 9 7 5 4 
.so 699 175 78 44 28 19 14 11 9 
.60 859 215 95 54 34 24 18 13 II 
213 979 245 109 61 39 27 20 15 12 
. 70 1045 261 116 65 42 29 21 16 13 
. 75 1155 289 128 72 46 32 24 18 14 
.80 1283 321 143 80 51 36 26 20 16 
.8s 1439 360 160 90 58 40 29 22 18 
.90 1647 412 183 103 66 46 34 26 20 
.95 1978 494 220 124 79 55 40 31 24 
.99 2673 668 297 167 107 74 55 42 33 
u = 6 
w 
Power .10 .20 . 30 .40 .so .60 . 70 .so .90 
.25 370 92 41 23 15 10 8 6 5 .so 750 188 83 47 30 21 15 12 9 .60 919 230 102 57 37 25 19 14 11 
2/3 1044 261 116 65 42 29 21 16 13 
• 70 1114 279 124 70 45 31 23 17 14 
• 75 1229 307 137 77 49 34 25 19 15 
.80 1362 341 151 85 54 38 28 21 17 
.as 1526 381 170 95 61 42 31 24 19 
.90 1742 435 194 109 70 48 36 27 22 
.95 2086 521 232 130 83 58 43 33 26 
.99 2805 701 312 175 112 78 57 44 35

260 7 CHI-SQUARE TESTS FOR GOODNESS OF FIT AND CONTINGENCY TABLES 
TABLE 7.4.8 
N TO DETECT W BY X2 AT a= .05, U = 7, 8, 9 
~ 
w 
Power • 10 .20 .30 .Ito .so .60 • 70 .80 .90 
.25 397 99 44 25 16 II 8 6 5 
.so 797 199 89 50 32 22 16 12 10 
.60 973 243 108 61 39 27 20 15 12 
2/3 1104 276 123 69 44 31 23 17 14 
.]0 1177 294 131 74 lt7 33 24 18 15 
• 75 1296 324 lltlt 81 52 36 26 20 16 
.80 1435 359 159 90 57 4o 29 22 18 
.85 1604 ItO I 178 100 64 45 33 25 20 
.90 1828 457 203 114 73 51 37 29 23 
.95 2184 546 243 136 87 61 ItS 34 27 
.99 2925 731 325 183 117 81 60 46 36 
.\!...!..! w 
Power • 10 .20 .30 .40 .so .60 • 70 .80 .90 
.25 422 105 47 26 17 12 9 7 5 
.su 840 210 93 53 34 23 17 13 10 
.60 1024 256 114 64 41 28 21 16 13 
2/3 1160 290 129 72 46 32 24 18 14 
.70 1235 309 137 77 49 34 25 19 15 
• 75 1359 340 151 85 54 38 28 21 17 
.so 1502 376 167 94 60 42 31 23 19 
.85 1677 419 186 105 67 47 34 26 21 
.90 1908 477 212 119 76 53 39 30 24 
.95 2274 569 253 Jlt2 91 63 46 36 28 
.99 3036 759 337 189 121 84 62 47 37 
~ 
w 
Power .10 .20 .30 .40 .so .60 • 70 .80 .90 
.25 445 Ill 49 28 18 12 9 7 5 
.so 881 220 98 55 35 24 13 14 11 
.60 1071 268 119 67 43 30 22 17 13 
213 1212 303 135 76 48 34 25 19 15 
.]0 1289 322 143 81 52 36 26 20 16 
.• 75 1417 354 157 89 57 39 29 22 17 
.lio 1565 391 174 98 63 43 32 24 19 
.as 1745 436 194 109 70 48 36 27 22 
.90 1983 496 220 124 79 55 40 31 24 
.95 2359 590 262 147 94 66 48 37 29 
.99 3139 785 349 196 126 87 64 49 39

7.4 SAMPLE SIZE TABLES 261 
TABLE 7.4.9 
N TO DETECT W BY X2 AT a= .05, U = 10, 12, 16 
~ 
w 
Power .10 .20 .30 .40 .so .60 .70 .80 .90 
.25 467 117 52 29 19 13 10 7 6 
.so 919 230 102 57 37 26 19 14 11 
.60 1115 279 124 60 45 31 23 17 14 
2/3 1260 315 140 79 50 35 26 20 16 
. 70 1340 335 149 84 54 37 27 21 17 
.75 1472 368 164 92 59 41 30 23 18 
.so 1624 406 180 102 65 45 33 25 20 
.85 1809 452 201 113 72 50 37 28 22 
.90 2053 513 228 128 82 57 42 32 25 
.95 2438 610 271 152 98 68 50 38 30 
.99 3236 809 360 202 129 90 66 51 40 
.!!...:..11. 
w 
Power .10 .20 . 30 .40 .so .60 . 70 .80 .90 
.25 508 127 56 32 20 14 10 8 6 
.so 990 248 110 62 40 28 20 15 12 
.60 1198 299 133 75 48 33 24 19 15 
2/3 1351 338 150 84 54 38 28 21 17 
• 70 1435 359 159 90 57 40 29 22 18 
. 75 1574 393 175 98 63 44 32 25 19 
.80 1734 433 193 108 69 48 35 27 21 
.as 1928 482 214 120 77 54 39 30 24 
.90 2183 546 243 136 87 61 45 34 27 
.95 2586 646 287 162 103 72 53 40 32 
.99 3416 854 380 214 137 95 70 53 42 
.!:!...=..li 
w 
Power .10 .20 .30 .40 .so .60 . 70 .80 .90 
.25 581 145 65 36 23 16 12 9 7 
.so 1116 279 124 70 45 31 23 17 14 
.60 1343 336 149 84 54 37 27 21 17 
2/3 1511 378 168 94 60 42 31 24 19 
. 70 1603 401 178 100 64 45 33 25 20 
.]5 1753 438 195 110 70 49 36 27 22 
.so 1927 482 214 120 77 54 39 30 24 
.as 2137 534 237 134 f35 59 44 33 26 
.90 2412 603 268 151 96 67 49 38 30 
.95 2845 711 316 178 114 79 58 44 35 
.99 3733 933 415 233 149 104 76 58 46

262 7 CHI-SQUARE TESTS FOR GOODNESS OF FIT AND CONTINGENCY TABLES 
TABLE 7.4.10 
N TO DETECT W BY X2 AT a= .05, U = 20, 24 
u - 20 
w 
Power .10 .20 .30 .40 .so .60 . 70 .80 .90 
.25 646 161 72 40 26 18 13 10 8 
.so 1226 307 136 77 49 34 25 19 15 
.60 1471 368 163 92 59 41 30 23 18 
2/3 1651 413 183 103 66 46 34 26 20 
·.70 1750 437 194 109 70 49 36 27 22 
-75 1911 478 212 119 76 53 39 30 24 
.so 2096 524 233 131 84 53 43 33 26 
.85 2320 580 258 145 93 64 47 36 29 
.90 2613 653 290 163 105 73 53 41 32 
.95 3072 768 341 192 123 85 63 48 38 
.99 4010 1002 446 251 160 111 82 63 50 
u - 24 
w 
Power .10 .20 . 30 .40 .so .60 . 70 .80 .90 
.25 704 176 78 44 28 20 14 II 9 .so 1326 331 147 83 53 37 27 21 16 
.60 1587 397 176 99 63 44 32 25 20 
2/3 1778 444 198 111 71 49 36 28 22 
.]0 1882 470 209 118 75 52 38 29 23 
. 75 2053 513 228 128 82 57 42 32 25 
.so 2249 562 250 141 90 62 46 35 28 
.as 2484 621 276 155 99 59 51 39 31 
.90 2794 698 310 175 112 78 57 44 34 
.95 3276 819 364 205 131 91 67 51 40 
.99 4259 1065 473 266 170 118 87 67 53

7.4 SAMPLE SIZE TABLES 263 
TABLE 7.4.11 
N TO DETECT w BY X2 AT a= .10, u =I, 2, 3 
~ w 
Power • 10 .20 . 30 .Ito .so .60 :7o .so .90 
.25 91 23 10 6 It 3 2 I I 
.so 270 68 30 17 II 8 6 It 3 
.60 360 90 ItO 23 14 10 7 6 It 
2/3 430 JOB 48 27 17 12 _9 7 5 
• 70 470 118 52 29 19 13 10 7 6 
. 75 538 134 60 34 22 15 11 8 7 .so 618 155 69 39 25 17 13 10 8 
. 85 719 180 80 ItS 29 20 15 11 9 
.90 856 214 95 53 34 24 17 13 11 
.95 1082 271 120 68 43 30 22 17 13 
.99 1577 394 175 99 63 ltlt 32 25 19 
.!!..-=....1. w 
Power • 10 .20 .30 • Ito .so .60 . 70 • .so .90 
.25 127 32 lit 8 5 It 3 2 2 
.so 356 89 ItO 22 14 10 7 6 It 
.60 465 I 16 52 29 19 13 9 7 6 
2/3 550 137 61 34 22 15 II 9 7 
.70 597 149 66 37 24 17 12 9 7 
.75 677 169 75 42 27 19 lit 11 8 
.80 771 193 86 48 31 21 16 12 10 
.as 888 222 99 55 36 25 18 14 II 
.90 1046 261 116 65 42 29 21 16 13 
.95 1302 326 145 81 52 36 27 20 16 
.99 1856 464 206 116 74 52 38 29 23 
!:!...:....1. w 
Power .10 .20 .JO .40 .so .60 . 70 .so .90 
.25 155 39 17 10 6 4 3 2 2 
.so 418 104 46 26 17 12 9 7 5 .60 541 135 60 34 22 15 II 8 7 
2/3 636 159 71 Ito 25 18 I 3 10 8 
. 70 688 172 76 43 28 19 lit 11 8 
. 75 776 194 86 49 31 22 16 12 10 
.bo 880 220 98 55 35 24 18 14 II 
.85 1008 252 I 12 63 Ito 28 21 16 12 
.90 1180 295 131 74 47 33 24 18 15 
.95 1457 364 162 91 58 40 30 23 18 
.99 2051 513 228 128 82 57 42 32 25

264 7 CHI-SQUARE TESTS FOR GOODNESS OF FIT AND CONTINGENCY TABLES 
TABLE 7.4.12 
N TO DETECT W BY X2 AT a= .10, U = 4, 5, 6 
!L!...!:!. 
w 
Power .10 .20 .30 .Ito .so .60 • 70 .80 .90 
.25 178 44 20 II 7 5 It 3 2 
.so 469 117 52 29 19 13 10 7 6 
.60 604 151 67 38 24 17 12 9 7 
2/3 706 176 78 44 28 20 14 II 9 
.70 763 191 85 48 31 21 16 12 9 
• 75 857 214 95 54 34 24 17 13 II 
.80 968 242 108 61 39 27 20 15 12 
.85 1105 276 123 69 44 31 23 17 14 
.90 1288 322 143 81 52 36 26 20 16 
.95 1583 396 176 99 63 44 32 25 20 
.99 2209 552 245 138 88 61 45 35 27 
~ 
w 
Power .10 .20 .30 .Ito .so .60 • 70 .80 .90 
.25 198 50 22 12 8 6 It 3 2 
.so 514 128 57 32 21 lit 10 8 6 
.60 658 164 73 41 26 18 13 10 8 
213 766 192 85 48 31 21 16 12 9 
• 70 827 207 92 52 33 23 17 13 10 
. 75 927 232 103 58 37 26 19 14 11 
.80 1045 261 116 65 42 29 21 16 13 
.85 1189 297 132 74 48 33 24 19 15 
.90 1382 345 154 86 55 38 28 22 17 
.95 1691 423 188 106 68 47 35 26 21 
.99 2344 586 260 147 94 65 48 37 29 
.!!...!...i 
w 
Power .10 .20 .30 .40 .so .60 • 70 .so .90 
.25 216 54 24 lit 9 6 It 3 3 
.so 553 138 61 35 22 15 11 9 7 
.60 706 176 78 ltlt 28 20 lit 11 9 
2/3 820 205 91 51 33 23 17 13 10 
. 70 884 221 98 55 35 25 18 lit 11 
• 75 990 247 110 62 Ito 27 20 15 12 
.so 1113 278 124 70 45 31 23 17 lit 
.85 1264 316 litO 79 51 35 26 20 16 
.90 1465 366 163 92 59 ltl 30 23 18 
.95 1787 447 199 112 71 50 36 28 22 
.99 2465 616 274 154 99 68 50 39 30

7.4 SAMPLE SIZE TABLES 265 
TABLE 7.4.13 
N TO DETECT W BY X2 AT&= .10, U = 7, 8, 9 
~ w 
P0o1er .10 .20 .30 .40 .so .60 . 70 .80 .90 
.25 233 58 26 15 9 6 5 4 3 
.so 590 147 66 37 24 16 12 9 7 
.60 750 187 83 47 30 21 15 12 9 
2/3 670 217 97 54 35 24 18 14 11 
• 70 936 234 104 59 37 26 19 15 12 
. 75 1047 262 116 65 42 29 21 16 13 
.80 1175 294 131 73 47 33 24 18 15 
.85 1332 333 148 83 53 37 27 21 16 
.90 1541 385 171 96 62 43 31 24 19 
.95 1875 469 208 117 75 52 38 29 23 
.99 2574 644 286 161 103 72 53 40 32 
~ 
w 
P0o1er .10 .20 . 30 .40 .so .60 . 70 .So .90 
.25 249 62 28 16 10 7 5 4 3 
.so 624 156 69 39 25 17 13 10 8 
.60 791 198 88 49 32 22 16 12 10 
2/3 916 229 102 57 37 25 19 14 11 
• 70 985 246 109 62 39 27 20 15 12 
• 75 1099 275 122 69 44 31 22 17 14 
.so 1232 308 137 77 49 34 25 19 15 
.85 1395 349 155 87 56 39 28 22 17 
.90 1611 403 179 101 64 45 33 25 20 
.95 1955 489 217 122 78 54 ItO 31 24 
.99 2676 669 297 167 107 74 55 42 33 
.!!.....:....2. w 
P0o1er .10 .20 .30 .Ito .so .60 . 70 .80 .90 
.25 263 66 29 16 11 7 5 
" 
3 .so 655 164 73 It I 26 18 13 10 8 
.60 829 207 92 52 33 23 17 13 10 
213 958 240 106 60 38 27 20 15 12 
.]0 1030 258 114 64 41 29 21 16 13 
. 75 1148 287 128 72 46 32 23 18 14 
.so 1286 322 143 80 51 36 26 20 16 
.85 1454 364 162 91 58 40 30 23 18 
.90 1677 419 186 105 67 47 34 26 21 
.95 2031 508 226 127 81 56 41 32 25 
.99 2770 692 308 173 111 77 57 43 34

266 7 CHI-SQUARE TESTS FOR GOODNESS OF FIT AND CONTINGENCY TABLES 
TABLE 7.4.14 
N TO DETECT W BY Xz AT a= .10, U = 10, 12, 16 
.!:!...=..J..Q. 
w 
Power .10 .20 .30 .Ito .so .60 • 70 .80 .90 
.25 277 69 31 17 II 8 6 It 3 
.so 685 171 76 43 27 19 lit II 8 
.60 865 216 96 54 35 24 18 lit II 
2/3 999 250 Ill 62 40 28 20 16 12 
.]0 1073 268 119 67 43 30 22 17 13 
• 75 1195 299 133 75 48 33 24 19 15 
.80 1337 334 149 84 53 37 27 21 17 
.85 1510 377 168 94 60 42 31 24 19 
.90 1739 435 193 109 70 48 35 27 21 
.95 2102 525 234 131 84 58 43 33 26 
.99 2858 715 318 179 lilt 79 58 45 35 
~ w 
Power .10 .20 .30 .Ito .so .60 • 70 .80 .90 
.25 303 76 34 19 12 8 6 5 It 
.so 740 185 82 46 30 21 15 12 9 
.60 931 233 103 58 37 26 19 15 II 
2/3 1073 268 119 67 43 30 22 17 13 
• 70 1152 288 128 72 46 32 24 18 14 
.]5 1281 320 142 80 51 36 26 20 16 
.80 1430 358 159 89 57 40 29 22 18 
.85 1612 403 179 101 64 ItS 33 25 20 
.90 1853 463 206 116 74 51 38 29 23 
·95 2233 558 248 140 89 62 46 35 28 
-99 3022 756 336 189 121 84 62 47 37 
.!L:...l§. 
w 
Power .10 .20 • 30 .40 .so .60 • 70 .80 .90 
.25 348 87 39 22 14 10 7 5 4 
.so 838 210 93 52 34 23 17 13 10 
.60 1049 262 117 66 42 29 21 16 13 
2/3 1205 301 134 75 48 33 25 19 15 
.70 1291 323 143 81 52 36 26 20 16 
• 75 1432 358 159 90 57 ItO 29 22 18 
.80 1595 399 177 100 64 44 33 25 20 
.85 1793 448 199 112 72 50 37 28 22 
.90 2054 513 228 128 82 57 42 32 25 
-95 2464 616 274 154 99 68 so 38 30 
-99 3310 828 368 207 132 92 68 52 41

7.4 SAMPLE SIZE TABLES 267 
TABLE 7.4.15 
N TO DETECT W BY X2 AT&= .10, U = 20,24 
~ 
w 
Power .10 .20 . 30 .40 .so .60 . 70 .80 .90 
.25 388 97 43 24 16 II 8 6 5 
.so 924 231 103 58 37 26 19 14 11 
.60 1153 288 128 72 46 32 24 18 14 
213 1321 330 147 83 53 37 27 21 16 
• 70 1414 353 157 88 57 39 29 22 17 
. 75 1565 391 174 98 63 43 32 24 19 
.80 1740 435 193 109 70 48 36 27 21 
.85 1951 488 217 122 78 54 40 30 24 
.90 2230 557 248 139 89 62 46 35 28 
.95 2666 667 296 167 107 74 54 42 33 
.99 3562 891 396 223 142 99 73 56 44 
u = 24 
w 
Power .10 .20 . 30 .40 .so .60 • 70 .80 .90 
.25 425 106 47 27 17 12 9 7 5 
.so 1002 250 111 63 40 28 20 16 12 
.60 1246 311 138 78 so 35 25 19 15 
2/3 1425 356 158 89 57 40 29 22 18 
.70 1524 381 169 95 61 42 31 24 19 
• 75 1685 421 187 105 67 47 34 26 21 
.so 1870 468 208 117 75 52 38 29 23 
.85 2094 524 233 131 84 58 43 33 26 
.90 2388 597 265 149 96 66 49 37 29 
.95 2848 712 316 178 114 79 58 44 35 
.99 3788 947 421 237 152 lOS 77 59 47

268 7 CHI-SQUARE TESTS FOR GOODNESS OF FIT AND CONTINGENCY TABLES 
For typographic convenience, the 42 tables are arranged generally three 
to a table number, by a levels and successively tabled u values within each 
a level. The subtable for the relevant a, u combination is found and entered 
with w and desired power. The same provisions for a, u, and w are made as 
for the power tables in Section 7.3, as follows: 
I. Significance Criterion, a. Table sets are provided for nondirectional a 
of .01, .05, and .10, each set made up of tables for the values of u. 
2. Degrees of Freedom, u. For each a level, tables are provided in succes
sion for the 14 values of u = 1 (I) 10, 12 (4) 24. 
3. Effect Size, w. w is defined by formula (7.2.1) and interpreted as de
scribed in Section 7.2. As before, 9 values of ware given: .10 (.10), .90. 
For w values not tabled, find N by 
(7.4.1) 
where N. 10 is the necessary sample size for the given a, u, and desired power 
at w = .10 (read from the table), and w is the nontabulated ES. Round to the 
nearest integer. This formula may be used not only for w values in the range 
covered by the table, but also for w less than .10 or greater than .90. 
4. Desired Power. Provision is made for desired power values of .25, 
.50, .60, 2/3, .70 (.05), .95, .99. See Section 2.4.1 for the basis for selection of 
these values, and a discussion of the proposal that .80 serve as a convention 
for desired power in the absence of another basis for a choice. 
A caveat is necessary at this point. Some values of N are given in the 
tables which are quite small (i.e., large w and a, small u and power). These 
are not to be taken as a sanction for the use of x2 tests where the null-hypo
thetical frequencies (P 0 ;N) become very small, since such test.s are of question
able validity. These small N values are given for the sake of completeness 
and for other applications of l, not illustrated here, which are not limited in 
this way. For useful guidance with regard to sample size requirements in x2 , 
the reader is referred to the textbooks cited in Section 7 .2. 
7.4.1 CASE 0: GOODNESS OF FIT. For Case 0 tests, one finds the subtable 
for the significance criterion (a) and degrees of freedom (u) which obtain, 
locates w and desired power, and finds N, the necessary total sample size. 
For nontabulated w, use formula (7.4.1).

7.4 SAMPLE SIZE TABLES 269 
Illustrative Examples 
7.6 Reconsider the problem posed in example 7.2, where a psycho
metrician is testing by means of x2 the conformity of a sample distribution of 
test scores to the normal curve for m = 9 step intervals, the latter constituting 
H 0 • He wished a lenient (a= .10) test of H 0 . Given that the population de
parture is w = .20, it was found that power was .66 for N = 200. On the 
assumption that the power is too small for a convincing" demonstration" (see 
Section 1.5.5) of normality, how many cases would he need for power to be .99? 
Recalling that in such applications, u = m - 3 = 6, his specification 
summary is 
a= .10, u =6, W=.20, power= .99 
He uses the last subtable of Table 7.4.12 for a= .10, u = 6, column 
w = .20, and row power= .99, and finds N = 616. With this sample size, he 
runs a b risk of only I - .99 = .01 that, if the departure from normality 
is w = .20, he will fail to detect it at a = .10. 
If this sample size is a great strain on his resources, he might consider 
settling for power = .95 (hence b = .05), where, from the same subtable, he 
finds the necessary N to be 447. 
7.7 Consider example 7.1 again, now from the point of view of sample 
size decision as part of experimental planning. The market researcher wishes 
to detect a departure in the population from equal preference among m = 4 
package designs by means of a x2 test with u = m - I = 3, using an a = .05 
significance criterion. The alternate hypothesis which was posited resulted in 
w = .289. From the power tables, it was found that, using N = 100, power 
was .67. If the conventional .80 power were desired, what N would be 
required? 
a= .05, u = 3, w = .289, power= .80. 
Since w = .289 is not tabled, the use of formula (7 .4.1) is required. 
For N. 10, the sample size needed to detect w = .10 with power= .80 for 
a= .05 and u = 3, we use the third subtable of Table 7.4.6 (for a= .05, 
u = 3) for column w = .10 and row power= .80, and find N .to= 1090. 
Substituting in formula (7.4.1), 
N- 1090-35 - 100(.2892) - I O. . 
Thus, 131 repondents will lead to a .80 probability of rejecting the null 
hypothesis of equal preference at a = .05, given that the population departure 
is indexed by w = .289.

270 7 CHI-SQUARE TESTS FOR GOODNESS OF FIT AND CONTINGENCY TABLES 
7.4.2 CASE 1: CoNTINGENCY TEST. As in Case 0, one finds the necessary 
total sample size N in Case 1 by finding the subtable for the significance 
criterion (a) and degrees of freedom [u = (k- I)(r- I)] which obtain, and 
seeking w and the power desired. Formula (7.4.1) is again used for non
tabulated w. 
IUustrative Examples 
7.8 In example 7.5, a community psychiatry research team was studying 
the relationship between religious-ethnic group membership ( r = 5) and 
diagnosis (k = 6) for child clinic referrals. To detect w = .10 at the a= .01 
significance level by a x2 contingency test with u = (5- 1)(6- 1) = 20, it 
was found that for N = 400, power was only .05. What sample size is required 
for conventional desired power of .80? The specification summary is 
a= .01, u = 20, w = .10, power= .80. 
The first subtable for Table 7.4.5 (for a= .01, u = 20) for column w = .10 
and row power= .80, is used to determine N = 2816. 
Later in example 7.5, the same problem was considered using the less 
stringent a= .10 significance criterion. To find N for power of .80, in the first 
subtable of Table 7.4.15 (for a= .10, u = 20) locate column w = .10 and row 
power = .80, the result is N = 1740, still a very large N. In contrast, if a 
medium ES (w = .30) could have been posited, power = .80 at a = .01 would 
be attained with N = 313 (first subtable of Table 7 .4.5). 
7.9 Reconsider example 7.3, where a political scientist was studying the 
relationship between sex (r = 2) and political preference (k = 3). Assuming 
the degree of relationship given by the alternate-hypothetical P 11 of Table 
7.2.1, and the null-hypothetical or no association P01 of Table 7.2.2, w was 
found to equal.346. For the x2 contingency test with u = (2- 1)(3- 1) = 2, 
at the a= .01level with N = 140 cases, power was found to be .55. Assume 
now that power is desired to be .99, so that b = .01 = a, i.e., that the Type I 
and Type II risks are equal and very small. What sample size is needed? 
a=.01, u =2, w = .346, power= .99. 
Since w = .346 is not tabulated, recourse will be taken to formula (7 .4.1 ). 
To find theN needed to detect w = .346 for a= .01, u = 2, and power= .99, 
the second subtable of Table 7.4.1 (for a= .01, u = 2) is used for column 
w = .10 and row power= .99, and N. 10 = 2742 is found. Substituting in 
formula (7.4.1), 
2742 
N = 100(.3462) = 229.0.

7.4 SAMPLE SIZE TABLES 271 
Thus 229 respondents are needed to yield a = b = .01 risks in a contin
gency test of this 2 x 3 table, given an ES of w = .346. 
Maintaining the a = b requirement, but at .05, what N would be necessary? 
a = .05, u = 2, w = .346, power = .95. 
To find N. 10, the second subtable of Table 7.4.6 (for a= .05, u = 2) is 
used for column w = .10 and row power = .95, and 1544 is found. Substituting 
in formula (7.4.1), 
N- 1544 - 29 - 100(.3462) - I .O. 
The reduction in stringency from a= b = .01 to a= b = .05 results in a 
reduction in sample size demand from 229 to 129.