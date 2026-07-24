---
source: "Statistical Power Analysis for the Behavioral Sciences"
author: "Jacob Cohen"
chapter: 2
title: "The t Test for Means"
tags: [cohen, power-analysis, statistics]
---

# Chapter 2: The t Test for Means

CHAPTER 2 
The t Test for Means 
2.1 INTRODUCTION AND USE 
The arithmetic mean is by far the most frequently used measure of 
location by behavioral scientists, and hypotheses about means the most 
frequently tested. The tables have been designed to render very simple the 
procedure for power analysis in the case where two samples, each ofn cases, 
have been randomly and independently drawn from normal populations, 
and the investigator wishes to test the null hypothesis that their respective 
population means are equal, H 0 : rnA - rna = 0 (Hays, I 973, p. 408f; Edwards, 
1972, p. 86), referred to below as Case 0. The test is the t test for independent 
means. The tables can also be used to analyze power for (a) the t test on means 
of two independent samples when nA :F na (Case 1), (b) an approximate t test 
on the means of independent samples when a A :Faa (Case 2), (c) a one-sample 
t test of the null hypothesis that a population mean equals some specified 
value, H0 :m = c (Case 3) (Hays, 1981, p. 279), and (d) the t test on the means 
of dependent samples, i.e., paired values (Case 4) (Hays, 1981, pp. 296-298; 
Edwards, 1972, p. 247f). These latter four applications will be discussed below. 
following consideration of the (Case 0) t test for independent means drawn 
from equally varying populations and based on equal size samples. Finally, 
the tables can also be used for significance testing, as detailed in Section 2.5. 
In the formal development of the t distribution for the difference between 
two independent means, the assumption is made that the populations sampled 
are normally distributed and that they are of homogeneous (i.e., equal) 
variance. Moderate departures from these assumptions, however, have 
generally negligible effects on the validity of both Type I and Type II error 
calculations. This is particularly true for nondirectional tests and as sample 
19

20 2 THE t TEST FOR MEANS 
sizes increase above 20 or 30 cases. The only noteworthy exception to the 
above is under the condition of substantially unequal variances together 
with substantially unequal sample sizes (whether small or large). Summaries 
of the evidence in regard to the "robustness" of the t (and F) test is provided 
by Scheffe (1959, Chapter 10), and in less technical terms, by Cohen (1965, 
pp. 114-116). See also Boneau ( 1960, 1962). 
2.2 THE EFFECT SIZE INDEX: d 
As noted above (Section 1.4), we need a "pure" number, one free of our 
original measurement unit, with which to index what can be alternately 
called the degree of departure from the null hypothesis of the alternate 
hypothesis, or the ES (effect size) we wish to detect. This is accomplished by 
standardizing the raw effect size as expressed in the measurement unit of 
the dependent variable by dividing it by the (common) standard deviation 
of the measures in their respective populations, the latter also in the original 
measurement unit. For the two independent samples case, this is simply 
(2.2.1) 
for the directional (one-tailed) case, and 
d = lmA -mal (2.2.2) a 
for the nondirectional (two-tailed) case, 
where d = ES index fort tests of means in standard unit, 
m", m8 =population means expressed in raw (original measurement) 
unit, and 
a = the standard deviation of either population (since they are 
assumed equal). 
The use of d is not only a necessity demanded by the practical require
ments of table making, but proves salutary in those areas of the behavioral 
sciences where raw units are used which are quite arbitrary or lack meaning 
outside the investigation in which they are used, or both. Consider, for ex
ample, the question whether religious groups A and B differ in their favor
ableness toward the United Nations. The latter may well be indexed by an 
ad hoc attitude scale which yields a score expressed in points, such that 
the more points the more favorable the attitude. The absolute size of a 
point is a consequence of arbitrariness in the decisions made by the investi
gator, and/or in the scale construction method, and/or in the writing or selec
tion of the items. If the A population has a mean of 280 and the B popula
tion a mean of 270, the question "How large is the effect?" can only be

2.2 THE EFFECT SIZE INDEX: d 21 
answered with "ten points," a generally unsatisfactory answer in the ab
sence of a basis for answering the necessarily following question, "Well, 
how large is a point?" 
d provides an answer to such questions by expressing score distances in 
units of variability. If, in the above situation, the common within-popula
tion standard deviation is a= 100 scale points, 
d= mA-m 8 = 280-270 = ~ = 1 
(1 100 100 . ' 
i.e., the means differ by a tenth of a standard deviation. Since both numera
tor and denominator are expressed in scale units, these "cancel out," and 
d is a pure number (here a ratio), freed of dependence upon any specific 
unit of measurement. 
On the other hand, consider the circumstance when a = 5 rather than 
100. Now, 
10 
d=s-=2.0, 
i.e., the means differ by two standard deviations. This is obviously a much 
larger difference than is d =.I. 
But how large are each of these differences, and how much larger is the 
second than the first? There are various ways the values of d may be under
stood. 
2.2.1 d AS PERCENT NONOVERLAP: THE U MEASURES. If we maintain 
the assumption that the populations being compared are normal and with 
equal variability, and conceive them further as equally numerous, it is possible 
to define measures of nonoverlap (U) associated with d which are intuitively 
compelling and meaningful. As examples: 
I. When d = 0, and therefore either population distribution is perfectly 
superimposed on the other, there is 100% overlap or 0% nonoverlap, 
hence U 1 = 0. In such a circumstance, the highest 50% of population B 
exceeds the lowest 50% of population A. We designate as U 2 (50% in this 
example), a second percentage measure of nonoverlap, the percentage in 
the B population that exceeds the same percentage in the A population. 
Finally, as third measure of nonoverlap, U 3, we take the percentage of the 
A population which the upper half of the cases of the B population exceeds. 
When d = 0, U 3 = 50.0%. 
2. When d = .I as in the above example, the distribution of the popula
tion with the larger mean, B, is almost superimposed on A, but with some 
slight excess, i.e., some nonoverlap. U 1 here equals 7.7%, that is, 7.7% of 
the area covered by both populations combined is not overlapped. For U 2 ,

ll 2 THE t TEST FOR MEANS 
the value is 52.0%, i.e., the highest 52.0% of the B population exceeds 
the lowest 52.0% of the A population. For U3 , the value is 54.0%, i.e., the 
upper 50% of population B exceeds 54.0% of the values in the A popula
tion. 
3. When we posited the smaller a ( = 5), we found d = 2.0. U 1 then 
equals 81.1 %. the amount of combined area not shared by the two popula
tion distributions. In this case, the highest 84.1% of the B population 
exceeds the lowest 84.1% of the A population, thus U 2 = 84.1 %. Finally, 
the upper half of the B population exceeds 97.7% of the A population, so 
that U3 = 97.7%. 
Table 2.2.1 
Equivalents of d 
d u, u2 u., r r2 
0 0.0% 50.0% 50.0% .ooo .ooo 
.1 7.7 52.0 S!t.O .050 .002 
.2 1ft.7 Slt.O 57.9 .100 .010 
.3 21.) 56.0 61.8 .lft8 .022 
.ft 27.ft 57.9 65.5 .196 .038 
.5 33.0 59.9 69.1 .2ft) .059 
.6 38.2 61.8 72.6 .287 .083 
.7 ft).O 63.7 75.8 .3)0 .109 
.8 lt7.ft 65.5 78.8 .371 .138 
.9 S1.6 67 ... 81.6 ... 10 .168 
t.o ss ... 69.1 81o.1 ..... 7 .200 
I .1 58.9 70.9 86 ... ... 82 .232 
1.2 62.2 72.6 88.s .SI .. .265 
1.3 6S.3 7'-.2 90.3 .s .. s .297 
l.lt 611. I 75.8 91.9 .5n .329 
1.5 70.7 77.3 93.3 .600 .360 
1.6 73.1 78.8 91t.5 .625 .390 
1.7 75.ft 80.2 95.5 .61t8 .ft19 
1.8 77.4 81.6 96.ft .669 .ltlt8 
1.9 79.ft 82.9 97.1 .689 .ft7ft 
2.0 81.1 81t.1 97.7 .707 .500 
2.2 81t.3 86.ft 98.6 • 7ft0 .548 
2.1t 87.0 88.5 99.2 .768 .590 
2.6 89.3 90.3 99.5 .793 .628 
2.8 91.2 91.9 99.7 .81ft .662 
3.0 92.8 93.3 99.9 .832 .692 
3.2 !)lt.2 91t.5 99.9 .SitS .719 
).It 95.3 95.5 • .862 .7ft3 
3.6 96.3 96.ft * .87ft • 76ft 
3.8 97.0 97.1 * .ass .783 
lt.O 97.7 97.7 * .891+ .Boo 
* Gr•t• tNn 99.95

2.2 THE EFFECT SIZE INDEX: d 23 
The reader is free to use whichever of these U measures he finds most 
meaningful to him in the context of his application. They are simply related 
to d and each other through the cumulative normal distribution. If d is 
taken as a deviate in the unit normal curve and P as the percentage of the 
area (population of cases) falling below a given normal deviate, then 
(2.2.3) u3 = Pd, 
(2.2.4) u2 = Pd/2 
(2.2.5) U - 2Pd/2- I 2U 2 -I 
1- = 
pd/2 u2 
Table 2.2.1 presents U~> U 2 , and U3 for values of d =.I (.I) 2.0 (.2) 
4.0. Its use will be illustrated after we have considered two other bases for 
the understanding of d. 
2.2.2 d IN TERMS OF CORRELATION AND PROPORTION OF VARIANCE. 
Membership in the A or in the B population may be considered to be a 
simple dichotomy or a two point scale. Scoring it, for example, 0 for member
ship in A and l for membership in B (the values assigned are immaterial), 
one can express the relationship between population membership and any 
other variable as a Pearson product-moment correlation coefficient (r). 
Each member in the two populations may be characterized by a pair of 
variables, the "score" on population membership (X) and the value of the 
other variable (Y), and the r between X and Y can then be found by any of 
the usual computing formulas for r (Hays, 1973, p. 63lf; Cohen & Cohen, 
1975, pp. 32-35), or more readily as the point biserial r (Cohen & Cohen, 
1975, p. 35ff). Investigators may prefer to think of effect sizes for mean 
differences in terms of r's, rather than d's, and they are related by 
(2.2.6) 
Formula (2.2.6) is appropriately used when the A and B populations are 
such that they can be conceived as equally numerous. This will usually be 
the case when A and B represent some experimental manipulation (e.g., the 
presence or absence of a stimulus, or two different sets of instructions), 
or some abstract property (e.g., high versus low anxiety level, or native 
versus foreign speaker), as well as when the dichotomy represents real and 
equally numerous populations, as is the case (at least approximately) with 
males and females. The case of equally numerous populations is the usual 
one. This is the case assumed for the values of r given in Table 2.2.1. 
When, however, the populations are concrete and unequal collections of

24 2 THE t TEST FOR MEANS 
cases, the inequality should figure in the assessment of the degree of relation
ship (e.g., finally diagnosed schizophrenics versus others on a diagnostic 
psychological test). The more general formula for r should then be used: 
d r = -...,.....,..,.......,--,-.,.-
v'd2+ (1/pq)' 
(2.2.7) 
where p =proportion of A's in combined A and B populations, and 
q = I - p (i.e., proportion of B's). 
[The reader will note that when p =q = .5, formula (2.2.7) reduces to 
formula (2.2.6).] 
Once a difference between population means of A and B can be expressed 
as r, it can also and usually most usefully be expressed as r 2 , the proportion 
of the total variance (PV) of Y in the combined A and B populations as
sociated with or accounted for by population membership (X = 0 or .I). 
Table 2.2.1 present values of both rand r 2 equivalent to d for the case 
where equally numerous populations are assumed. If the means of two 
equally numerous populations on a variable Y differ by d = 1.0, then popu
lation membership relates toY with r = .447, and r2 = .200 of the combined 
population variance in Y is associated with A versus B membership (X). 
2.2.3 "SMALL," "MEDIUM," AND "LARGE" d VA LUES. When working 
with a variable Y which has been well studied, the selection of an effect size 
expressed in d offers no particular difficulty. On the one hand, estimates of 
the within-population a are readily at hand and the number of raw points 
difference between A and B population means to be detected (or to serve as 
an alternate hypothesis to the null) arise naturally out of the content of 
the inquiry. Thus, a psychologist studying the effects of treatment in phenyl
pyruvic mental deficiency will likely have an estimate of the a of IQ in such a 
population (e.g., a= 12.5) and be able to posit an interest in detecting a mean 
difference between treated and untreated cases of, say, 10 IQ points. Thus, 
he goes directly to d = 10/12.5 = .8. Similarly, an anthropologist studying 
social class differences in height in a preliterate culture would have an esti
mated a of height, for example, 2.5 in., and would posit the mean difference he 
was seeking to detect between two social class populations, say 2 in. He, too, 
could then find his difference expressed as d = 2/2.5, which (also) equals .8. 
But consider now the frequently arising circumstance where the variable 
Y is a new measure for which previously collected data or experience are 
sparse or even nonexistent. Take, for example, an especially constructed 
test of learning ability appropriate for use with phenylpyruvic mental 
deficients. The investigator may well be satisfied with the relevance of the 
test to his purpose, yet may have no idea of either what the a is or how 
many points of difference on Y between means of treated and untreated

2.2 THE EFFECT SIZE INDEX: d 25 
populations he can expect. Thus, he has neither the numerator (rnA- m 8) 
nor the denominator {a) needed to compute d. 
It is precisely at this point in the apparent dilemma that the utility of 
the d concept comes to the fore. It is not necessary to compute d from a 
posited difference between means and an estimated standard deviation; one 
can posit d directly. Thus, if the investigator thinks that the effect of his 
treatment method on learning ability in phenylpyruvia is small, he might 
posit ad value such as .2 or .3. If he anticipates it to be large, he might posit 
d as .8 or 1.0. If he expects it to be medium (or simply seeks to straddle 
the fence on the issue), he might select some such value as d = .5. 
The terms "small," "medium," and "large" are relative, not only to 
each other, but to the area of behavioral science or even more particularly 
to the specific content and research method being employed in any given 
investigation (see Sections 1.4 and 11.1). In the face of this relativity, there is 
a certain risk inherent in offering conventional operational definitions for 
these terms for use in power analysis in as diverse a field of inquiry as be
havioral science. This risk is nevertheless accepted in the belief that more 
is to be gained than lost by supplying a common conventional frame of 
reference which is recommended for use only when no better basis for esti
mating the ES index is available. 
SMALL EFFECT SIZE: d = .2. In new areas of research inquiry, effect 
sizes are likely to be small (when they are not zero!). This is because the 
phenomena under study are typically not under good experimental or 
measurement control or both. When phenomena are studied which cannot 
be brought into the laboratory, the influence of uncontrollable extraneous 
variables(" noise") makes the size of the effect small relative to these (makes 
the "signal" difficult to detect). 
The implication of d = .2 as the operational definition of a small differ
ence between means can be seen in Table 2.2.1. When d = .2, normally 
distributed populations of equal size and variability have only 14.7% of 
their combined area which is not overlapped (U 1 ). If B is the population 
with the larger mean and A the other, the highest 54% of the B population 
exceeds the lowest 54% of the A population (U 2 ). Our third measure of 
nonoverlap (U 3 ) indicates that 57.9% of the A population is exceeded by 
the mean (or equivalently the upper half) of the B population. 
From the point of view of correlation and maintaining the idea of equally 
numerous populations, d = .2 means that the (point biserial) r between 
population membership (A vs. B) and the dependent variable Y is .100, 
and r 2 is accordingly .010. The latter can be interpreted as meaning that 
population membership accounts for I% of the variance of Y in the com
bined A and B populations. 
The above sounds indeed small (but see Section 11.2). Yet it is the order of

26 2 THE t TEST FOR MEANS 
magnitude of the difference in mean IQ between twins and nontwins, the lat
ter being the larger (Husen, 1959). It is also approximately the size of the dif
ferencein mean height between 15-and 16-year-oldgirls (i.e., .5 in. where the 
o is about 2.1 ). Other examples of small effect sizes are adult sex differences 
on the Information and Picture Completion Subtests of the Wechsler Adult 
Intelligence Scale, favoring men, while a difference favoring women on the 
Digit Symbol Test which is twice as large (Wechsler, 1958, p. 147). 
MEDIUM EFFECT SIZE: d = .5. A medium effect size is conceived as 
one large enough to be visible to the naked eye. That is, in the course of 
normal experience, one would become aware of an average difference in 
IQ between clerical and semiskilled workers or between members of pro
fessional and managerial occupational groups (Super, 1949, p. 98). 
In terms of measures of nonoverlap (Table 2.2.1 ), ad = .5 indicates that 
33.0% ( =U 1) of the combined area covered by two normal equal-sized 
equally varying populations is not overlapped; that (where m8 >rnA) 59.9% 
( = U 2 ) of the B population exceeds 59.9% of the A population; finally, 
that the upper half of the B population exceeds 69.1% ( = U3) of the A 
population. 
In terms of correlation, d = .5 means a point biserial r between popula
tion membership (A vs. B) and a dependent variable Y of .243. Thus, .059 
( = r2) of theY variance is "accounted for" by population membership. 
Expressed in the above terms, the reader may feel that the effect size desig
nated medium is too small. That is, an amount not quite equal to 6% of 
variance may well not seem large enough to be called medium. But d = .5 
is the magnitude of the difference in height between 14- and 18-year-old 
girls (about I in. where u = 2). As noted above, it represents the difference in 
mean IQ between clerical and semiskilled workers and between professionals 
and managers (about 8 points where u = 15). It is also the difference in 
means on the World War II General Classification Test for enlisted men 
who had been teachers versus those who had been general clerks (Harrell 
and Harrell, 1945, pp. 231-232). Depending on his frame of reference, the 
reader may consider such differences either small or large. We are thus 
reminded of the arbitrariness of this assignment of quantitative operational 
definitions to qualitative adjectives. See Section 11.2. 
LARGE EFFECT SIZE: d = .8. When our two populations are so separ
ated as to make d = .8, almost half (U 1 = 47.4%) of their areas are not 
overlapped. U 2 = 65.5 %, i.e., the highest 65.5% of the B population exceeds 
the lowest 65.5% of the A population. As a third measure, the mean or 
upper half of the B population exceeds the lower 78.8% ( = U3) of the A 
population. 
The point biserial r here equals .371, and r 2 thus equals .138. 
Behavioral scientists who work with correlation coefficients (such as, for

2.3 POWER TABLES 27 
example, educational psychologists) do not ordinarily consider an r of .371 
as large. Nor, in that frame of reference, does the writer. Note however that 
it is the .8 separation between means which is being designated as large, 
not the implied point biserial r. Such a separation, for example, is represented 
by the mean IQ difference estimated between holders of the Ph.D. degree 
and typical college freshmen, or between college graduates and persons with 
only a 50-50 chance of passing in an academic high school curriculum 
(Cronbach, 1960, p. 174). These seem like grossly perceptible and therefore 
large differences, as does the mean difference in height between 13- and IS
year-old girls, which is of the same size (d = .8). 
2.3 POWER TABLES 
The power tables are used when, in addition to the significance criterion 
and ES, the sample size is also specified; the tables then yield power values. 
Their major use will then be post hoc, i.e., to find the power of a test after 
the experiment has been performed. They can, of course, also be used in 
experimental planning by varying n (orES or a or all these) to see the conse
quences to power of such alternatives. 
2.3.1 CASE 0: a A = a 8 , nA = n8 . The power tables are designed to yield 
power values for the t test for the difference between the means of two 
independent samples of equal size drawn from normal populations having 
equal variances (Case 0). They are described for such use below, and in a 
later section for other conditions (Cases l-4). Tables list values for a, d, 
andn: 
I. Significance Criterion, a. There are tables for the following values of 
a: a 1 = .01, a 1 = .05, a 1 = .10; a2 = .01, a2 =.05, a2 = .10, where the sub
scripts refer to one- and two-tailed tests. Since power at a 1 is to an adequate 
approximation equal to power at a2 = 2a1 for power greater than (say) .10, 
one can also use the tables for power at a2 = .02 (from the table for a 1 = .01 ), 
a2 = .20 (from a 1 = .10), a 1 = .005 (from a2 = .01}, and a1 = .025 (from 
a2 = .05). 
2. Effect Size, ES. It will be recalled that in formula (2.2.1) the index d 
was defined for one-tailed tests as 
where the alternate hypothesis specifies that m8 >rnA> and u is the common 
within-population standard deviation (i.e., uA = u8 = u).

28 2 THE t TEST FOR MEANS 
Table 2.3.1 
Power oft test of m1 = m1 at a1 = .01 
d 
n d .10 c .20 .30 .40 .so .60 .70 .ao 1.00 1.20 1.40 
a 1.31 02 03 04 OS 08 12 14 19 30 43 57 
9 1.22 02 03 04 06 09 13 16 22 35 .. , 63 
10 1.14 02 03 04 07 10 lit Ia 25 Ito 55 70 
11 1.08 02 03 OS 07 11 IS 21 za ItS 61 76 
12 1.02 02 03 05 08 12 17 23 31 49 66 al 
13 .98 02 03 OS 08 13 19 26 34 53 71 as ,,. .94 02 03 06 09 lit 20 28 38 57 75 8a 
IS .90 02 04 06 10 IS 22 31 41 61 79 90 
16 .a7 02 04 06 10 16 24 34 .... 64 az 92 
17 .Sit 02 04 07 11 Ia 26 36 lt7 68 as 94 
Ia .al 02 04 07 12 19 27 3a .. , 71 a7 95 
19 .79 02 04 07 13 20 29 Ito 51 74 a, 96 
20 .n 02 04 08 13 21 30 42 54 76 91 97 
21 .7S 02 OS 08 14 22 32 .... 56 79 93 98 
22 .73 02 OS 08 IS 23 )It 46 59 al 94 98 
23 .71 02 OS 09 IS 24 36 Ita 61 83 95 99 
2ft .70 02 OS 09 16 2S 37 so 64 as 95 99 
2S .68 02 OS 10 17 27 39 53 66 87 96 99 
26 .67 02 05 10 17 28 .. , 55 68 89 97 99 
27 .65 02 05 10 Ia 29 42 57 70 90 97 * za .64 02 OS 11 19 30 .... 59 72 91 98 
29 .63 02 06 II 19 31 46 60 74 92 98 
30 .62 03 06 11 20 32 48 62 75 93 99 
31 .61 03 06 12 21 )It so 64 77 94 99 
32 .60 03 06 12 22 35 51 66 79 94 99 
33 .59 03 06 13 22 36 52 67 80 95 99 
34 .sa 03 06 13 23 37 53 69 81 95 99 
3S .s7 03 07 13 24 ,a ss 70 a, 96 * 36 .s& 03 07 lit 25 ItO S6 72 8lt 96 
37 .ss 03 07 14 26 41 sa 73 as 97 
3a .ss 03 07 IS 26 42 60 75 86 97 
39 .54 03 07 1S 27 43 61 76 a7 98 
4o .s3 03 07 IS za 4S 62 7a 88 98 lt2 .sz 03 08 16 30 47 64 80 90 98 .... .SI 03 08 17 31 49 67 az 91 99 
46 .49 03 08 Ia 33 Sl 69 83 93 99 
4a .4a 03 08 19 34 53 71 as 94 99

2.3 POWER TABLES 29 
Table 2.3.1 (continued) 
d 
n d .10 .20 .30 .liD .so .60 .70 .eo 1.00 1.20 1.110 c 
so .117 03 09 20 36 ss 73 87 95 99 * * 52 .1+6 03 09 21 37 57 75 88 95 * Sli .lis 01! 10 21 39 59 77 90 96 
56 .lis OS 10 22 Ito 61 79 91 97 
58 .1+11 05 10 23 Ill 62 81 92 97 
60 .113 OS II 211 113 611 82 93 98 
611 .112 05 11 26 116 68 es ,.. 98 
68 .liD 05 12 27 119 71 87 96 99 
72 .39 OS 12 29 52 711 89 97 99 
76 .38 05 13 31 55 76 91 97 99 
80 .37 05 111 33 57 78 92 98 * 811 .36 06 15 311 60 81 ,.. 99 
88 .3S 06 16 36 62 83 95 99 
92 .35 06 16 38 611 es 96 99 
96 .311 06 17 39 66 86 96 99 
100 .n 06 18 111 69 88 97 * 120 .30 07 21 119 77 93 99 
1110 .28 07 25 57 811 96 * 160 .26 07 29 63 89 98 
180 .25 08 33 69 93 99 
200 .23 09 37 75 95 * 250 .21 11 lt6 811 98 
300 .19 13 ss 91 99 
350 .18 16 61 9S * ltoo .16 18 69 97 
II SO .16 20 75 98 
SOD .15 22 80 99 
600 .13 27 87 * 700 .12 32 92 
800 .12 37 95 
900 .11 112 97 
1000 .10 116 98 
* P- v•lues below this pofnt •re gr•ter tNn .995.

30 2 THE t TEST FOR MEANS 
Table 2.3.2 
Power of I lest of m1 = m: at a1 ,. .05 
d 
" 
de .10 .20 .]0 .Ito .so .60 .70 .ao 1.00 1.20 1.1to 
a .88 07 10 13 19 25 31 ]a lt6 61 7ft as 
9 .a2 07 11 15 20 27 ]It .. , so 66 79 aa 
10 .78 08 11 16 22 29 ]6 Its 53 70 a] 91 
11 .7ft 08 12 17 23 31 39 Ita 57 7lt 86 ,.. 
12 .70 08 12 Ja 25 33 .. , 51 60 77 a9 96 
13 .67 08 13 Ja 26 , .. .... Sit 6] 80 91 97 , .. .61t 08 13 ,, 27 36 lt6 57 66 a] 93 98 
IS .62 08 13 20 2a 38 lt8 59 69 as ,. 98 16 • 60 09 , .. 21 30 ItO Sl 62 72 a7 95 
" 17 .sa 09 lit 22 ]I lt2 53 6lt 71t a9 
" " 18 .s6 09 IS 22 32 It] ss 
" 
76 90 97 
" 19 .ss 09 15 2] 33 ItS S7 6a 78 92 9a * 
20 .53 09 15 21t ]It lt6 59 70 ao 93 98 21 .52 09 16 25 36 Ita 60 72 a2 ,.. " 22 .51 09 16 26 37 50 62 7ft a] 95 
" 23 .so 10 16 26 ]a 51 6lt 76 as 96 
" 2ft .lt8 10 17 27 39 53 66 77 86 
" " 25 .lt7 10 17 2a ItO Sit 67 79 aa 97 
" 26 .lt6 10 18 28 lt1 ss 69 ao a9 97 * 27 .lt6 10 Ja 29 lt2 57 70 a2 90 ,a 
2a .Its 10 Ia ]0 lt3 58 72 a] 90 98 
29 ..... 10 19 ]0 .... 59 73 Bit 91 98 
30 .It] 10 19 31 lt6 61 7lt as 92 
" 31 ... 2 10 19 32 lt7 62 76 86 
" " 32 ... 2 11 20 33 Ita 6] 77 87 93 
" 33 .... 11 20 33 .. , 6lt 7a 88 ,.. " ]It .Ito 11 20 ]It so 66 79 a9 95 
" 35 .Ito 11 21 ]It so 67 ao a9 95 
" ]6 
·" 
11 21 35 51 68 at 90 
" " 37 .39 11 21 36 52 69 a2 91 
" * ]a .]a 11 22 36 53 70 83 91 
" 39 .]a 11 22 37 Sit 71 Bit 92 97 
ItO .37 11 22 38 55 72 8lt 93 97 
lt2 .]6 12 23 39 57 7ft 86 ,.. ,. .... .]5 12 2ft Ito 59 75 a7 95 98 
lt6 .]5 12 2ft .. , 60 77 ., 95 
" lt8 .]It 12 25 It] 62 79 90 
" "

2.3 POWER TABLES 31 
Table 2.3.2 (continued} 
cl 
II clc .10 .20 .30 ... o .so .60 .70 .10 1.00 1.20 .... o 
so • 33 12 26 .... 63 ao 91 97 
" * * * 52 .33 13 26 ItS 6S al 92 97 
" Sit .32 13 27 lt6 66 a3 93 98 
" 56 .31 13 2a lt7 6a 8ft 93 98 
" sa .31 13 2a .. , 69 as ,.. 98 * 
60 .30 13 29 so 70 86 95 98 
"' 
.29 lit 30 52 73 88 
" 
99 
68 .2a ... 31 Sit 75 90 97 99 
72 .2a IS 33 56 77 91 97 
" 76 .27 IS 31t sa 79 92 98 * 
80 .26 IS 35 60 at 93 98 
8ft .26 16 36 61 a2 ,.. 99 
aa .25 16 37 63 8ft 95 99 
92 .2 .. 17 3a 6S as 96 99 
" 
.2 .. 17 .. 0 66 a7 96 99 
100 .23 17 ... 68 88 97 * 120 .21 19 lt6 75 93 99 
litO .20 21 51 80 95 99 
160 .18 23 56 as 97 * 180 .17 21t 60 88 98 
200 .16 26 
"' 
91 99 
250 .IS 30 72 96 * 300 .13 ,.. 79 98 
350 .12 37 8ft 99 
.. 00 .12 It I 88 * .. so .II .... 91 
soo .10 lt7 93 
600 .10 53 97 
700 .09 59 98 
aoo .oa 6lt 99 
900 .08 68 * 1000 .07 72 
* P-r v.lues below this pofnt ere gr•ter then .99S.

32 2 THE t TEST FOR MEANS 
Table 2.3.3 
Power oft test of m1 = m2 at a1 = .10 
d 
n d .10 .20 .30 .r.o c .50 .60 .70 .eo 1.00 1.20 1.1to 
8 .67 13 18 21t 30 37 ..,. S3 60 74 as 92 
9 .63 lit 19 2S 32 39 lt7 S6 64 78 88 ,.. 
10 .S9 ... 19 26 31t lt2 so S9 67 81 91 96 
11 .s1 lit 20 27 3S ..,. S3 62 70 Bit 93 97 
12 .sr. IS 21 28 37 46 56 65 73 87 ,.. 98 
13 .52 IS 21 29 38 48 58 68 76 89 96 99 
lit .so IS 22 30 ItO so 61 70 79 90 97 
" IS .48 IS 23 31 lt2 52 63 72 81 92 97 99 
16 .46 16 23 32 lt3 Sit 6S 7S 83 93 98 * 17 .Its 16 24 33 ..,. S6 67 76 8ft ,.. 98 
18 
·" 
16 24 34 46 S8 69 78 86 9S 99 
19 .42 16 25 3S 47 S9 70 80 87 96 99 
20 .41 16 2S 36 48 61 72 82 89 97 99 
21 .Ito 17 26 37 so 62 74 83 90 97 99 
22 .)9 17 26 38 51 64 75 8ft 91 98 * 23 .38 17 27 39 S2 6S 77 86 92 98 
24 .38 17 27 Ito S3 67 78 87 93 98 
2S .37 17 28 ... 55 68 79 88 ,.. 99 
26 .36 18 28 ... 56 69 80 89 9ft 99 
27 .35 18 29 42 57 70 82 90 95 99 28 .35 18 29 lt3 58 72 83 91 95 99 
29 .3ft 18 30 ..,. 59 73 8ft 91 96 99 
30 .33 18 30 ItS 60 74 as 92 96 99 
31 .33 19 31 ItS 61 75 86 93 97 * 32 .32 19 31 46 62 76 86 93 97 
33 .32 19 32 47 63 77 87 9ft 97 
34 .31 19 32 ItS 64 78 88 9ft 98 
35 .31 19 33 48 6S 79 89 95 98 
36 .30 19 33 49 66 80 89 95 98 
37 .30 20 33 so 66 80 90 96 98 38 .30 20 3lt Sl 67 81 91 96 99 
39 .29 20 3lt 51 68 82 91 96 99 
ItO .29 20 35 52 69 83 92 97 99 42 .28 20 35 53 70 8ft 93 97 99 ..,. .28 21 36 ss 72 as ,.. 98 99 
46 .27 21 37 56 73 86 ,.. 98 99 48 .26 21 38 57 75 88 9S 98 *

2.3 POWER TABLES 33 
Table 2.3.3 (continued} 
d 
----·-
n de .10 .20 .30 .•o .so .&o .70 .80 1.00 1.20 I.IJO 
-------
so .2& 22 39 58 7& 89 9& 99 • • • • 52 .25 22 39 59 77 90 9& 99 
SIJ .25 22 IJO &I 78 90 97 99 
5& .21J 22 ... &2 80 91 97 99 
58 .21J 23 42 &3 81 92 97 99 
&o .24 23 42 &It 82 93 98 99 
&It • 23 24 .... && 83 94 98 • &8 .22 2lt ItS &8 as 95 99 
72 .21 25 47 70 87 9& 99 
7& .21 25 48 71 88 9& 99 
so .20 2& 49 73 89 97 99 
Sit .20 2& 51 74 90 97 • 88 .19 27 52 7& 91 98 
92 .19 27 53 77 92 98 
9& .19 28 SIJ 79 93 99 
100 .18 29 ss 80 9't 99 
120 .17 31 &o 85 9& • 140 .IS 33 &s 89 98 
1&0 .14 35 &9 92 99 
180 .14 37 73 94 99 
200 
·" 
39 7& 9& • 250 .11 .... 83 98 
300 .10 lt8 88 99 
350 • 10 52 91 • 400 .09 ss 94 
450 .09 59 9& 
500 .08 &2 97 &oo .07 &7 99 
700 .07 72 99 
800 .o& 7& * 900 .o& 80 
1000 .o& 83 
* Power values below thfs point are greater than .995.

34 2 THE t TEST FOR MEANS 
Table 2.3.4 
Power oft test of m1 = m2 at a, = .01 
d 
------------------
n de .10 .20 .30 .Ito .so .60 .70 .80 1.00 1.20 1.1to 
8 l.lt9 01 02 02 03 OS 07 09 12 21 33 46 
9 1.38 01 02 02 olt OS o8 II IS 25 39 Sit 
10 1.28 01 02 03 olt 06 09 12 17 29 ItS 61 
II 1.21 01 02 03 olt 07 10 lit 20 33 so 67 
12 I.IS 01 02 03 OS 07 II 16 22 38 ss 72 
13 1.10 01 02 03 OS 08 12 18 25 42 61 77 , .. t.os 01 02 03 06 09 lit 20 27 46 65 81 
IS 1.01 01 02 olt 06 10 IS 22 30 so 70 as 
16 .97 01 02 olt 07 II 16 Zit 33 Sit 73 88 
17 .9'+ 01 02 olt 07 12 18 26 35 57 77 90 
18 .91 01 02 Olt 08 12 19 28 38 61 80 92 
19 .88 01 02 OS 08 13 21 30 Itt 64 83 9lt 
20 • 86 01 02 OS 09 , .. 22 32 .... 67 8s 9S 
21 .83 01 03 OS 09 IS 24 34 46 70 87 96 
22 .81 01 03 OS 10 16 25 36 49 73 89 97 
23 .79 01 03 06 10 17 27 38 51 75 91 98 2ft .78 01 03 06 II 18 28 ItO Sit 78 92 98 
25 .76 01 03 06 I 1 19 30 lt2 56 80 93 99 
26 .71t 01 03 06 12 20 31 .... 58 82 95 99 
27 .73 01 03 07 12 21 33 lt6 60 8lt 95 99 
28 .71 02 03 07 13 22 34 lt8 63 85 96 99 
29 .70 02 03 07 lit 23 36 50 65 87 97 * 
30 .69 02 03 07 lit 21t 37 52 66 88 97 
31 .68 02 Olt 08 15 25 39 sit 68 89 98 
32 .66 02 olt 08 15 26 ItO 56 70 91 98 
33 .6S 02 olt 08 16 27 42 57 72 92 98 
34 .64 02 Olt 08 17 28 lt3 59 7ft 92 99 
3S .63 02 olt 09 17 30 ItS 61 75 93 99 
36 .62 02 Oft 09 18 31 46 62 77 9lt 99 
37 .62 02 olt 09 18 32 48 64 78 95 99 
38 .61 02 olt 10 19 33 49 66 80 9S 99 
39 .60 02 olt 10 20 34 50 67 81 96 * 
ItO .59 02 olt 10 20 35 52 68 82 96 
42 .sa 02 OS 11 22 37 ss 71 8lt 97 .... .56 02 OS 12 23 39 57 7lt 86 98 
lt6 .ss 02 OS 12 21t Itt 60 76 88 98 lt8 .sit 02 05 13 26 lt3 62 78 90 99

2.3 POWER TABLES 35 
Table 2.3.4 (continued) 
---------- -------------------
d 
----·- -----------
n d c .10 .20 .30 .40 .so .60 .70 .so 1.00 1.20 1.40 
---· -------
so .53 02 06 ,,. 27 45 64 81 91 99 * * 52 .51 02 06 14 28 47 67 82 92 99 
S4 .so 02 06 IS 30 49 69 84 93 99 
S6 .so 02 06 16 31 51 71 86 94 * ss .49 02 06 16 32 53 73 87 95 
60 .48 02 07 17 34 55 75 88 96 
64 .46 02 07 18 36 58 78 91 97 
68 .45 02 o8 20 39 62 81 93 98 
72 .44 02 o8 21 42 65 84 94 98 
76 .42 03 09 23 44 68 86 95 99 
80 .41 03 09 24 47 71 88 96 99 
84 .40 03 10 26 50 74 90 97 99 
88 .39 03 10 27 52 76 91 98 * 92 .38 03 11 29 S4 78 93 98 
96 .38 03 11 30 57 80 94 99 
100 .37 03 12 32 59 82 9S 99 
120 .34 04 IS 39 69 90 98 * 140 .31 04 18 47 77 94 99 
160 .29 OS 21 54 84 97 * 180 .27 OS 25 60 88 98 
200 .26 06 29 66 92 99 250 .23 07 36 78 97 * 300 .21 09 4S 86 99 
350 .20 10 53 92 * 400 .18 12 60 95 4SO .17 14 66 97 
soo .16 16 72 98 600 .1 s 20 81 * 700 .14 24 88 
800 • 13 28 92 
900 .12 33 95 
1000 .12 37 97 
* Power values below thfs pofnt are greater than .995.

36 2 THE t TEST FOR MEANS 
Table 2.3.5 
Power of t test of m1 = m, at a2 = .05 
d 
n de .10 .20 .)0 .Ito .so .60 .70 .so 1.00 1.20 1.1to 
8 1.07 OS 07 09 11 IS 20 2S )I 46 60 73 
9 1.00 OS 07 09 12 16 22 28 3S Sl 6S 79 
10 .94 06 07 10 1) 18 Zit )I 39 S6 71 Bit 
11 .89 06 07 10 lit 20 26 )It It) 61 76 a7 
12 .as 06 08 11 IS 21 28 37 46 6S ao 90 
13 .81 06 08 11 16 23 31 ItO so 69 a) 93 lit .78 06 08 12 17 25 33 It) 53 72 a6 9lt 
IS .75 06 08 12 .a 26 3S ItS S6 75 88 96 
16 .72 06 08 1) 19 28 37 48 59 78 90 97 
17 .70 06 09 13 20 29 39 51 62 80 92 9a 
Ia .68 06 09 lit 21 31 ltl 53 6lt 8) 9lt 98 
19 .66 06 09 IS 22 32 It) ss 67 as 9S 99 
20 .64 06 09 IS 23 33 ItS sa 69 a7 96 99 
21 .62 06 10 16 24 3S lt7 60 71 aa 97 99 
22 .61 06 10 16 2S 36 49 62 73 90 97 99 
23 .59 06 10 17 26 )a Sl 6lt 7S 91 98 * 2ft .sa 06 10 17 27 39 S3 66 77 92 98 
25 .S7 06 II t8 28 Itt ss 68 79 93 99 
26 .56 06 11 t9 29 lt2 56 69 80 9lt 99 
27 .ss 06 II 19 30 It) sa 71 82 95 99 28 .sit 07 11 20 31 ItS 59 73 83 96 99 
29 .53 07 12 20 32 46 61 74 as 96 99 
30 .sz 07 12 21 33 lt7 63 76 a6 97 * 31 .51 07 12 21 )It lt9 6lt 77 87 97 
32 .so 07 12 22 3S so 6S 78 88 98 
33 .49 07 13 22 36 Sl 67 ao 89 98 )It .ItS 07 13 23 37 53 68 al 90 98 
35 .Ita 07 13 23 38 sit 70 az 91 98 
36 .47 07 13 Zit 39 ss 71 a) 92 99 
37 .46 07 lit 25 39 S6 72 8lt 92 99 )a .46 07 lit 25 ItO 57 73 as 93 99 
39 .Its 07 lit 26 Itt sa 74 a6 9lt 99 
Ito .Its 07 lit 26 lt2 60 75 87 9lt 99 lt2 .It) 07 IS 27 ltlt 62 77 89 95 99 
ltlt .lt2 07 IS za 46 6lt 79 90 96 * lt6 .It I 08 16 30 ItS 66 a. 91 97 
ItS .It I 08 16 31 lt9 6a a) 92 97

2.3 POWER TABLES 37 
Table 2.3.5 (continued) 
d 
--------
n d .10 c .20 .30 .40 .so .60 .70 .80 1.00 1.20 1.40 
·--·~----
so .40 08 17 32 so 70 84 93 98 * * * 52 .39 08 17 34 51 71 86 94 98 
S4 .38 08 18 34 53 73 87 95 98 
S6 .37 08 Ia 3S ss 74 aa 96 99 
sa .37 08 19 36 57 76 a9 96 99 
60 .36 oa 19 37 sa 77 90 97 99 
64 .35 09 20 39 61 ao 92 9a 99 
6a .34 09 21 41 64 82 93 9a * 72 .33 09 22 43 66 as 94 99 
76 .32 09 23 45 69 86 95 99 
ao .31 10 24 47 71 sa 96 99 
84 .30 10 25 49 73 90 97 99 
a a .30 10 26 51 75 91 9a * 92 .29 10 27 52 77 92 9a 
96. .29 11 2a 54 79 93 99 
100 .2a 11 29 56 ao 94 99 
120 .26 12 34 64 87 97 * 140 .24 13 3a 71 92 99 
160 .22 14 43 76 95 99 
180 .21 16 47 al 97 * 
200 .20 17 51 as 9a 
250 .1!! 20 61 92 99 
300 .l!i 23 69 96 * 350 .1 5 26 75 9a 
400 .14 29 a1 99 4SO .13 32 as 99 
soo .12 35 as * 600 .11 41 93 
700 .10 46 96 
aoo .10 52 9a 
900 .09 56 99 
1000 .09 61 99 
* Power values below this point are greater than .995.

38 2 THE t TEST FOR MEANS 
Table2.3.6 
Power oft test of m1 = mz at ilz = .10 
d 
n de .10 .20 .30 .40 .so .60 .70 .so 1.00 1.20 1.40 
8 .88 11 12 1S 20 25 31 38 46 61 74 as 
9 .82 11 13 16 21 27 34 42 so 66 79 89 
10 .78 11 13 17 22 29 37 4S S3 70 83 92 
11 .74 11 13 18 24 31 39 48 S7 74 86 ,. 
12 .70 11 14 19 2S 33 42 Sl 60 77 89 96 
13 .67 11 14 19 26 34 44 S4 63 so 91 97 
14 .64 11 14 20 27 36 46 S7 66 83 93 98 
1S .62 11 IS 21 29 38 49 S9 69 ss ,. 98 
16 .60 11 1S 21 30 40 Sl 62 72 87 9S 
" 17 .sa 11 IS 22 31 42 S3 64 74 89 96 
" 18 .s6 11 16 23 32 43 ss 66 76 90 97 
" 19 .ss 11 16 24 33 4S S7 68 78 92 98 * 
20 .s3 12 16 24 3S 47 S9 70 so 93 98 
21 .52 12 17 25 36 48 61 72 82 ,. 99 22 .Sl 12 17 26 37 so 62 74 83 95 
" 23 .so 12 17 26 38 51 64 76 as 96 99 24 .48 12 18 27 39 53 66 77 86 96 
" 25 .47 12 18 28 40 S4 67 79 88 97 
" 26 .46 12 18 29 41 55 69 80 89 97 * 27 .46 12 19 29 42, 57 70 82 90 98 
28 .4S 12 19 30 44 sa 72 83 90 98 
29 .44 12 19 31 4S S9 73 84 91 98 
30 .43 12 20 31 46 61 74 as 92 99 
31 .42 13 20 32 47 62 76 86 93 99 
32 .42 13 20 33 48 63 77 87 93 99 
33 .41 13 21 33 49 64 78 88 ,. 99 34 .40 13 21 34 50 66 79 89 95 
" 35 .40 13 21 3S S1 67 80 89 9S 99 
36 .39 13 22 3S 52 68 81 90 96 99 
37 .39 13 22 36 52 69 82 91 96 * 38 .38 13 22 37 53 70 83 91 96 
39 .38 13 23 37 54 71 84 92 97 
40 .37 13 23 38 55 72 84 93 97 42 .36 13 24 39 57 74 86 ,. 98 
44 .3S 14 24 40 58 75 87 95 98 
46 .3S 14 25 41 60 77 89 95 
" 48 .34 14 25 43 62 79 90 96 
"

2.3 POWER TABLES 39 
Table 2.3.6 (continued} 
-----------· 
d 
n de .10 .20 .30 .40 .so .60 .70 .so 1.00 1.20 1.40 
so .33 14 26 .... 63 80 91 97 99 * * * 52 .)3 Ill 27 ItS 6S 81 92 97 99 
511 .32 Ill 27 116 66 83 93 98 99 
56 .31 IS 28 117 68 811 93 98 99 
sa .31 IS 29 49 69 as 94 98 * 
60 .30 IS 29 so 70 86 95 98 
611 .29 IS 30 52 73 88 96 99 
68 .28 16 32 54 75 90 97 99 
72 .28 16 33 56 77 91 97 99 
76 .27 16 34 ss 79 92 98 * 
80 .26 17 35 60 81 93 98 
84 .26 17 36 61 82 94 98 
88 .25 17 37 63 84 95 99 
92 .211 18 39 65 ss 96 99 
96 .24 18 110 66 87 96 99 
100 .23 18 Ill 68 88 97 99 
120 .21 20 46 75 93 99 * 140 .20 22 Sl 80 95 99 
160 .18 23 56 as 97 * 180 .17 25 60 88 98 
200 .16 26 611 91 99 
250 .Is 30 72 96 * 300 .13 34 79 98 
350 .12 37 84 99 400 • 12 41 88 * 4SO 
·" .... 91 
soo .10 117 93 600 • 10 53 97 
700 .09 59 98 
800 .oa 611 99 
900 .oa 68 * 1000 .07 72 
* Power values below this point ere greeter than .995.

40 
For two-tailed tests [formula (2.2.2)], 
d-lmA-mal 
- ' (J 
2 THE t TEST FOR MEANS 
where the alternate hypothesis specifies only that mA =1= m 8 • 
Provision is made ford = .10 (.10) .80 (.20) 1.40. Conventional definitions 
of ES have been offered above, as follows: 
small: d= .20, 
medium: d= .50, 
large: d = .80. 
3. Sample Size, n. This is the size of each of the two samples being 
compared. Provision is made for n = 8 {I) 40 (2) 60 (4) 100 (20) 200 (50) 
500 (1 00) 1000. 
The values in the body of the table are the power of the test times 100, 
i.e., the percentage of tests carried out under the given conditions which will 
result in the rejection of the null hypothesis. The values are rounded to the 
nearest unit, and they are generally accurate to within ± 1 as tabled (i.e., 
to within .01). 
Illustrative Examples 
2.1 An experimental psychologist designs a study to appraise the effect 
of opportunity to explore a maze without reward on subsequent maze 
learning in rats. Random samples of 30 cases each are drawn from the 
available supply and assigned to an experimental (E) group which is given 
an exploratory period and a control (C) group, which is not. Following 
this, the 60 rats are tested and the number of trials needed to reach a cri
terion of two successive errorless runs is determined. The (nondirectional) 
null hypothesis is I mE - me I = 0. She anticipates that the ES would be 
such that the highest 600Jo of one population would exceed the lowest 60% of 
the other, i.e., U2 = 60% (Section 2.2). Referring to Table 2.2.1, she finds 
that U 2 = 59.9% is equivalent to our conventional definition of a medium 
effect: d = .50. That is, the alternative hypothesis is that the population 
means differ by half a within-population standard deviation. The significance 
criterion is a 2 = .05. What is the power of the test? Summarizing the speci
fications, 
a2 = .05, d=.50, ne =nc =n = 30. 
In Table 2.3.5 (for a 2 = .05), for column d = .50 and row n = 30, power

2.3 POWER TABLES 41 
equals .47. Thus, for the given sample sizes and using the a 2 = .05 signifi
cance criterion, the investigator does not quite have a fifty-fifty chance of 
detecting d = .50. 
The choice of d need not have proceeded by asserting the expectation 
that the ES was "medium" and using the conventional d = .5 value. Experi
ence with the subjects and the maze in question or reference to the literature 
may have provided the experimenter with an estimate of the within
population standard deviation of trials scores, a (say 2.8), and theory or 
intuition may have suggested a specific value for the experimental effect, 
I me - mE I ( = 2 trials, let us say). She would then use the explicit formula 
(2.2.2), 
d= lmt-mzl=2=.71. 
CT 2.8 
In this case, in Table 2.3.5 with n = 30 as before but now with 
d = . 70, power is found to be . 76 (or by linear interpolation for d = . 71, 
power = . 77). 
It can also be argued that, given a theory, the psychologist would probably 
predict the direction of the difference, say me> mE (i.e., the animals profit 
from their exploratory experience) and that therefore a directional test 
should be used. In this case, Table 2.3.2 for a 1 = .05 would be used, with 
the results 
for "medium" d = .50: 
for explicit d (from (2.2.1)) = .71: 
n=30, 
n=30, 
power= .61, 
power= .86. 
As described above (Chapter I, Section 1.2), power is greater for direc
tional tests than nondirectional tests, other things equal, provided that the 
experimental results are in the anticipated direction. Experimenters are in an 
embarassing position when they obtain large experimental effects in the un
anticipated direction (Cohen, 1965, pp. 106-111). 
This example was chosen, in part, to point out that the frequently selec
ted sample size of 30 does not provide adequate power at the conventional 
a2 = .05 against a medium ES, which is frequently as large as can reasonably 
be expected. Only when a large (d = .80) ES can be anticipated, for n = 30 
at a2 = .05, is .power as high as most investigators would wish, in this in
stance .86 (from Table 2.3.5). When a small (d = .20) ES is anticipated, for 
n = 30, a 2 = .05, power is only .12 (Table 2.3.5)-probably not worth the 
effort involved in performing the experiment. 
2.2 A psychiatric investigator, in pursuing certain endocrinological 
factors implicated in schizophrenia, performs an experiment in which urine 
samples of 500 schizophrenics and 500 comparable normals are analyzed

42 2 THE t TEST FOR MEANS 
for a certain relevant metabolic product which is approximately normally 
distributed with homogeneous variability. Since the implicated endocrino
logical factor is only indirectly related to the metabolic product in the urine 
and perhaps for other reasons, he anticipates only a small ES, specifically 
that d = .20. He selects the conservative significance criterion of a2 = .01. 
What is the power of his t test? Summarizing the specifications: 
d=.20, 
In Table 2.3.4 (for a2 = .01), for column d = .20, row n = 500, power 
=.72. 
Were he to be satisfied with the less stringent a2 = .05 significance 
criterion, he would find (from Table 2.3.5) power equal to .88. Note that 
rather large samples are required to detect small effects (at least as we have 
conventionally defined them). Ordinarily, the investigator seeking to detect 
a small effect will hardly be able to afford the luxury of a stringent signifi
cance criterion such as a= .01. He may well want to consider increasing his 
Type I (a) error risk to perhaps .10 in order to keep the magnitude of his 
Type II (b) error risk from becoming so large as to make the experiment 
uninformative in the likely event of a nonsignificant difference. Naturally, 
the increase in a is made before, not after, the data are collected. 
2.3.2 CASE 1 : nA # n8 , u A = u8 • The power tables will yield useful 
approximate values when, from the two normal equally varying populations, 
samples of different sizes are drawn. In such cases, compute the harmonic 
mean ofnA and n8 , 
(2.3.1) 
and in the n column of the table, find n'. 
Power values found under these conditions will be underestimates. 1 How
ever, within the values for n available in the table when nA/n8 is between .5 
and 2.0, the true value will generally be within .01 of the tabled value. 
Further, once n' is large (say greater than 25), even far greater discrepancies 
between nA and n8 will result in trivially small underestimates. 2 
The fact that nA is not equal to n8 will not effect the validity of the interpre
tation of d in terms of the U and r measures of Section 2.2, provided we 
continue to conceive of the populations as equally numerous, although the 
samples are of unequal n. 
1 This is because the table is treating the t test for n as based on df = 2n' - 2, when 
there are actually df =nA + n8 - 2, a larger value. 
z This is because of the speed with which the t distribution with df >SO approaches 
that with df = oo, i.e., the normal distribution.

2.3 POWER TABLES 43 
Dlustrative Example 
2.3 In a psychological service center, cases are assigned by an essen
tially random process to different psychotherapeutic techniques, a "standard" 
technique (A) and one featuring some innovation (B). After a period of 
time, 90 cases have been treated by Method A and 60 cases by Method B. 
The investigators wish to determine whether the new method (B) is better 
than the old (A), using final staff conference consensus ratings of improve
ment as the criterion. They posits an ES such that, with the B population 
higher, about 40% ( = U 1) of the area covered by both population distri
butions would not overlap (see Chapter 2, Section 2.2). From Table 2.2.1, 
he finds that U 1 = 38.2% is equivalent to d = .6. The statement of the problem 
implies a directional test, since presumably they are indifferent to the possi
bility that B is worse than A. (Recall that the null hypothesis here is mA :S 
m8 , thus that B worse than A is indistinguishable from B = A.) Accord
ingly, they use a one-tailed test, with, say the a 1 = .05 significance criterion. 
Thus, the specifications are 
a1 = .05, d = .6 (U 1 = 38.2%), nA = 90 =1= 60 = na 
With unequal n, he finds [from (2.3.1 )] 
n' = 2nA na = 2(90) (60) = 10800 = n. 
nA+n 8 90+60 150 
(Note that n', the harmonic mean, is smaller than the arithmetic mean, 
which is (90 + 60)/2 = 75.) 
In Table 2.3.2 (for a 1 = .05), column d = .6, row n = 72, he finds power 
equal to .97 (a trivially small underestimate). 
Note that had they performed a nondirectional test which would have 
permitted the conclusion that B was worse than A, power (Table 2.3.5 for a2 
= .05) would have been .94. Power is less, but at this level not much less; 
they might consider the possibility of reaching the conclusion that B is worse 
than A worth the small loss of power. 
2.3.3. CASE 2: aA =l=aa, "" = n8 • For normal populations of unequal 
variance, the formula for t does not follow the tabled values fort, that is, 
this condition constitutes a "failure of the assumptions" (or more properly 
conditions) under which t is generated. However, there is ample evidence 
for the robustness of the t test despite moderate failure of this assumption 
provided that sample sizes are about equal (Scheffe, 1959; Cohen, 1965). 
Approximations to the true power values which are adequate for most 
purposes are available by using the tables in the ordinary way. 
It should be kept in mind that when u A =I= u8 , the definition of d will be

44 2 THE t TEST FOR MEANS 
slightly modified. Since there is no longer a common within-population a, 
d is defined as above (formulas (2.2.1) and (2.2.2)), but instead of a in the 
denominator, the formula requires the root mean square of aA and a 8 , 
that is, the square root of the mean of the two variances: 
(2.3.2) a'= Ja:2-;-~~2 
The unequal variability need not affect the conception of d developed 
in Section 2.2. Given that there is a difference between a A and a 8 , we merely 
are using a kind of average within-population standard deviation to standar
dize the difference between means. It is not the arithmetic mean of a A 
and a 8 , but, as noted, the root mean square. (However, unless aA and a 8 
differ markedly, a' will not differ greatly from the arithmetic mean of aA 
and a8 .) 
'In interpreting d for this case, the U (percent nonoverlap) measures can 
no longer be generally defined and the Table 2.2.1 U columns will not obtain. 
However, interpreting d in terms of r and r 2 proceeds completely unaffected 
by a A =F a 8 , and the conventional definitions of small, medium, and large d 
can also continue to be used. 
Note that if a A =I= a 8 and it is also the case that nA =I= n 8 , the nominal values 
for t and power at a given significance criterion, a, may differ greatly from 
the true values (Scheffe, 1959; Cohen, 1965, p. 115). Under these conditions 
(a A oF- a 8 and nA ~·n 8 , simultaneously), the values in Tables 2.3 may be greatly 
in error. 
Illustrative Example 
2.4 A labor economist plans a sample survey of men and women 
workers in a given occupation to determine whether their mean weekly 
wages differ. He proceeds to do at test, 3 using random samples of 100 cases 
in each group and a nondirectional significance criterion of a2 = .01. He 
deems it quite possible that the wage variability differs between the two 
populations, i.e., a A =1= a 8 • He may arrive at the ES = d he is interested in de
tecting in any of the following ways: 
J. Explicit d. He may plan for allowing that the difference between 
means, lmA-m8 l, is $2.00 a week, and that the "average" variability of 
the two populations is $4.00. Note that this value is not the standard devia
tion of either the population of men workers or that of women workers, 
3 Departure from normality of the population distributions should not materially 
affect the validity of the t test and power estimate for samples of this size.

2.3 POWER TABLES 45 
but the root mean square of their respective population standard deviations, 
a' (formula (2.3.2)). He then finds d by formula (2.2.2), at $2.00/$4.00 = .5. 
2. Direct Use of d. From the experience with the d concept, he may 
directly posit d = .5, or arrive at that value as a convention. Although the 
unit he is using is a' and not a, this need not substantially alter his concep
tion ofd. 
3. Correlation and Proportion of Variance. If he finds it conceptually 
convenient to work in correlational terms, he may conceive of the ES he 
seeks to detect as a degree of (point biserial) correlation between sex and 
weekly wage as r ~ .25, or as the amount of wage variance associated with 
sex as r 2 ~ .06. In Table 2.2.1, he finds that r = .243 and r 2 = .059 are equiva
lent to d = .5. The fact that a A# a 8 does not at all affect the validity of the 
correlational interpretation of a mean difference. Note, however, that under 
these conditions the U measures no longer apply. 
Thus, by any of the above routes, we have the specifications: 
d=.5, 
In Table 2.3.4, for column d = .5, row n = 100, he finds power equal to 
.82. If he is prepared to work with the less stringent a 2 = .05, he would find 
from Table 2.3.5 power equal to .94. On the other hand, if he is prepared to 
restrict his test to detecting a wage difference favoring men workers and 
not the opposite, he would use the a 1 = .01 level and from Table 2.3.1 find 
power= .88. 
2.3.4 CASE 3: ONE SAMPLE OF n OBSERVATIONS. Up to this point we 
have considered the most frequent application of the t test, i.e., to cases 
involving the difference between two sample means where we test the hypoth
esis that two population means are equal or, equivalently, that their differ
ence is zero. The t test can also be used with a single sample of observations 
to test the hypothesis that the population mean equals some specified value, 
H 0 : m =c. The value specified is relevant to some theory under considera
tion. As an example, consider an anthropological field study of a preliterate 
group in which a random sample of n children is tested by means of a 
"culture-fair" intelligence test which yields an IQ whose mean, as standar
dized in Western culture, is 100. The null hypothesis then is that the popula
tion mean for the preliterate children is 100. As another example, consider 
an attitude scale so constructed that a neutral position is represented by a 
value of 6 (as in Thurstone equal-appearing interval scaling). For a single 
sample of n subjects, one can test the null hypothesis that the population 
from whence they are drawn is, on the average, neutral, i.e., H 0 : m =6. 
Rejection with a sample mean greater than 6 yields the conclusion that the

46 2 THE t TEST FOR MEANS 
population is on the average "favorable" toward the social object, and 
with less than 6 that the population is on the average "unfavorable." 
For the one-sample case (Case 3), we define 
(2.3.3) 
as the ES index. Conceptually there has been no change: d3 ' is the differ
ence between the (alternate) population mean (m) and the mean specified by 
the null hypothesis (c), standardized by the population standard deviation 
(a). Since cis conceived as the mean of a normal population whose standard 
deviation is also a, i.e., the population specified by the null hypothesis, the 
interpretation ofd/ proceeds exactly as described in Section 2.2 with regard 
to Table 2.2.I and the operational definition of small, medium, and large 
effects. 
However, the tables cannot be used as for the Case 0 two-sample test 
for two reasons: 
I. In the statistical test for Case 0, there are two sample means, each 
of n cases, each contributing sampling error to the observed sample difference 
between means, while in the one-sample test, there is only one sample mean 
based on n cases, the value c being a hypothetical population parameter 
and thus without sampling error. 
2. The power tables were computed on the basis that n is the size of 
each of two samples and that therefore the t test would be based on 2(n- I) 
degrees of freedom. In the one-sample case, t is perforce based on only n - I 
degrees of freedom. 
Thus, if one simply used the power tables directly for d3 ' and n for the 
one-sample case, one would be presuming (a) twice as much sampling error 
with consequently less power and (b) twice the number of degrees of freedom 
with consequently more power than the values on which the tables' prepara
tion was predicated. These are not, however, equal influences; unless the 
sample size is small (say less than 25 or 30), the effect of the underestimation 
of the degrees of freedom is negligible. On the other hand, the doubling of 
the sampling error would have a substantial effect for all values of n. How
ever, the latter is readily compensated for. For the one-sample case, use 
the power tables with n and 
(2.3.4) 
Multiplying d3' by J2 {approximately 1.4) compensates for the tables' 
assumption of double the error variance. The other problem resulting from 
the use of n is that the tabled value for power presumes that the degrees of

2.3 POWER TABLES 47 
freedom are 2( n - 1 ), when actually there are only n - 1 degrees of freedom. 
However, since t approximates the limiting normal distribution fairly well 
even when its degrees of freedom are as few as 25 or 30, power values based 
on double the actual degrees of freedom will not be materially overestimated 
except in very small samples. 
Seeking values ford =d 3 'V2 raises the troublesome problem of numbers 
intermediate between the ones tabled. However, linear interpolation between 
power values will, except in rare instances, provide approximate power 
values which will differ from the true ones by no more than one or two units. 
The value of d3 ' (not d) may be arrived at (or interpreted) through the 
equivalences with the U and r statistics (Section 2.2 and Table 2.2.1 ). It 
requires the further conceptualization that c [the "null" value of the popu
lation mean, formula (2.3.3)] is the mean of a normal population whose 
a and size are equal to that of the population being sampled. 
In summary, for Case 3, one defines d3 ' as above and interprets it exactly 
as described in Section 2.2, but values for power are sought in the power tables 
by means ofd =d 3 'V2. The resulting value is, except for very small samples, 
a very slight overestimate. 
Illustrative Example 
2.5 It can be taken as known because of extensive record keeping over 
a long period, that under standard conditions a given strain of laboratory 
rats has a mean weight gain of 70 grams from birth to 90 days. To test the 
implications of a developmental theory, an experiment is performed in which 
a sample of 60 animals is reared from birth in total darkness. The investigator 
is interested in whether, under these experimental conditions, the mean 
weight gain of a population of animals departs from the standard population 
mean of 70 in either direction, even slightly. Thus, the null hypothesis he 
tests is H0 : m = c = 70. The investigator accepts d3 ' = .20 [formula (2.3.3)] 
as a conventional operational definition of a slight departure. He uses the 
relatively lenient significance criterion of a2 = .I 0. 
In order to allow for the fact that we have only one sample mean contri
buting to error, rather than the two which the construction of the tables 
presumes, the tables must be considered not ford 3 ', but using formula (2.3.4), 
for d =d 3 'V2 = .20 (1.4) = .28. Thus, the specifications for estimating 
power are 
a2 = .10, d = .28, n=60. 
In Table 2.3.6. (for a2 = .10), for row b = 60, he finds power in columns 
d = .20 and d = .30 to be .29 and .50, respectively. Linear interpolation

48 2 THE t TEST FOR MEANS 
between these values yields approximate power at d = .28 of .8(.50- .29) 
+ .29 = .46. 
2.3.5 CASE 4: ONE SAMPLE OF n DIFFERENCES BETWEEN PAIRED OBSER
VATIONS. Although the general one-sample case as described in Case 3 
above does not occur with much frequency in behavioral science applications, 
a special form of it appears quite often. Data are frequently gathered in 
X, Y pairs which are matched in some relevant way so that there are n pairs 
of X, Y observations. The t test of the mx- my difference proceeds with the 
paired differences, X- Y = Z. Since mx- my= m<X-Y) = mz, the null 
hypothesis that mx- my = 0, or equivalently that mx = my, is identical 
to the null hypothesis that mz = 0. This in turn means that the one-sample 
formula for d3 ' (2.3.3) has c = 0 and becomes 
(2.3.5) 
The Z subscript is used to emphasize the fact that our raw score unit 
is no longer X or Y, but Z. If the investigator is content to work with <7z 
as the standardizing unit, he can proceed to do so as described for Case 3, 
usingdz', and looking in the power tables ford =dz'Vl [formula (2.3.4) for 
Z). 
Note, however, that the t test predicated here is the one described in 
textbooks as being for matched, dependent, or correlated means. If one were 
to compute the product moment r between the X andY values for each pair 
in the population, the result would in general be a nonzero value. Indeed, 
since matching is an experimental design technique used to remove irrelevant 
sources of variance (see above, section 1.3), in practice such an r will be posi
tive and material, say at least greater than + .30. In contrast, with indepen
dent samples such as have been described in previous sections of this chapter, 
the random pairing of X and Y values implied would perforce yield a popu
lation r of zero. 
Now, the <7z of the denominator in formula (2.3.4), and hence the unit in 
which the ES index dz' for the difference in matched pairs is expressed, is 
given by 
(2.3.6) - - ~ ~-- ~+ --2-2----· <7z- <1 x-Y- v ax <7y - raxay. 
Note that as r (the population between X and Y as paired) increases, 
az decreases. In the case of matched pairs here being considered, on the 
assumption of equal variance, i.e., <7x2 = ay2 = <12, 
(2.3.7) 
Thus, the relative size of the standardizing unit for the dz' of Case 4

2.3 POWER TABLES 49 
(dependent) to the d of Case 0 (independent) is uv'2(1 - r)fu = V2(1 - r). 
In other words, a given difference between population means for matched 
(dependent) samples is standardized by a value which is V2(1-~r) as large 
as would be the case were they independent. Alternatively (and equivalently}, 
the dz' value used as an ES index for means from matched samples, when 
expressed in the same terms as for independent samples, namely a, the 
common within-population standard deviation, is l/v'2(t.=. r) larger than 
the d value for the same raw score difference in independent samples. 
Although one can treat the matched pairs in Case 3 form, the standard
izing unit, uz, will vary in size inversely with the size of r, as shown in formula 
(2.3.7.). When no estimate of r can be made, one has no choice but simply 
to apply the Case 3 procedure to the one sample of paired differences Z, 
keeping in mind that the dz' unit is uz. With an estimate of r available, a 
preferable procedure is to use as the ES index 
(2.3.8) 
Note that this is identically the same index as the d of formulas (2.2.1) 
and (2.2.2), the difference between means standardized by the within
population u. As was the case for d3', all the interpretive material (e.g., 
U, r, r 2) of Section 2.2 holds. However, for correct power values, the value 
located in the power tables is not d4 ', but rather 
(2.3.9) d = d4 ' 
v'I-r 
As in Case 3, this procedure leads to an overestimate of power which 
is trivial for all but small samples, since the tables assume 2(n- I} degrees 
of freedom where only n - 1 are actually available. 
The advantages of matching can now be made readily apparent. Con
sider an investigation which is to concern itself with the question of a sex 
difference in some aptitude variable. Assume that elementary school boys 
and girls each have population u = 16, and one wishes to detect a difference 
in raw population means of 8 points, using samples of n = 40 subjects. 
Assume the test is to be performed at the two-tailed .05 level (a2 = .05). 
The relevant power table is 2.3.5. 
Case 0. Since the plan is to work with independent samples of 40 boys 
and 40 girls, we use n = 40 and 
d = lmA - mal = _!. 
0' 16 = •5 
to find power = .60.

so 2 THE t TEST FOR MEANS 
Case 4. Instead of independent samples of boys and girls, the investi
gator plans to draw 40 brother-sister pairs to detect the 8 point difference. 
There is the same ES, namely, 
d4' = lm.-m,l = _!. = .5. 
C1 16 
However, he estimates the r between brothers and sisters on this apti
tude variable as .6 and in Table 2.3.5 for n = 40 and 
d4' .5 .5 d = -= ·- = -- =. 79, VI-r VI- .60 .6325 
he finds power ~ .93. Thus, given the same 8 point or .5 standardized 
difference between means to detect, the use of the matched pairs design with 
an estimated matching r of .60 has resulted in power of .93 instead of only 
.60. 
Note that if r were .40 instead of .60, he would look for the value 
d= .s =~ =.65 
VI- .40 .7746 ' 
and find power~ .81 (by linear interpolation), a lesser increase because the 
matching r is smaller. See Section 11.4 for a general treatment of the relative 
power of difference and regressed difference scores. 
Dlustrative Examples 
2.6 An educational researcher has developed two different programed 
tests for teaching elementary algebra. From a high school grade, he selects 
50 pairs of pupils so that the two members of each pair have IQs within 3 
points of each other. He randomly assigns the members of each pair to the 
A and B programs, and following instruction, tests all subjects on a common 
algebra achievement test. He wishes to detect a difference [formula (2.3.8)] 
a small to medium value, using the a 2 = .05 significance criterion. It would 
not be correct to look for the value in the power table d4 ' = .40, because 
this value does not take into account the advantageous effect of matching. 
The appropriate ES for this situation is [formula (2.3.9)]: 
d = d4' = .4 
VI-r VI-r'

2.3 POWER TABLES 51 
r is the population correlation between IQ-matched pairs in algebra 
achievement. It is also the population r between IQ and algebra achieve
ment.4 From past educational research, or from the sample data (if this 
power analysis is being performed post hoc), he can estimate the population 
r as .55. Thus, 
.4 .4 d= =-=60 vi- .55 .6708 . . 
If he were lacking a basis for estimating r, the investigator would have 
reached the same result if he had postulated that the ES he was seeking to 
detect in terms of paired differences in the achievement test, A- B = Z 
units, was [from formula (2.3.5)) dz' = .42, so that, in Case 3 fashion, he 
would use the power tables ford = .42v2 ~ .60 [formula (2.3.4)]. 
Thus, in either instance, summarizing his specifications: 
a2 = .05, d= .60, n =50. 
From Table 2.3.5, column d = .60, row n = 50, he finds power = .84. 
Note that had the same problem been undertaken with independent 
random samples of 50 cases with the same ES, namely d = .40, power would 
be only .50 (Table 2.3.5). The effect of matching with an r of .55 makes the 
effective d equal to .60 with a resultant large increase in power (from .50 to 
.84). 
2.7 Many behavioral science researchers use the "own-control" prin
ciple, i.e., each subject is observed under two conditions, X and Y, and 
the experimental issue is the existence of a difference between mx and my. 
Thus, X, Y constitute the paired observations and the significance test is a 
straightforward instance of Case 4. Sometimes Y and X represent "before" 
and "after" some intervening experimental manipulation whose effect on 
a dependent variable is to be scrutinized. (In their failure to control for other 
concomitants of time, such studies may be misleading.) 
Consider a study to appraise the efficacy of prescribing a program of diet 
and exercises to a group of overweight male students. The researcher gets 
from each subject his" before" weight X, prescribes the program, and checks 
the "after" weight Y 60 days later. The study employs a sample of 80 sub
jects. The researcher wishes to know the power of a test at a1 = .01 to detect 
a mean loss (Z = X - Y) of 4 lb where the estimate of the population 
a= 12 lb. Thus [from formula (2.3.8)], d4 ' = 4/12 = .33. He may estimate 
4 Strictly speaking, this is true only if matching on IQ had been perfect. The postulated 
matching (within 3 points) approaches closely enough to make the equation of the two 
r's substantially accurate.

52 2 THE t TEST FOR MEANS 
that under these circumstances the population r of before with after weight 
would be in the vicinity of .80. Thus, his effective d [from formula (2.3.9)] 
is 
d .33 .33 
= - - = -- = .74. VI- .80 .4472 
Alternatively, he might have avoided the need to estimate rand reasoned 
that, considering the distribution of weight loss Z, he wanted to detect a 
mean loss of about .5 of the standard deviation of weight losses, i.e. [formula 
(2.3.5)] 
d , mz z =- =.5. uz 
To find the effective d, .5v'2 = .71, or, in this instance, about the same 
value (.74) found from the approach via formula (2.3.9). 
Summarizing the specifications: 
d=.74, n=60. 
In Table 2.3.1 (for a 1 = .01), in the row n = 60, columns d = .70 and 
.80, we find respectively power of .93 and .98 between which linear interpola
tion gives power of approximately .95. Thus, the researcher is almost certain 
of detecting a mean loss of 4 lb at the a 1 = .01 level, with n = 60. 
Note how a relatively small d4 ' of .33 becomes a d for table entry of 
.74 which yields a high power value because of the effectiveness of "own
control" matching. Such large matching r's are not infrequent in own
control designs in behavioral science. 
2.4 SAMPLE SIZE TABLES 
The tables in this section use values for the significance criterion, the 
ES to be detected, and the desired power to determine the sample size. They 
would therefore be of primary utility in the planning of experiments to provide 
a basis for the decision as to how many sampling units (n) are to be used. 
Although decisions about sample size in behavioral science are frequently 
made by appeal to tradition or precedent, ready availability of data, or 
intuition (Cohen, 1965, p. 97ff), unless Type II error rate considerations 
contribute to the decision, they can hardly be rational. 
2.4.1 CASE 0: uA = u 8 , nA = n8 . As was done in Section 2.3 for the 
power tables, the use of the sample size tables is first described for the 
conditions for which they were optimally designed, Case 0, where they yield 
the sample size, n, for each of two independent samples drawn from normal

2.4 SAMPLE SIZE TABLES 53 
populations having equal variances. Their use in other cases is described 
later. Tables are used for a, d, and the desired power; 
I. Significance Criterion, a. The same values of a are provided as for 
the power tables. For each of the following a levels, a table is provided: 
a1 = .01 (a2 = .02), a1 = .05 (a2 = .10), a1 = .10 (a2 = .20), a2 = .01 (a1 = 
.005), and a2 = .05 (a1 = .025). 
2. Effect Size, d. This value is defined and interpreted as above [formu
las (2.2.1, 2.2.2)] and used as in the power tables. The same provision is 
made: .10 (.10) .80 (.20) 1.40. 
To find n for a value of d not provided, an adequate approximation is 
given by substituting in the following: 
(2.4.1) 
where n.10 is the necessary sample size for the given a and desired power at 
d = .l 0, and d is the non tabulated ES. Round the result to the nearest integer. 5 
3. Desired Power. The sample size tables list desired values of .25, .50, 
.60, 2/3, .70 (.05), .95, .99. 
Some comment about the selection of the above values is in order. The 
.25 value is given only to help provide a frame of reference in sample size 
determination; it seems very unlikely that a behavioral scientist would nor
mally desire only one chance in four of rejecting a null hypothesis. The values 
are about equally spaced between .50 and .99. An exception to this equality 
of power interval is the provision of power of 2/3. This was made so as to 
give the sample size at which the odds are two to one that a given d would 
be detected. 
Entries for desired power values of .99, .95, and .90 are offered. This 
makes possible the setting of Type II error risk equal to the conventional 
Type I, or a, risks of .OJ, .05, and . 10. There are conceivable research cir
cumstances where, given an alternate-hypothetical value ofd, the investigator 
may wish to equalize his Type I (a) and Type II (b = I -power) risks. 
The tables will accommodate this demand and provide the n values to 
accomplish this aim at conventional a levels. 
5 The + 1 in the formula is optimal for tests at a1 =.OS (a 1 = .025). Slightly greater 
accuracy is obtained if constants other than 1 are added at other a levels, as follows: 
+ 1.5 at a1 = .01 (a 1 = .005) and a1 = .01 (az = .02), 
+ .7 at a1 =.OS (a1 = .10), and 
+ .4 at a1 = .10 (a 1 = .20). 
These constants are empirical and were determined by averaging discrepancies over the 
range power ;:::.70, .20 ~d ~ 1.00.

54 2 THE t TEST FOR MEANS 
TR!e 2.4.1 
n to detect d by t test 
•1 •• o• <•z •. oz> 
d 
P-r .10 .20 .30 .Ito .so .60 .70 .eo 1.00 1.20 1.40 
.25 Slt7 13e 62 36 24 17 13 10 7 s .. 
.so 1083 272 122 69 Its 31 24 1e 12 9 7 .60 1332 )34 149 es 55 38 29 22 15 11 8 
2/3 1552 382 170 97 62 .... 33 25 17 12 9 
.70 1627 408 le2 103 66 47 35 27 18 13 10 
.75 1803 452 202 114 74 52 38 30 20 14 11 
.eo 2009 503 224 127 82 57 42 33 22 IS 12 
.es 2263 567 253 143 92 64 48 37 24 17 13 
.90 2605 6S2 290 164 lOS 74 55 42 27 20 IS 
.95 3155 790 352 198 128 e9 66 51 33 23 18 
.99 4330 1084 482 272 175 122 90 69 45 31 23 
a1 • .os fez,. .10) 
d 
P-r .10 .20 .30 .Ito .so .60 .70 .eo 1.00 1.20 1.40 
.25 189 48 21 12 8 6 5 .. 3 2 2 
.so 542 136 61 35 22 16 12 9 6 5 .. 
.60 721 181 81 46 30 21 15 12 e 6 5 2/3 862 216 96 55 35 25 18 , .. 9 7 5 
.70 942 236 lOS 60 38 27 20 15 10 7 6 
.75 1076 270 120 68 .... 31 23 18 11 8 6 .eo 1237 310 138 78 so 35 26 20 13 9 7 .as 1438 360 160 91 58 .. , 30 23 15 11 8 
.90 1713 429 191 108 69 48 36 27 18 13 10 
.95 2165 S't2 241 136 87 61 45 35 22 16 12 
.99 3155 789 351 198 127 88 65 so 32 23 17 
a 1 = .10 (a 2 • .20) 
d 
Power .10 .20 .30 .Ito .so .60 .70 .eo 1.00 1.20 1.40 
.25 74 19 9 5 3 3 2 2 2 2 2 .so 329 82 37 21 14 10 7 5 .. 3 2 .60 471 118 53 30 19 14 10 e 5 .. 3 2/3 586 147 6S 37 24 17 12 10 6 .. 3 
.70 6S3 163 n 41 27 19 14 11 7 s .. 
.75 766 192 85 48 31 22 16 13 8 6 .. .eo 902 226 100 57 36 26 19 14 10 7 5 .as 1075 269 120 67 43 30 22 17 II 8 6 
.90 1314 329 146 82 53 37 27 21 14 10 7 .9S 1713 428 191 107 69 48 3S 27 18 12 9 .99 2604 651 290 163 104 n 53 41 26 18 14

2.4 SAMPLE SIZE TABLES 55 
Table 2.4.1 (continued} 
.2 = .01 c., •• 005) 
d 
,_,. .to .20 .30 ... 0 .so .60 .70 .so 1.00 1.20 t.lto 
.25 72S IS) S2 1!7 )I 22 17 1) 9 7 6 
.so 1329 333 11!9 ss ss 39 29 22 IS II 9 
.60 1603 402 ISO 102 66 1!6 )I! 27 IS 13 10 
2/3 ISIO 4Sit 20) liS 71! 52 39 30 20 , .. II 
.70 1921! ltS2 215 122 79 ss .. , 32 21 IS 12 
.1s 2108 S2S 236 131! S6 60 liS 35 23 17 13 
.so 233S 586 259 I liS 9S 67 1!9 )S 25 IS , .. 
.ss 2611 6Sit 292 165 106 ]I! 55 I!) 2S 20 IS 
.90 297S 746 ))2 188 120 81! 62 liS 31 22 17 
-95 3561! S92 39S 221! '" 
101 71! 57 37 26 20 
·" 
l!S08 120) 536 302 ,,. 1)6 100 77 so 35 26 
•z • .os c., = .o2sJ 
d 
,_,. .to .20 .)0 .1!0 .so .60 .]0 .so 1.00 1.20 t.lio 
.2S 332 84 )S 22 , .. 10 s 6 s .. 3 
.so 769 193 S6 .. , 32 22 17 13 9 7 5 .60 9SI 21!6 110 62 l!O 2S 21 16 11 s 6 
2/3 111!4 2S7 12S 73 1!7 33 21! 19 12 9 7 
.]0 123S )10 I)S 7S so 35 26 20 13 10 7 
.75 13S9 )liS ISS ss 57 l!O 29 2) IS 11 s 
.so 1571 393 175 99 6lt 45 33 26 17 12 9 
.S5 1797 4SO 201 113 73 Sl )S 29 19 ... 10 
.90 2102 526 2)1! 132 S5 59 1!4 )I! 22 16 12 
-95 2600 6SI 290 16) 105 73 51! 42 27 19 , .. 
.99 3675 920 1!09 231 I liS 103 76 ss )S 27 20 
However, in the judgment of the author, for most behavioral science 
research (although admitting of many exceptions), power values as large as 
.90-.99 would demand sample sizes so large as to exceed an investigator's 
resources. Even when, with much effort or at much cost, these large n's can 
be attained, they are probably inefficient, given the nature of statistical 
inference and the sociology of science. 
Why not seek power approaching 1.00, or equivalently, b risks close to 
zero? Why not use the simple principle, "the smaller the Type II error, the 
better"? For reasons that parallel the rejection of this principle as an opera-
tiona! principle for setting a levels. Other things equal, if a is made vanishingly 
small, power becomes quite small. Similarly, ifb is made very small (desired 
power very large), other things being equal, required sample sizes become 
very large. The behavioral scientist must set desired power values as well 
as desired a significance criteria on the basis of the consideration of the

2 THE t TEST FOR MEANS 
seriousness of the consequences of the two kinds of errors and the cost of 
obtaining data. He cannot literally place a dollar value on the "cost" of 
each kind of error, as can the industrial quality control engineer who uses 
exactly the same formal statistical inferential procedures. He can, however, 
approximate this approach by subjectively weighing the gravity of these 
two possibilities and the cost of generating data (but see Overall & Dalal, 
1965). 
The view offered here is that more often than not, the behavioral scientist 
will decide that Type I errors, which result in false positive claims, are more 
serious and therefore to be more stringently guarded against than Type II 
errors, which result in false negative claims. The notion that failure to find is 
less serious than finding something that is not there accords with the conven
tional scientific view. 
It is proposed here as a convention that, when the investigator has no 
other basis for setting the desired power value, the value .80 be used. This 
means that b is set at .20. This arbitrary but reasonable value is offered for 
several reasons (Cohen, 1965, pp. 98-99). The chief among them takes into 
consideration the implicit convention for a of .05. The b of .20 is chosen 
with the idea that the general relative seriousness of these two kinds of 
errors is of the order of .20/.05, i.e., that Type I errors are of the order of 
four times as serious as Type II errors. This .80 desired power convention 
is offered with the hope that it will be ignored whenever an investigator 
can find a basis in his substantive concerns in his specific research investi
gation to choose a value ad hoc. 
Returning to the Case 0 use of the n tables and summarizing, the investi
gator finds (a) the table for the significance criterion (a) he is using, and 
looks for (b) the standardized difference between the population means 
(d) along the horizontal stub and (c) the desired power along the vertical 
stub. These determine n, the necessary size of each sample to detect d at the 
a significance criterion with the desired power. 
Illustrative Examples 
2.8 Reconsider example 2.1 for the Case 0 use of the power tables in 
which an experimental psychologist is studying the effect of opportunity 
to explore a maze on subsequent maze-learning in rats. As described there, 
initially she wished to detect an ES of d = .50 at a2 = .05. Her plan to use n 
= 30 animals in each of her E and C groups resulted in a power estimate of 
.47. She will likely consider this value too low. Now let us assume that

2.4 SAMPLE SIZE TABLES 57 
she wishes power to be .80 and wants to know the sample size necessary to 
accomplish this. The specifications thus are 
a2 = .05, d = .50, power= .80. 
In Table 2.4.1 for a2 = .05, column d = .50, row power= .80, n ( = nc = 
nE equals 64. She will need two samples of 64 animals each to have an .80 
probability of detecting d = .50 at a2 = .05. Thus, under these conditions, 
she will have to slightly more than double the planned n of 30 per group to 
go from power of .47 to power of .80. 
If, on the other hand, she had reason to anticipate a higher d, say of .80 
(our conventional definition of a large ES), which she wished to detect with 
the same power at the same a level, then 
a2 = .05, d = .80, power= .80. 
In the same Table 2.4.1 for a2 = .05, column d = .80, row power = .80, 
she finds n = 26 animals per group. 
Alternatively, if she had reason to expect d = .20 (our conventional 
definition of a small ES), for the same significance criterion and desired 
power, the specifications are: 
a2 = .05, d= .20, power= .80. 
Again in Table 2.4.1 for a2 = .05, column d = .20, the same row power 
= .80, n is 393 for each group. 
This example illustrates dramatically the importance of putting oneself 
in the position to estimate ES in experimental planning. Depending on 
whether one posits d = .20 or .80, for representative conditions (i.e., a2 = .05, 
power = .80), one needs two samples of 26 or 393 animals for the Case 0 
design. It seems fairly apparent that experimental planning can hardly pro
ceed in the absence of a prior rendering of judgment about the size of the 
effect one wishes to detect. 
The researcher can, of course, reduce the n demanded by making his 
specifications less stringent with regard to either the significance level or 
the desired power (or both), if these are tolerable alternatives. 
Thus, to take an extreme case with regard to the significance criterion, he 
can both increase his a risk to .10 and further define "the existence of the 
phenomenon" in directional terms, i.e., predict that mE< me. Keeping the 
other specifications for the original problem, he has: 
d=.50, power= .80. 
In Table 2.4.1 for a 1 = .10, for column d =.50, row power= .80, he 
finds n ( = nc = nd = 36, compared with n = 64 for a2 = .05 (same d and 
power).

58 2 THE t TEST FOR MEANS 
Or, he can increase his b risk and settle for a 2:1 chance of detecting 
his assumed d = .50, i.e., 
a2 = .05, d=.50, power= 2/3. 
In Table 2.4.1 for a2 = .05, for column d = .40, row power= 2/3, he 
finds n ( = nc= nE) = 47, again compared with n = 64 for power= .80 
(same a and d). 
If he relaxes both a and desired power as above simultaneously, the 
specifications are now 
a1 = .10, d=.50, power= 2/3. 
In Table 2.4.1 for a1 = . 10, for column d = .50 and row power = 2/3, 
he finds n ( = nc = nE) = 24 compared with 64 for more stringent a and power 
(for the same d). 
Experimental planning will frequently involve the study of then demanded 
by various combinations of levels of a, desired power, and possibly d, with a 
final choice being determined by the specific circumstances of a given research 
(for illustration, see example 3.4 in the next chapter). If no acceptable com
bination yields an n within the resources of the investigator, the feasibility 
of more powerful designs (e.g., Case 4 for matched pairs) should be con
sidered. 
2.9 Consider again the circumstances of the investigation of an endo
crinological factor in schizophrenia, presented above in example 2.2. The 
design calls for a test of the significance of the difference between independent 
means of hospitalized schizophrenics and normal controls, and the investi
gator has large resources of patients and laboratory facilities. He anticipates 
a relatively small ES, namely d = .20, and wants to decide the necessary n 
for the research. He is prepared to use as a significance criterion a2 = .05, 
but in this instance wishes that his b (Type II) risk be of the same magnitude. 
That is, he wishes to incur no greater risk that he will fail to detect a hypo
thetical d = .20 than the risk that he will mistakenly conclude that a differ
ence exists when d = 0. His specifications thus are 
a2 = .05, d=.20, power = I - b = I - .05 = .95. 
In Table 2.4.1 for a2 = .05, column d = .20, row power= .95, he finds 
n ( =nA =n8 ) = 651. 
This example lends itself to illustrating the procedure of "proving" the 
null hypothesis (Section 1.5.5). Assume that this experiment is now carried 
out with n = 651 and that the investigator is prepared to consider d less than 
.20 to be negligible, hence i = d = .20. If the t test on the sample data yields 
a nonsignificant result, he can conclude that the population difference is

2.4 SAMPLE SIZE TABLES 59 
negligible with a Type II risk of b no larger than .05 since were d .20 or larg
er, the probability of detecting it would have been at least .95. 
2.4.2 CASE I: nA # n 8 , uA = u 8 . Case I is not common when the sample 
size tables are used in experimental planning, since normally the planning 
will presume the selection of samples of equal size. Equal-sized samples 
are desirable, since it is demonstrable that with a given number of cases 
available for division into two samples for experimentation, equal division 
yields greater power than does unequal division. 
There are, however, situations in which the size of one of the two samples 
is fixed in advance by circumstances. Perhaps the resources to apply to a 
given experimental treatment are limited to some fixed number, or perhaps 
no more than a given number can be withheld for use as control subjects. 
In such instances, the fixed sample size (nF) will in general be different 
from the other sample, whose size is at the experimenter's discretion (nu). 
The tables entries, as in Case 0, are a, d, and desired power, and n is sought. 
To find nu, substitute the fixed n (nF) and then read from the table in 
(2.4:2) 
where nF = the fixed sample size, 
n = the value read from the table, and 
nu = the necessary sample size for the other sample. 
When nF < !n, a zero or negative denominator results, and the problem 
is insoluble for the given specifications. One must either increase nF (usually 
not possible) or change desired power, a, or d so as to decrease n. 
ruustrative Example 
2.10 An educational psychologist plans research which will compare 
the effectiveness of a computer-based program for teaching reading to 
illiterates with a standard lecture method. He wishes to detect a d = .30 
(i.e., between "slight" and "moderate") and is only interested in testing 
whether the computer-based method (C) yields higher criterion scores than 
the standard method (S), i.e., a directional (one-tailed) test. He sets his 
significance criterion at .05 ( = a 1) and wishes power to be .75. That is, 
if the C method is superior to the S method by d = .30, he is prepared to 
run a risk of .25 (=b) of failing to get significant results, compared to the .05 
risk he runs of concluding C's superiority when the means are equal. Now, 
if there were no restrictions of time or equipment availability, this would 
be a Case 0 problem with the specifications

60 2 THE t TEST FOR MEANS 
a 1 = .05, d = .30, power= .75. 
In Table 2.4.1 for a 1 = .05, column d = .30, row power= .75, he would 
find n = (nc =n5) = 120, i.e., samples of 120 cases are needed in each group. 
But now consider the real possibility that limitations in time and avail
ability of equipment make it impossible for him to have more than 80 subjects 
in the computer group, while he is relatively unrestricted in regard to the 
sample size for the standard group. Given the fixed nF of 80, how many 
cases does he need in the standard group (nu) to meet the same specifications? 
In formula (2.4.2), withnF = 80 and n = 120 (from Table 2.4.1 at a 1 = .05), 
he finds 
(80)(120) 
"u = 2(80) - 120 = 240· 
Thus, the specifications for a, d, and power would be met with a fixed 
sample size of 80 in the C group, if he has 240 subjects in the standard 
group. 
2.4.3 CASE 2: a A =I= a 8 , nA = n8 . The n tables are used in Case 2 in 
exactly the same way as in Case 0. The inequality of population a values 
results only in a standardization of the difference in population means by 
the root mean square of the population variances [formula (2.3.2)] instead 
of the common population standard deviation. This has no effect on the 
use of the n tables. Only d is affected, and only in its interpretation via U 
measures; its interpretation in terms of r and r 2 remain unaffected. See the 
discussion of the use of the power tables for Case 2, Section 2.3.3. 
IUustrative Example 
2.11 A clinical psychologist plans a study of the orienting reflex in 
which she will compare means of process paranoid schizophrenics (S) and 
employee controls (C). On the basis of past findings, she expects that the S 
group will show greater variability than the C group, but it is a mean differ
ence she wishes to detect the a2 = .05level with power of .90. 
In considering setting her ES, she may proceed in either of the following 
ways (among others): 
I. She may hypothesize that the ES of S vs. C population membership 
is such that it accounts for about lOOfo of the variance of the combined pop
ulations. She notes from Table 2.2.1 that when a~ = .109, d = . 7. Note that 
the fact that the within-population variances of Sand C are assumed to dif
fer does not affect the validity of the r interpretation. Her specifications 
then are

2.4 SAMPLE SIZE TABLES 61 
a 2 = .05, d=.7, power= .90. 
In Table 2.4.1 for a2 = .05, column d = . 7, row power = .90, she finds n 
(=ns = nc) = 44cases. 
2. She may she the value of d = . 70 (or any other), not on the basis of 
its r2 equivalent, but directly. That is, she may hypothesize that the standard
ized difference between the population means is . 70. Since she is assuming 
that u/ =/:. u/, the standardizing unit cannot be the common within-popula
tion standard deviation, but is instead the square root of the mean of the 
two variances, i.e., V(u 52 + uc2)/2 [formula (2.3.2)]. 
2.4.4 CASE 3: ONE SAMPLE OF n OBSERVATIONS. In using then tables 
for the one-sample t test, the only departure from Case 0 is that which was 
discussed in connection with the power tables for Case 3, i.e., the appro
priate value of d for table entry. The reader is referred to Section 2.3.4. for 
the relevant discussion of the details. Briefly, if one is testing, with a single 
sample, the null hypothesis that the population mean has some specified 
value, H0 :m = c, and scales the ES in the usual way as a standardized 
difference, namely [formula (2.3.3)] 
d ,_m-e 3---, u 
one uses the n tables for the value of d = d3 'J2. The size of n will be 
underestimated, but only to a trivial degree, unless it is quite small (e.g., 
less than 10 or 15), when prudence might dictate using n + 1, instead of n 
cases. 
Illustrative Example 
2.12 A political scientist plans to appraise the status of the attitude 
toward the United Nations of the urban population of a new African repub
lic. He will use an orally administered Thurstone Attitude Scale which has 
the property that a neutral response is scaled 6 (on an 11-point scale). His 
null hypothesis, then, is H0 : m = 6. Since he wishes to be able to conclude 
that the average is either "pro" or "anti," he plans a nondirectional test 
and wishes to use a stringent significance criterion, namely a2 = .01. He 
also seeks the assurance of relatively high power, .90. Furthermore, he wants 
to be in a position to conclude that the population in question is, on the 
average, only trivially different from neutral if, when the data are in, he 
does not find t to be significant. He defines such a trivial difference (i) as one 
no greater than a departure of .10 of the population mean from 6 ( =c),

62 2 THE t TEST FOR MEANS 
expressed in population standard deviation units. But this .10 value is d3 ' 
[formula (2.3.3)], the Case 3 ES measure, not d. To find d, d3' must be multi-
plied by v'2 [formula (2.3.4)]. The result is d = .10v'2 = .1414. The specifi
cations are 
a2 = .01, d = .1414, power= .90. 
In Table 2.4.1 for a2 = .01, his d value is not tabled. Following the 
procedure of Section 2.4.1, formula (2.4.1), he finds row power= .90 and 
column d = .10, in order to find n. 10 = 2978. He then substitutes this value 
and d = .1414 in formula (2.4.1) to find 
2978 
n = 100(.1414)2 + 1 = 1490. 
Thus, he will need to draw a random sample of 1490 urban dwellers to 
assure with .90 probability the detection at the a2 = .01 level of a .10 stan
dard deviation departure of the population m from neutrality (a value of 6). 
If he should find, when the sample data are analyzed, that t is not significant, 
he may conclude with Type II error risk b = 1-.90 = .10 that the departure 
from neutrality in the population is negligible (Section 1.5.5). 
2.4.5 CASE 4: ONE SAMPLE OF n DIFFERENCES BETWEEN PAIRED OBSERVA
TIONS. Here, again, the considzration involved in using the n tables are 
exactly the same as for the power tables and involve the determination of 
d. The issues are discussed in detail in Section 2.3.5, to which the reader 
is referred. See also Section 11.2 for a more general treatment. 
Summarizing for convenience, if the investigator has no basis for esti
mating the population matching r between the X, Y pairs, he has no recourse 
but to work with their difference, Z (=X- Y) in the fashion of Case 3. 
That is, he indexes the effect size as [formula (2.3.$)] 
with the standard deviation of the difference scores as the unit in which the 
the mean difference is expressed, and enters the n tables with d =dz:'v'2, 
using formula (2.4.1) for .. interpolation" when necessary. 
If the investigator has a basis for estimating the matching r, he can 
define [formula (2.3.8)] 
d ,_ mx-mv 
4 - ' (] 
which is exactly the same index as the d of independent samples (2.2.1) and 
(2.2.2), and use the n tables with [formula (2.3.9)] for

2.4 SAMPLE SIZE TABLES 
d' d = -4---. 
v't-r 
63 
The n read from the tables [or the tables plus formula (2.4.1)] is the 
necessary number of pairs to detect dz' or d4 ' (for which we enter with d) 
at the a significance criterion with the desired power. The Case 4 n (as was 
true for the Case 3 n) is, in principle, an underestimate, but unless n is 
quite small, the degree of underestimation is so small that it can be ignored. 
Illustrative Examples 
2.13 In a child development study of maternal attitude toward children 
with cerebral palsy, data are to be gathered in the following way. Each mother 
to be selected has a child with cerebral palsy (P) and at least one other child 
within 3 years of age who is free of the disease (C). The mothers are to 
complete a series of attitude scales for each of their two children separately. 
For each scale, a comparison is planned between mp and me. Each mother's 
attitude toward her P child is "controlled" by her attitude toward her C 
child. The plan is to use a 2 = .05 as the significance criterion and power of 
.80. A conventional definition of a medium effect size, d4 ' = .50, is posited 
for each scale. Note that d.' is simply the mp- me difference, standardized 
by the common within-population standard deviation [or, if ap =F ac, their 
root mean square, a', formula (2.3.2)]. What sample size of mothers is neces
sary for these specifications? 
For table entry, we required from formula (2.3.9) and hence an estimate 
of r, the population correlation between attitude scale scores toward P and 
those toward C of such mothers, i.e., the within mother between child pairs 
r. The investigator, drawing on relevant evidence from the research literature 
and on the judgment that all sources of individual differences in attitude 
between mothers (e.g., differences in education, personality factors, response 
style) are contributing to this correlation, estimates r (probably conserva-
tively) as .40. Thus d = .50/v'(l.:::. :4o) = .50/.7746 = .645. The specifications 
are 
a2 = .05, d = .645, power= .80. 
As will generally be the case in Case 4 applications, the necessary d 
value is not tabulated and formula (2.4.1) is used. In Table 2.4.1 for a2 = .05, 
one finds for row power= .80 in column d = .10, the n. 10 value of 1571, 
and substitutes it together with din formula (2.4.1): 
1571 
n = 100(.645)2 + I = 38.8.

64 2 THE t TEST FOR MEANS 
Thus, a sample of 39 mothers is required. Note that if the research design 
had involved comparisons of the means of indepr.ndent samples of P mothers 
with comparable C mothers (or equivalently if r were zero), 64 mothers of 
each type would have been needed (for the specifications a2 = .05, power = 
.80, d = .50). 
2.14 A neuropsychologist plans an investigation of the effect of leg 
amputation on various aspects of sensory threshold and discrimination 
above the amputation (A). He plans to control each A observation by 
measurement of the amputee subject on the same area on the contralateral 
side (C). He specifies a two-tailed test with Type I error risk of .02 ( = a2) 
and Type II error risk of .10 ( = b, hence, power = . 90). In specifying the 
ES, he may reason along either of the following lines: 
I. He considers the distribution of the differences between the paired 
measures, A - C = Z. He anticipates that the mean Z value for the popula
tion is of the order of .35 of a standard deviation of such differences (mid
way between operationally defined small and medium ES), i.e., dz' = mz/ 
az = .35 [formula (2.3.5)]. For table entry, he requires [formula (2.3.4)] 
d = dz'v'2 = .35(1.414) = .495. His specifications thus are 
a2 = .02, d = .495, power = .90. 
In Table 2.4.1 for a1 = .01 (a2 = .02) at row power= .90, if he is con
tent to used= .50, he finds6 n = 105. This is the number of amputee subjects 
(i.e., pairs of observations) he needs. 
2. Alternately, he may prefer to work with the standard deviation of 
the separate measures, a ( = a A = a c) as unit, 7 and conceive his ES as [formula 
(2.3.8)] d4 ' = mA- me/a= .35 (say). He must also posit a value of the popula
tion correlation coefficient between measures on the two limbs, r. In consider
ing how to estimate this r, he may have information from normal (N) 
subjects that estimates this value for them as rN = .70. It seems reasonable 
to him that the effect of amputation may well be to reduce this correlation 
to a value in the range .40-.60, for his sample. To find the values of d, he 
substitutes in formula (2.3.9): 
for r = .40, 
for r = .60, 
d = .35/v'0~40) = .452, 
d = .35/v'(t-=-.60) = .553. 
6 Otherwise, he uses formula (2.4.1), for which he reads out of the table n.10 = 2605 
and, substituting it and d = .495, finds n = 107 (or 108, see footnote 5). 
'If there is reason to believe that u4 c# uc (for example, u4 > uc is not unlikely), we 
revert to a Case 2 definition, and use [formula (2.3.2)] u' = V (ul + u~)/2 in place of u in 
the definition of d;, with no effect on what foliQws.

2.4 SAMPLE SIZE TABLES 65 
Summarizing these specifications: 
d = .452 
. 553 ' power= .90 . 
These d values will require the use of formula (2.4.1 ). In Table 2.4.1 for 
a1 = .01 (a2 = .02), for row power= .90, and column d = .10, he finds 
n. 10 = 2605, and substituting 
ford= .452 (i.e., r = .40), n = 129, 
ford = .553 (i.e., r = .60), n = 86. 
Note how critical is the effect on n of the value of r posited. Since n 
varies inversely with d2 , and d2 varies inversely with 1- r, the increase in 
the required n from a smaller correlation r s to a larger one rL will require an 
increase by a factor of (I - r5)/(l - rL), in the case above, (1 - .40)/(1 - .60) 
= 1.50, i.e., a 50% increase in n. 
This may suggest that the route to d by means ofd 4 ' (which is equivalent 
to the Case 0 definition of d), because of its critical dependence on r, is 
less desirable than the previous alternative, which only requires the setting 
of ES in terms ofdz, and avoids the necessity of positing a value for r. This 
would, however, be a mistaken conclusion, since the decision about ES in 
terms of dz' carries with it an implicit value of r, as can be seen from the 
relationship [formula (2.3.7)] uz = aV2(1 - r) [where a is either the com
mon population standard deviation or a' from formula (2.3.2)]. Thus, if 
one proceeds to d from dz' in order to avoid the estimation of r, which is 
necessary to proceed to d from d4 ', one has implicitly posited (by simple 
algebra) 
(2.3.10) ( d ')2 r = 1-! d:' · 
Thus, if the investigator would want to set d4 ' at (let us say, for concrete
ness) .4, but because he has no idea ofr, instead elects to set dz' at .6, he has 
in effect unwittingly assumed r to be 
i.e., a definite value. The point being emphasized is that r is inevitably a 
part of the d value, and one can estimate it either explicitly or implicitly. 
There are circumstances where the paired differences, Z, represent a 
"natural" basis of study with which the investigator has some familiarity. 
In such cases he more readily expresses the ES as dz', and the fact that an 
r is implicit in his value of d is only of academic interest. But, as we have 
seen, the use of Z to evade the estimation of r does not succeed; a definite

66 2 THE t TEST FOR MEANS 
value for r is merely being posited implicitly, rather than explicitly. It appears 
obviously preferable that the researcher at least know, by means of formula 
(2.3.10), what r is being implicitly posited when he uses dz', or employ the 
usually more natural approach via d4 ' and come to terms with the problem of 
explicitly estimating r for formula (2.3.9). 
2.15 An experimenter in a psychology laboratory is organizing a study 
to compare the effects of two reinforcement schedules on trials to response 
acquisition, using white rats. The design she will employ will utilize pairs 
of animals both of which come from the same litter and are free of obvious 
defects; she will randomly assign one to the A group and the other to the B 
group. She will consider the phenomenon she is interested in to be the super
iority of the B over the A schedule, that is, more trials for A than B, and 
moreover wants to keep her Type I risk quite small. She then chooses 
a1 = .01. The ES anticipated is moderate, as indexed by d4' = .50. On the ba
sis of past work, she estimates the between litter-mates learning abil
ity correlation as r = .65. Her effective d, therefore, is [formula (2.3.9)) 
.50 ...jl/(1 - .65) = .845. Finally, she wishes to have a probability of .95 of 
detecting this (assumed) large effect. Thus, summarzing, 
a1 = .01, d = .845, power= .95. 
Recourse must be taken to formula (2.4.1). In Table 2.4.1 for a1 = .01, 
row power = .95, n. 10 = 3155 and in formula (2.4.1) 
3155 
n = 100(.845)2 + 1 = 45. 
Thus, 45 litter pairs will be needed. 
2.5 THE USE OF THE TABLES FOR SIGNIFICANCE TESTING 
2.5.1 GENERAL INTRODUCTION. As noted above in Section 1.5, provi· 
sion has been made in the power tables to facilitate significance testing. 
Here, our focus shifts from research planning to the appraisal of research 
results, and from the consideration of the alternate-hypothetical state of 
affairs in the population to the palpable characteristics of the sample and 
their bearing on the null hypothesis. 
Accordingly, we redefine our ES index, d, so that its elements are sample 
results, rather than population parameters, and call it d •. For all tests of 
the difference between means of independent samples, 
(2.5.1) 8 
8 It has been shown by Hedges (1981) and Kraemer (1983), in the context ofthe use of d,in 
meta-analysis that the absolute value of d, is positively biased by a factor of approximately (4df 
- l)/(4df - 4), which is of little consequence except for small samples. However, because the 
relationships with t given below are purely algebraic, this in no way affects its use in significance 
testing.

2.5 THE USE OF THE TABLES FOR SIGNIFICANCE TESTING 67 
where XA and X 8 =the two sample means, and 
s = the usual pooled within sample estimate of the popu
lation standard deviation, 
that is, 
S = J Ici<:-XA)2 + IiXa - Xa)i, (2.5.2) 2 
"" +ns-Note that we have defined s quite generally so that it will hold for all 
cases involving two independent samples, whether or not sample sizes are 
equal. 
Formula (2.5.1) should be interpreted literally for a directional (one
tailed) test and as an absolute difference [i.e., without sign, as in formula 
(2.2.2)] for the nondirectional (two-tailed) test. 
Thus, d, is the standardized mean difference for the sample. It is simply 
related to the t statistic by 
(2.5.3) d - J"~-+~; .- t ---. 
"""a 
(2.5.4) -dJ~~n;-t- 5 ---. 
"" +ns 
The value of d, necessary for significance is called de, i.e., the criterion 
value of d,. The second column of each of the power tables 2.3, headed d c• 
carries these values as a function of n. Using these values, the investigator 
need not computet; the standardized difference between his sample means, 
d., is compared with the tabled de values for his sample size. If the obtained 
d. value equals or exceeds de, his results are significant at the a value for 
that table; otherwise, they are not significant. 
The advantages of using this approach are twofold: 
I. The value s is approximately the mea:n of the separate sample stan
dard deviations. The latter are almost always computed, and often known 
approximately even prior to computation, so that the sample d. can be 
approximated at a glance once the sample means are determined. If such an 
approximate. value of d. is materially different from the tabulated de value, 
the significance decision can be made without any computation. Thus, the 
de values can be used for a quick check on the significance of results. 
2. A second advantage lies in the convenience of having the de values 
for many values ofn. Most t tables provide criterion values oft for relatively 
few values for degrees of freedom; each power table provides de values for 
68 entries of n between 8 and l 000. 
In general, these advantages are probably not great. They are judged,

68 2 THE t TEST FOR MEANS 
however, to be useful with sufficient frequency to warrant the inclusion of 
the de values in the power tables. 
The d. concept has virtues which should be noted quite apart from its use 
in significance testing. In general, the equivalents of d in terms of non
overlap (U), correlation (r), and proportion of variance accounted for (r2), 
described for the population in Section 2.2, also hold for the sample, subject 
to the restrictions described there and in section 2.3. One simply uses Table 
2.2.1 with de as d. The U measures will hold only to the extent to which the 
samples approach the conditions of normal distribution, equal variability, 
and equal sample size, on which these measures are predicated. The (point 
biserial) r and r 2 equivalents, on the other hand, have no such restrictions. 
Further, their systematic use as an accompaniment to significance testing 
will frequently prove illuminating and has been advocated as a routine pro
cedure (Cohen, 1965, pp. 101-104). Finally, formula (2.5.4) makes quite 
explicit the fact that a significance decision (from t) is a function both of the 
sample effect size (how much) and n, the amount of evidence brought to 
bear on the null hypothesis. Behavioral scientists too often use evidence in 
regard to significance (e.g., t values) as arbiters with which to judge the size 
of the effect or degree of relationship (e.g., as estimates of d values and their 
equivalents). The formula starkly exposes this error. 
2.5.2 SIGNIFICANCE TESTING IN CASE 0. In Case 0, the use of the de 
values in the power tables 2.3 is quite straightforward. The investigator 
computes (or estimates) his sample de value and enters the appropriate 
power table for his a, in the row for his n ( = nA = n8), and checks to see 
whether his d. equals or exceeds the tabled de value. Whether significant or 
not, he may then wish to express his de in terms of one or more of the U 
indices, r, or r 2, using Table 2.2.1, or for greater accuracy, formulas (2.2.3)
(2.2.6). 
IUustrative Example 
2.16 Consider the conditions stated initially for example 2.1. Whatever 
the details of his expected ES (given there as d = .50), the experiment has been 
run at a 2 = .05 with two independent experimental and control samples of 
30 cases each. He computes his sample result as a standardized difference 
between means [d., formula (2.5.1)] and finds that it equals .46. His specifica
tions are simply 
a2 = .05, n = 30, d. = .46. 
In Table 2.3.5 for a 2 = .05 and n = 30, de =.52. Since his d, value is

2.5 THE USE OF THE TABLES FOR SIGNIFICANCE TESTING 69 
smaller than de, his observed difference is not significant at a2 = .05. 
(He learns incidentally that with samples of 30 cases, it takes a difference 
between means of about half a standard deviation to reach significance at 
a2 = .05.) 
He may go on to refer to Table 2.2.1 [or, for greater accuracy, formula 
(2.2.6)] from which he learns that the point biserial r between E versus C 
group membership and number of trials to learning is about .22 which, 
in turn, means that about .05 ( = r 2) of the total among rat variance in 
trials is associated with group membership, in his sample. 
If, for the purpose of reporting in the literature, he wants the t value, 
it is very readily found for Case 0, where formula (2.5.4) simplifies (since 
nE =nc =n) to 
(2.5.5) 
which is here 
t = .46v15 = 1.18. 
This example can be used as an illustration of approximate "at-a-glance" 
significance decisions. Assume, instead, that he finds the following sample 
means and standard deviations (n = 30, a 2 = .05 criterion): 
XE = 10.8, Xc = 12.1, 
SE = 3.81, Sc= 4.24. 
One notes at a glance that s is approximately 4 and the difference between 
means, 1.3. The latter is only about a third of s, hence d.~ .33, clearly less 
than the de = .52 for the specified conditions. 
2.5.3 SIGNIFICANCE TESTING IN CASE I, nA =/= na. The inequality of the 
sample sizes in a t test for independent means provides no new problems 
in the use of de. Formula (2.5.2) for s, the standardizing unit for the sample 
mean difference, is written for the (more general) case which provides for 
differing values ofnA and na. In entering the tables, the value ofn to be used 
is the harmonic mean of nA and "a, which we have already described above 
when Case I was first discussed in Section 2.3.2 [formula (2.3.1)]: 
The tabulated de value for Case 1 is an overestimate, but a very slight 
one unless n' is both absolutely small (say less than 20) and much smaller 
than (nA + n8 )/2 (see Section 2.3.2).

70 2 THE t TEST FOR MEANS 
mustrative Example 
2.17 Reconsider the conditions of example 2.3. Assume that the experi
ment has been performed, and the psychologists are appraising the results of 
their directional hypothesis at a1 = .05 that the new psychotherapeutic tech
nique B (n8 = 60) yields a higher mean criterion rating than the standard 
technique A (nA = 90). Using the sample means (which differ in the pre
dicted direction) and s, they find d. = .32 [formula (2.5.1)].They also com
pute [formula (2.3.1)] 
n'= 
Their specifications thus are 
2(90)(60) = 72. 
90+60 
a1 = .05, n' = 72, d.= .32. 
In Table 2.3.2 for a1 = .05 at n' = 72, de = .~8. The d5 value of .32 ex
ceeds the criterion value, so they conclude that the mean for the new method 
is significantly higher than that of the old (at a1 = .05) on the rating criteri
on. 
Ifthey had instead computed t,.they would have found it to equal1.92. If 
they then wanted to have a d5 value (for example, to express their results in 
terms of aU value,or r, or r2), they can find it from formula (2.5.3): 
d - J9o+6o - 32 s- 1.92 (90)(60)-. . 
Or, alternatively, if they first compute d5 and requires the t value, they 
can find it from formula (2.5.4). 
2.5.4 SIGNIFICANCE TESTING IN CASE 2: aA :f:a8 , nA = n8 . Case 2 speci
fies that the standard deviations of the two populations are not equal. It 
is included here to stress two facts. One is that the sample standard devia
tions are virtually never equal but that this does not matter in the relation
ships discussed above in Section 2.5.1. ,The other is that even if the population 
standard deviations are judged to be unequal (for example, on the basis of 
a variance ratio test), the relationship between d, and t nevertheless holds, 
since it is purely algebraic, and further, that the interpretation of d. in terms 
ofr and r 2 continues to hold (but not in terms of the U indices). 
An issue not to be confused with that of the t-d,-r relationships is the 
question of the validity of the t test under conditions of population variance 
heterogeneity. As discussed above in Section 2.3.3, provided that the sample 
sizes are approximately equal, the validity of the t test is hardly affected by 
any but relatively extreme population variance discrepancies. Thus, the 
de values will remain approximately valid under nonextreme Case 2 con
ditions.

2.5 THE USE OF THE TABLES FOR SIGNIFICANCE TESTING 71 
Illustrative Example 
2.18 Consider again the wage survey by the labor economist of example 
2.4. When the survey of men and women workers' (n = 100) weekly wages 
is completed, he proceeds to compare their means at the prespecified a2 = .01 
level. His expected population difference u A :;t u8 is reflected in the sample, 
where one variance is about twice the other (a highly significant difference 
with n's of 100). He nevertheless proceeds to determine the d, value as (say) 
.40. His specifications are: 
n·= 100, d.= .40. 
In Table 2.3.4. (for a2 = .01) with n = 100, he finds d.= .37. He con
cludes, at a 2 = .01, that there is a sex difference in mean wages in the popu
lation sampled, since d. exceeds d •. Since the effect of u A =I= u8 on the validity 
of the test is trivial for large and equal samples (Scheffe, 1959, p. 340) 
his conclusion is valid. 
Note, incidentally, that the d. turned out to be smaller than the d value 
he had posited in planning the experiment (see example 2.4). His smaller d. 
is nevertheless significant because of the large power he had had against 
the ES ofd =.50, namely .82. A good reason to seek high power is, of course, 
the real possibility that the d., when found, will prove materially smaller than 
the d expected in the planning. This leaves a margin for error, either judg
mental or sampling, in the setting of d. 
2.5.5 SIGNIFICANCE TESTING IN CASE 3: ONE SAMPLE OFn OBSERVATIONS. 
For those circumstances in which the null hypothesis takes the form: A 
single sample ofn observations comes from a normal population whose mean 
is c, one must take into account the construction of the Tables 2.3, including 
the d. values. The reader is reminded that the latter proceeded on the assump
tion of two-sample tests, with, therefore, the sampling error variance of two 
means. Thus, it is necessary in one-sample tests to adjust the tabulated d. 
value. This proceeds very simply: To find the proper criterion value for 
one-sample tests, d.', one finds: 
(2.5.6) 
This value is an underestimate, but a very slight one unless n is less than 
30 (see Section 2.3.4). 
As for the observed d. value for Case 3, we follow the principle expressed 
in Section 2.5.1 and merely define d. as we defined d3' with sample values 
substituted for the population values of formula (2.3.3):

72 2 THE t TEST FOR MEANS 
(2.5.7) d '= X-c 
5 • 
s 
The prime is used to indicate that a one-sample test is involved. The 
relationship between d.' and t as given in formulas (2.5.3) and (2.5.4) must 
be revised for one-sample tests, as follows: 
(2.5.8) d.'t=J1· 
(2.5.9) 
The first of these formulae may be useful when at has been computed and 
a standardized sample ES index is desired; the second is of use when the t 
value is needed (e.g., for reporting results in an article). 
Formula (2.5.9) [as well as formulas (2.5.4) and (2.5.5)] makes patent the 
dependence of the significance decision on both effect size in the sample 
(d.') and the amount of evidence provided by the sample (n). 
lllustrative Example 
2.19 In example 2.5, an experimenter was planning a test on the effect 
of rearing rats in total darkness on their weight gain from birth to 90 days. 
The test is of the departure, in either direction, from an established standard 
value of 70 ( =c). The sample used was of 60 cases, and the test was planned 
and performed at a 2 = .10. He finds the sample mean gain to be X = 68.8 
and the standard deviation to be s = 8.1. From formula (2.5. 7), he finds 
d.'= (-).15. His specifications are: 
a 2 =.10, n=60, d.'=.l5. 
In Table 2.3.6 for a 2 = . I 0, n = 60, he finds de = .30. Since this is a one
sample test, he goes on to find de'= .30Vl = .21. Comparing his observed 
d5 ' with the criterion de', he concludes that the sample mean departure from 
70 is not significant at a 2 = . 10. 
2.5.6 SIGNIFICANCE TESTING IN CASE 4: ONE SAMPLE OF n DIFFERENCES 
BETWEEN PAIRED OBSERVATIONS. The significance test of the difference 
between means of paired observations is a special case of the one-sample 
test (Case 3) where c = 0 (see discussion in Section 2.3.5). That is, the compu
tations proceed by taking the X, Y pairs, of which there are n, and finding the 
differences, X - Y = Z. The result is a single sample of n Z observations. 
From this point one proceeds as in Case 3, the null hypothesis being

2.5 THE USE OF THE TABLES FOR SIGNIFICANCE TESTING 73 
that the population mean of these Z values is 0. Once the sample data 
are being analyzed, the issue of the population (or sample) r between X 
and Y, discussed in the power and sample size sections on Case 4 (Sections 
2.3.5. and 2.4.5), plays no role in the computations of significance. 
For case 4, we define d.' as in formula (2.5.6), calling the variable Z 
instead of X and treating c as 0, i.e., 
(2.5.10) 
where s is the sample standard deviation of the Z values. 
Note that this is the exact sample analog of formula (2.3.5). 
Also as in Case 3, we must make the adjustment of the tables de value, 
to allow for sampling error variance of only one mean, (here, a mean differ
ence) instead of the two on which the tables are based. This requires multi-
plying d.' by vi [formula (2.5.6)] to find the Case 4 criterion, d/. 
As in Case 3, the relationship between d.' and t as given in formulas 
(2.5.8) and (2.5.9) hold for Case 4. Thus, one can simply translate a d.' value 
into t, if the latter value is required, or a t value into d.', if one wants to 
express the size of the mean difference in the sample in standardized terms, 
that is, in terms of the standard deviation of the differences. 
Finally, and again as in Case 3, the de' value is slightly underestimated, 
but to a degree which can be safely ignored unless n is small. 
IUustrative Example 
2.20 In example 2.6, an educational researcher was planning an experi
mental comparison of two programed texts in algebra by assigning the 
members of 50 IQ-matched pairs at random to the two texts, and, following 
instruction, testing their achievement. Assume that the experiment has 
been performed and the data marshalled for the significance test, to be per
formed at a 2 = .05, as specified in the plans. 
The test is of the significance of the departure of the mean difference, ----- -- -Z = (X - Y), from zero, which is equivalent to a test of X - Y = 0. He finds 
Z = -2.78, s· (of the Z's) = 8.22, and entering these in formula (2.5.10), 
d.' = (- ).34. (Since the test is nondirectional, the negative sign does not 
enter, other than to indicate the X is less than Y.) His specifications are: 
a2 = .05, n=50, d.'= .34. 
In Table 2.3.5 for a2 = .05, n = 50, he finds de = .40. Since this is a 
one-sample test, he needs to find de' = .40Vl = .28. Comparing his observed

74 2 THE t TEST FOR MEANS 
d.' value of .34 with the criterion de' value of .28, he concludes that his depar
ture from no difference of 2. 78 (in favour of the X program) is significant at 
a2 = .05. If a value oft is required, it can be found from formula (2.5.9) 
as t = .34V 50= 2.40.