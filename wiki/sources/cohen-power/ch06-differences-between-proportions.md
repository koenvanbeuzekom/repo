---
source: "Statistical Power Analysis for the Behavioral Sciences"
author: "Jacob Cohen"
chapter: 6
title: "Differences between Proportions"
tags: [cohen, power-analysis, statistics]
---

# Chapter 6: Differences between Proportions

CHAPTER 6 
Differences between Proportions 
6.1 INTRODUCTION AND USE 
This chapter is concerned with the testing of hypotheses concerning 
differences between independent population proportions (P). Chapter 5 
was devoted to a frequently occurring related issue, namely, the difference 
between a population proportion and .50. In the present chapter, other cases 
are considered: the difference between two independent population P's when 
a random sample is available from each, and the difference between a popula
tion P and any specified hypothetical value. 
A proportion is a special case of an arithmetic mean, one in which the 
measurement scale has only two possible values, zero for the absence of a 
characteristic and one for its presence. Thus, one can describe a population 
as having a proportion of males of .62, or, with equal validity (if not equal 
stylistic grace), as having a mean "male-ness" of .62, the same value neces
sarily coming about when one scores each male I, each non male 0, and finds 
the mean. It follows, then, that the same kinds of inferential issues arise 
for this special kind of mean as arise for means in general. 
When one considers a difference between independent population pro
portions it becomes apparent that one can just as well think of the issue in 
terms of a relationship between two variables. Thus, if the P of Republicans 
in a given population above a certain income level is .30 and the P of Demo
crats above that level is .20, it is a matter of convenience or habit of thought 
whether this is viewed as a difference between Republicans and Democrats 
in income or as a relationship between political affiliation and income. 
It is apparent, then, that differences between proportions (as, indeed, be
tween means) can be viewed in correlational terms. 
179

180 6 DIFFERENCES BETWEEN PROPORTIONS 
It is possible to approach the testing of hypotheses about proportions 
by different statistical techniques, including the classical normal curve 
test using a "critical ratio" applied directly to the proportions (Edwards, 
1972, pp. 42-44; Guilford&Fruchter, 1978, pp. 159-161; Blalock, 1972, pp. 
228-232), by a chi-square contingency test (see Chapter 7 and references), by 
a special case of the hypergeometric probability distribution ("Fisher's Exact 
Method'') for 2 x 2 tables (Hays, 1981, pp. 552-554; Owen, 1962, pp. 
479-496), or by means of a normal curve test applied to the arcsine transfor
mation of the proportions. Despite its unfamiliarity, it is the last of these al
ternatives that provides the basis for the approach of this chapter because of 
certain advantages it has, particularly from the viewpoint of power analysis. 
However, the results from using any of these procedures will be the same to a 
close approximation, particularly when samples are not small (Cohen, 1970). 
The types of tests on proportions which the methods of this chapter 
facilitate are organized into cases, according to the specific hypothesis and 
sample(s) employed: 
Case 0. P. values from equal size samples to test P1 = P2 . 
Case I. The same hypothesis, but n1 =F n2 • 
Case 2. One sample drawn from a population to test P =c. 
6.2 THE ARCSINE TRANSFORMATION AND THE EFFECT SIZE INDEX: h 
P. shares with the product moment r. the difficulty that the standard 
deviation of the sampling distributions depend upon their population para
meters, which are unknown. A consequence of this is that the delectability 
of a difference in magnitude between either population P's or r's is not a 
simple function of the difference. This problem and its resolution for differ
ences in r's was discussed in Section 4.2 (q.v.). The same problem with P's 
has a similar resolution. 
If we were to define j = P 1 - P 2 , and try to use j as our ES, we would 
soon discover that the delectability of some given value of j, under given 
fixed conditions of a and n, would not be constant, but would vary depend
ing upon where along the scale of P between zero and one the value j occurred. 
Concretely, when 
1. P1 = .65 and P2 = .45, j = .65-.45 = .20; and when 
2. P1 = .25 and P2 = .05, j = .25- .05 = .20 also. 
But for these two equal differences of j = .20, given a2 = .05 and n = 46 (for

6.2 THE ARCSINE TRANSFORMATION AND THE EFFECT SIZE INDEX: h 181 
Table 6.2.1 
P 1 values as a function of P 2 and h = 1/11 - 1/12 
h.+ - + 1 2 
'2 .10 .20 .30 .40 .so .60 .70 .so .90 1.00 1.10 1.20 
.os 07 10 13 17 21 25 30 34 39 44 49 54 
.10 13 17 21 25 29 3'+ 39 44 49 54 59 63 
.15 19 23 27 32 36 '+1 46 51 56 61 66 71 
.20 24 29 33 38 43 48 53 58 63 67 72 76 
.25 29 34 39 44 49 54 59 64 68 73 77 81 
.30 35 ItO 44 lt9 54 59 64 69 73 78 82 85 
.35 40 45 50 55 60 65 69 74 78 82 86 89 
.40 45 so 55 60 65 69 74 78 82 86 89 92 
.45 50 55 60 65 69 74 78 82 86 89 92 95 
.so 55 60 65 69 74 78 82 86 89 92 95 97 
.ss 60 65 69 74 78 82 86 89 92 95 97 98 
.60 65 70 74 78 82 86 89 92 95 97 98 99 
.65 70 7lt 78 82 86 89 92 95 97 98 99 * .70 74 79 83 86 90 92 95 97 98 99 * 
.75 79 83 87 90 93 95 97 98 99 * .so 84 87 91 93 96 97 99 * * .85 88 91 94 96 98 99 * .90 93 95 97 99 * * .95 97 98 99 * 
* Values below thfs pofnt •~e g~eate~ than .995. 
example), the power to detect the first difference (.65- .45) is .48, while 
the power for the second (.25 - .05) is .82. Thus, P does not provide a 
scale of equal units of detectability, hence the difference between P's is not 
an appropriate ES index. 
As was the case with r, a nonlinear transformation of P provides a solution 
to the problem. When P's are transformed by the relationship. 1 
(6.2.1) ~ = 2 arcsin VP, 
equal differences between ~·s are equally detectable. Thus, we define as the 
ES index for a difference in proportions 
(6.2".2) h =~1 -~2 (directional) 
= 1~1- ~21 (nondirectional). 
1 The use of the symbol ~ for the arcsin transformation should not be confused with 
its use elsewhere in this book to represent the fourfold point product-moment correlation 
coefficient.

182 6 DIFFERENCES BETWEEN PROPORTIONS 
Thus, unlike P 1 - P 2 , 4> 1 - 4>2 = h gives values whose delectability does 
not depend on whether the 4>'s (and hence the P's) fall around the middle or 
on one side of their possible range. The power and sample size tables in this 
chapter provide values for h = .10 (.10) 1.20. 
Tables 6.2.1 and 6.2.2 provide the necessary conversion of P 1 - P 2 to 
4>1 - 4>2 = h values. Table 6.2.1 gives h values as a function of P 1 - P 2 ; 
Table 6.2.2 is a P to 4> transformation table. 
Table 6.2.1 is likely to be more convenient for use in power analysis, 
and when the tabled h values are sufficient. It provides direct conversion 
of P 1 - P 2 to 4> 1 - 4>2 = h values for tabled h. Taking P 1 > P 2 , locate at 
the left P 2 , the smaller P, and read horizontally to P 1, the larger. When 
P 1 is found, determine the heading of the column which is h, the difference 
between the arcsine transformations of the P's, that is, 4> 1 - 4>2 • For example, 
with P's of .35 ( = P 2 ) and .50 ( = P 1), the table provides the difference 
h between their respective 4> values, as follows: Find in the first column 
P 2 = .35 and read across to P 1 = .50; then read up to the head of that column, 
where you find h = .30. 
Since one cannot have both convenient multiples of .10 for h and simul
taneously convenient multi pies of .05 for both P 1 and P 2 , the use of 
Table 6.2.1 may require interpolation in h. Thus, for P 2 = .25 and P 1 = .50, 
values in the row for P 2 = .25 indicate that h = .50 for P 1 = .49 and 
h = .60 for P 1 = .54. Linear interpolation gives the approximate value of 
h=.52. 
Alternatively, for exact values ofh, P1 =.50 and P2 = .25 may be located 
in Table 6.2.2 and their respective</> values found: </> 1 = 1.571, </>2 = 1.047. 
Then, h = 1.571 - 1.047 = .524. Note that with the resulting nontabled 
h value, interpolation would be required in order to use it in the power tables 
(but not for sample size determination 2 ). 
Table 6.2.2 will also be useful for finding h. when the power tables are 
used for significance testing, as described in Section 6.5. 
In practice, the need to use non tabled values of h in power and sample 
size determination will not arise frequently. This is because one rarely has 
so highly specified an alternate hypothesis in terms of P 1 and P 2 that one 
must find power or sample size for a value of h which is not tabled. A looser 
specification of the P 1 - P 2 difference permits the use of the nearest tabled 
value of h in Table 6.2.1 and the later tables in this chapter. Indeed, the 
even looser procedure of defining h as "small," "medium," or "large," 
with the operational definitions proposed below, will suffice for most pur
poses. 
2 As will be seen below, determining n from the sample size Table (4.4.1) requires no 
interpolation. For nontabled values of h, formula (6.4.1) is used.

6.2 THE ARCSINE TRANSFORMATION AND THE EFFECT SIZE INDEX; h 183 
Table6.2.2 
Transformations of Proportion (P) to q,•• 
p 1/J p 1/J p 1/J p 1/J 
.00 .ooo• .25 1.047 .50 1.571 .75 2.094 
.01 .200 .26 1.070 .51 1.591 .76 2.118 
.02 .284 .27 1.093 .52 1.611 .77 2.141 
.03 .348 .28 1.115 .53 1.631 .78 2.165 
.04 .403 .29 1.137 .54 1.651 .79 2.190 
.05 .451 .30 1.159 .55 1.671 .80 2.214 
.06 .495 .31 1.181 .56 1.691 .81 2.240 
.07 .536 .32 1.203 .57 1.711 .82 2.265 
.08 .574 .33 1.224 .58 1.731 .83 2.292 
.09 .609 .34 1.245 .59 1.752 .84 2.319 
.10 .644 .35 1.266 .60 p72 .85 2.346 
.11 .676 .36 1.287 .61 1.793 .86 2.375 
.12 .707 .37 1.308 .62 1.813 .87 2.404 
.13 .738 .38 1.328 .63 1.834 .88 2.434 
.14 .767 .39 1.349 .64 1.855 .89 2.465 
.15 .795 .40 1.369 .65 1.875 .90 2.498 
.16 .823 .41 1.390 .66 1.897 .91 2.532 
.17 .850 .42 1.410 .67 1.918 .92 2.568 
.18 .876 .43 1.430 .68 1.939 .93 2.606 
.19 .902 .44 1.451 .69 1.961 :94 2.647 
.20 .927 .45 1.471 .70 1.982 .95 2.691 
.21 .952 .46 1.491 .71 2.004 .96 2.739 
.22 .976 .47 1.511 .72 2.026 .97 2.793 
.23 1.000 .48 1.531 .73 2.049 .98 2.858 
.24 1.024 .49 1.551 .74 2.071 .99 2.941 
1.00 3.142* 
*For observed P. "'0, 1/Jo "'2 arcsin 1/4n; 
for observed~"' 1, I/J1 "'3.142- 1/Jo (Owen, 1962, p. 293). 
"*This table is abridged from Table 9.9 in Owen, D. B .. Handbook of Statistical 
Tables. Reading, Mass.: Addison-Wesley, 1962. Reproduced with the permission of the 
publisher. (Courtesy of the U.S. Atomic Energy Commission.)

184 6 DIFFERENCES BETWEEN PROPORTIONS 
6.2.1 "SMALL," "MEDIUM," AND "LARGE" DIFFERENCES BETWEEN 
PROPORTIONS. To provide the investigator with a frame of reference for 
the appraisal of differences between proportions, we define the adjectives 
"small," "medium," and "large" in terms of specific values of h at these 
levels to serve as conventions, as has been done with each type of statistical 
test discussed in this handbook. As before, the reader is counseled to avoid 
the use of these conventions, if he can, in favor of exact values provided 
by theory or experience in the specific area in which he is working. 
As noted above, in working with h, we use an index of ES which provides 
units which are equal in detectability, rather than equal in units of raw 
differences in proportion (i.e., j = P 1 - P 2 ). This means that for any given 
value ofh, the value of j varies depending on whether j occurs symmetrically 
about .50 as a midpoint between P 1 and P 2 , where it is at its largest, or 
toward either tail (P2 near zero or P1 near one), where it is at its smallest. 
If we restrict ourselves to the part of the P scale between .05 and .95, the 
range of j is tolerably small. Thus, we do not have to pay a large price in 
consistency of interpretation of h in terms of P 1 - P 2 = j for the convenience 
of using an equal power unit. In the description of each conventional 
level of ES which follows, the range of j values for each value of h will be 
described. 
SMALL EFFECT SIZE: h = .20. A small difference between proportions 
is defined as a difference between their arcsine transformation values of .20. 
The following pairs of P's illustrate this amount of difference: .05, .10; .20, 
.29; .40, .50; .60, .70; .80, .87; .90, .95 (Table 6.2.1). The (P 1, P2) pairs 
yielding any value of h are symmetric about P =.50 (where q, = 1.571); 
also, j is largest when P 1 and P 2 are symmetrical about .50. Thus, for h = .20, 
j reaches its maximum of .100 when the Ps are .45 and .55. The minimum 
value of j is not useful, since it approaches zero as P 1 approaches one or 
P 2 approaches zero. If we stay within a P range .05-.95, the minimum 
value of j is .052. Summarizing then, a small difference between proportions, 
h = .20, means a raw difference j which varies from .05 near either extreme 
to .10 around the middle of the P scale. As can be seen from the values of 
P given above, and from Table 6.2.2, between .20 and .80, j equals .09 or 
.10 when h = .20. 
As has already been noted, a difference between populations 1 and 2 in 
the proportions having attribute X can alternatively be viewed as a relation
ship between population membership (I versus 2) and having-not having 
X. This relationship can be indexed by the product-moment correlation 
coefficient r, which, when applied to dichotomous variables, is frequently 
called the phi or four-fold point correlation coefficient. When the two 
populations are equally numerous, the value of this r implied by h = .20 
varies narrowly from .095 {for P's of .05-.10 or .90-.95) to .100 {for P's of

6.3 POWER TABLES 185 
.45-.55).3 This is quite consistent with the definition of a small r given in 
Section 3.2. 
In summary, a small difference in proportions is a difference of about .10 
(down to .05 near the extremes) and is equivalent to an r of about .10. 
MEDIUM EFFECT SIZE: h = .50. With h =.50 taken to define a medium 
ES, we find (from Table 6.2.1) the following pairs of P's illustrating this 
amount of difference: .05, .21; .20, .43; .40, .65; .60, .82; .80, .96. The 
difference j reaches its maximum of .248 for P values of .376 and .624. Within 
a restricted .05-.95 scale for P, the minimum value of j is .160 (P's of .050 
and .210 or .790 and .950). Over a broad range of midscale values, say between 
.20 and .80, a medium difference between proportions is a j of .23 to .25. 
Expressed in terms of r, this is equivalent to a value of .238 to .248. 
This is lower than our operational definition of a medium ES for r in general, 
which was .30, but quite consistent with the more relevant point biserial r 
or"'' (see Sections 3.2, 8.2). 
Thus, a medium difference in proportions is a raw difference of about 
.20 to .25 over most of the scale and is equivalent to an r between population 
and attribute of about .25. 
LARGE EFFECT SIZE: h = .80. A large difference in proportions is oper
ationally defined as one which yields h = ~ 1 - ~ 2 = .80. Pairs of P's 
illustrative of this degree of difference are: .05, .34; .20, .58; .40, .78; .60, 
.92; .80, .996. The maximum difference is .390 and occurs for P's of .305 
and .695. For P's between .05 and .95, the smallest difference is .293 (for 
P's of .050 and .343 or .657 and .950). Over a wide range of midscale 
values (P's between .12 and .88), a large difference between proportions is 
.35 to .39. 
Again, when this difference in proportions is translated into a fourfold 
product moment r, the value ranges between .37 and .39. Note, again, that 
this value is smaller than the ES for a large r defined in Section 3.2, which 
was .50. 
Thus, a large ES in differences between proportions is defined as being 
about .35 to .39, and implying an r between population membership and 
presence-absence of the attribute of about .37-.39. 
For a further consideration of the interpretation of the difference be
tween proportions 0) as a measure of effect size, see Section 11.1 "Effect 
Size" in Chapter 11 and Rosenthal and Rubin (1982). 
6.3 POWER TABLES 
When the significance criterion, ES, and sample size are specified, the 
tables in this section can be used to determine power values. Thus, they 
will receive their major use after a research is performed, or at least after 
3 The equality of the maximum j for a given value of h with the r for this maximum 
(both .100 here) is no accident. For any value of h, this equality holds. When two pro
portions are symmetrical about .SO, their difference equals the fourfold point r.

186 6 DIFFERENCES BETWEEN PROPORTIONS 
Table 6.3.1 
Power of Normal Curve Test of P1 = P, 
via Arcsine Transformation at a1 = .01 
h 
n he .to .zo .38 .40 .so .60 .70 .eo .90 1.00 1.10 1.20 
10 1.040 02 03 OS 08 11 16 22 30 38 46 55 64 
11 .992 02 03 05 08 12 18 25 33 41 51 60 69 
12 .950 02 03 06 09 14 20 27 36 45 55 64 73 
13 .912 02 03 06 10 15 21 29 39 49 59 68 77 
14 .879 02 04 06 10 16 23 32 42 52 63 72 80 
15 .849 02 04 07 11 17 25 34 45 56 66 75 83 
16 .823 02 04 07 12 18 26 36 47 59 69 78 86 
17 .798 02 04 07 12 19 28 39 50 62 72 81 88 
18 .775 02 04 08 13 20 30 41 53 65 75 83 90 
19 .755 02 04 08 14 22 32 43 56 67 77 86 91 
20 .736 02 OS 08 14 23 33 lt6 58 70 80 88 93 
21 .718 02 05 09 15 24 35 48 60 72 82 89 94 
22 .701 02 05 09 16 25 37 50 63 75 84 91 95 
23 .686 02 05 10 17 26 39 52 65 77 86 92 96 
Zit .672 02 05 10 17 28 40 Sit 67 79 87 93 97 
25 .658 02 OS 10 18 29 42 56 69 80 89 94 97 
26 .645 02 05 11 19 30 ..,. 58 71 82 90 95 98 
27 .633 03 06 11 20 31 45 60 73 84 91 96 98 
28 .622 Q3 06 11 20 32 47 62 75 85 92 96 98 
29 .611 03 06 12 21 3ft lt8 63 76 86 93 97 99 
30 .601 03 06 12 22 35 50 65 78 88 ,. 97 99 
31 .591 03 06 13 23 36 51 67 79 89 95 98 99 
32 .582 03 06 13 23 37 53 68 81 90 95 98 99 
33 .573 03 07 13 24 38 Sit 70 82 91 96 98 99 
3ft .564 03 07 14 25 40 56 71 83 92 96 99 * 
35 .556 03 07 ... 26 41 57 73 85 92 97 99 
36 .sits 03 07 15 26 ftZ 59 7ft 86 93 97 99 
37 .$Itt 03 07 15 27 43 60 75 87 94 98 99 
38 .53ft 03 07 15 28 ..,. 61 77 88 94 98 99 
39 .527 03 07 16 29 ft5 63 78 89 95 98 99 
Ito .szo 03 08 16 30 ft6 64 79 89 96 98 * ft2 .soB 03 08 17 31 ft9 66 81 91 96 99 ..,. .ft96 03 08 18 33 51 69 83 92 97 99 
lt6 .485 03 09 19 3ft 53 71 as 93 98 99 
ItS .lt7S 03 09 20 36 ss 73 86 ,. 98 99

6.3 POWER TABLES 187 
Table 6.3.1 (continued) 
h 
n he .10 .20 .30 .40 .so .60 .70 .so .90 1.00 1.10 1.20 
50 .465 03 09 20 37 57 75 88 95 99 * * * 52 .456 03 10 21 39 59 77 89 96 99 
54 ..... 8 olt 10 22 40 61 79 91 97 99 
56 ..... o olt 10 23 42 63 80 92 97 99 
58 .432 olt II 24 43 ~ 82 93 98 99 
60 .425 olt II 25 4S 66 83 93 98 * ~ 
·"" 
olt 12 26 47 69 86 95 99 
68 .399 olt 12 28 so 72 88 96 99 
72 .388 olt 13 30 53 75 90 97 99 
76 .3n olt 14 32 56 78 91 98 * 
80 .368 OS 14 33 s8 80 93 98 
a.. .359 OS 15 35 60 82 ~ 99 
88 .351 OS 16 37 63 84 95 99 
92 .343 OS 17 39 65 86 96 99 
96 .336 OS 17 40 67 87 97 99 
100 .329 OS 18 42 69 89 97 * 120 .300 06 22 so 78 91+ 99 140 .278 07 26 57 85 97 * 160 .260 08 30 ~ 89 98 
180 .245 08 33 70 93 99 
200 .233 09 37 75 95 * 250 .208 11 46 as 98 
300 .190 14 55 91 99 
350 .176 16 63 95 * 400 .165 18 69 97 450 .I 55 20 75 99 
500 .147 23 80 99 600 .134 28 87 * 700 .124 32 92 800 .116 37 95 900 .110 42 97 1000 .1 olt 46 98 
* Power values below thfs pofnt are greater than .995.

188 6 DIFFERENCES BETWEEN PROPORTIONS 
Table6.3.2 
Power of Normal Curve Test of P1 .. P2 
viaArcsineTransformation at a1 = .05 
h 
" 
h .10 c .20 .30 .40 .so .60 .70 .80 .90 1.00 1.10 1.20 
10 .736 08 12 17 23 30 38 47 56 ~ 72 79 as 
11 .701 08 12 17 24 32 41 so 59 68 76 83 88 
12 .672 08 12 Ia 25 )It It] 53 62 71 79 as 90 
13 .~s 08 13 19 27 36 ItS S6 6S 74 82 sa 92 
lit .622 08 13 20 28 37 lt8 sa 68 77 8lt 90 9lt 
IS .601 09 lit 21 29 39 50 61 71 79 86 91 95 
16 .S82 09 lit 21 30 ltl 52 63 73 82 88 93 96 
17 .5~ 09 lit 22 32 lt3 Sit 6S 75 8lt 90 9lt 97 
Ia .S4a 09 15 23 33 44 S6 68 77 as 91 95 97 
19 .s34 09 IS 24 ]It 46 sa 70 79 a7 92 96 98 
20 .szo 09 16 24 3S 47 60 72 al 89 9lt 97 98 
21 .508 09 16 2S 36 lt9 62 73 a] 90 9lt 97 99 
22 .496 09 16 26 38 51 ~ 75 8lt 91 95 98 99 
23 .lt8S 10 17 27 39 52 6S 77 a6 92 96 98 99 
24 .47S 10 17 27 40 53 67 78 a7 93 97 98 99 
2S .465 10 17 28 41 ss 68 ao 88 9lt 97 99 * 26 .4S6 10 Ia 29 42 56 70 al 89 95 98 99 
27 .448 10 18 29 It] sa 71 az 90 9S 98 99 
28 .440 10 18 30 44 59 73 8lt 91 96 98 99 
29 .lt32 10 19 31 ItS 60 7'+ 8S 92 96 98 99 
30 .lt25 10 19 31 lt6 61 7S 86 93 97 99 * 31 .418 II 20 32 lt7 63 76 87 93 97 99 
32 .411 II 20 33 ItS ~ 77 88 9lt 97 99 
33 .ltos II 20 33 lt9 6S 79 88 9S 98 99 
34 .399 11 21 ]It 50 66 80 89 95 98 99 
3S .393 11 21 35 51 67 81 90 96 98 99 
36 .388 11 21 35 52 68 82 91 96 99 * 37 .382 11 22 36 53 69 83 91 96 99 
38 .377 II 22 37 54 70 83 92 97 99 
39 .372 12 22 37 ss 71 84 93 97 99 
40 .368 12 23 38 S6 72 as 93 97 99 
42 .359 12 23 39 57 71t 87 9lt 98 99 
44 .351 12 21t 41 59 76 88 95 98 * 46 .343 12 25 lt2 61 77 89 96 99 
4a .336 13 2S 43 62 79 90 96 99

6.3 POWER TABLES 189 
Table 6.3.2 (continued} 
h 
n he • to .20 .30 .Ito .so .60 .70 .so .90 t.oo t.to 1.20 
so .329 13 26 .... 64 80 91 97 99 * * * * 52 .323 13 27 ItS 65 82 92 97 99 
Sit .317 13 27 lt7 67 83 93 98 99 
56 .311 13 28 ItS 68 Sit ,.. 98 * 58 .305 , .. 28 lt9 69 as ,.. 98 
60 .300 tit 29 so 71 86 95 99 
64 .291 tit 30 52 73 88 96 99 
68 • 282 , .. 32 Sit 75 90 97 99 
72 .271t IS 33 56 77 91 97 99 
76 .267 IS )It sa 79 92 98 * 
80 .260 16 35 60 81 ,.. 98 
Sit .2Sit 16 36 62 83 ,.. 99 
88 .21t8 16 38 63 Sit 95 99 
92 .21+3 17 39 65 86 96 99 
96 .237 17 Ito 67 87 97 99 
too .233 17 ,., 68 88 97 * 120 .212 19 1+6 75 93 99 
tltO • 197 21 51 81 96 99 
160 .I Sit 23 56 8s 97 * 180 • 173 21t 60 89 98 
200 .164 26 64 91 99 
250 .llt7 30 72 96 * 300 .131+ )It 79 98 
350 .12 .. 38 Sit 99 I+OO .116 I+ I 88 * It SO .110 .... 91 
500 • 1 Olt lt7 ,.. 
600 .095 53 97 
700 .088 59 98 
800 .082 64 99 
900 .078 68 * 1000 .071+ 72 
* Po.er values below thfs pofnt are greater than .995.

190 6 DIFFERENCES BETWEEN PROPORTIONS 
Tlble6.3.3 
Power of Normal Curve Test of P 1 "' P 2 
via Arcsine Transformation at a, = .10 
h 
n he .10 .20 .30 .Ito .so .60 .70 .80 .90 1.00 l.to t.20 
to .sn IS 20 27 3S .... 52 61 69 77 83 88 92 
11 .Sit7 IS 21 28 37 lt6 ss 6lt 72 80 86 90 9lt 
12 .sn IS 21 29 38 lt8 57 67 75 82 88 92 95 
t) .SOl IS 22 30 Ito so 60 69 7a Bit 90 9lt 96 
tit .lt&lt 15 23 )t Itt 52 62 72 80 86 91 9S 97 
IS ... 68 t6 2) 32 .. , 53 6lt 71t 82 88 93 96 98 
16 • ItS) 16 2lt 33 .... ss 66 76 Bit 90 9lt 97 98 
17 .ltltO ~~ 21t ,.. ItS 57 68 ~ as 9t 9S 97 99 
ta .lt27 16 25 3S lt7 59 70 79 a7 92 96 98 99 
t9 .lt16 17 25 36 Ita 60 7t 81 88 93 96 98 99 
20 .ltos 17 26 37 lt9 62 73 82 89 9lt 97 99 99 
2t .396 t7 26 38 St 63 75 8lt 90 9S 97 99 * 22 .386 t7 27 39 52 6S 76 as 9t 96 98 99 
23 .)7a 17 27 ItO 53 66 77 a6 92 96 98 99 
2ft .370 t7 28 Ito Sit 67 79 a7 93 97 99 99 
zs .362 18 za Itt ss 69 80 88 9lt 97 99 * 26 .3SS Ia 29 lt2 S6 70 8t 89 9S 98 99 
27 .31t9 ta 29 lt3 57 7t 82 90 9S 98 99 
28 .31t2 t8 30 .... 59 72 83 91 96 98 99 
29 .337 18 30 .... 60 73 8lt 92 96 98 99 
30 .33t t9 31 ItS 6t 71t as 92 97 99 * 3t .)26 19 31 .. , 62 75 86 93 97 99 
32 .)20 t9 32 lt7 62 75 87 9lt 97 99 
33 .316 19 32 lt7 63 77 88 9lt 98 99 , .. .311 t9 32 Ita 6lt 78 88 9S 98 99 
3S .)06 19 33 lt9 6S 79 89 9S 98 99 
36 .302 20 33 so 66 80 90 9S 98 99 
37 • 298 20 , .. so 67 81 90 96 98 * 38 • 29'+ 20 , .. Sl 68 82 91 96 99 
39 .290 20 3S 52 69 82 91 96 99 
ItO .287 20 3S 52 69 83 92 97 99 
lt2 .280 2t 36 Sit 7t 8lt 93 97 99 
.... .273 21 37 ss 72 86 9lt 98 99 
le6 .267 21 37 56 71t 87 ,.. 98 99 
lt8 .262 21 38 57 7S 88 9S 98 *

6.3 POWER TABLES 191 
Table 6.3.3 (continued} 
h 
" 
h c ,10 ,20 .30 .40 .so .60 .70 .so .90 1,00 1,10 1.20 
so .2S6 22 39 S9 76 89 96 
" * * * * * S2 .2S1 22 40 60 78 90 96 
" S4 .247 22 40 61 79 ,, 97 
" S6 .242 23 41 62 80 ,, 97 
" ss .238 23 42 63 81 92 97 
" 60 .234 23 43 64 82 93 98 
" 64 ,227 24 44 66 84 94 98 * 68 .220 24 4S 68 85 9S 
" 72 .214 25 47 70 87 96 99 
76 .208 25 48 71 88 96 99 
80 .203 26 49 73 89 97 99 
84 .198 26 51 75 91 97 * 88 .193 27 S2 76 91 98 
92 .189 27 53 77 92 98 
96 .18S 28 S4 79 93 99 
100 .181 28 ss 80 94 
" 120 .16S 31 61 as 97 * 140 .1S3 33 6S 89 98 
160 .143 3S 69 92 
" 180 .135 37 73 94 
" 200 .128 39 76 96 * 2SO ,11 s 44 83 98 
300 ,105 48 88 
" 350 ,097 52 91 * 400 .091 55 ,.. 
4SO .oe5 59 96 
500 .o81 62 97 
600 .074 67 
" 700 .069 72 
" 800 .064 76 * 900 ,060 80 
1000 ,OS7 83 
* Power values below thfs pofnt are greater than ,995.

192 6 DIFFERENCES BETWEEN PROPORTIONS 
Tlble6.3.4 
Power of Normal Curve Test of P1 = P2 
via Arcsine Transformation at a2 = .01 
h 
n h .10 .20 .]0 .Ito .so .60 .70 .eo .90 1.00 1.10 1.20 c 
10 1.1S2 01 02 03 OS 07 11 16 22 29 37 ItS Sit 
11 1.098 01 02 0] 05 o8 12 18 21t 32 lt1 so S9 
12 1.0S2 01 02 0] 06 09 13 19 27 ]6 ItS ss 6ft 
13 1.010 01 02 03 06 10 1S 21 ]0 39 .. ~ S9 69 
11t .973 01 02 Olt 06 11 16 23 32 lt2 Sl 6] 73 
1S .91to 01 02 Olt 07 11 18 26 3S lt6 S6 67 76 
16 .911 01 02 Olt 07 12 19 28 ]8 lt9 60 70 79 
17 .88ft 01 02 Olt o8 13 20 30 ItO S2 6] 71t 82 
18 .8S9 01 02 OS o8 11t 22 32 .. , ss 66 77 as 
19 .8]6 01 0] OS 09 1S 23 , .. ItS sa 69 79 87 
20 .81S 01 0] OS 09 16 2S ]6 ItS 61 72 82 89 
21 .79S 01 0] OS 10 17 26 ]8 S1 63 7S 8ft 91 
22 .777 01 03 06 11 18 28 Ito S3 66 77 86 92 
23 .760 01 03 06 11 19 29 lt2 ss 68 79 88 93 
2ft .7ltlt 01 03 06 12 20 31 .... sa 71 81 89 ,.. 
2S .728 01 03 06 12 21 32 lt6 60 73 83 91 9S 
26 .71 .. 02 03 07 13 22 3ft ItS 62 7S as 92 96 
27 .701 02 03 07 13 23 36 so 6ft 77 86 93 97 
28 .688 02 03 07 11t 2ft 37 52 66 79 88 ,.. 97 
29 .676 02 Olt 08 15 25 39 Sit 68 80 89 95 98 
]0 .66S 02 Olt 08 1S 26 Ito ss 70 82 90 9S 98 
31 .65ft 02 Olt 08 16 27 lt2 S7 72 83 91 96 98 
32 
·'" 
02 Olt o8 16 2a .. , S9 73 a5 92 97 99 
33 .6]1t 02 Olt 09 17 29 .... 61 7S a6 93 97 99 ,.. .62S 02 oft 09 18 30 lt6 62 77 87 ,.. 97 99 
3S .616 02 Olt 09 18 31 lt7 6ft 78 88 9S 98 99 
36 .607 02 Olt 10 19 32 lt9 6S 79 89 9S 98 99 
37 .s99 02 Oft 10 20 ]It so 67 81 90 96 98 * 38 .S91 02 oft 10 20 3S S2 68 82 91 96 99 
39 .s83 02 OS 11 21 ]6 S3 70 83 92 97 99 
ItO .S76 02 OS 11 22 37 Sit 71 8ft 93 97 99 
lt2 .S62 02 OS 11 23 39 S7 71t 86 ,.. 98 99 
.... .Sit9 02 OS 12 2lt lt1 S9 76 88 95 98 * lt6 .sn 02 OS 13 26 .. , 62 78 90 
" 
99 
lt8 .S26 02 06 1] 27 ItS 6ft 80 91 97 99

6.3 POWER TABLES 193 
Table 6.3.4 (continued) 
-------------·-·-
h 
n he ,10 ,20 .30 ,40 .so ,60 .70 .so .90 1,00 1,10 1.20 
------------
so .SIS 02 06 14 28 47 66 82 92 97 99 * * S2 .sos 02 06 IS 30 49 69 84 93 98 99 
S4 .496 02 06 IS 31 Sl 7l 86 94 98 * S6 .487 02 06 16 32 S3 73 87 9S 99 
S8 .478 02 07 17 34 ss 74 88 96 99 
60 .470 02 07 18 3S S6 76 90 96 99 64 .4ss 02 07 19 38 60 79 92 97 99 
68 .442 02 08 20 40 63 82 93 98 * 72 .429 02 08 22 43 66 8s 9S 99 
76 .418 03 09 23 46 69 87 96 99 
80 .407 03 09 2S 48 72 89 97 99 
84 .397 0) 10 26 Sl 7S 91 98 * 88 .388 03 II 28 53 77 92 98 
92 .380 03 II 29 ss 79 93 99 
96 .372 03 12 31 S8 81 94 99 
100 .364 03 12 33 60 83 9S 99 
120 .333 04 IS 40 70 90 98 * 140 .308 04 18 47 78 9S 99 160 .288 OS 22 S4 84 97 * 180 .272 OS 2S 61 89 98 
200 .2S8 06 28 66 92 99 250 .230 07 37 78 97 * 300 .210 09 45 86 99 
350 .195 II 53 92 * 400 .182 12 60 9S 450 .172 14 66 97 
500 .163 16 72 98 600 .149 20 81 * 700 .138 24 88 
Boo ,129 28 92 
900 .121 32 9S 1000 ,115 37 97 
* Powe~ values below thfs pofnt •~e g~eate~ than ,995,

194 6 DIFFERENCES BETWEEN PROPORTIONS 
Tllble 6.3.5 
Power of Normal Curve Test of P1 = P1 
via Arcsine Transformation at a1 = .05 
h 
n h c .10 .20 .30 .40 .so .60 .70 .so .90 1.00 1.10 1.20 
10 .877 06 07 10 IS 20 27 35 43 52 61 69 77 
11 .836 06 08 II 16 22 29 38 47 56 65 73 80 
12 .800 06 08 11 17 23 31 40 so 60 69 77 84 
13 .769 06 08 12 17 25 33 43 53 63 72 80 86 
14 .741 06 08 12 18 26 36 46 56 66 75 83 89 
IS .716 06 09 13 19 28 38 48 59 69 78 as 91 
16 .693 06 09 14 20 29 40 51 62 72 81 88 92 
17 .672 06 09 14 21 31 lt2 53 65 75 83 89 94 
18 .653 o6 09 IS 22 32 44 56 67 77 as 91 95 
19 .636 06 09 IS 23 34 lt6 sa 69 79 87 92 96 
20 .620 06 10 16 24 35 48 60 72 81 89 94 97 
21 .60S 06 10 16 25 37 49 62 74 83 90 95 97 
22 .591 06 10 17 26 38 51 64 76 as 91 95 98 
23 .578 06 10 17 27 39 53 66 77 86 92 96 98 
24 .566 06 11 18 28 41 55 68 79 88 93 97 99 
25 .55'+ 06 11 19 29 42 56 70 81 89 94 97 99 
26 .S44 07 11 19 30 44 58 71 82 90 95 98 99 
27 .533 07 11 20 31 45 60 73 84 91 96 98 99 
28 .524 07 12 20 32 46 61 75 85 92 96 98 99 
29 .SIS 07 12 21 33 48 63 76 86 93 97 99 * 
30 .506 07 12 21 34 49 64 77 87 94 97 99 
31 .498 07 12 22 35 so 66 79 88 94 98 99 
32 .490 07 13 22 36 52 67 80 89 95 98 99 
33 .483 07 13 23 37 53 69 81 90 96 98 99 
34 .475 07 13 23 38 54 70 82 91 96 98 99 
35 .469 07 13 24 39 55 71 83 92 96 99 * 36 ,462 07 14 24 40 56 72 84 92 97 99 
37 .456 07 14 25 41 58 73 85 93 97 99 
38 .450 07 14 26 41 59 74 86 94 98 99 
39 .444 07 14 26 42 60 75 87 94 98 99 
ItO .438 07 IS 27 43 61 77 88 95 98 99 
lt2 .428 07 IS 28 ItS 63 79 89 96 98 * 44 ,418 08 16 29 47 65 80 91 96 99 
lt6 ,409 08 16 30 48 67 82 92 97 99 
ItS ,400 08 17 31 so 69 84 93 97 99

6.3 POWER TABLES 195 
Table 6.3.5 (continued) 
h 
" he .10 .20 .30 .a.o .so .60 .70 .eo .90 1.00 1.10 1.20 
50 .392 08 17 32 52 71 85 94 98 99 * * * 52 .)Ba. 08 18 33 53 72 86 95 98 * Sit .377 08 18 )It 55 7ft 88 95 99 
56 .370 08 18 3S 56 75 89 96 99 
58 .)6a. 08 19 37 58 77 90 96 99 
60 .358 09 19 38 59 78 91 97 99 
6a. .)a.6 09 20 ItO 62 81 92 98 99 
68 .336 09 21 lt2 65 83 94 98 * 72 .327 09 22 ltlt 67 85 95 99 
76 .)18 09 23 a.6 69 87 96 99 
80 .)10 10 2a. ItS 72 89 97 99 
8IJ .)02 10 25 a.9 7a. 90 97 * 88 .295 10 26 51 76 91 98 
92 .289 10 27 53 77 92 98 
96 .283 11 28 55 79 93 99 
100 .277 11 29 56 81 94 99 
120 .253 12 )a. 6a. 87 97 * ta.o .2)a. ta. 39 71 92 99 
160 .219 16 a.) 77 95 99 
180 .207 16 ItS 81 97 * 
200 .196 17 52 85 98 
250 .175 20 61 92 99 
300 .160 23 69 96 * )50 .ta.8 26 75 98 400 .139 29 81 99 
4SO .1)1 32 85 99 
500 .124 3S 89 * 600 .113 41 93 
700 .105 46 96 
800 .098 52 98 
900 .092 S6 99 1000 .088 61 99 
* Powe~ values below thfs pofnt •~• g~tltt~ than .995.

196 6 DIFFERENCES BETWEEN PROPORTIONS 
T8ble6.3.6 
Power of Normal Curve Test of P1 "P2 
via Arcsine Transformation at a2 " .10 
h 
" 
he .10 .20 .30 .Ito .so .60 .70 .80 .90 1.00 1.10 1.20 
10 .736 11 13 18 23 30 38 47 56 6lt 72 79 85 
11 .701 11 ... 18 24 32 41 so 59 68 76 83 88 
12 .672 11 lit 19 26 , .. .. , 53 62 71 79 85 90 
13 .61ts 11 14 20 27 36 ItS 56 65 74 82 88 92 
lit .622 11 15 20 28 38 48 58 68 77 8lt 90 ,.. 
15 .601 11 15 21 29 39 so 61 71 79 86 91 95 
16 .582 11 15 22 31 ... 52 63 73 82 88 
" " 17 .s61t 11 16 23 32 43 54 65 75 8lt 90 ,.. 97 
18 .548 12 16 23 33 .... 56 68 77 as 91 95 97 
19 .534 12 16 24 34 lt6 58 70 79 117 92 
" 
98 
20 .520 12 17 25 35 48 60 72 81 89 ,.. 97 98 
21 .5o& 12 17 25 37 .. , 62 73 83 90 ,.. 97 
" 22 ... ,, 12 17 26 38 51 6lt 75 8lt 91 95 98 
" 23 .485 12 18 27 39 52 65 77 86 92 96 98 
" 2lt .475 12 18 28 ItO 54 67 78 87 93 97 98 
" 25 .465 12 18 28 lt1 55 68 80 88 ,.. 97 
" * 26 .lt56 12 19 29 lt2 56 70 81 89 95 98 
" 27 ..... , 12 19 30 lt3 58 71 82 90 95 98 
" 28 .ltlto 12 19 30 .... 59 73 8ft 91 
" 
98 
" 29 .lt32 12 20 31 ItS 60 71t as 92 96 98 
" 30 .lt2S 13 20 32 lt6 61 75 86 93 97 
" * 31 .lt18 13 20 32 lt7 63 76 87 93 97 
" 32 .lt11 13 21 33 lt8 6lt 77 88 ,.. 97 
" 33 • lt05 13 21 , .. 49 65 79 88 95 98 
" ,.. .399 13 21 34 so 66 80 89 95 98 
" 3S 
·'" 
13 22 35 51 67 81 90 96 98 
" 36 .388 13 22 36 52 68 82 91 96 
" * 37 .382 13 22 36 53 69 83 91 96 
" 38 .377 13 23 37 Sit 70 83 92 97 
" 39 .372 13 23 38 55 71 8ft 93 97 
" Ito .368 13 23 38 56 72 85 93 97 
" lt2 .359 lit 2ft 39 57 7ft 87 ,.. 98 
" .... .351 ... 2ft lt1 59 76 88 95 98 * lt6 .31t3 lit 25 lt2 61 77 89 
" " 48 .336 lit 26 lt3 62 79 90 
" "

6.3 POWER TABLES 197 
Table 6.3.6 (continued} 
h 
n h ,10 ,20 ,]0 ,40 c .so .60 .70 .80 .90 1.00 1,10 1,20 
so .]29 14 26 .... ~ 80 91 97 99 * * * * 52 ,]2] 14 27 4S 6S 82 92 97 99 
~ .317 15 28 47 67 83 93 98 99 
56 .]11 1S 28 48 68 84 94 98 * 58 ,]OS 15 29 49 69 8S 94 98 
60 .300 15 29 so 71 86 95 99 
~ .291 1S 31 S2 73 88 96 99 
68 ,282 16 32 ~ 7S 90 97 99 
72 .274 16 33 56 77 91 97 99 
76 ,267 16 34 S8 79 92 98 * 
80 ,260 17 3S 60 81 94 98 
84 .2~ 17 37 62 83 94 99 
88 ,248 17 38 ~ 84 95 99 
92 .243 18 39 65 86 96 99 
96 .237 18 40 67 87 97 99 
100 .233 18 41 68 88 97 * 120 ,212 20 46 75 93 99 
140 .197 22 51 81 96 99 
160 .184 23 56 8S 97 * 180 .173 25 60 89 98 
200 .1~ 26 ~ 91 99 
250 ,147 30 72 96 * 300 .134 34 79 98 
350 .124 ]8 84 99 400 .116 41 88 * 4SO .110 .... ,, 
soo .1oft 48 94 600 .095 ~ 97 700 .oss 59 98 800 .082 ~ 99 
900 .078 68 * 1000 .074 72 
* Powe~ values below this point •~• g~e~te~ then .995.

198 6 DIFFERENCES BETWEEN PROPORTIONS 
it is planned. They can, of course, also be used in research planning by 
varying n, ES or a, or all three to see how their variation affects power. 
6.3.1 CASE 0: n 1 =n2 • The power tables of this chapter are designed 
to yield directly power values for the normal curve test of the difference 
between P's of two independent samples of equal size (via the arcsine trans
formation). This is designated Case 0. Other cases are described and illus
trated in succeeding sections. Tables are entered with a, h, and n. 
1. Significance Criterion, a. Six tables are provided for the following 
values of a: a 1 = . 01, .05, . 10 and a 2 = .01, .05, and . 10, where the subscripts 
refer to one- and two-tailed tests. since power at a 1 is to a close approxima
tion equal to power at a 2 = 2a 1 for power greater than (say) .10, the tables 
can also be used for power at a 2 = .02, a 2 = .20, a 1 = .005, and a 1 = .025. 
2. Effect Size, ES. This is the difference between arcsine-transformed 
P's, i.e., f/>1 - 4>2 = h, whose properties are described in Section 6.2. Table 
6.2.1 facilitates the conversion of P 1, P 2 pairs into h values. The tables pro
vide for h = .I 0 (. 10) 1.20. Conventional or operational definitions of ES 
have been offered, as follows: 
small: h = .20, 
medium: h = .50, 
large: h = .80. 
3. Sample Size, n. This is the size of each of the two samples whose 
proportions are being compared. Provision is made for n = 10 (I) 40 (2) 60 
(4) 100 (20) 200 (50) 500 (100) 1000. 
The values in the table are the power of the test times 100, i.e., the per
cent of tests carried out under the given conditions which will result in the 
rejection of the null hypothesis. They are rounded to the nearest unit and 
are accurate to within ± I as tabulated. 
Illustrative Examples 
6.1 A social psychologist is interested in the cross-cultural generaliza
bility of the finding in the United States that first-born and only child Ss 
(A) more frequently than later-born Ss (B) prefer waiting with others to 
waiting alone while anticipating an anxiety provoking experience. In a non
Western culture, he performs a replicating experiment for which he obtains 
the cooperation of 80 S's of each birth order type, 160 in all. The prior work 
in the U.S. suggests that about two-thirds of the A's prefer waiting "to
gether" while only about half of the B's do. On the expectation of a

6.3 POWER TABLES 199 
difference of similar magnitude in the other culture, even though both P's 
might rise or fall under his particular conditions, he posits an ES of about 
the same size, namelyh = .30 (actually, h = </>.67 - </>.so= 1.918- 1.571 = .347 
from Table 6.2.2). He plans a directional test of H0: P A= P0 at a1 = .05. 
What is the power of the test? The specification summary is 
a1 =.05, h=.30, nA =n 8 =n = 80. 
In Table 6.3.2 for a 1 = .05, column h = .30, and row n = 80, he finds 
power = .60. Thus, he works with only 3 : 2 odds of obtaining a significant 
(a 1 = .05) result if the populations in the new culture have proportions 
whose .P's differ by .30 in favor of the A sample. Note that h = .30 when the 
following pairs of proportions are compared: . 10 and .21, .25 and .39, 
.40 and .55, .60 and .78, .75 and .87, .90 and .97, as well as .50 and .65, 
the values approximated by the original experiments. 
On the reasonable assumption that the psychologist finds the power value 
of .60 unsatisfactorily low, he would need to change his plans, either by 
increasing n or by increasing a, preferably the former. This assumes, of 
course, that the experiment has not yet been run. If it has, and his results 
were nonsignificant, he could not readily conclude that the U.S. finding did 
not generalize, since even if h were .30 in the new culture, his b risk was 
much too large (I - .60 = .40) for such a conclusion. If, on the other hand, 
the results were significant, although he can conclude that P A> P0 , he cannot 
conclude that the population difference in terms of h was .30 (although his 
results are consistent with h being .30, and, of course, other values). 
6.2 A clinical psychologist plans a research in which patients, upon 
admission to a mental hospital, are randomly assigned to two admission 
wards of different treatment atmospheres, one "custodial-authoritarian" (C), 
the other "therapeutic-democratic" (T). Among other criteria, she plans six 
months after admission, to compare the proportions that have been dis
charged. The issue, then, is the effect of the atmosphere of the initial ward 
placement on length of stay in the hospital. The hospital admits about 50 
patients a month, and she plans to assign randomly to C and T conditions 
for a four-month period, yielding two samples of about 100 cases each. She 
reviews Table 6.2.1 and decides that the ES she expects is given by h = .40, 
since the pairs of proportions which differ by this amount around the middle 
of the scale of P (where from experience she expects the results to lie) are .40 
and .60, .45 and .65, .50 and .69, and .55 and. 74. The test will be performed 
at a2 = .05. She wishes to assess the power of the eventual test of the signifi
cance of the difference between P c and PT. In summary, the specifications 
are 
a2 = .05, h = .40, nc =ny =n = 100.

200 6 DIFFERENCES BETWEEN PROPORTIONS 
To find the power of this test, use Table 6.3.5 (for a 2 = .05) with column 
h = .40, row n = 100; power is .81. She thus has about four chances in five 
of concluding (at the .05 level) that the atmosphere difference has conse
quence to length of stay !f the difference in proportions amounts to h = .40. 
If either (a) she wishes a better probability than .81 under these specifica
tions, or (b) she wants to assure high power if the difference in proportions 
were smaller, say h = .30, she might consider running her experiment longer 
in order to get more Ss. If she can run a fifth month for a total of about 250 
Ss, under condition (a) above the specifications are: 
a2 = .05, h=.40, nc =ny =n = 125. 
In Table 6.3.5, again for column h = .40, and roughly interpolating 
between the rows n = 120 and n = 140, we find power with this larger n to 
be about .88 (i.e., one-quarter of the way between .87 and .92), a better than 
7:1 chance of rejecting the null hypothesis if h = .40. Or, assuming the (b) 
condition, the specifications become 
a2 = .05, h=.30, nc=ny=n= 125. 
When we move to the left one column in Table 6.3.5, i.e., to h = .30, 
roughly interpolating again between the rows n = 120 and n = 140, we find 
power to be about .66 (i.e., one-quarter of the way between .61 and .71). 
This value may well give her pause.If h is as small as .30, she would have to 
run about seven months (so that n = 180) to get power of .81 at a2 = .05. 
6.3.2 CASE 1: n1 =1= n2. The tables will yield valid power values for 
tests on differences between population proportions when samples of differ
ent sizes are drawn. In such cases, find the harmonic mean ofn 1 and n2, i.e., 
(6.3.1) ' 2nln2 n =---nl +n2 
and use the n column of the power table for n'. The results of this procedure 
are exact,4 provided that neither n is very small ( < 10). 
IUustrative Example 
6.3 In example 6.1 we described a cross-cultural research on the experi
mental hypothesis that first-born and only children (A) have a preference for 
waiting with others rather than alone relative to the later born (B) while 
anticipating an experience that is contemplated with anxiety. There, we 
posited that the social psychologist obtained the cooperation of 80 Ss of 
4 That is, as exact as the Case 0 value, generally within ± 1 as tabulated.

6.3 POWER TABLES 201 
each birth-order type. It was found there that if h = .30, the probability 
of finding a difference significant at a 1 = .05 was .60. That example was 
somewhat artificial, in that in canvassing people to volunteer for the experi
ment, it is likely that the number of first and only born volunteers would not 
equal the number of later born volunteers, since there are more of the latter 
in most populations, particularly in a non-Western culture. If, for example, 
80 A's and 245 B's volunteered, it would be a mistake to accept only 80 of 
the B's in order to keep the sample n's equal. The mistake lies in the loss 
of power through reduced total n. What is the power of the test using all 
the volunteers? Keeping the other conditions the same, the specifications are 
a1 = .05, h = .30, 
With unequal n's, one finds [from (6.3.1)] 
n' = 2(80)(245) = 120 6 
80 + 245 .. 
Using Table 6.3.2 for a1 = .05, as before, and column h = .30, but now 
row n = 120, one finds that power= .75, in contrast with the value of .60 
obtained for nA = n8 = 80. 
6.4 A proposition derivable from psychoanalytic theory holds that the 
incidence of homosexuality should be higher in female paranoid schizo
phrenics (P) than in females bearing other psychiatric diagnoses (0). A 
clinical psychologist has records available for 85 P's and 450 O's. On the 
expectation that the difference in relative incidence or proportion of cases 
in which homosexuality is found in the case records of the two popula
tions is "medium," i.e., h =.50, what is the power of a (directional) test of 
H 0 : Pp< P0 at a1 = .01? The specifications are 
a1 = .01, h=.50, np = 85 ::;i-450 = n0 . 
For unequal n's, first find [from formula (6.3.1)] 
n' = 2(85)( 450) = 143 0 
85 + 450 .. 
Using Table 6.3.1 (for a1 = .01) for column h =.50, row n = 140, one 
finds power= .97. 
The psychologist formulated the test as directional, since the theory's 
prediction was not merely that there would be a difference, but that Pp > P0 . 
Theories normally do predict the direction of differences. However, if, in 
fact, it turned out that the sample proportions differed in the direction 
opposite to prediction, no conclusion could be drawn no matter how great

lOl 6 DIFFERENCES BETWEEN PROPORTIONS 
the difference. (See Section 1.2 and Cohen, 1965, pp. 106-111.) It is instruc
tive to inquire here what the power would be if a nondirectional test, which 
permits conclusions in either direction, were performed. The specifications 
are to be otherwise held constant, i.e., 
a2 = .01, h =.50, n' = 143. 
In Table 6.3.4 (for a2 = .01) for column h =.50, row n = 140, we find 
power= .95, in contrast to the a 1 = .01 power value of .97. The clinical 
psychologist might well decide that the loss in power is trivial, and that it 
is worth formulating the problem in nondirectional (two-tailed) terms to 
make possible the converse conclusion. 5 
6.3.3 CASE 2: ONE SAMPLE OF n OBSERVATIONS TO TEST P =c. Thus 
far we have been considering the power of the test of the difference between 
proportions of two independent samples, where the . null hypothesis is 
P 1 = P 2 • Essentially the same test procedure can be used to test the depar
ture of the P in a single population from some specified value c. H0 for the 
one-sample test is P =c. The test is employed when, given a random· sample 
of n cases, the investigator's purpose is to determine whether the data are 
consonant with the hypothesis that the population P is .62 or .90 or any 
other value. It is thus the general case of which the test that P = .50 of 
the preceding chapter is a special case. 6 
Although the special case P = c = .50 occurs quite widely in behavioral 
science (including particularly the "Sign Test"), the case of P = c :1= .50 is 
not as frequently found. Increasingly, however, the use of mathematical 
models provides ever stronger and more precise hypotheses, which are 
frequently cast in a form which predicts values of P not generally equal to 
.50. The rejection or affirmation of such hypotheses may proceed by use of 
the tables provided in this chapter. 
For Case 2 we define the ES as for the other cases, that is, as the differ
ence between arcsine-transformed P's. However, in formula (6.2.2), P2 -</>2 
is an estimable population parameter. Here it is a constant, so that for Case 2 
(6.3.2) h2' = </>1 - </>c 
= l</>1- 4>c I 
(directional) 
(nondirectional), 
where 4> 1 =the arcsine transformation of P 1 as before, and 
4>c = the arcsine transformation of c. 
5 It should be noted that the smallness of the power difference is due to the fact that 
the power values are close to 1.00. 
6 As in the case where H0 : P =.SO, the test of Ho: P = c can be performed exactly 
by means of tables for the binomial distribution. The present procedure, however, requires 
no additional tables and provides an excellent approximation unless n is quite small.

6.3 POWER TABLES 203 
There is no conceptual change in the ES; h/ is the difference between 
the (alternate) population value P 1 and the value specified by the null hypoth
esis, c, expressed in units of the arcsine transformation of formula (6.2.1). 
and Table 6.2.2. The interpretation of h2 ' proceeds exactly as described in 
Section 6.2 with regard to Table 6.2.1 and the operational definition of 
small, medium, and large ES. 
The power and sample size tables, however, cannot be used directly with 
h2' since they are constructed for Case 0, where there are two sample statis
tics each of which contributes sampling error variance for a total of 2/n. 
Here, there is only one sample contributing sampling error variance, yielding 
half the amount, 1/n. This is simply allowed for by finding 
(6.3.3) 
The value h is sought in the tables, while hz' is the ES index which is 
interpreted. 
If h2 ' is chosen as a convenient multiple of .10, h will in general not be 
such a multiple. Thus, the proposed operational definitions of ES for hz' 
of .20, .50, and .80 become, for table entry, .28, . 71, and 1.13. Linear inter
polation between columns will provide values which are sufficiently close 
(within .01 or .02) for most purposes. 
Illustrative Example 
6.5 A mathematical model predicts that a certain response will occur 
in {H0 : P 1 = c =) .40 of the animals subjected to a certain set of conditions. 
An experimental psychologist plans to test this model using n = 60 animals 
and as the significance criterion a2 = .05. Assuming that the model is incor
rect, and that the population rate is actually .50, what would be the power of 
this test? 
The ES is found directly from Table 6.2.1, where, from .40 (column P 2) 
to .50 amounts to a difference in t/>'s of .20. This value is for hz'. For entry 
into the power table, we require [from (6.3.3)], h = h2 ' v'2 = .20 v'2 = .28. 
Thus, the specifications are 
a2 = .05, h=.28, n=60. 
In Table 6.3.5 (for a 2 = .05), row n = 60, for column h = .20, power is 
.19 and for h = .30, power is .38. Interpolating linearly between these values, 
we approximate the power as . 19 + (.38- . 1 9)(.28 - .20)/(.30- .20) = .34. 
Thus, even if a discrepancy of .50-.40 in the parameter existed, the experi
ment as planned would have only about one chance in three of detecting it. 
It is apparent that if this experimental plan is followed, and the result is

6 DIFFERENCES BETWEEN PROPORTIONS 
a nonsignificant departure of the sample P value, the psychologist would 
be making an error to conclude that the results were confirmatory of the 
model. Our alternate hypothetical value of .50 would likely be considered a 
large discrepancy in this context, and failing to reject the model when there 
was only a one-third chance of doing so, given a large true departure from 
it, can hardly be considered confirmatory. 
The above results hold to a sufficient approximation whether the test is to 
be performed by means of the arcsine transformation (as described in Section 
6.5), or the exact binomial, or the approximations to the latter provided by 
either the normal curve test using proportions or the equivalent x2 " goodness 
of fit" test on frequencies. 
6.4 SAMPLE SIZE TABLES 
The tables in this section list the significance criterion, the ES to be 
detected, and the desired power. One then can find the necessary sample 
size. Their primary utility lies in the planning of experiments to provide 
a basis for the decision as to the sample size to use. 
6.4.1 CASE 0: n 1 = n 2 • The use of the sample size tables is first described 
for the application for which they were optimally designed, Case 0, where 
they yield the sample size, n, for each of two independent samples whose 
populations P's are to be compared. The description of their use in two 
other cases follows this subsection. Tables give values for a, h, and desired 
power: 
1. Significance Criterion, a. The same a values are provided as in the 
power tables by means of a table for each of the following: a 1 = .01 {a2 = .02), 
a1 = .05 (a2 = .10), a1 = .10 (a2 = .20), a2 = .01 (a 1 = .005), and a2 = .05 
(a1 = .025). 
2. Effect Size. h is defined and interpreted as above [formula (6.2.2)) 
and used as in the power tables. The same provision is made: h = .10 (.10) 
1.20. 
To find n for a value of h not tabled, substitute in 
(6.4.1) 
n.IO 
n = l00h2' 
where n. 10 is the necessary sample size for the given a and desired power at 
h = .10 (read from the table) and his the nontabled ES. Round to the nearest 
integer. 
3. Desired Power. Provision is made for desired power values of .25, 
.50, .60, 2/3, .70 (.05) .95, .99.(See Section 2.4.1 for a discussion of the basis 
for the selection of these values, and the proposal that power = .80 serve 
as a convention in the absence of another basis for a choice. )

6.4 SAMPLE SIZE TABLES 205 
Tlble6.4.1 
n to detect h • ~. - ~ 2 via Arcsine Transformation 
., •• 01 Ca2 • .02) 
Power .10 .20 .30 .40 .so .60 .70 .so .90 1.00 1.10 1.20 
.25 546 136 61 34 22 15 11 9 7 5 5 .. 
.so 1082 271 120 68 .. , 30 22 17 13 11 9 8 
.60 1331 333 148 83 53 37 27 21 16 13 11 9 
2/3 1520 380 169 95 61 42 31 24 19 15 13 11 
.70 1625 406 181 102 65 45 33 25 20 16 13 11 
.75 1801 450 200 113 72 50 37 28 22 18 15 13 
.so 2007 502 223 12S 80 56 41 31 25 20 17 14 
.as 2262 565 251 141 90 63 46 35 28 23 19 16 
.90 2603 651 289 163 104 72 53 41 32 26 22 18 
.9S 31S4 789 3SO 197 126 88 6lt 49 39 32 26 22 
.99 4330 1082 481 271 173 120 88 68 S3 .. , 36 30 
e1 • .os Ca2 • .lo) 
h 
Power .10 .20 .30 .Ito .so .60 .70 .so .90 1.00 1.10 1.20 
.25 188 47 21 12 8 s .. 3 2 2 2 1 
.so 541 135 60 34 22 IS 11 8 7 5 .. .. 
.60 721 180 80 45 29 20 15 11 9 7 6 5 
2/3 862 215 96 54 34 24 18 13 11 9 7 6 
.70 ,.., 235 105 59 38 26 19 15 12 9 8 7 
.7S 1076 269 120 67 43 30 22 17 13 11 9 7 
.so 1237 309 137 77 .. , 34 25 19 IS 12 10 9 
.as 1438 359 160 90 58 Ito 29 22 18 14 12 10 
.90 1713 428 190 107 69 48 3S 27 21 17 14 12 
.95 216ft 541 240 135 87 60 44 34 27 22 18 IS 
·" 
)154 789 350 197 126 88 6ft 49 39 32 26 22 
a1 = .1~ Ca2 = .20) 
h 
Power .10 .20 .30 .40 .so .60 .70 .so .90 1.00 1.10 1.20 
.zs 74 18 8 s 3 2 2 1 1 1 1 1 
.so 328 82 36 21 13 9 7 s .. 3 3 2 
.60 471 118 S2 29 19 13 10 7 6 s .. 3 
2/3 586 147 65 37 23 16 12 9 7 6 s .. 
.70 652 163 72 41 26 18 13 10 8 7 s 5 
.75 765 191 85 48 31 21 16 12 9 8 6 s .80 902 22S 100 S6 36 25 18 14 11 9 7 6 
.85 1075 269 119 67 .. , 30 22 17 13 11 9 7 
.90 1314 328 146 82 53 36 27 21 16 13 11 9 
.9S 1713 428 190 107 69 48 3S 27 21 17 14 12 
.99 2603 651 289 163 104 72 53 41 32 26 22 18

206 6 DIFFERENCES BETWEEN PROPORTIONS 
Table 6.4.1 (continued) 
.2 r: .01 (a1 r: .OOS) 
Power .10 .20 .30 .40 .so .60 .70 .so .90 1.00 1.10 1.20 
.2S 723 181 80 4S 29 20 IS 11 9 7 6 s 
.so 1327 332 147 83 53 37 27 21 16 13 11 9 
.60 1601 400 178 100 64 .... 33 25 20 16 13 11 
2/3 1808 ltS2 201 113 72 so 37 28 22 18 IS 13 
.70 1922 481 214 120 77 53 39 30 24 19 16 13 
.7S 2113 528 23S 132 as 59 43 33 26 21 17 15 
.so 2336 S84 260 146 93 6S 48 36 29 23 19 16 
.85 2610 652 290 163 104 72 53 41 32 26 22 18 
.90 2976 71t4 331 186 119 83 61 46 37 30 25 21 
.95 3563 891 396 223 143 99 73 56 .... 36 29 25 
.99 4806 1202 S34 300 192 134 98 75 59 48 40 33 
•z ... os <•1 • .o2sl 
li 
Power • 10 .20 .30 .Ito .so .60 .70 .so .90 1.00 1.10 1.20 
.2S 330 83 37 21 13 9 7 s .. 3 3 2 
.so 768 192 as 48 31 21 16 12 9 8 6 5 
.60 980 245 109 61 39 27 20 IS 12 10 8 7 
2/3 1143 286 127 71 46 32 23 18 14 11 9 8 
.70 1234 309 137 77 49 34 25 19 IS 12 10 9 
.75 1388 347 1$4 87 56 39 28 22 17 14 II 10 
.80 1570 392 174 98 63 .... 32 25 19 16 13 11 
.as 1796 lt49 200 112 72 so 37 28 22 18 IS 12 
.90 2101 525 233 131 84 sa 43 33 26 21 17 15 
.9S 2599 650 289 162 104 72 53 41 32 26 21 18 
.99 3674 919 408 230 147 102 75 57 ItS 37 30 26 
The Case 0 procedure involves finding (a) the table for the significance 
criterion (a) being used, then finding (b) the difference in arcsine-transformed 
P's (h) along the horizontal stub and (c) the desired power along the verti-
cal stub. This gives n, the necessary size for each sample to detect h at the a 
sign,ficance level with the desired power. 
mustradve Example 
6.6 Consider again the research in example 6.1, where there is described 
a crosscultural test of the experimental hypothesis that, in circumstances 
which arouse anxiety, Ss who were first-born or only children more fre-
quently prefer to wait with others than do Ss who were later born. It was

6.4 SAMPLE SIZE TABLES 207 
found there that if the population proportions differed by h = .30, a test of 
the null hypothesis at a 1 = .05 using samples of 80 cases in each group, 
would have only a .60 probability of rejection (power). If power of .80 is 
desired, what sample sizes should be used? The specifications are 
a 1 = .05, h= .30, power= .80. 
Table 6.4.1 for a1 = .05, column h = .30, and row power= .80 yields n = 
137. The social psychologist would thus need samples of I 37 each of the two 
kinds of Ss in order to have a probability of .80 of rejecting the null hypoth
esis if the population P's differed by h = .30. 
6.4.2 CASE I: n1 -=1= n2 . Although in manipulative experiments one 
does not ordinarily plan to use samples of unequal size (since the equal n 
condition is optimal), unequal n's can occur in planning when a sample pro
portion is already available for one population or when the size of one 
sample is necessarily fixed by other circumstances. In such an eventuality, 
the investigator is free to set the size of only one of the two samples. With 
on! sample size fixed at nF, the problem is to determine the necessary size 
of the sample whose size is at the investigator's disposal (nu). Table 6.4.1 
is used as in Case 0 with a, h, and desired power, and n is determined. In 
order to find nu, substitute the fixed sample size (nF) and the n read from 
Table 6.4.1 in 
(6.4.2) n nF "u = -----'--2nF -n · 
(See Section 2.4.2 when denominator is zero or negative.) 
Illustrative Example 
6.7 A psychopharmacologist plans to study the efficacy of a new drug 
for first psychiatric admissions bearing a given admission diagnosis. He wishes 
to compare the discharge rate four months from admission of patients 
treated with this drug (E) with that of patients currently treated by other 
means (C). He wishes to detect with power of .90 a small difference, in either 
direction from the rate for C patients, accepting the proposed convention 
of a small difference of h = .20. He plans the test at the a2 = .01 criterion. 
From past records of nF = 1600 patients bearing the diagnosis, he has avail
able a sample P c· His specifications summary is 
h=.20, power= .90. 
In the section of Table 6.4.1. for a 2 = .01, column h = .20, and row 
power= .90, he findsn = 744. Thus, his specifications are met by two samples,

208 6 DIFFERENCES BETWEEN PROPORTIONS 
each of 744 cases. But he already has one sample of nF = 1600 cases for the 
C group. To find how many patients he requires in the E group, he substitutes 
in formula (6.4.2) to find 
744(1600) 
nu = 2{l600) _ 744 = 485 cases. 
Thus, the availability of a sample of nF = 1600 cases makes it possible 
for him to satisfy his specifications (attain power of .90 to detect h = .20 
at a2 = .01) with a sample for the new drug of 485 cases. 
6.4.3 CASE 2: ONE SAMPLE OF n OBSERVATIONS TO TEST P =c. In 
using the n tables for the one-sample test, the only departure from Case 0 
is that which was discussed for the use of the power tables for Case 2, namely 
the proper value of h to use the tables (see Section 6.3.3). Briefly, to test 
with a single sample the null hypothesis that a population P has some 
specified value, i.e., H0 : P = c, and the ES is indexed in the usual way, 
as a difference between arcsine transformed values of the alternate, P" 
and c, namely h/ = .P 1 - </>2 , entry into then tables is made with h = h2 ' Vi~ 
If, as is probable, the resultant h is not tabled, recourse is taken to formula 
(6.4.1). 
Illustrative Example 
6.8 Return to example 6.5, where an experimental psychologist was 
testing a derivation from a mathematical model that a population response 
rate was P = .40. With a test to be performed at a2 = .05, given that the true 
parameter differs from .40 byES= h2 ' = .20, how large a sample of animals 
does he need to attain power of .95? He sets this high power requirement 
because he wishes to interpret nonsignificance as confirmatory of the model 
(Section 1.5.5). 
Since there is only one sample P yielding sampling error, as described in 
Section 6.3.3, for the table entry he requires [formula (6.4.1)] h = h2 ' v2 = 
.20 v'2 = .2828. Thus, the specifications are 
a2 = .05, h = .2828, power= .95. 
Since h = .2828 is not tabled, he follows the procedure described in 
Section 6.4.1. Use the part of Table 6.4.1 for a2 = .05, row power= .95, 
and column h = .10 to find n.10 = 2599. Then substitute n.10 = 2599 and 
h = .2828 in formula (6.4.1) for the required n: 
2599 
n = 100(.2828)2 = 325.

6.5 THE USE OF THE TABLES FOR SIGNIFICANCE TESTING 209 
Thus, if P = .50, a one-sample test of H0 : P = .40 performed at the 
a2 = .05 level, in order to have .95 probability of rejection of H 0 , must 
have sample n = 325. (This is much larger than the n = 60 experiment origi
nally posited, but a nonsignificant result from the latter would have been 
inconclusive.) 
6.5 THE USE OF THE TABLES FOR SIGNIFICANCE TESTING 
6.5.1 GENERAL INTRODUCTION. As a convenience to the researcher, 
provision has been made in the power tables to facilitate significance test
ing. Power analysis is primarily relevant to the planning of experiments and 
thus with the alternate-hypothetical ES. Once the experiment is performed 
and the data are in, attention turns to the assessment of the null hypothesis 
in the light of the sample data. 
For significance testing, we redefine our ES index, h, so that its elements 
are observed sample statistics rather than hypothetical population para
meters, and call it h,. For Cases 0 and 1, where the P's of two independent 
samples are being compared, the sample P. values are transformed by the 
arcsine function, and 
(6.5.1) (directional) 
( nondirectional). 
Thus, h. is simply the difference in sample 4> values. It is related to the 
unit normal curve deviate (or "critical ratio") x, by 
(6.5.2) 
(6.5.3) 
These formulas are stated generally, so that the sample n's need not be 
equal. They simplify for the Case 0 condition of equal n (see below) . 
. The value of h, necessary for significance is called he, i.e., the criterion 
value of h •. The second column of the power tables 6.3, headed he, carries 
these values as a function ofn. Using these values, the normal curve deviate 
x need not be computed. One simply finds the sample difference in arcsine 
transformed tf>'s using Table 6.2.2, and compares it with the tabled he value 
for his sample size. If the obtained h, value equals or exceeds he, his obtained 
difference is significant at the a level for that table; otherwise, it is not.

210 6 DIFFERENCES BETWEEN PROPORTIONS 
6.5.2 SIGNIFICANCE TESTING IN CASE 0, n 1 = n 2 = n. When the sample 
sizes are equal, the relationship between h. and the normal deviate x are 
simplified: 
(6.5.4) 
(6.S.5) 
h5 =xJ~, 
X=h5 J~. 
[Formula (6.5.4) was used for the computation of the tables, qc values, x 
being taken as the normal curve deviate for the a criterion.] 
Use of the he values in Case 0 is straightforward: the investigator looks 
up the arcsine P = </1 values for the two P.'s in Table 6.2.2, finds their differ
ence, h. , and enters the appropriate power table depending on a, in the row 
for his n ( = n 1 = n2), and checks whether his h. value equals or exceeds the 
tabled he value. 
Wustrative Example 
6.9 Reconsider the research described in example 6.2, where a clinical 
psychologist was planning a study to compare the relative treatment etfec
. tiveness of two ward atmospheres (T and· C) by comparing the proportions 
of 100 cases originally admitted to each ward who are discharged within 
six months. Now assume that the experiment is performed as planned and 
the sample proportions discharged turn out to be .41 for the C condition 
and .57 for the T condition. Is this difference significant at the planned 
8 2 = .05level? First, she looks up the cp transformation ofthese P.'s in Table 
6.2.2, and finds them to be respectively, 1.390 and I. 711: Thus, h. = II. 711 -
1.3901 = .321. Therefore, the specifications are: 
a2 = .OS, n = 100, h.= .321. 
In Table 6.3.5 (for 8 2 = .05) for row n = 100, she finds under he the 
value .277. Since her h5 value exceeds he, her observed difference is signifi
cant. This determination may be sufficient for her purposes, but if she wants 
the exact normal deviate value, x, she can substitute in formula (6.5.5) and 
find X = .321 ..J100/2= 2.27. 
6.5.3 SIGNIFICANCE TESTING IN CASE 1, n1 =F n2 • Inequality of sample 
sizes in significance testing using the tabled he values requires only finding 
the harmonic mean of the two n's, n', as described in Section 6.3.2 [formula 
(6.3.1)]: 
n'=

6.5 THE USE OF THE TABLES FOR SIGNIFICANCE TESTING 211 
The Tables 6.3 are applied, using n' for n. The procedure is otherwise 
exactly the same as for Case 0. 
If the normal curve deviate value x is desired, it is found using formula 
(6.5.3), or, if n' has already been found, more simply by substituting n' for 
n in formula (6.5.5). 
Illustrative Example 
6.10 Example 6.3, which in turn referred to example 6.1, described a 
cross-cultural test of the experimental hypothesis that, under anxiety con
ditions, first-born and only children (A) more frequently than later-born (B) 
prefer to wait with others. As revised in example 6.3, sample sizes ofnA = 80 
and n8 = 245 are available for a test at a 1 = .05. Assume now that when the 
experiment is run, he finds the sample proportions preferring to wait with 
others to be 56/80 = .70 for the A sample and 159/245 = .65 for the B sample. 
Since the difference is in the predicted direction (P A> P8 ), the test pro
ceeds. The P,'s are transformed to ,P's by finding in Table 6.2.2 the values 
respectively of 1.982 and 1.875. Their difference, h.= 1.982- 1.875 = .107, 
is found. For use in the table, find n' from formula (6.3.1) (as in example 
6.3): 
n'= ~(80)(245) = 120 6 
80+ 245 .. 
The specifications for significance testing of the sample difference are: 
a1 = .05, n' = 120.6, h, = .107. 
Table 6.3.2 (for a 1 = .05) for row n = 120 and column h., yields .212 
Since h, is smaller than the criterion h., the difference is not significant at 
a 1 = .05.7 Thus, the research provides no warrant for concluding the general
izability of the United States finding to this culture. 
6.5.4 SIGNIFICANCE TESTING IN CASE 2: ONE SAMPLE, H 0 : P =c. When 
the null hypothesis takes the form: "For a population from which a sample 
of n observations is randomly drawn, the P having a given characteristic 
equals c," an adjustment must be made of the tabled h., value. This is because 
the tables were constructed for Case 0 conditions and hence allow for 
7 When n' is not tabulated, and intermediate h. values are desired, linear interpolation 
will usually provide an adequate approximation. If greater accuracy is desired, either h. 
or x can be solved by using formulas (6.5.2) and (6.5.3).

212 6 DIFFERENCES BETWEEN PROPORTIONS 
sampling error variance of two P.'s, while in Case 2 there is only one. The 
proper criterion for one sample tests of P = c is 
(6.5.6) 
where he is the tabulated value for n. 
As for the observed h. value for Case 2, we follow the principle expressed 
in (6.5.1) and simply define h.' as we defined h2 ' [formula (6.3.2)], merely 
substituting the sample value of cp. for the population parameter cp 1 : 
(6.5.7) h.'= cp5 - c/Je (directional) 
(nondirectional). 
The prime is used to denote a one-sample test. The relationships between 
h.' and the normal deviate x for the case are now 
(6.5.8) h.'= xJr' 
(6.5.9) x= h.'vn. 
Formula (6.5.9} can be used if the exact normal deviate ("critical ratio") 
is desired, e.g., for reporting results for publication. 
Illustrative Example 
6.11 Assume that the experimental psychologist of example 6;5, follow
ing the power analysis described therein, actually performs the experiment 
to test H 0 : P = .40, but uses instead the more liberal rejection criterion of 
a 2 = .20 and a larger sample size ofn = 100, both of these changes in specifi
cations serving to make it easier to detect departures from, and hence reject, 
the model. (The reader can determine as an exercise that, if in fact, P =.SO, 
then power is now approximately .75.) Given these new conditions, he finds 
that the sample proportion of animals giving the response is 47/100 = .47. 
Can he conclude from this result that the null hypothesis is false, i.e., that 
the value predicted by the mathematical model, .40, is incorrect? 
He finds the arcsine transformations of these two values from Table 
6.2.2 to be 1.511 (for .47) and 1.369 (for ;40), and their difference [formula 
(6.5.7)]h.' = 11.511- 1.3691 = .142. This is the sample ES. His specifications, 
then, are 
a2 = .20, n = 100, h.'= .142. 
Table 6.3.3 (for a 1 = .10, but used here for a 2 = .20}, with row n = 100 
and column he, gives the value .181. This would be the criterion for a

6.5 THE USE OF THE TABLES FOR SIGNIFICANCE TESTING 213 
two-sample test where each n = 100. For this one-sample case, he goes on to 
find [formula (6.5.6)] he' = .181 v l = (. 707)(.181) = .128. This is the relevant 
criterion value, and since the sample h.'= .142 exceeds it, the null hypothesis 
of P = c = .40 is rejected. The experiment, thus, casts serious doubt on the 
validity of the model. 
If he wishes to determine the exact normal deviate value x which would 
result from this test, he finds [formula (6.5.9)] x = .142V I 00 = 1.42.