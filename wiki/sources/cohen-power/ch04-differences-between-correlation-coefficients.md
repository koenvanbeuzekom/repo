---
source: "Statistical Power Analysis for the Behavioral Sciences"
author: "Jacob Cohen"
chapter: 4
title: "Differences between Correlation Coefficients"
tags: [cohen, power-analysis, statistics]
---

# Chapter 4: Differences between Correlation Coefficients

CHAPTER 4 
Differences between Correlation 
Coefficients 
4.1 INTRODUCTION AND UsE 
This chapter is concerned with the testing under various specified con
ditions of hypotheses concerning differences between population correlation 
coefficients. The previous chapter was devoted to a frequently occurring 
special case of this issue, namely, the difference between a population r and 
zero. In the present chapter, other cases are considered: the difference between 
two population r's when a sample is available from each (Cases 0 and I), and 
the difference between a population r and any specified hypothetical value 
(Case 2). 
Interest in relationships in behavioral sciences transcends the simple 
question of whether a relationship exists (Chapter 3). Whether the degree of 
relationship between two variables is greater in one natural population or 
given experimental condition than it is in another, is an issue that arises with 
some frequency. A related issue involves the question of whether, in a popula
tion or condition, the degree of relationship differs from some specified value, 
not necessarily zero. Tests of these issues are available through Fisher's z 
transformation of r (e.g., Cohen & Cohen, 1983, pp. 53-55, 62; Hays, 1981, 
466-467; Blalock, 1972, 401-407), and the power analyses in this chapter re
late to these tests. 
The above informal statement requires closer specification. By "relation
ship," linear correlation indexed by the Pearson product-moment correlation 
coefficient, r, is intended. The usual normality and homoscedasticity assump
tions are formally assumed for the r's involved (Cohen & Cohen, 1983), 
but even with considerable departure from these assumptions, the validity of 
109

110 4 DIFFERENCES BETWEEN CORRELATION COEmCIENTS 
tabled a and power values is not greatly affected, particularly for large 
samples. 
The material in this chapter will be organized into "cases," according to 
the specific hypothesis and sample(s) employed: 
Case 0. r. values from equal size samples to test r1 = r2 • 
Case 1. The same hypothesis, but n1 =I= n2 . 
Case 2. One sample drawn from a population to test r =c. 
A word about differences between independent regression coefficients. As 
such, the procedures and tables of this chapter do not provide a basis for 
power analysis of the test of H 0 : 8 1 -82 = 0. (Note, however, that if the 
standard deviations of X andY can be assumed equal over the two popula
tions, the test of the equality of r's is equivalent to the test of equality of 8's.) 
The more general test can be analyzed by the method of Chapter 9. 
4.2 THE EFFECT SIZE INDEX: q 
The detectability of a difference in magnitude between population r's is 
not a simple function of the difference. That is, if we were to define j = r 1 - r2 
and try to use j as our ES, we would soon discover that the delectability of j, 
under fixed conditions of a and n, would not be constant, but would depend on 
where along the r scale the difference j occurred. As a concrete example, when 
I. r 1 =.50 and r 2 = .25, j =.50- .25 = .25; and when 
2. r 1 = .90 and r 2 = .65, j = .90- .65 = .25 also. 
But for these two equal differences of j = .25, given a2 = .05 and n = 35 (for 
example), the power to detect the first difference (.50- .25) is only .22, while 
the power for the second (.90- .65) is .80. Thus, r does not supply a scale of 
equal units of detectability, and so the difference between r's is not an appro
priate ES index. 
The Fisher z transformation of r provides a solution to the problem. 
When r's are transformed by the relationship 
(4.2.1) l+r z= !log.--, 1-r 
equal differences between z's are equally detectable. Thus, we define as our 
ES index 
(4.2.2) q = Zt- Z2 
=I Zt- z2l 
(directional) 
(nondirectional).

4.2 THE EFFECT SIZE INDEX: q 111 
Thus, unlike r 1 - r2 , z 1 -z2 =q gives values whose delectability does not 
depend on whether the z's (and hence the r's) are both small or both large. 
The power and sample size tables of this chapter provide entry for q = .10 
(.JO) .80 (.20) 1.40. 
To facilitate the conversion ofr 1 -r2 to z 1 -z2 =q values, Tables 4.2.1 
and 4.2.2 have been provided. Table 4.2.1 yields q values as a function of 
r 1 - r 2 ; Table 4.2.2 is the usual r to z transformation table. 
Table 4.2.1 
r1 values as a function of r1 and Q = z1 - z1 
q = z1 - z2 
r2 .10 .20 .30 .40 .so .60 .70 .so 1.00 1,2() 1.40 
.oo 10 20 29 38 46 S4 60 66 762 834 88S 
.os IS 2S 34 42 so S7 64 69 782 848 896 
·' 0 20 29 38 46 S4 60 66 72 801 862 90S 
.IS 2S 34 42 so S7 64 69 74 at a a74 914 
.20 29 3a 46 S4 61 67 72 76 a34 886 922 
.2S 34 43 so sa 64 69 74 7a a so 897 930 .30 39 47 S4 61 67 72 77 ao a64 907 937 
.3S 43 Sl sa 64 70 7S 79 a2 a7a 916 943 .40 4a ss 62 68 73 77 at 84 890 92S 949 .4S S3 S9 66 71 76 79 a3 86 902 933 9SS 
.so S7 63 69 74 7a 82 as 87 914 941 960 .ss 62 67 73 77 81 84 87 89 924 949 96S .60 66 71 76 80 83 86 88 90 93S 9S6 970 .6s 70 7S 79 83 86 88 90 92 944 962 97S .70 75 79 82 as 88 90 92 93 953 968 979 
.1s 79 83 as 88 90 92 93 94 962 974 983 .so 83 86 89 90 92 94 9S 96 970 9aO 987 .as 88 90 91 93 94 9S 96 97 978 98S 990 .90 92 93 94 9S 96 97 97 98 986 990 994 .9S 96 97 97 98 98 98 99 99 993 99S 997 
Table4.2.1 is generally more convenient for use in power analysis and when 
r 1 and r 2 are of the same sign. Assume both positive and r 1 >r2 • Given r2 , 
the smaller, read across tor 1, the larger. When r 1 is found, it is used to deter-
mine q, the column heading, which is the difference between the z transforma-
tions of the r's, i.e., q = z 1 - z2 • For example, if you wished to detect a differ-
ence between population r's of .25 ( = r2) and .50 ( = r 1), the table provides the 
difference q between their respective z values, as follows: Locate in the first

111 4 DIFFERENCES BETWEEN CORRELATION COEFFICIENTS 
Table4.2.2 
Transformation of Product Moment r to z 
r z z z z 
.00 .000 .25 .255 .50 .549 .75 0.973 
.01 .010 .26 .266 .51 .563 .76 0.996 
.02 .020 21 .277 .52 .576 .77 1.020 
.03 .030 .28 .288 .53 .590 .78 1.045 
,04 .040 29 .299 .54 .604 .79 1.071 
.05 .050 .30 .310 .55 .618 .80 1.099 
.06 .060 .31 .321 .56 .633 .81 1.127 
.07 .070 .32 .332 .57 .648 .82 1.157 
.08 .080 .33 .343 .58 .662 .83 1.188 
.Q9 .090 .34 .354 .59 .678 .84 1.221 
.10 .100 .35 .365 .60 .693 .85 1.256 
.11 .110 .36 .377 .61 .709 .86 1.293 
.12 .121 .37 .388 .62 .725 .87 1.333 
.13 .131 .38 .400 .63 .741 .88 1.376 
.14 .141 .39 .412 .64 .758 .89 1.422 
.15 .151 .40 .424 .65 .775 .90 1.472 
.16 .161 .41 .436 .66 .793 .91 1.528 
.17 .172 .42 .448 .67 .811 .92 1.589 
.18 .182 .43 .460 .68 .829 .93 1.658 
.19 .192 .44 .472 .69 .848 .94 1.738 
20 .203 •. 45 .485 .70 .867 .95 1.832 
.21 213 .46 .497 .71 .887 .96 1.946 
.22 224 .47 .510 .72 .908 .97 2.092 
.23 .234 .48 .523 .73 .929 .98 2.298 
24 .245 .49 .536 .74 .950 .99 2.647

4.2 THE EFFECT SIZE INDEX: q 113 
column the value r 2 = .2S, then read across to r 1 = .SO, and at the top of the 
::olumn, find q = .30. 
Since one cannot have both convenient multiples of . 10 for q and sim
ultaneously convenient multiples of .05 for both r 1 and r 2 , the use of Table 
4.2.1 may require interpolation in q. Thus, for r 1 = .2S, r 1 = .60, entry in the 
row for r 2 = .2S yields q = .40 for r 1 =.58 and q =.SO for r 1 = .64. Linear· 
interpolation gives the approximate value ofq = .433. 
Alternatively, for exact values of q, Table 4.2.2 may be used to locate 
r, = .60 and r2 = .2S and their respectivez values found: z 1 = .693, z2 = .2SS. 
Then, q = .693 - .2SS = .438. Note that in either case, interpolation would be 
needed when this nontabled q value is used in the power tables (but not for 
sample size determination 1 ). 
Table 4.2.2 would also be used when r 1 and r 2 are of different sign. For 
example, for r 1 = + .60 and r 2 = - .2S, the respective z values are found from 
Table 4.2.2 as z1 = +.693 and z2 = -.2SS. Then q =z1 -z2 = +.693-
(- .2S5) = .948. 
Finally, Table 4.2.2 will be necessary to find q5 when the power tables are 
used for significance testing, as described in Section 4.S. 
In practice, the need to use nontabled values ofq in power and sample size 
determination will not arise frequently. This is because one rarely has so 
highly specified an alternate hypothesis in terms ofr 1 and r2 values that one 
must find power or sample size for a value of q which is not tabled. A less 
exact specification of the r 1 - r 2 difference permits the use of the nearest 
tabled value ofq in Table 4.2.1 and the later tables of this chapter. Indeed, 
the even less exact procedure of defining q as "small," "medium," or "large" 
with the operational definitions proposed below will suffice for many purposes. 
4.2.1 "SMALL," "MEDIUM," AND "LARGE" DIFFERENCES IN CORRELA· 
TION. To provide the behavioral scientist with a frame of reference in which to 
appraise differences in degree of correlation, we attach specific values of q to 
the adjectives "small," "medium," and "large" to serve as operational 
definitions which are offered as conventions. This conforms to the general 
plan which has been followed with each type of statistical test in this hand
book. Again, the reader is urged to avoid the use of these conventions, if he 
can, in favor of exact values provided by theory. However, it is less likely here 
than, say, in testing differences between means, that contemporary theory will 
lead to exact alternative-hypothetical values of q. 
EQUAL UNITS AND AMOUNTS OF RELATIONSHIP. Differences in "amounts" 
of relationship expressed in Fisher z's, i.e., q values, are not generally 
1 As will be seen below, determining n from the sample size table (Table 4.4.1) requires 
no interpolation. For nontabled values of q, formula (4.4.1) is used.

114 4 DIFFERENCES BETWEEN CORRELATION COEFFICIENTS 
familiar to behavioral scientists. Indeed, the intuitive concept "amount" 
of relationship requires specification for it to be useful. It is frequently 
pointed out in textbooks in applied statistics that r is an index number, 
not a measurement on a linear scale of equal units, and that in consequence 
equal changes in r do not represent equal changes in amount of relationship 
at different points along the range of possible values. (It has already been 
stated above that equal differences in population r's are not equally detect
able.) 
There are, however, simple functions ofr which more closely accord with 
intuitive notions about amounts of relationship so that differences in these 
functions are equal in some acceptable sense. 
One of these functions has already been encountered. Given an r for a 
population of X, Y pairs, r 2 , the "coefficient of determination," is the propor
tion of variance (PV) in either variable which is linearly accounted for by the 
other. Thus, the quantity r /- r/ represents amount of change in the pro
portion of variance accounted for; equal amounts ofPV change can be mean
ingfully understood as equal amounts of change in amount of relationship, 
anywhere along the r scale. In this sense, the r 1, r 2 pairs .38, .10 and .88, .80 
represent equal differences in amount of relationship, since in both pairs, 
r 12 - r 2 2 = .134-the larger r 1 of each pair accounts for 13.4% more variance 
than the smaller; similarly the pairs .60, .00 and .92, .70 (r12 - r/ = .36). 
Another of those conversion functions is the complement of the coefficient 
of alienation, 1 - vi-= r 2: expressed as percent and called E, the "index of 
forecasting efficiency" (Guilford & Fruchter, 1978, pp.356-358). E indexes 
the amount of reduction in errors of prediction relative to the case where r = 
0, when errors of prediction are measured by their standard deviation about 
the linearly predicted value. This standard deviation, called the "standard er
ror of estimate," is reduced as r increases, and when r = ± 1, becomes zero, 
so that E = 100%. When a pair of r's is converted to a pair of E's, the index 
E1 - E2 , in the sense of amount of reduction in error standard deviation, 
represents another meaningful rendition of the concept "differences in 
amount of relationship" which is independent of where on the r scale the 
difference occurs. In this sense, the r 1 , r 2 pairs .38, .10 and .53, .40 represent 
(approximately) equal differences in amount of relationship, since in both 
pairs, E 1 - E2 = 7 %-the larger r 1 of each pair results in an additional 7% 
reduction of standard error of estimate over the smaller r; similarly the pairs 
.50, .25 and .64, .50 (where E1 - E2 = 10%). 
The difference functions r/ -r/ and E1 - E2 are not equivalent, yet 
each offers a reasonable rendition of"equal differences in amount of relation
ship." Our ES index, q =z 1 -z2 was chosen on the criterion of equal detect
ability, rather than equal amounts. Fortunately, over the most frequently 
encountered values of the correlation scale, equal q values yield not grossly

4.2 THE EFFECT SIZE INDEX: q 115 
unequal values of either r 12 - r 2 2 or E 1 - E2 . Thus equal detectability over 
much of the correlation scale represents approximately equal "differences in 
amount of relationship" as rendered either by difference in proportion of 
variance accounted for or by percent reduction in the standard error of 
estimate. In the description of our operational definitions of "small," 
"medium," and "large" q values, each will be interpreted in the latter terms 
and the range of approximate constancy will be described for each. 
SMALL EFFECT SIZE : q = .10. A small difference between correlations 
is defined as q = .10. The following pairs of r's illustrate this amount of 
difference: .00, .10; .20, .29; .40, .48; .60, .66; .80, .83; .90, .92; .95, .96 
(Table 4.2. 1). 
When the smaller r 2 falls between .25 and .80, a q = .I 0 implies r 12 - r 2 2 
falling in the range .05-.08. (Outside these r 2 limits, r 12 - r 2 2 is below .05). 
Thus one can generally think of a small difference in correlation as one for 
which the population of larger r has an X, Y percentage shared variance 
5-8% larger than that of the population with the smaller r. 
In terms of difference between amounts of relationship expressed in fore
casting efficiency terms for r2 between .25 and .95, q = .10 implies E1 - E2 
values of 3-5%. (For r 2 outside these limits, E1 - E2 is smaller than 3 %.) 
MEDIUM EFFECT SIZE: q = .30. With q = .30 taken to define a med
ium ES, we find (Table 4.2.1) the following pairs of r's illustrating this 
amount of difference: .00, .29; .20, .46; .40, .62; .60, .76; .80, .89; .90, .94; 
.95, .97. 
When the smaller r 2 falls between .15 and . 75, q = .30 implies a difference 
between r 2 falling between .15-.23. Taking a narrower range of r 2 between 
.25 and . 70, r / - r 2 2 falls between .18-.23. Thus, over the middle of the 
correlation scale, a medium difference in correlation can be understood as one 
for which the population of larger r has a percentage of shared variance 
between X andY which is about 20% larger than that of the smaller r. Outside 
these ranges of r2 , the shared variance difference is less; for low r 2 , it reaches a 
minimum value (for r2 = .00, r1 = .29) of .084. 
Interpreted in forecasting efficiency. terms, for r 2 between .25 and .90, 
q = .30 implies E1 - E2 values of 10-15%, values outside these r 2 limits again 
yielding smaller discrepancies in E1 - E2 • 
LARGE EFFECT SIZE: q = .50. A large difference in r's is operationally 
defined as one which yields q = .50. Pairs of r's illustrating this degree of 
difference are: .00, .46; .20, .61; .40, .73; .60, .83; .80, .92; .90, .96; and .95, 
.98 (Table 4.2.1 ). Here it becomes particularly obvious how different is 
our approach via q from the simple difference r 1 - r 2 • 
Large differences, so defined, mean r 12 - r 2 2 values falling in the range .28 
to .38 when r2 (the smaller) falls between the limits .10-.70, or, taking a slightly 
narrower range for r2 of .20 to .65, PV differences of .32 to .38. Thus, a large

116 4 DIFFERENCES BETWEEN CORRELATION COEFFICIENTS 
difference in r's in the middle of the scale is taken to mean one which involves 
about a third of the total variance. 
In terms of difference in forecasting efficiency, when r 2 lies between .20 
and .80, E 1 - E2 is within the limits of 20-25 %. If the latter seems small to 
the reader, it should be pointed out that a substantial reduction of the stan
dard error of estimate from its maximum value when r = 0 requires very large 
values of r. Thus, for example, when one considers the definition in Chapter 3 
of a large ES, r = .50, one finds that its E value is only 13.4 %. For E to be as 
much as 50%, rmust be .866. Thus, a difference between E's of20-25% should 
be consonant with the intuitive conception of a large difference between 
amounts of correlation. 
Comparison with Definitions for Significance Test ofr. We can reinterpret 
the operational definitions of "small," "medium," and "large" ES of 
Chapter 3 on significance testing of a single r in the light of the q of the present 
chapter. Since q =z 1 - z2 , and r2 = 0 transforms to z2 = 0, given the defini
tions of Chapter 3 of ES = r = .10, .30, and .50, these become respectively 
q = . 1 0, .31, and .55. They are thus approximately comparable with the q 
values .10, .30, and .50 of the present chapter. However, the set r = .10, .30, 
.50 yields smaller values when expressed as r 2 and E differences from zero 
than those of the middle range described above. Thus the ES definitions for 
differences in relationship expressed as shared variance or reduction in error 
of prediction are larger than the ES definitions for significance testing of a 
single r. 
4.3 POWER TABLES 
When the significance criterion, ES, and sample size are specified, the 
tables in this section can be used to determine power values. Their major use 
will thus be after a research is performed or at least planned. They can, of 
course, also be used in research planning by varying n, ES, or a, or all three, 
to see the consequences to power of such alternatives. 
4.3.1 CASE 0: n1 =n2 • The power tables are designed to yield conveni
ently power values for the normal curve test of the difference between the 
Fisher transformations of the r•s ( q = z1 - z2) of two independent samples of 
equal size. This is designated Case 0; other cases are described and illustrated 
in later sections. Tables give values for a, q, and n: 
1. Significance Criterion, a. Six tables are provided for the following 
values of a: a1 = .01, a1 = .05, a1 = .10, a2 = .01, a2 = .05, a2 = .10, where 
the subscripts refer to one- and two-tailed tests. Since power at a1 is to an 
adequate approximation equal to power at a2 = 2a1 for power greater than

4.3 POWER TABLES 117 
Table 4.3.1 
Power of Normal Curve Test of r 1 = r 1 
via Fisher z transormation at a 1 = .01 
q 
n qc .10 .20 .30 .Ito .so .60 .70 .so 1.00 1.20 1.40 
s 1.471 02 02 03 OS 06 08 11 14 23 33 lt6 
9 1.343 02 02 olt OS 07 10 13 17 2S 40 Sit 
10 1.243 02 03 olt 06 OS 11 15 20 32 lt7 62 
11 1.163 02 03 olt 06 09 13 18 23 37 53 68 
12 1.097 02 03 OS 07 10 15 20 26 lt2 59 71t 
13 1.040 02 03 OS OS 11 16 22 30 46 6lt 79 , .. .992 02 03 05 08 12 18 25 :n 51 69 83 
IS .950 02 03 06 09 , .. 20 27 36 ss 73 86 
16 .912 02 03 06 10 IS 21 29 39 59 77 S9 
17 .879 02 olt 06 10 16 23 32 lt2 63 80 92 
IS .849 02 olt 07 11 17 25 34 ItS 66 83 93 
19 .S22 02 olt 07 12 18 26 36 47 69 86 95 
20 .798 02 Olt 07 12 19 28 39 so 72 ae 96 
21 .ns 02 Olt 08 13 20 30 41 SJ 7S 90 97 
22 .7SS 02 04 08 , .. 22 32 43 S6 78 92 98 
23 .736 02 OS 08 14 23 33 46 sa ao 93 98 
24 .71a 02 OS 09 IS 24 3S 48 60 82 94 99 
2S .701 02 OS 09 16 25 37 so 63 Bit 95 99 
26 .6S6 02 OS 10 16 26 39 52 6S 86 96 99 
27 .672 02 OS 10 17 28 ItO Sit 67 87 97 99 
2S .6SS 02 OS 10 18 29 lt2 56 69 89 97 * 29 .64S 02 OS 11 19 30 .... sa 71 90 9a 
30 .633 03 06 11 20 31 45 60 73 91 98 
31 .622 03 06 11 20 32 47 62 75 92 98 
32 .611 03 06 12 21 34 48 63 76 93 99 
33 .601 03 06 12 22 35 so 65 78 94 99 
34 .S91 03 06 13 23 36 S2 67 79 95 99 
35 .582 03 06 13 23 37 53 68 at 95 99 
36 .573 03 07 13 24 )a Sit 70 82 96 99 
37 .s64 03 07 14 25 40 56 71 83 96 * 3S .ss6 03 07 14 26 .. , 57 73 as 97 
39 .site 03 07 IS 26 lt2 59 74 86 97 
Ito .S41 03 07 IS 27 lt3 60 75 87 98 
lt2 .527 03 07 16 29 45 63 78 S9 98 ..,. .Slit 03 08 17 30 48 65 eo 90 99 
lt6 .502 03 08 18 32 so 68 82 92 99 
ItS .490 03 08 18 33 52 70 Bit 93 99

118 4 DIFFERENCES BETWEEN CORilELA TION COEFFICIENTS 
Table 4.3. 1 (continued) 
q 
n qc .10 .20 .30 .Ito .so .60 .70 .eo 1.00 1.20 1.1to 
so .ltBO 03 09 19 3S Sit 72 86 ,.. 99 * * S2 .lt70 03 09 20 36 S6 74 87 9S * Sit .lt61 03 09 21 38 sa 76 89 
" S6 .4S2 04 10 22 
" 
60 78 90 
" sa .ltltlt 04 10 23 41 62 79 91 97 
60 .434 04 10 23 42 63 81 92 97 
6li .421 04 11 2S ItS (7 84 ,.. 98 
68 .408 04 12 27 48 70 86 9S 99 
72 .396 04 12 29 S1 73 88 96 
" 76 .38S 04 13 30 Sit 76 90 97 99 
8o .37S 04 14 32 S6 78 92 98 * 84 .36S OS IS 34 S9 80 93 98 
88 .3S7 OS IS 36 61 82 ,.. 99 
92 .349 OS 16 37 63 84 9S 99 
96 .341 OS 17 39 66 86 96 99 
100 ., .. OS 18 41 68 88 97 99 120 .304 06 21 .. , 77 
" 
99 * 140 .281 07 2S S6 84 97 * 160 .263 07 29 63 89 98 
ISO .247 08 
" ,, 92 99 
200 .231t 09 37 71t 9S * 2SO .206 12 47 86 99 
300 .191 13 Sit 91 
" 3$0 .177 16 62 9S * 400 .16S 18 69 97 ltSO .IS6 20 7S "98 
soo .I ItS 23 80 99 
600 .13S 27 87 * 700 .12S 32 92 
800 .117 37 9S 
900 .110 42 97 1000 .104 46 98 
* P- values below thfs pofnt are greater than .99S.

4.3 POWER TABLES 119 
Tlble4.3.2 
Power of Normal Curve Test of r1 "'r 2 
via Fisher z transformation at a1 = .OS 
41 
n 41c .10 .zo .30 .Ito .so .60 .70 .80 1.00 1.20 1.'«1 
a 1.01to 07 09 1Z 16 20 Zit 30 35 lt7 60 71 
9 .950 07 10 13 17 22 27 , ItO Sit 67 78 
10 .a79 07 10 , .. 19 Zit 30 37 .... 59 73 83 
11 .azz 07 11 1S 20 26 , ItO lt8 A 77 88 
12 .776 08 11 16 21 za 36 .... 52 68 8Z 91 
13 .736 08 1Z 16 23 30 3a lt7 56 n as , ... .701 08 1Z 17 Zit 32 ... so 59 76 88 ts 
15 .672 08 12 .a 25 31t lt3 53 62 79 90 
" 16 .61ts 08 ., ., 27 36 ItS 56 65 8Z 9Z t7 
17 • 622 08 13 20 za 37 Ita sa 68 ... ,.. ,. 
Ia • 606 09 ... 20 29 ,, so 61 71 86 9S 
" 19 • sa2 09 ... 21 30 lt1 52 63 73 88 
" " 20 • s"' 09 ... 22 32 .. , Sit 65 75 .90 97 
" 21 • SitS 09 15 23 , .... 56 67 77 91 97 
" 22 .S:Jit 09 15 Zit 31t 
"' sa 70 79 9Z 98 .. 
23 .szo 09 16 Zit 35 lt7 60 71 a1 ,.. 98 
Zit .s08 09 16 25 36 lt9 62 73 83 ,.. " 25 ... 96 09 16 26 3a 51 
"' 
75 8lt 95 
" 26 .lt8S 10 17 27 39 52 .65 77 86 
" " 27 .lt75 10 17 27 ItO 53 67 7a a7 97 
" za .lt6S 10 17 za .. , ss 68 80 88 97 .. 
29 • ltS6 10 ta 29 lt2 56 70 at 89 98 
30 ..... 8 10 18 29 .. , 58 71 82 90 .98 31 .ltlto 10 • a 30 .... 59 73 8lt 91 98 32 .lt32 10 19 31 Its 60 7lt as 9Z 98 
33 .lt25 10 19 31 lt6 61 75 86 93 
" , .. .lt1a 11 20 32 lt7 ,, 76 87 93 
" 35 .lt11 11 20 33 lt8 
"' 
77 88 ,.. " ,, .ltos 11 20 33 lt9 65 79 88 95 
" 37 .399 11 21 ,,. so 
" 
80 89 95 
" Ja .393 11 21 35 51 67 81 90 
" " , .388 11 21 35 52 68 az 91 
" .. 
Ito .3a2 11 22 36 53 
" 
83 91 
" lt2 .372 11 22 37 ss 71 8lt 93 97 .... .363 t2 23 , 57 73 86 ,.. 98 lt6 .3ss 12 Zit ItO sa 75 a7 95 98 
lt8 .]lt7 12 Zit ,., 60 77 89 9S 98

120 4 DIFFERENCES BETWEEN CORRELATION COEFFICIENTS 
Table 4.3.2 (continued} 
q 
n lie .10 .20 .30 .Ito .so .60 .70 .80 1.00 1.20 1.40 
so .339 12 2S 42 62 78 90 96 99 * * * 52 .332 13 26 .... 63 80 91 97 99 
5lt .326 13 26 ItS 6S 81 92 97 99 
56 .320 13 27 46 66 82 93 97 99 
58 .314 13 28 47 67 84 93 98 99 
60 .308 13 28 48 69 as ,.. 98 * 6ft .298 14 29 so 71 87 9S 99 
68 .289 14 31 S3 74 89 96 99 
72 .280 14 32 ss 76 90 97 99 
76 .272 15 33 S7 78 92 98 * 
80 .265 IS 34 59 80 93 98 
84 .2S8 16 3S 60 82 ,.. 99 
88 .2S2 16 37 62 83 95 99 
92 .247 16 38 6ft 8S 95 99 
96 .241 16 39 66 86 96 99 
100 .236 17 41 68 87 97 99 
120 .231 19 4S 74 92 99 * 140 .199 21 50 80 9S 99 
160 .186 22 55 84 97 * 180 .175 24 S9 88 98 
200 .166 26 63 91 99 
2SO .146 30 73 96 * 300 .135 34 79 98 
3SO .ns 37 84 99 
400 .117 40 88 * 4SO .110 .... 91 
soo .104 47 93 
600 .095 S3 96 
700 .088 59 98 
800 .082 6ft 99 
900 .078 68 * 1000 .074 72 
* P-r ,.lues below thh pofnt are greater than .995

4.3 POWER TABLES lll 
Table4.3.3 
Power of Normal Curve Test of r 1 = r 2 
via Fisher z transformation at a 1 = .1 0 
q 
n qc .10 .20 .30 .~to .so .60 .70 .so 1.00 1.20 t.lto 
8 .811 13 17 21 26 31 37 lt3 lt9 62 73 82 
9 .7/tO 13 17 22 28 )It ItO lt7 54 67 79 87 
10 .685 ,,. 18 24 30 36 .... 51 59 72 83 91 11 .61t1 ,,. 19 25 31 39 lt7 ss 62 76 87 9't 12 .601t ,,. 20 26 33 Itt so 58 66 80 90 95 13 .573 14 20 27 35 lt3 52 61 69 83 92 97 14 .547 15 21 28 37 lt6 55 6/t 72 86 9't 98 
15 .523 15 21 29 3S ItS 57 67 75 88 95 98 16 .503 15 22 30 ~to 50 60 69 7S 90 96 99 
'17 .48/t 15 23 31 Itt 52 62 72 so 91 97 99 tS .lt68 16 23 32 lt3 53 6/t 74 S2 93 9S 99 
19 .453 16 24 33 .... 55 66 76 Sit 9't 98 * 
20 .lt4o 16 24 34 45 57 6S 7S 85 95 99 21 .427 16 25 35 47 59 70 79 S7 96 99 22 .lt16 17 25 36 ItS 60 71 S1 88 96 99 23 .~tos 17 26 37 49 62 73 S2 S9 97 99 24 .396 17 26 3S 51 63 75 Sit 90 97 * 
25 .3S7 17 27 39 52 65 76 85 92 98 26 .37S 17 27 40 53 66 77 S6 92 98 27 .370 17 2S Ito 54 67 79 S7 93 99 28 .363 18 28 Itt 55 69 80 88 9't 99 29 .3SS 18 29 42 56 70 81 89 95 99 
30 .349 1S 29 It) 57 71 S2 90 95 99 31 .343 18 30 .... 59 72 83 91 96 99 32 .337 1S 30 .... 60 73 Sit 92 96 99 
33 .331 19 31 45 61 74 85 92 97 * 34 .326 19 31 46 62 75 S6 93 97 
35 .320 19 31 47 62 76 87 9't 97 36 .316 19 32 47 63 77 88 9't 9S 37 .311 19 32 48 64 7S 8S 95 9S 3S .307 19 33 49 65 79 89 95 98 39 .302 20 33 50 66 so 90 95 98 
40 .298 20 34 so 67 81 90 96 98 42 .290 20 35 52 69 82 91 96 99 .... .2S3 20 35 53 70 84 92 97 99 46 .277 21 36 54 72 S5 93 98 99 48 .270 21 37 56 73 S6 9't 98 99

lll 4 DIFFERENCES BETWEEN CORRELATION COEFFICIENTS 
Table 4.3.3. (continued} 
q 
n qc .to .20 .30 .40 .so .60 .70 .80 1.00 1.20 1.40 
so .264 21 38 57 74 87 95 98 * * * * 52 .259 22 39 58 76 88 95 99 
54 .254 22 39 59 77 89 96 99 
56 .249 22 40 60 78 90 96 99 
58 .244 22 41 61 79 91 97 99 
60 .240 23 42 63 80 92 97 99 
64 .232 23 43 65 82 93 98 * 68 .225 24 .... 67 84 ,.. 98 
72 .218 2lt lt6 68 86 95 99 
76 .212 25 47 70 87 96 99 
80 .207 25 48 72 88 97 99 
84 .201 26 50 73 90 97 99 
88 .197 26 51 75 91 98 * 92 .192 27 52 76 92 98 
96 .188 27 53 78 93 98 
100 .184 28 54 79 93 99 
120 .168 30 60 84 96 99 
140 .155 32 65 89 98 * 160 .145 35 69 92 99 
180 .136 37 73 ,.. 99 
200 .129 39 76 96 * 250 .113 .... 84 98 
300 .lOS 47 88 99 
350 .097 51 91 * 400 .091 55 ,.. 
450 .086 58 96 
soo .081 62 97 600 .074 67 99 
700 .069 72 99 
800 .~ 76 * 900 .o61 80 
1000 .057 83 
* Power values below thfs pofnt are greater than .995,

4.3 POWER TABLES ll3 
Table4.3.4 
Power of Normal Curve Test of r 1 = r z 
via Fisher z transformation at az = .01 
q 
" qc .10 .20 .)0 .40 .so .60 .70 .so 1.00 1.20 1.40 
8 1.629 01 01 02 03 04 05 07 09 16 25 36 
' 
1.487 01 01 02 03 04 06 09 12 20 ,, .... 
10 1.377 01 02 02 03 05 07 10 14 24 37 52 
11 1.288 01 02 02 01+ 06 o8 12 16 28 43 59 
12 1.215 01 02 03 01+ 06 10 14 19 32 49 65 
13 1.152 01 02 03 OS 07 11 16 22 37 54 71 
14 1.098 01 02 03 OS 08 12 17 24 41 59 76 
15 1.052 01 02 0) 06 09 13 19 27 45 64 80 
16 1.010 01 02 04 06 10 15 21 30 49 69 84 
17 .973 01 02 04 06 11 16 23 32 53 73 87 
18 .9'-0 01 02 04 07 11 18 26 35 56 76 90 ,, .911 01 02 04 07 12 19 28 38 60 79 92 
20 .884 01 02 04 08 13 20 30 40 63 82 93 
21 .859 01 02 05 08 14 22 32 43 66 85 95 
22 .836 01 03 OS 09 15 23 34 46 69 87 96 
23 .815 01 03 05 09 16 25 36 48 72 89 97 
24 .795 01 03 05 10 17 26 38 51 75 ,, 98 
25 .777 01 03 06 11 18 28 40 53 77 92 98 
26 .760 01 03 06 11 19 29 42 55 79 93 
" 27 .7 .... 01 03 06 12 20 31 .... 58 81 9'f 
" 28 .728 01 03 07 12 21 32 46 60 83 95 
" 29 .714 02 03 07 13 27 34 48 62 85 96 99 
30 .701 02 03 07 13 23 36 so 64 86 97 
" 31 .688 02 03 07 14 24 37 52 66 88 97 • 32 .676 02 04 07 15 25 39 54 68 89 98 
33 .665 02 04 oe IS 26 40 55 70 90 98 
34 .654 02 04 08 16 27 42 57 72 91 98 
35 .644 02 04 08 16 28 43 59 73 92 99 
36 .634 02 04 09 17 29 .... 61 75 93 99 
37 .625 02 04 09 18 30 46 62 76 9'f 99 
38 .616 02 04 09 18 31 47 64 78 95 99 
39 .607 02 04 10 19 32 49 65 79 95 
" 40 .599 02 04 10 20 34 so 67 81 96 • 42 • 583 02 OS 11 21 36 53 70 82 97 .... .569 02 05 11 22 38 56 72 85 97 46 .5s6 02 OS 12 24 40 58 75 87 98 48 .543 02 OS 12 25 42 61 77 89 98

124 4 DIFFERENCES BETWEEN CORRELATION COEFFICIENTS 
Table 4.3.4 (continued} 
q 
ft qc .10 .20 .]0 .Ito .so .60 .70 .eo 1.00 1.20 1.1to 
so .m 02 OS 13 26 .... 6] 79 90 99 * * 52 .520 02 06 lit 28 lt6 65 81 92 99 
Sit .SIO 02 06 lit 29 ItS 68 83 93 99 
56 .SOl 02 06 IS 30 so 69 as ,. 99 
S8 .lt91 02 06 16 32 S2 72 86 9S * 
60 .lt82 02 07 16 33 Sit 73 88 9S 
6lt .lt67 02 07 18 36 S7 77 90 97 
68 .ltS2 02 08 19 38 61 80 92 98 
72 .lt38 02 08 21 It I 6lt 83 ,. 98 
76 .lt26 03 09 22 .... 67 as 9S 99 
80 .It IS 03 09 2lt lt6 70 87 96 99 
Bit .ltos 03 10 2S lt9 73 89 97 99 
88 .39S 03 10 27 Sl 7S 91 98 * 92 .386 03 II 28 Sit 78 92 98 
96 .378 03 II 30 56 80 ,. 99 
100 .370 03 12 31 58 82 9S 99 
120 .337 04 IS 39 69 89 98 * litO .311 04 18 lt6 77 ,. 99 
160 .291 OS 21 S3 83 97 * 180 .271t 05 21t 60 88 98 
200 .260 06 28 66 92 99 
2SO .228 07 38 79 97 * 300 .211 09 .... 86 99 
3SO .196 II 52 92 * ltoo .183 12 60 95 
ltSO .172 lit 66 97 
soo .163 16 72 98 
600 .llt9 20 81 * 700 .138 2lt 88 
80o .129 28 92 
900 .122 32 95 
1000 .115 37 97 
* Pa.w ,.I ues below thfs pofnt ere greeter then .995.

4.3 POWER TABLES 115 
Table4.3.5 
Power of Normal Curve Test of r 1 = r 2 
via Fisher z transformation at a2 = .05 
q 
n qc .to .20 .30 .'+o .so .60 .70 .so 1.00 1.20 t.lto 
8 1.2'+0 OS 06 08 10 12 16 20 2'+ 35 ItS 60 
9 1.132 OS 06 08 11 tit 18 23 28 Itt ss 68 
10 1.01+8 OS 07 09 12 IS 20 26 32 lt6 61 75 
11 .980 OS 07 09 13 17 22 29 36 52 1:.7 80 
12 .921t 06 07 to 14 19 25 32 40 S6 72 84 
13 .877 06 07 10 IS 20 27 3S 43 61 77 88 
tit .836 06 08 11 16 22 29 38 lt7 65 80 91 
IS .Boo 06 08 11 17 23 31 ItO so 69 84 93 16 .769 06 08 12 17 25 33 '+3 53 72 86 95 
17 • 7'+1 06 08 12 18 26 3S '+6 S6 75 89 96 18 .716 06 09 13 19 28 38 '+8 59 78 91 97 19 .693 06 09 tit 20 29 40 51 62 81 92 98 
20 .672 06 09 14 21 30 42 53 6S 83 94 98 21 .653 06 09 IS 22 32 44 56 67 as 95 99 22 .6)6 06 09 IS 23 33 46 58 69 87 96 99 23 .620 06 10 16 24 3S 48 60 72 88 97 99 24 .60S 06 10 16 25 36 '+9 62 74 90 97 * 
25 .591 06 10 17 26 38 Sl 64 76 91 98 26 .s7B 06 10 18 27 39 53 66 77 92 98 
27 .S66 06 II 18 28 41 ss 68 79 93 99 28 .ss4 06 11 19 29 42 56 70 81 94 99 29 .S44 07 II 19 30 44 58 71 82 9S 99 
30 .5)4 07 II 20 31 4S 60 73 84 96 99 31 .S24 07 12 20 32 46 61 7S 8S 96 99 32 .SIS 07 12 21 33 48 63 76 86 97 * 33 .S06 07 12 21 34 49 64 77 87 97 )It .498 07 12 22 3S 51 66 79 88 98 
35 .490 07 13 22 36 52 67 80 89 98 36 .483 07 13 23 37 53 68 81 90 98 37 .475 07 13 24 38 54 70 82 91 98 38 .469 07 13 24 39 55 71 83 92 99 39 .462 07 14 25 40 51:. 72 Sit 92 99 
40 .456 07 14 25 41 58 73 85 93 99 42 .444 07 14 26 42 60 75 87 94 99 44 .433 07 IS 27 44 62 78 89 9S 99 lt6 .423 08 IS 29 46 64 79 90 96 * 48 .413 08 16 30 48 66 81 91 97

126 4 DIFFERENCES BETWEEN CORRELATION COEFFICIENTS 
Table 4.3.5 (continued} 
q 
n qc .10 .20 .30 .Ito .so .60 .70 .so 1.00 1.20 1.1to 
so .ltCJII 08 16 31 lt9 68 83 92 97 * * * 52 .396 08 17 32 51 70 a.. 93 9(! 
Sit .388 08 17 33 52 71 36 9't 93 56 .381 08 18 ]It 54 73 S7 95 98 sa .31 .. 08 18 35 ss 75 Sll 96 99 
60 .367 08 19 36 57 76 89 96 99 64 .3SS 09 20 38 60 79 91 97 99 
68 .3 .... 09 21 ItO 63 81 93 98 * 72 .331t 09 22 lt2 65 Bit 9't 98 76 • 321t 09 23 .... 68 86 95 99 
8o .316 10 21t lt6 70 S7 96 99 
Bit .301! 10 25 ItS 72 89 97 99 
88 .301 10 26 so 71t 90 97 * 92 .29'1 10 27 52 76 92 98 
96 .2S7 10 28 53 78 93 98 
100 .281 II 29 ss 80 9't 99 120 .256 12 33 63 86 97 * litO .237 13 38 70 91 99 
160 .221 ... lt3 76 ,.. 99 180 .208 16 lt7 81 96 * 
200 .198 17 51 as 98 250 .173 20 62 92 99 
300 .161 23 68 96 * 350 .... , 26 75 98 ltOO .139 29 80 99 It SO .131 32 as 99 
500 .12 .. 35 88 * 600 .113 ... 93 
700 .lOS lt6 96 
100 .098 Sl 98 
900 .093 56 99 
1000 .088 61 99 
* Power values below this pofnt are greater than .995.

4.3 POWER TABLES 127 
Table 4.3.6 
Power of Normal Curve Test of r 1 = r 1 
via Fisher z transformation at a1 = .10 
q 
n qc .10 .20 .30 .40 .so .60 .70 .eo 1.00 1.20 1.40 
8 1.040 10 12 14 17 20 2S 30 3S 48 60 71 
9 .950 11 12 15 18 22 28 33 Ito 54 67 78 
10 .879 11 12 15 19 24 30 37 ..,. 59 73 83 
11 .822 11 13 16 20 26 33 ItO 48 64 77 88 
12 .776 11 13 17 22 28 36 44 52 68 82 91 
13 .736 11 13 18 23 30 38 47 56 72 8s 93 
14 .701 11 14 18 24 32 41 50 59 76 88 95 
IS .672 11 14 19 26 34 43 53 62 79 90 96 16 .645 11 14 20 27 36 45 5~ 65 82 92 97 17 .622 11 IS 20 28 38 48 58 68 8lt 94 98 18 .606 11 15 21 29 39 50 61 71 86 95 99 
19 .S82 11 IS 22 31 41 52 63 73 88 96 99 
20 .s64 11 16 23 32 43 54 65 75 90 97 99 
21 .548 12 16 23 33 ..,. 56 67 77 91 97 99 
22 .S34 12 16 24 34 46 sa 70 79 92 98 * 23 .520 12 17 25 35 48 60 71 81 94 98 24 .soa 12 17 2S 37 49 67 n 83 94 99 
25 .496 12 17 26 38 51 64 75 84 95 99 
26 .485 12 18 27 39 52 65 77 86 96 99 
27 .475 12 18 27 40 54 67 78 87 97 99 28 .465 12 18 28 41 55 68 80 88 97 * 29 .4S6 12 19 29 42 56 70 81 89 98 
30 .ltlt8 12 19 30 43 58 71 82 90 98 31 .ltlto 12 19 30 44 59 73 8lt 91 98 32 .432 12 20 31 4S 60 74 85 92 98 
33 .425 13 20 32 46 61 75 86 93 99 34 .418 13 20 32 47 63 76 87 93 99 
35 .411 13 21 33 48 64 77 88 94 99 36 .405 13 21 34 49 6S 79 88 95 99 
37 .399 13 21 34 so 66 80 89 95 99 38 .393 13 22 35 51 67 81 90 96 99 
39 .388 13 22 36 52 68 82 91 96 * 
40 .382 13 22 36 53 69 83 91 96 42 .372 13 23 38 ss 71 84 93 97 44 .363 13 24 39 57 n 86 94 98 46 .3SS 14 24 40 sa 75 87 95 98 48 .347 14 25 41 60 77 89 95 98

128 4 DIFFERENCES BETWEEN CORRELATION COEFFICIENTS 
Table 4.3.6 (continued; 
q 
n lfc .10 .20 .30 .Ito .so .60 .70 .80 1.00 1.20 1.40 
so .339 14 2S 43 62 7a 90 96 99 * * * S2 .332 ... 26 .... 63 80 91 97 99 
Sit .326 14 26 ItS 6S al 92 97 99 
S6 .320 14 27 46 66 a2 93 97 99 
sa .311t IS 2a 47 67 84 93 98 99 
60 .308 IS 29 r.a 69 as ,.. 98 * 64 .298 IS 30 Sl 71 a7 9S 99 
68 .2a9 IS 31 S3 74 a9 96 99 
72 .2ao 16 32 ss 76 90 97 99 
76 .272 16 33 S7 7a 92 98 * 
80 .26S 16 3S S9 ao 93 98 
84 .2sa 17 36 60 a2 ,.. 99 
88 .2S2 17 37 62 a3 9S 99 
92 .247 17 3a 64 as 9S 99 
96 .241 17 39 66 a6 96 99 
100 .236 Ia 41 68 a7 97 99 
120 .231 20 ItS 74 92 99 * 140 .199 21 so ao 9S 99 
160 .186 23 ss 84 97 * 180 .17S 2S S9 aa 98 
200 0166 26 63 91 
" 2SO .llt6 31 73 96 * 300 .13S )It 79 98 
3SO .us 37 84 99 
400 .117 ItO aa * 4so .110 .... 91 
soo .104 47 93 
600 .09S S3 96 
700 .088 S9 98 
aoo .082 64 99 
900 .o7a 6a * 1000 .074 72 
* P-r values below thfs pofnt are greater than .99S.

4.3 POWER TABLES 129 
(say) .10, the tables can also be used for power at a2 = .02, a2 = .20, a 1 = .005, 
and a1 = .025. 
2. Effect Size, ES. This is the difference between Fisher z-transformed r's, 
q, whose properties are described in Section 4.2. Tables 4.2.1 and 4.2.2 
facilitate the conversion of r 1, r 2 pairs into q values. Provision in the power 
tables is made for q = .I 0 (.1 0) .80 (.20) 1.40. Conventional definitions of ES 
have been offered, as follows: 
small: q = .10, medium: q = .30, large: q = .50. 
3. Sample Size, n. This is the size of each of the two samples whose r,'s 
are being compared. Provision is made for n = 8 (I) 40 (2) 60 (4) 100 (20) 
200 (50) 500 (100) 1000. 
The values in the body of the table are the power of the test x 100, i.e., 
the percentage of tests carried out under the given conditions which will 
result in the rejection of the null hypothesis. They are rounded to the nearest 
unit and are accurate to within ± I as tabled. 
Wustrative Examples 
4.1 A marriage counselor has been studying the issue of personality 
similarity as a factor in the quality of marriage relationships. She has gath
ered data on several personality questionnaire variables from 60 husband
wife pairs in marriages rated as harmonious (Group I) and from another 60 
pairs with marital difficulties (Group 2). The study design involves the deter
mination of the husband-wife correlation in each group for each personality 
variable, followed by a test of the significance of the difference between the 
two groups' rs's (for each variable), i.e., H0 :r1 = r2 • Her significance criterion 
is a2 = .05. Given that the ES is q = .30 (the optional definition of a medium 
difference), what is the power of each test? The specifications are 
a2 = .05, q=.30, 
To find the test's power, in Table 4.3.5 for a2 = .05, column q = .30, and 
row n = 60, power = .36. Thus, the probability of a significant (a2 = .05) 
result is only slightly greater than one in three if the two populations differ in 
degree of relationship by q = .30 (e.g., population r values of .20, .46, or .40, 
.62 or .60, .76 from Table 4.2.1, or, if of opposite sign, e.g., -.15, .15 or -.10, 
+.20). 
If one posits large ( q = .50) instead of medium ES, one finds in the same 
table and row, but for column q = .SO, power = . 76. Only if one is seeking to 
detect an ES ofq = .60--.70 does power increase to the low nineties, but this 
ES implies r pairs such as .20, . 70 or .40, .80 or opposite sign pairs of the 
order of -.30, +.30 or -.10, +.50.

130 4 DIFFERENCES BETWEEN CORRELATION COEFFICIENTS 
4.2 A theory of psychopathology yields the derivation that the correla
ation between two variables X, Y, should be higher for paranoid schizo
phrenics than for catatonic schizophrenics. A research psychiatrist gathers the 
relevant data for 180 cases in each diagnostic group, in order to perform a 
one-tailed significance test at a 1 = .01. On the several alternative hypotheses 
that the difference in r is small (q = .10), medium(q = .30), and large (q =.50), 
what is the power in each instance? Specifications are 
.10 
q= .30, 
.50 
In Table 4.3.1 for a 1 = .01, row n = 180, and for columnsq = .10, .30, and 
.50, one finds respectively power values of .08, .69; and .99. The extreme 
spread of these power values strongly suggests the importance of deciding 
how large the anticipated ES is (at least at this level ofn). Depending on the 
ES, the experiment has either a poor, fairly good, or virtually certain proba
bility of a significant result. If the result is not significant, the only con
clusion that can be drawn is that the difference in degree of relationship 
between the populations favoring the paranoid schizophrenics, if any, is not 
large. Were the degree of relationship large, with power of .99 to detect a 
large effect, it would likely have been found. A medium or small difference 
may well exist; the latter possibility, in particular, is quite consonant with the 
results. Of course, given nonsignificant results, the investigator cannot con
clude that a difference exists, whatever the a priori power. 
4.3.2 CASE l: n 1 =F n2 • The tables will yield power values when, under 
the conditions for a valid test of the significance of the difference between two 
population r's, samples of different sizes are drawn. In such cases, compute 
(4.3.1) , 2(n 1 - 3)(n2 - 3) 3 n= +, n1 +n2 -6 
and use then' value in then column of the table. Unless one of then's is very 
small ( < 10), the power value found is an exact value. 2 Also, all of the 
interpretative material of Section 4.3.1 on differences between degrees of 
relationship holds for Case I. 
Dlustrative Example 
4.3 A psycholinguist has developed and used in a series of researches a 
certain procedure (P 2) for measuring speech disruption whose population 
reliability (i.e., correlation between parallel forms) is estimated as falling in 
the .75-.85 range. For theoretical and practical reasons, he designs an alter-
2 That is, it is as exact as the Case 0 value, i.e., accurate within ± 1.

4.3 POWER TABLES 131 
native procedure (P1) whose reliability compared to P2 he wishes to assess. 
For practical reasons he is interested in the possibility that r 1 > r2 , but differ
ence in the other direction would also be quite meaningful to theory. Thus a 
nondirectional test is indicated, and he elects to use a2 = .05. lfr2 is approxi
mately .80, he is interested in the possibility that r 1 is about .10 away (par
ticularly if it is about .90). Reference to Table 4.2.1 indicates that the r pairs 
.75,.88; .80, .90; and .85, .93, all of which define an ES = q = .40 (i.e., be
tween medium and large), represent the magnitude involved. Now, he has 
accumulated data on the original procedure for n2 = 260, and uses the new 
procedure on an independent sample of n1 =51. What is the power of the 
test? 
a2 =.05, q=.40, n1 =5l:;.i:260=n 2 • 
With unequal n, he finds [from formula (4.3.1)] 
I = 2 (51- 3)(260- 3) 3 = 2 (48)(257) 3 = 84 
n 51 + 260- 6 + 305 + · 
In Table 4.3.5 for a2 = .05, column q = .40, and row n' = n = 84, power= 
.72. Thus, his chances are (not quite) three in four of detecting a difference of 
q = .40, given these conditions. 
Note the implication ofn'. His samples of 51 and 260, a total of 311 cases, 
yields as much power as two equal samples of 84 cases, a total of 168 cases. 
As previously noted in two-sample comparisons, for a given total number 
cases, optimal power for any specified conditions occurs when the total 
number is divided equally. That is, an equal division of his 311 cases would 
yield two samples of 155 cases, for which the power would be .93 (interpola
ting in Table 4.3.5), instead of the value of .72 for the actual unequal division. 
4.3.3 CASE 2: ONE SAMPLE OF n OBSERVATIONS TO TEST r =c. Thus far 
we have considered the power of the normal curve test via the difference 
between Fisher's transformations of r's of two independent samples, where 
the null hypothesis is r 1 = r 2 • The same transformation and test can be used 
to test the departure of the r of a single population from some specified value 
c. The null hypothesis for the one-sample test is r = c. The test is employed 
when, given a sample of n cases, the investigator's purpose is to determine 
whether the data are consonant with the hypothesis that the population r is 
.50 or .90 or - .25 or any other value. It is thus the general case of which the 
test of Chapter 3 that r is zero is a special case. 
Although the special case r = c = 0 arises frequently in behavioral science, 
the r = c -::1: 0 form is also encountered. It will be found useful in psycho
metric technology where experience has led to certain expectations or 
standards for values of reliability and validity coefficients which would then 
serve as values for c. In behavioral genetics or other areas of behavioral 
science where strong theory exists, derivations from theory may also yield 
specific values of c whose statistical testing brings important information.

132 4 DIFFERENCES BETWEEN CORRELATION COEFFICIENTS 
For the one-sample case (Case 2), we define our ES as for the other cases, 
i.e., as the difference between z-transformed r's, but whereas in formula 
(4.2.2), r2 -+z 2 is an estimable population parameter, here it is a constant, so 
that for Case 2 
(4.3.2) q2' = z, - Zc 
= lz, -zcl 
(directional) 
(nondirectional), 
where z1 =the Fisher z transformation of the alternative-hypothetical r as 
before and 
zc = the Fisher z transformation of the null-hypothetical c. 
There is no conceptual change: q/ is the difference between the (alternate) 
population value (r1) and the value specified by the null hypothesis (c) ex
pressed, as before, in units of the z transformation. The interpretation of 
q2 ' proceeds exactly as described in Section 4.2 with regard to Table 4.2.1, r2 , 
and E, and the operational definitions of small, medium, and large ES. 
The tables, however, are not applied to the value q2' since they are con
structed for Case 0, where there are two sample statistics (z 1 and z2 ) which 
each contribute sampling error variance to the observed sample difference, for 
a total variance of2/(n- 3). Here only one sample contributes sampling error 
variance, yielding half the amount, 1/(n- 3). This is simply allowed for by 
finding 
(4.3.3) q =q2' v'2. 
The q value is sought in the tables, while q2 ' is the ES index which is inter
preted. This procedure is exact. 3 
If q2 ' is chosen as a convenient multiple of .10, q will in general not be a 
multiple of. 10. Thus the operational definitions of ES for q/ of. 10, .30, and 
.50 become, for the one sample test, q = .14, .42, and . 71. Linear interpolation 
between power values will provide values which are sufficiently close (within 
.01 or .02) for most purposes. 
Illustrative Example 
4.4 A social psychologist has developed a considerable body of data on 
attitudes toward the mentally ill. One of his scales yields an alternate-form 
correlation coefficient which he can estimate as being very close to .60 in the 
population. He has prepared a revision of this scale to improve its reliability 
but must weigh an improvement of reliability against the loss of compara
bility of a revised scale. He decides that if he could raise the population 
3 Unlike the one-sample test of a mean (Section 2.3.4) which proceeds by a t test 
with its dependence on varying n and df, the present test uses the normal curve for all n, 
and no overestimation of power occurs when the tables are used for the one-sample test 
ofr.

4.4 SAMPLE SIZE TABLES 133 
reliability (correlation) to the middle seventies, say .76 (see Table 4.2.1), it 
would warrant the replacement of the original scale. Thus, he will perform 
a one-sample test to determine whether he can conclude that the revision is 
superior. As formulated, he has no interest in the possibility that the revision 
has lower reliability; thus his test is one-tailed (directional), and he selects as 
his significance criterion a1 = .05. He administers the revised scale to a sample 
of 50 subjects. 
The null hypothesis he is testing is, therefore, r ~ .60 with an alternative 
hypothesis (or ES) of r = . 76. Informally stated, his research questions are: 
Does the revised scale have reliability in the population better than .60? For 
the power analysis, he asks: If it is as high as . 76, what is the probability that 
I will conclude that it is better than .60 with n =50 at a 1 = .05? 
Reference to Table 4.2.1 shows that the .60, . 76 values of r yield q2 ' = .30 
(and incidentally, why the author chose the value .76). Note that q2' = .30 
represents a medium effect. For table entry, we need q = .30v2 = .424. 
Summarizing the specifications 
a 1 = .05, q = .424, n = 50. 
In Table 4.3.2 for a1 = .05 and row n =50, he finds power in columns 
q = .40 and .50 to be .62 and .78, respectively. Linear interpolation between 
thesevaluesyieldspower'atq = .424of(.424- .40)(.78- .62)/.10 + .62 = .66. 
Thus, if r = .76, his a1 = .05 test for n =50 has a two in three chance of get
ting a significant result, warranting the conclusion that r > .60. Note that no 
mention has been made of the sampler.; this is irrelevant to the power anal
ysis, which may (or better, should) be performed prior to the data collection. 
4.4 SAMPLE SIZE TABLES 
The tables in this section list values of the significance criterion, the ES 
to be detected, and the desired power. One then finds the necessary sample 
size. Their primary utility lies in the planning of experiments to provide a 
basis for the decision as to the number of sampling units (n) to use. 
4.4.1 CASE 0: n1 = n2 • The use of the sample size tables first described is 
that for which they were optimally designed, Case 0, where they yield the 
sample size, n, for each of two independent samples whose population r's 
are to be compared. The description of their use in two other cases follows this 
subsection. Tables are entered with a, q, and desired power. 
I. Significance Criterion, a. The same values of a are provided as in the 
power tables, a table for each of the following: a1 = .01 (a2 = .02), a1 = .05 
(a2 = .10), a1 = .10 (a2 = .20), a2 = .01 (a1 = .005), and a2 = .05 (a1 = .025). 
2. Effect Size, q. This value is defined and interpreted as above [formula

134 4 DIFFERENCES BETWEEN CORRELATION COEFFICIENTS 
T•ble4 .... 1 
n to detect q • z1 - z3 by Fisher 
z Transformation of r 
.I •• 01 <•2 • .02) 
,_ .10 .20 .]0 .Ito .so .60 .70 .8o 1.00 1.20 1.1to 
.25 Sft9 1]9 6ft 37 25 18 1ft 12 8 7 6 .so 1085 27ft 123 71 lt6 ]] 25 20 1ft 11 9 .6o 133ft ]36 151 86 56 Ito 30 2ft 16 12 10 2/3 1523 383 172 98 6ft ItS 34 27 18 lit 11 
.70 1628 lt09 18ft 105 68 lt8 36 28 19 14 11 
.75 180ft It 53 203 116 75 53 Ito 31 21 16 12 .ao 2010 50S 226 128 8] 59 ltlt ]It 23 17 13 .as 226S S68 25ft lltlt 93 66 .. , ]a 26 19 IS 
.90 2606 65ft 292 166 107 75 56 ltlt 29 21 16 
.95 3157 792 353 200 129 91 67 52 35 25 19 
·" 
It]]] 1085 lt8lt 27ft 176 123 91 71 lt6 33 25 
a1 • .os <•2 • .lo) 
,_r .10 .20 .30 .ItO .so .60 .70 .80 1.00 1.20 1.1to 
.25 191 so 2ft 15 11 8 7 6 5 It .. 
.so Sltlt 138 63 37 25 Ia 1ft 11 a 7 6 
.60 72ft 183 8] lt8 32 23 1a 1ft 10 a 7 2/3 865 218 99 57 37 27 21 16 12 9 7 
.70 ,.... 238 108 62 41 29 22 18 12 10 8 
.75 1079 272 t23 70 lt6 33 25 20 lit 10 9 .ao 121t0 312 litO eo 52 37 2a 22 15 12 9 
.as lltlt I 362 163 93 61 It] 32 25 17 13 10 
.90 1716 lt]l 193 110 72 51 38 30 20 15 12 
.95 2167 5ftlt 21t3 138 90 63 lt7 37 25 Ia 1ft 
·" 
3157 792 353 200 129 91 67 52 3S 25 19 
•1 • .to <•z • .2o) 
Q 
,_r .10 .20 .)0 .Ito .so .60 .70 .80 1.00 1.20 1.1to 
.25 77 21 11 8 6 5 It It It 
.so 331 85 39 2ft 16 12 10 a 6 5 5 .60 lt71t 121 55 32 22 16 13 10 a 6 5 
2/3 sa9 150 68 Ito 26 19 15 12 9 7 6 
.70 655 166 75 ltlt 29 21 16 13 to a 6 
.75 76a 19ft 88 51 )It 21t 19 15 11 8 7 
.80 90S 22a 10) 59 ]9 2a 21 17 12 9 a 
.as 1078 272 122 70 lt6 33 25 20 1ft 10 a 
.90 1317 331 11t9 as 56 39 30 21t 16 12 10 
.95 1716 lt31 193 110 72 51 38 30 20 15 12 
·" 
2606 65ft 292 166 107 75 56 ltlt 29 21 16

4.4 SAMPLE SIZE TABLES 135 
Table 4.4.1 (continued} 
.2 •• 01 c., • .oos> 
,_ .. .10 .20 .30 .40 .so .60 .70 .80 1.00 1.20 1.40 
.2S 726 184 83 48 32 23 18 14 10 8 7 
.so 1330 33S ISO 86 S6 40 30 24 16 12 10 
.60 1604 403 181 103 67 lt7 36 28 19 ,,. 11 
2/3 1811 ltSS 20ft 116 7S S3 ItO 31 21 16 12 
.70 192S lt84 217 123 80 S6 lt2 
" 
22 16 13 
.7S 2116 S31 238 135 88 62 lt6 36 2ft 18 14 
.80 2339 S87 263 149 96 68 51 
" 
26 19 IS 
.as 2613 6SS 293 166 107 7S S6 ,... ~ 21 16 
.90 2979 71t7 334 189 122 86 6ft 49 
" 
24 18 
.9S 3566 89ft 399 226 146 102 76 S9 
" 
28 21 
·" 
4809 1205 S37 303 19S 137 101 78 S1 36 28 
e2 = .os Ce1 = .02S) 
,_ .. .10 .20 .30 .40 .so .60 .70 .so 1.00 1.20 1.40 
.2S 333 86 40 24 16 12 10 8 6 s s .so 771 195 88 Sl 31t 21t 19 IS 11 8 7 .60 983 2ft8 112 6ft lt2 30 23 18 13 10 8 
2/3 11ft6 289 130 7ft lt9 3S 26 21 14 11 9 
.70 1237 312 140 80 52 37 28 22 IS 12 9 .7s '"' 3SO 1S7 90 S9 lt2 31 25 17 13 10 .so 1S73 39S 177 101 66 lt7 3S 28 19 14 11 
.as 1799 4S2 203 liS 7S S3 40 31 21 IS 12 
.90 210ft 528 236 134 87 61 46 36 2ft 18 ,,. 
.9S 2602 6S3 292 165 107 7S S6 ,... 29 21 16 
.99 3677 922 lt11 233 ISO lOS 78 60 Ito 29 22 
(4.2.2)] and used as in the power tables. The same provision is made: .10 (.10) 
.80 (.20) 1.40. 
To find n for a value of q not tabled, a good approximation is given by 
substituting in 
(4.4.1) n.to- 3 
n= 100q2 +3, 
where n. 10 is the necessary sample size for the given a and desired power at 
q = .10, and q is the non tabled ES. Round to the nearest integer. 
3. Desired Power. Provision is made for entering the sample size tables 
with desired power values of .25, .50, .60, 2/3, .70 (.05) .95, .99. See the dis-
cussion in Section 2.4.1 on the selection of these values and considerations 
affecting choice in a given investigation. The suggestion of desired power -

136 4 DIFFERENCES BETWEEN CORRELATION COEFFICIENTS 
.80 to serve as a convention, in the absence of other bases for choice, is reiter
ated here. 
Summarizing the Case 0 procedure, the investigator finds (a) the table 
for the significance criterion (a) he is using, and looks for (b) the difference in 
z-transformed r's( q) along the horizontal stub and (c) the desired power along 
the vertical stub. He then finds n, the necessary size of each sample to detect 
q at the a significance criterion with the desired power. 
Illustrative Examples 
4.5 Reconsider example 4.1, where a research study in personality simi
larity between spouses as a factor in the quality of marital relationships is 
described. In its initial formulation, a medium difference in correlation, i.e., 
ES = q = .30 was posited, and the significance criterion of a2 = .05 was to be 
used. If power of .80 is desired, what is the sample size necessary? The speci
fications thus are 
a2 = .05, q=.30, power= .80. 
In Table 4.4.1 for a2 = .05, column q = .30, and row power = .80, 
n = 177. The investigator will thus need samples of good and poor marital 
pairs with 177 couples in each in order to detect a q = .30 difference in 
z-transformed correlations at the a2 = .05 level. If she reconsiders her speci
fications and is content to posit q = .50 instead, the sample size required in 
each group is 66. 
4.6 In example 4.2, a study testing for a higher correlation of a given pair 
of variables in paranoid than in catatonic schizophrenics was described. The 
significance criterion is 8 1 = .01. Assume that the psychiatrist is content with 
power of .75 and poses the question: How many cases are required, assuming 
successively that q = .10, .30, and .50? 
.10 
q=.30, 
.50 
power= .75. 
In the section of Table 4.4.1 for a 1 = .01 and row power= .75, the values 
in columns q = .10, .30, .50 are found to be 1804, 203, and 75, respectively. 
She may then decide that she is content to try to detect a medium effect and 
plan to collect samples of 203 cases of each schizophrenic type. Alternative
ly, she may reconsider her significance criterion. If she sets it at 8 1 = .05, she 
finds from Table 4.4.1 (specifications otherwise the same) n's of 1079, 123, 
and 46 for the three q levels; if she sets it at a 1 = .10, she finds in the next 
section of the table 768, 88, and 34. Her explorations in sample size require
ments can be summarized in tabular form:

4.4 SAMPLE SIZE TABLES 137 
n FOR DESIRED PoWER = .75 
q 
.10 .30 .50 
Significance .01 1804 203 75 
level a, .05 1079 123 46 
.10 768 88 34 
Depending on her resources for data gathering and the theory being test
ed, she can make a choice among these possibilities, or investigate others 
(non-directional a, q of .20, .40). 
4.4.2 CASE I: n 1 =I= n2 • One does not ordinarily plan to use samples of 
unequal size (since equal sample sizes are optimal), but Case I can occur in 
planning when a value ofr. is already available from a given sample or one 
sample's size is necessarily fixed by circumstances, so that the researcher's 
freedom in setting sample size is restricted to only one of the two samples. 
With one sample size fixed at nF, this value will generally differ from that of 
the other sample, whose size is at the researcher's disposal (nu). As in Case 0, 
given a, q, and desired power, Table 4.4.1 gives values for n. To find nu, 
substitute the fixed sample size (nF) and then read from the table in 
(4.4.2) 
(See Section 2.4.2 when denominator is zero or negative.) 
Illustrative Example 
4.7 Return to consider again the situation described in example 4.3. The 
issue is whether a new procedure (P2) has a significantly different (a2 = .05) 
parallel form correlation from that of an older procedure (P 1). The ES to be 
detected is q = .40, and a sample is already available to estimate the correla
tion of P 1, with nF = 260. Assuming that he desires power of. 90, what sample 
size nu does he require for the test? 
If he were unconstrained in the choice ofn for both samples, i.e., if Case 0 
conditions prevailed, his specifications would simply be 
a2 = .05, q=.40, power= .90. 
In the section of Table 4.4.1 for a 2 = .05, with column q = .40 and row 
power= .90, one finds that samples of 134 cases each would be required. But 
in this instance, he already has one sample whose size is fixed at nF = 260.

138 4 DIFFERENCES BETWEEN CORRELATION COEFFICIENTS 
Thus, the other sample need only contain (substituting nF = 260 and n = 134 
in formula (4.4.2)) 
260(134 + 3)- 6(134) 
nu = 2(260)- 134-3 = 91 cases. 
Thus, the availability of a sample of nF = 260 cases makes it possible for 
him to satisfy his specifications (attain power of .90 to detect q = .40 at a2 = 
.05) with a sample for the new procedure of91 cases. 
4.4.3 CASE 2: ONE SAMPLE OF n OBSERVATIONS TO TEST r =c. In using 
the n tables for the one-sample test, the only departure from Case 0 is that 
which was discussed in connection with the power tables for Case 2, the proper 
value of q to be sought in the table (see Section 4.3.3 for details). Briefly, if 
one is testing with a single sample the null hypothesis that the population r 
has some specified value, i.e., H 0 : r = c, and scales his ES in the usual way, 
as a difference betweenz-transformed values ofr 1 and c, namelyq 2' = z 1 - z., 
then value is determined forq = q2' v2. If the resultantq is not tabled (a likely 
occurrence), he takes recourse to the procedure described in connection with 
formula (4.4.1). 
Illustrative Example 
4.8 We return to example 4.4, where a social psychologist, engaged in an 
attitude-scale revision effort, plans a test at a 1 = .05 of H 0 : r ~ .60 against 
the alternate H 1 : r 1 = . 76. Instead of assuming a sample size and determining 
the resulting power, as was done in problem 4.4, let us here assume that he 
seeks the sample size necessary for power to be .95. Note that this is an in
stance in which the investigator wishes the two kinds of errors to be equal, 
i.e., Type I = .05, Type II = b = 1.- .95 = .05. 
As before, for r's of .60 and . 76, the difference in z units (Table 4.2.1) is 
.30, which is q 2'. To use the table we require q = .30 v2 = .4243, as in prob
lem 4.4. Thus, the specifications are 
a 1 = .05, q = .4243, power= .95. 
Since q = .4243 is not tabled, we follow the procedure described in Section 
4.4.1. In the part of Table 4.4.1 for a 1 = .05, row power= .95, and column 
q = .10, find n. 10 , = 2167. Then substitute n. 10 = 2167 and q = .4243 in 
formula (4.4.1) for the required n: 
2167-3 
n = 100 (.4243)2 + 3 = 123. 
Thus ifr = .76, a one-sample test ofH 0 : r = .60 performed at thea 1 = .05 
level will have .95 probability of a significant result if the sample n is 123.

4.5 THE USE OF THE TABLES FOR SIGNIFICANCE TESTING 139 
4.5 THE USE OF THE TABLES FOR SIGNIFICANCE TESTING 
4.5.1. GENERAL INTRODUCTION. Provision has been made in the power 
tables to facilitate significance testing. Power analysis is largely concerned 
with the planning of experiments and thus with the alternate-hypothetical 
ES. Once the experiment is performed, attention turns to the assessment of 
the null hypothesis in the light of the sample data. 
We accordingly redefine our ES index, q, so that its elements are sample 
statistics, rather than population values, and call it q,. For cases 0 and I, 
where the r's of two independent samples are being compared, the sample r. 
values are transformed into sample Fisher z. values, and 
(4.5.1) (directional) 
(nondirectional). 
Thus, q, is simply the difference in sample z values. It is related to the 
unit normal curve deviate (or "critical ratio") x, by4 
(4.5.2) J n 1 +n2 -6 
q.= X ' (n 1 - 3)(n 2 - 3) 
(4.5.3) _ J(n 1 - 3)(n 2 - 3) X- q, . 
nl + n2- 6 
The relationships are stated here for the more general situation where 
the sample n's need not be equal. They simplify for the Case 0, equal n 
condition (see below). 
The value of q, necessary for significance is called q., i.e., the criterion 
value of q •. The second column of the power Tables 4.3, headed q., carries 
these values as a function ofn. Using these values, the investigator need not 
compute the normal curve deviate x. He simply finds the z transformations 
of his sample r,'s in Table 4.2.2, then finds their difference, q., and compares 
it with the tabled q. value for his sample size. If the obtained q. value equals 
or exceeds q. , his obtained difference is significant at the a value for that 
table; otherwise, it is not. 
4.5.2 SIGNIFICANCE TESTING IN CASE 0, n 1 =n2 =n. In Case 0, where 
n 1 = n 2 = n, the relationships between q. and the normal deviate x are simpli
fied: 
(4.5.4) 
(4.5.5) 
q.= xJ 2 ' n-3 
J-
n-3 
X= qs -2-. 
4 The unit normal curve deviate is frequently represented by the symbol z. We use x 
here to avoid confusion.

140 4 DIFFERENCES BETWEEN CORRELATION COEFFICIENTS 
[Formula (4.5.4) was used in the computation of the qc values of the 
power tables, x being the normal curve deviate for the a criterion.] 
The Case 0 use of the qc values is quite straightforward: The investigator 
looks up the Z5 values for the two r;s in Table 4.2.2, finds their difference, q. 
[formula (4.5.1 )], and uses the appropriate power table depending on a, in 
the row for his n( = n 1 = n 2 ), checking whether his q. value equals or exceeds 
the tabulated qc value. 
Illustrative Example 
4.9 Consider the conditions of example 4.1, where a marriage counselor 
is studying the difference in husband-wife correlation on a series of person
ality variables between 60 marriages ratedi as harmonious (Group I )1 and 
60 having marital difficulties (Group 2). The significance criterion is a2 = .05. 
When the data are analyzed, it is found for a specific variable A that r, 1 is 
.42 and r52 is .16. She looks up the z transformation of these rs's and finds Z5 , 
= .448 and Z52 = .161. Thus, q5 = .448 - .161 = .287. Her specifications, 
thus are 
a2 = .05, n=60, q. = .287. 
In Table 4.3.5 (for a2 = .05) for row n = 60, she finds under qc the value 
.367. Since her q. is smaller than qc, her observed difference is not significant 
ata2 = .05. [From formula (4.5.5), x = .287 V{60- 3)/2= 1.53.] 
Assume now that for another variable B, she finds r5 , = .35, r52 = - .14. 
Transformed by means of Table 4.2.2, these r values yield, respectively, 
z, 1 = .365, z,2 =- .141. By formula (4.5.1) for nondirectional tests, 
q. = 1.365- (- .141)1 = 1.5061 = .506. 
The specifications remain the same as for variable A, except that 
now q, = .506. Since this exceeds the qc = .367, the difference in correla
tion for variable 8 is significant at a 2 = .05. [From formula (4.5.5), x = .506 
v'(60- 3)/2 = 2.70.] 
Consider now the results for a third variable, C. Assume she finds r5 , = 
_ 20 r = - .06. Transformed, these r values yield, respectively, z, = 
• ' '2 I 
- .203, z,2 = - .060. By formula (4.5.1) for nondirectional tests, 
q. = 1-.203- (- .060)1 = 1- .1431 = .143, 
which is less than qc = .367 and hence not significant at a 2 = .05. [From formu
la (4.5.5), x = .143 v'(60- 3)/2 = .76.]

4.5 THE USE OF THE TABLES FOR SIGNIFICANCE TESTING 141 
4.10 Example 4.2 described a study in clinical psychiatry which 
depended on comparing at the a 1 = .01 level correlations of two variables 
between (a) paranoid and (b) catatonic schizophrenics, r. 1 being predicted 
the larger. When samples ofn = 180 are analyzed, it is found that r. 1 = .60, 
r.2 = .36. When transformed, these yield z. 1 = .693 and z.2 = .377. Thus 
q. = .693 - .377 = .316. The specifications are 
a1 = .01, n = 180, q. = .316. 
Table 4.3.1 (for a 1 = .01) for row n = 180 and column q., yields the 
value .247. Since q. (.316) exceeds the criterion value (.247), it can be con
cluded at a 1 = .01 that the relationship is significantly larger for the para
noids. [If desired, x can be found from formula (4.5.5) to be .316V(l80-=-3)12 
= 2.97.] Note that if the r;s for paranoids and catatonics were reversed, 
i.e., if the sample results were contrary to the predicted direction, no q 
values need be determined-the difference, being contrary to the predicted 
direction in a directional test, is nonsignificant whatever its magnitude. 
To make another point, we assume instead that r. 1, r.2 turn out to be 
+.15, -.14sothatz. 1,z, 2 are.l51, -.141,andq.=.l51-(-.141)=.292. 
Now, since q. = .292 is greater than q. = .247, the difference between r,'s 
is significant, i.e., we conclude that r 1 is (algebraically) greater than r 2 • 
Note that this is true despite the fact that neither is significantly different 
(at the same a 1 = .01 level) from zero. (In Chapter 3, Table 3.3.1, r. for 
n = 180 is .173, which neither value exceeds.) Thus, two-sample values 
departing in opposite directions from zero may be significantly different 
from each other while neither is significantly different from zero. There is 
no contradiction if nonsignificance is properly interpreted as the data not 
warranting the rejection of the null hypothesis. Thus, the results of each 
sample do not warrant the conclusion that its population r is not zero, but, 
together, they do warrant the conclusion that the population r's differ 
(subject, of course, to the Type I error). 
4.5.3. SIGNIFICANCE TESTING IN CASE I, n 1 =I= n2 . The fact of inequality 
of sample sizes in significance testing using the tabled q. values requires 
only finding the harmonic mean of the (n- 3)'s, n', as described in Section 
4.3.2 [formula (4.3.1)]: 
n' = 2(n 1 - 3)(n2 - 3) + 3. 
n 1 +n 2 -6 
In using Tables 4.3, values ofn' are substituted for n. Otherwise, exactly 
the same procedure is followed as in Case 0. 
If the normal curve deviate value x is desired, it is found using formula 
(4.5.3), or, if n' has been found, it is computationally simpler to substitute 
n' for n in formula (4.5.5).

142 4 DIFFERENCES BETWEEN CORRELATION COEFFICIENTS 
Illustrative Example 
4.11 Example 4.3 describes an investigation in psycholinguistics designed 
to improve the reliability (parallel forms correlation) of a speech disruption 
measure. The statistical test takes the form of comparing the r5's for the 
new (P 1) and old (P2) procedure at the a 2 = .05 significance level. Assume he 
finds r. 1 = .89 for n 1 =51 and r.2 = .79 for n2 = 260. The transformed values 
are found to be Z51 = 1.422 and Z52 = 1.071, so that 
q = 11.422- 1.0711 = 1.3511 = .351. 
To use the table, find n' from formula (4.3.1): 
n' = 2(51 - 3)(260- 3) + 3 = 84 
51+ 260-6 
(as before in example 4.3). 
The specifications for significance testing of the sample difference are: 
a 1 =.05, n' =84, q. = .351. 
Table 4.3.5 for a 2 = .05, row n = 84, and column qc, yields .308. Since 
q, exceeds qc, the difference in sample correlations is significant. (If desired, 
x may be found from formula (4.5.5) as .351 V(S4 --3)}2= 2.23.) 
Note that in planning (example 4.3), an ES of q = .40 was posited. Des
pite the fact that the observed difference q, = .351 fell short of this, it was 
nevertheless significant. As has been noted previously, this can only occur 
when, for the planning specifications, power exceeds .50. (In this example, 
it was .72.) 
4.5.4 SIGNIFICANCE TESTING IN CASE 2: ONE SAMPLE, H 0 : r =c. When 
the null hypothesis takes the form: The r of a population of paired values 
from which a sample of n observations has been randomly drawn equals c, 
an adjustment must be made of the tabled q. value. Since the tables were 
constructed for Case 0 conditions (two samples of equal size), they are 
designed to allow for sampling error variance of two z;s, while in Case 2 
there is only one. To find the proper criterion for one-sample tests of 
r = c, one finds 
(4.5.6) q; =q. v! = .1o1q •• 
where q. is the tabulated value for n. 
As for the observed q. value for Case 2, we follow the principle expressed

4.5 THE USE OF THE TABLES FOR SIGNIFICANCE TESTING 143 
in (4.5.1 ), and simply define q; as we defined q 2' [formula (4.3.2)], merely 
substituting the sample value ofz. for the population parameter z 1 : 
(4.5.7) 
= lz. -z.l 
(directional) 
(nondirectional) 
The prime is used to denote that a one-sample test is involved. The 
relationships between q.' and the normal deviate x for this case are now 
(4.5.8) , J J qs =X --' 
n-3 
(4.5.9) x = q.'v'n- 3. 
Formula (4.5.9) can be used if the exact value of the normal deviate 
("critical ratio") is desired, e.g., for reporting results for publication. 
Illustrative Example 
4.12 In example 4.4, which was concerned with an attempt to improve 
the reliability of an attitude scale, a test of H0 : r ~ .60 at a 1 = .05 (i.e., 
predicting r > .60) with a sample of n = 50 was described. When the data 
are collected, the social psychologist finds r. = .72. Can he safely conclude 
that the new scale has a population reliability coefficient (alternate form 
correlation) greater than .60? He converts these two values of r5 to z., 
and finds their difference: 
q; = .908- .693 = .215. 
This is the sample ES. His specifications, then, are 
a 1 = .05, n=50, q; = .215. 
In Table 4.3.2 (for a 1 = .05) with row n = 50, he finds in column q., 
.339. This would be the criterion for a two-sample test. For this one-sample 
case, he goes on to find [formula (4.5.6)] q.' = .339v'f = (.707){.339) = .240. 
This is the relevant criterion value, and since q.' = .215 is less than q.' = .240, 
he cannot conclude at a 1 = .05 that the population reliability of the new pro
cedure exceeds .60. 
If he wishes to determine the exact normal curve deviate value x which 
would result from the test, he finds [formula (4.5.9)] x = .215v'50- 3 = .147.