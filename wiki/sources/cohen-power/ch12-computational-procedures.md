---
source: "Statistical Power Analysis for the Behavioral Sciences"
author: "Jacob Cohen"
chapter: 12
title: "Computational Procedures"
tags: [cohen, power-analysis, statistics]
---

# Chapter 12: Computational Procedures

CHAPTER 12 
Computational Procedures 
12.1 INTRODUCTION 
Since this is a handbook intended for behavioral scientists, the computa
tional procedures used to determine the power and sample size values of the 
tables were not given in the previous chapters so as not to interrupt the flow 
of the exposition of concepts and methods of application. Instead, this 
material is presented here for the interested reader. It may be used for com
puting power values or sample sizes in circumstances which are not covered 
by the tables provided. 
All computed values were rounded to the nearest unit and are accurate 
within one or at most two units of the tabled value. Various computational 
checks were used, depending upon the function in question. For all tables, 
two additional checks were used: a monotonicity check throughout, and a 
check on consistency between power values and necessary sample size values 
where the latter fell within the range of the former and were independently 
determined. This check assures accuracy where it is most critical-when n 
is small. 
Unless otherwise noted, where interpolation was necessary in tables which 
provided necessary computing values, linear interpolation was used because 
of the density of the argument relative to the needed accuracy. 
543

544 12 COMPUTATIONAL PROCEDURES 
12.2 t TEST FOR MEANS 
12.2.1 POWER VALUES AND d0 • The approximation given by Dixon and 
Massey (1957, p. 253) was used for computing the power values in Tables 
2.3.1-2.3.6. Expressing it in terms of d, solving forz 1_b, setting n1 = n2 = n 
and df = 2 ( n - 1), gives (using the present notation): 
(12.2.1) d(n -I)$ 
zl-b = 2(n - I) + 1.2l(z 1 _ 8 - 1.06) - z•-• 
where z1 -b =the percentile of the unit normal curve which gives power, 
z1 _a = the percentile of the unit normal curve for the significance 
criterion-for one-tailed tests, a = a 1, and for two-tailed 
tests, a = a 2/2, 
d =the standardized mean difference [formula (2.2.1)], and 
n = the size of each sample. 
This approximation was found to be quite accurate over the range of 
values of the tables when checked against available exact values. After all 
power values were computed, they were compared· for the points made 
available by the computation of the n tables (2.4.1 ), and the few inconsis
tencies reconciled with the latter, which is an exact procedure (see Section 
12.2.2). 
The de values of the table, i.e., the sampled value necessary for significance, 
were found from the following relationship: 
(12.2.2) 8 = d Ji = t,_. + tl-b• 
where t 1 _ 8 and t 1 _b are percentile points for significance and power on the 
t distribution for df = 2(n- I), and 8 (delta) is the noncentrality parameter 
for noncentral t. As throughout, a in the subscript is a1 or a2/2. Since the 
de value occurs when power = .50, i.e., when t 1 _b = 0, then 
(12.2.3) de= tl-aJ~. 
The necessary t 1 -a values were obtained from Owen (1962, Table 2.1 ). 
12.2.2 SAMPLE SIZE VALUES. Owen (1965) provides tables for the non
centrality parameter of the t test, 8, as a function of degrees of freedom, a, 
and b. With equal sample sizes, each of n cases, 
(12.2.4) 8=dJi.

12.3 THE SIGNIFICANCE OF A PRODUCT MOMENT r 545 
so that 
(12.2.5) 
The df for trial in Owen's tables was estimated from the power tables, 
and o was found and substituted in formula (12.2.5) together with the d value 
for the column being computed in order to find n. When 2(n- l) did not 
agree with the trial entry df, the table was reentered with new df = 2(n - 1), 
until agreement was found. 
Owen's (1965) tables serve for all the a values in the subtables of Table 
2.4.1 except a1 = .1 0, and for all the desired power values except .25, f, . 75, 
and .85. Then entries for these cases were found by the following procedure; 
Formula (12.2.1) was rewritten as 
(12.2.6) z:,_. + z:,_b (n - l)j2n 
=~--~~~~------~ 
d 2(n - 1) + 1.21(z:1 _.- 1.06) · 
The left-hand side was found for a given table entry, and the integral 
value of n determined which made the right-hand side as nearly equal to it 
as possible. 
12.3 THE SIGNIFICANCE OF A PRODUCT MOMENT r 
12.3.1 POWER VALUES AND rc. The t test for the significance of r is 
given by 
rjdf 
t = --;:=== Jt- r 2 
(12.3.1) 
where r = the sample r and df = n - 2. 
Solving formula (12.3.1) for r gives 
(12.3.2) r=J-::::. 
Criterion values for t at the requisite values for a and df = n - 2 were 
found from Owen (1962, Table 2.1) and applied in (12.3.2), yielding the rc 
necessary for significance at a for the given df. 
To find the power values, two procedures were used. For n = 8 (I) 25, 
50, I 00, 200, the tables provided by David ( 1938) were used. These tables 
give the frequency distribution of sample r's for population r = .10 (.10) 
.90 for the above n. The rc value for each row of the Tables 3.3.1-3.3.6 was 
located in the appropriate column in David's tables and the probability

546 12 COMPUTATIONAL PROCEDURES 
integral (b, the Type II error rate) found by linear interpolation. 1 The comple
ment of this value is the value entered in the power tables of Chapter 3. 
For n other than the above, power values were found by means of the 
arctanh r function, after several other approximations were checked and 
found inferior in their agreement with David. Graybill writes that the arctanh 
transformation "has the remarkable property of approximating the normal 
distribution even for fairly small n" (1961, p. 209). An even better approxi
mation, recommended by Pearson and Hartley (1954, p. 29) was used, as well 
as their values for the transformation (Table 14): 
(12.3.3) 
r 
z' = arctanh r + 2(n _ 1) 
This transformation was applied to both the ES = r P (yielding zp') and 
r c (yielding zc'). Then, for each necessary table value, the percentile value for 
the unit normal curve which gives power, z1 _b, was found from 
(12.3.4) Z 1-b = (zp' - Zc')j n - 3. 
The resulting power values were found to agree with ± 1 unit as tabled 
with those found from David (1938), as described above. 
12.3.2 SAMPLE SIZE VALUES. Two procedures were used here. For n 
up to 40 (and where possible up to 60), the already computed power tables 
were used to find n for the given power value (i.e., inversely). Since most of 
these values were obtained via the David (1938) exact distribution tables, 
they were both more easily and more accurately determined than by transpo
sition of (12.3.4) The other values were found by substituting z,_.l.../n - 3 
for Zc' in formula (12.3.4), and solving for n: 
- (zt-b + Zt-•)2 3 n- + ' z, 
p 
(12.3.5) 
where z1 _b and z1 _ 8 are, as before, the percentile values of the unit normal 
distribution for desired power and the a significance criterion (i.e., a in the 
subscript is a1 or a2/2). 
12.4 DIFFERENCES BETWEEN CORRELATION COEFFICIENTS 
12.4.1 POWER VALUES AND qc. The significance test of the difference 
between r's is accomplished via the Fisher z transformation, i.e., z = arctanh 
r, and the ES is q = z 1 - z2 . Since the sample q is approximately normally 
1 Except for n = 100, rp = .40, where an error in printing seems to have occurred in 
which all values are displaced upward by one interval. For these values the arctanh 
transformation procedure was used (see below).

12.5 THE TEST THAT A PROPORTION IS .50 AND THE SIGN TEST 547 
distributed, power is given by 
(12.4.1) Jn-3 x'l-b = q -2-- x,_., 
where x,_b and x,_. are, respectively, the normal curve percentiles for power 
and significance criterion (a in the subscript is a1 or a2/2). (xis used in place 
of z to denote the normal curve deviate in order to avoid confusion of the 
latter with the Fisher r to z transformation.) Owen (1962) was the source of 
both the z transformation (Table 19.2) and normal curve values (Table 1.1). 
For the qc values necessary for significance, which are those for which 
power is .50, and therefore x.so = 0, we substitute x,_b = 0 in formula 
(12.4.1) andsolve for qc. 
(12.4.2) qc=x,_.Jn:3. 
12.4.2 SAMPLE SIZE VALUES. The n values for Table 4.4.1 were found 
by solving formula (12.4.1) for n: 
(12.4.3) n=2(x,_.;xl-br +3, 
where n = the size of each sample yielding an r. 
12.5 THE TEST THAT A PROPORTION IS .50 AND THE SIGN TEST 
12.5.1 POWER VALUES AND v. Except for a few values (see below), all 
the power values of Tables 5.3 were found from the Harvard tables of the 
cumulative binomial probability distribution (1955). For each value of n 
of our standard set, the appropriate Harvard table for P = .50 was entered, 
and the value of v (where v > n- v) was found which came nearest to the 
given a value. Both v, the frequency needed for significance, and the" nearest" 
(exact) value of a are given in Tables 5.3.1-5.3.6. Then, the distributions for 
each of our standard values of P (=.50 ± g) were entered with v to deter
mine the power for each g, i.e., the proportion of samples which equal or 
exceed v. 
The Harvard tables are unusually comprehensive, giving distributions for 
62 values of P and 135 values of· n, but it happens that none are given 
for n = 250, 350, and 450. For these values, power was found by means of 
the normal approximation: 
(12.5.1) nP- v + .5 
z,_b= JnP(l-P)'

548 12 COMPUTATIONAL PROCEDURES 
where the v necessary for significance at a ( = a1 or a 2/2) is 
n+z 1 _.Jn+1 v = --~:'--'----
2 ' (12.5.2) 
rounding both v and power to the nearest value. 
Formulas (12.5.1) and (12.5.2) can be used for nontabled values of n, 
a, and g. For n > SO, they agree closely with the exact value given by the 
Harvard tables. 
12.5.2 SAMPLE SIZE VALUES. As noted in Section 5.4, n values less 
than or equal to 50 given in Table 5.4.1 are for a no greater than and power no 
less than the value stated for the subtable (rather than nearest values). These 
n values are those obtained from the Harvard tables, which given= 1 (I) 50. 
For n > SO, formula (12.5.2) was substituted in formula (12.5.1) and the lat
ter solved for n, giving 
(12.5.3) = [2z1 _.JP(l-P) + z1 _ 11] 2 
n 2P- 1 ' 
rounding to the nearest value. Formula (12.5.3) may be used to determine 
values of n for values of power, a, or g not given in Table 5.4.1. 
12.6 DIFFERENCES BETWEEN PROPORTIONS 
12.6.1 POWER VALUES AND he. The significance test of the difference 
between proportions is accomplished through the use of the arcsin transfor-
mation, i.e., 4> = 2 arcsin JP, and the ES is h = t/>1 - t/>2 • Since the sample 
h is approximately normally distributed, power is given by 
(12.6.1) 
the z value being the normal curve percentiles for power and a level (a is 
a1 or a2/2). 
Owen (1962, Table 9.9) was the source of the </>values for Table 6.2.1, 
and, as throughout, the normal curve values (his Table 1.1). 
For he, the minimum sample difference in tf>'s necessary for significance, 
as before, set z1_b equal to zero in (12.6.1), and solve for he: 
(12.6.2)

12.7 CHI-SQUARE TESTS 549 
12.6.2 SAMPLE SIZE VALUES. Then values for Table 6.4.1 were found 
by solving formula (12.6.1) for n: 
(12.6.3) n = 2 el -a : z,_b) 2 
where n = the sample size for each sample. 
12.7 CHI-SQUARE TESTS FOR GOODNESS OF FIT AND CONTINGENCY TABLES 
The preparation of the tables for this chapter was greatly facilitated by 
Haynam, Govindarajulu, and Leone's "Tables of the cumulative noncentral 
chi-square distribution" (1962). This definitive set of tables gives power as a 
function of the noncentrality parameter of noncentral chi square A (lambda), 
a, and u (Haynam eta/., 1962, Table 1). and A as a function of a, power, and 
u (Haynam eta/., 1962, Table II). Many values of the arguments are presented, 
and it can readily be used to find power (Table I) and sample size (Table II) 
outside the limits of the tables provided in Chapter 7. 
12.7.1 POWER VALUES. The relationship between A, the noncen
trality parameter, and w, the ES index, is simply 
(12.7.1) A= w2 N, 
where N = the total sample size. 
Table I of Haynam et a/. (1962) was used for a, u, and A as found from 
(12.7.1), and power values were determined. Where interpolation for A was 
necessary, it was linear. It is recommended that when power value differences 
between adjacent w values of our Tables 7.3 are large (e.g., greater than .30), 
and intermediate values for w are needed, linear interpolation may give rise 
to errors in power ranging approximately up to between .05 and .10. When 
this degree of inaccuracy is excessive for the analyst's purpose, Table I of 
Haynam eta/. (1962) may be readily used, with formula (12.7.1) providing 
the A value with which to find the exact power value. Milligan (1979) gives a 
short FORTRAN computer program for determining approximate power 
for any combination of the parameters. 
12.7 .2 SAMPLE SIZE VALUES. Table II of Haynam eta/. (1962) was used 
for theN tables {Tables 7.4.1-7.4.15). The requisite a, u, and desired power 
were found and A was determined. Since transposing formula (12. 7.1 ), 
A (12.7.2) N = 2• w 
the tabulated A was divided by the requisite w2 , and the resulting N found to 
the nearest integer. Due to the reciprocal relationship between N and w2 , 
formula (7.4.1) quite accurately gives N for nontabulated w, making un
necessary either interpolation for w in Tables 7.4, or reference to Haynam 
eta/. (1962) for the a, u, and power entries provided by Tables 7.4.

550 12 COMPUTATIONAL PROCEDURES 
12.8 THE ANALYSIS OF VARIANCE AND COVARIANCE 
12.8.1 POWER AND Fe VALUES. The criterion values needed for signifi
cance, Fe, were based on the (central) F table provided by Owen (1962) in 
his Table 4.1. It contains as argument all the numerator df ( = u) needed for 
our Tables 8.3. For v (denominator df), which for these tables is (u + 1) 
(n- 1), Owen gives as argument I (I), 30, 40, 48, 60, 80, 120, oo. Interpolation 
between these values was linear in the reciprocal of the required values. 
The basic procedure used for computing the tabled power values was 
Laubscher's square root normal approximation of noncentral F (1960, 
Formula 6). In the present notation, this is 
(12.8.1) 
J 2(u + ,\)- _u_+_2_,\-J(2v- I) _uF_c 
u+,\ v 
z1-b = -----J;=,==~..---ufc + u + 2,\ 
v U+A 
where the noncentrality parameter is 
(12.8.2) ,\ = f 2 n(u + 1), 
and the denominator df is 
(12.8.3) v = (u + 1)(n- 1). 
The unit normal percentile value for power, z 1 _b, gave excellent agree
ment with exact value determinations given in the literature (e.g., Laubscher, 
1960; Lehmer, 1944; Tang, 1938) and computed from tables supplied by the 
National Bureau of Standards (NBS tables, see Section 12.8.2) except when 
n and f are small. Therefore, Laubscher's cube root normal approximation 
of noncentral F (1960, Formula 7) was also determined for all power values: 
1- 2(u + 2,\)- (t-~)( uFc )1/3 
9(u + ,\)2 9v u + ,\ (12.8.4) 
zt-b = [(2.) (~)2/3 + 2(u + 2,\)J 112 · 
9v u+,\ 9(u+,\) 2 
The cube root formula was used as a check and provided most of the 
power values for n, f small except for smoothing and reconciliation at avail
able points with the n values computed from the NBS tables which are exact 
(see below). 
12.8.2 SAMPLE SIZE VALUES. The sources used for computing the en
tries of then tables (8.4.1-8.4.9) give tf> as a function of a, power, u, and v. 
(12.8.5) ~= ~ jU+l 
where ,\ = the noncentrality parameter of the noncentral F distribution.

12.9 MULTIPLE REGRESSION AND CORRELATION ANALYSIS 551 
The relationship between f and 4> is simply 
(12.8.6) 
so that 
(12.8.7) 
The sources for the 4> values were: 
I. An unpublished tabular computer print-out furnished by the National 
Bureau of Standards," Tables of Power Points of Analysis of Variance Tests" 
(NBS tables). 2 These tables provide cJ> for varying u and vat a = .01, .05, 
.10, .20, and power= .10, .50, .90, .95, .99. 
2. Lehmer (1944) provides cJ> values for varying u and vat a = .01, .05, 
and power = . 70, .80. 
In both sources, the necessary u values are tabled, and interpolation for v 
was linear in the reciprocal. 
12.9 MULTIPLE REGRESSION AND CORRELATION ANALYSIS3 
12.9.1 POWERASAFuNCTIONOFA, U, V,ANDa. Thenoncentralitypara
meter, >..,absorbs the information of the ES, f2 , and the numerator (u) and 
denominator (v) degrees offreedom in Equation (9.3.1): >.. = t2 (u + v + 1). 
Power is an increasing monotonic function of the distribution parameters >.., 
v, and a, and a decreasing monotonic function of u. Because power does not 
vary greatly with v (beyond its absorption into >..), only four levels are pro
vided, v = 20, 60, 120, and oo, with interpolation in the reciprocals as shown 
in Equation (9.3.2). 
The relevant reference distribution is that of noncentral chi-square, 
whose parameters are>.., u, v, and a. The power values in Tables 9.3.1 and 
9.3.2 were derived from Tiku (1967), Laubscher (1960), and Haynam eta/ .. 
(1962). 
2 In a cover letter accompanying the NBS tables it is stated that partial checking of 
the computed values revealed no errors exceeding two units in the last (third) decimal 
place of the cf> values. The maximum error in n when formula (10.8.7) is applied is 
.OOlln, i.e., slightly more than one-tenth of one percent and therefore quite negligible. 
3In the Revised Edition (Cohen, 1977), the tables for power as a function ofll and u (Tables 
9.3.1-3) and those for}. as a function of power and u (Tables 9.4.1-3) were approximate in that 
they were derived from the Haynam et at. (1962) tables for noncentral chi-square, and thus were 
based on infinite v (denominator df). The present tables are also approximate but since they in
clude the u parameter and have a denser argument for }., they provide many more values and 
therefore are more accurate.

552 12 COMPUTATIONAL PROCEDURES 
Tiku (1967) tables b ( = 1 - power) as a function of the q, of Equation 
(12.8.5), which was readily converted to 
(12.9.1) A = q, ..j(u + 1). 
Lagrangian 3-point interpolation was used for </>. Tiku provides tables for u 
= 1(1)10, 12. Good agreement was found between the Tiku-derived power 
values and those of Chapter 8 (see Section 12.8.1). 
For the remaining values of u except u = oo, Laubscher's normalizing 
square root approximation to noncentral F (1960, Formula 6), given above 
as Equation (12.8.1), was used. An extensive Monte Carlo investigation of 
Laubscher's square root and cube root approximations showed them both to 
be quite accurate and led to the choice of the former (Cohen & Nee, 1987). 
Finally, because the distribution of F when v = oo is the same as that of 
noncentral chi-square, the Haynam et al. (1962) tables were used for v = oo. 
12.9.2 A AS A FUNCTION OF POWER, U, V, AND a. The relationship of A 
to the other parameters of the noncentral F distribution is that it is an in
creasing monotonic function of power, v and a, and a decreasing monotonic 
function of u. 
The A values for Tables 9.4.1 and 9.4.2 were found as follows: For each 
combination of u, v, and a, a low value of A was chosen, entered in the 
Laubscher square root formula (12.8.1), and the power determined. The 
value of A was incremented by .1 repeatedly to yield power over the range 
from .25 to .99, and the A values were determined that yielded power nearest 
to the tables' power argument (.25, .50, .60, ... , .99).

References 
Abelson, R. P. A variance explanation paradox: When a little is a lot. Psychological Bulletin, 
1985,97, 129-133. 
Alexander, R. A., Carson, K. P., Alliger, G. M., & Barrett, G. V., Furtherconsiderationofthe 
power to detect nonzero validity under range restriction. Journal of Applied Psychology, 
1985,70,451-460. 
Anderson, R. B. STAT POWER. An Apple computer program. Cambridge, MA: Abt Associ
ates, 1981. 
Arkin, C. F. The t-test and clinical relevance. Is your (j error showing? American Journal of 
Clinical Pathology, 1981,76,416-420. 
Bangert-Drowns, R. L. Review of developments in meta-analytic method. Psychological Bulle
tin, 1986, 99, 388-399. 
Barcikowski, R. S. Optimum sample size and number of levels in a one-way random-effects 
analysis of variance. Journal of Experimental Education, 1973, 41, 10-16. 
Berelson, B., & Steiner, G. A. Human behavior, an inventory of scientific findings. New York: 
Harcourt, Brace & World, 1964. 
Blalock, H. M., Jr. Social statistics. (2nd ed.) New York: McGraw-Hill, 1972. 
Boneau, C. A. The effects of violations of assumptions underlying the t test. Psychological Bul
letin, 1960, 57, 49-64. 
Boneau, C. A. A comparison of the power of the U and t test. Psychological Review, 1962, 69, 
246-256. 
Bones, J. Statistical power analysis and geography. Professional Geographer, 1972, 24, 
229-232. 
Borenstein, M., & Cohen, J. Statistical power analysis: A computer program. Hillsdale, NJ: 
Lawrence Erlbaum Associates, 1988. 
Brewer, J. K. On the power of statistical tests in the American Educational Research Journal, 
American Educational Research Journal, 1972,9,391-401. 
Brewer, J. K., & Owen, P. W. A note on the power of statistical tests in the Journal of Educa
tional Measurement. Journal of Educational Measurement, 1973, 10, 71-74. 
Budescu, D. V. The power of the F test in normal populations with heterogeneous variances. 
Educational and Psychological Measurement, 1982, 41, 409-416. 
553

554 REFERENCES 
Budescu, D. V ., & Appelbaum, M. l. Variance stabilizing transformations and the power of the 
F test. Journal of Educational Statistics, 1981, 6, 555-74. 
Bureau ofthe Census, 1976 U.S.fact book. New York: Grosset & Dunlap, 1975. 
Campbell, J. D. Manic-depressive disease. Philadelphia: Lippincott, 1953. 
Chase, L. J., & Baran, S. J. An assessment of quantitative research in mass communication. 
Journalism Quarterly, 1976, 53, 308-311. 
Chase, L. J., & Chase, R. B. A statistical power analysis of applied psychological research. 
Journal of Applied Psychology, 1976 61,234-237. 
Chase, L. J ., & Tucker, R. K. A power-analytic examination of contemporary communication 
research. Speech Monogrpahs, 1915, 42, 29-41. 
Christensen, J. E., & Christensen, C. E. Statistical power analysis of health, physical educa
tion, and recreation research. Research Quarterly, 1977,48,204-208. 
Cleary, T. A. & Lynn, R. L. Error of measurement and the power of a statistical test. British 
Journal of Mathematical and Statistical Psychology, 1969, 22, 49-55. 
Cliff, N. Analyzing multivariate data. New York: Harcourt, Brace, Jovanovich, 1987. 
Cohen, J. The statistical power of abnormal-social psychological research: A review. Journal 
of Abnormal and Social Psychology, 1962,65, 145-153. 
Cohen, J. Some statistical issues in psychological research.In B. B. Wolman (Ed.), Handbook 
of clinical psychology. New York: McGraw-Hill, 1965.Pp. 95-121. 
Cohen, J. Multiple regression as a general data-analytic system. Psychological Bulletin, 1968, 
70, 426-443. 
Cohen, J. Approximate power and sample size determination for common one-sample and 
two-sample hypothesis tests. Educational and Psychological Measurement, 1970, 30, 
811-831. 
Cohen, J. Statistical power analysis and research results. American Educatioanl Research Jour
nal, 1973, 10, 225-229. 
Cohen, J. Set correlation as a general multivariate data-analytic method. Multivariate Behav
ioral Research, 198217, 301-341. 
-Cohen; J. SETCOR: Set correlation analysis. Evanston, IL: SYSTAT, 1989. 
Cohen, J ., & Cohen, P. Applied multiple regression/correlation analysis for the behavioral sci
ences(2nded.). Hillsdale, NJ: LawrenceErlbaumAssociates, 1983. 
Cohen, J., & Nee, J. C. N. CORSET, a FORTRAN IV program for set correlation. Educa
tional and Psychological Measurement, 1983,43,817-820. 
Cohen, J., & Nee, J. C. N. Estimators for two measures of association for set correlation. Edu
cational and Psychological Measurement, 1984, 44, 907-917. 
Cohen, J., & Nee, J. C. N. A comparison of two noncentral F approximations, with applica
tions to power analysis in set correlation. Multivariate Behavioral Research, 1987, 22, 
483-490. 
Cohen, J., & Struening, E. L. Opinions about mental illness: Mental hospital occupational pro
files and profile clusters. Psychological Reports, 1963, 12, 111-124. 
Cohen, J., & Struening, E. L. Opinions about mental illness: Hospital social atmospheres and 
their relevance to effectiveness. Journal of Consulting Psychology, 1964, 28, 291-298. 
Cooper, H. M. On the significance of effects and the effects of significance. Journal of Person
ality and Social Psychology, 1981,41, 1013-1018. 
Cooper, H. M., & Findley, M. Expected effect sizes: estimates for statistical power analysis in 
social psychology. Personality and Social Psychology Bulletin, 1982, 8, 168-173. 
Cox, D. R. Planning of experiments. New York: Wiley, 1958. 
Cramer, E. M., & Nicewander, W.A. Some symmetric, invariant measures of multivariate as
sociation. Psychometrika, 1979, 44, 43-54. 
Crane, J. A. The power of social intervention experiments to discriminate differences between 
experimental and control groups. Social Service Review, 1976,50,224-242. 
Cronbach, L. J. Essentials of psychological testing. (2nd ed.) New York: McGraw-Hill, 1960. 
Cureton, E. E. On correlation coefficients. Psychometrika, 1966, 31, 605-607.

REFERENCES 555 
Dallal, G.E. DESIGN. Evanston, IL: SYSTAT, 1987. 
Daly, J. A., & Hexamer, A. Statistical power in research in English education. Research in the 
TeachingofEnglish, 1983,17, 157-164. 
David, F. N. Tables of the ordinates and probability integral of the distribution of the correla
tion coefficient in small samples. Cambridge: University Press, 1938. 
Davidson, P. 0., & Costello, C. G. (Eds.) N = 1: Experimental studies of single cases. New 
York: Van Nostrand Reinhold, 1969. 
Dixon, W. F., & Massey, F. J., Jr. Introduction to statistical analysis. (2nd ed.) New York: 
McGraw-Hill, 1957. 
Edwards, A. L. Experimental design in psychological research. (4th ed.) New York: Holt, 
Rinehart, & Winston, 1972. 
Fagley, N. S. Applied statistical power analysis and the interpretation of nonsignificant results 
by research consumers. Journal of Counseling Psychology, 1985, 32, 391-396. 
Fisher, R. A. The design of experiments. New York: Hafner, 1949. 
Fiske, D. W ., & Jones, L. V. Sequential analysis in psychological research. Psychological Bul
letin, 1954,51,264-275. 
Flury, B. K., & Riedwyl, H. Standard distance in univariate and multivariate analysis. The 
American Statistician, 1986,40, 249-251. 
Forsyth, R. A. A note on "Planning an experiment in the company of measurement error." Ap
plied Psychological Measurement, 1918,2, 379-381. 
Fowler, R. L. Testing for substantive significance is applied research by specifying nonzero ef
fect null hypotheses. Journal of Applied Psychology, 1985, 70, 215-218. 
Freiman, J. A., Chalmers, T. C., Smith, H., & Kuebler, R. R. The importance of beta, the type 
II error and sample size in the design and interpretation of the randomized control trial: 
Survey of 71 "negative" trials. New England Journal of Medicine, 1978, 299, 690-694. 
Friedman, H. Magnitude of experimental effect and a table for its rapid estimation. Psycholog
ical Bulletin, 1968, 70,245-251. 
Friedman, H. Simplified determinations of statistical power, magnitude of effect and research 
sample sizes. Educational and Psychological Measurement, 1982, 42, 521-526. 
Getzels, J. W ., & Jackson, P. W. Creativity and intelligence: Explorations with gifted students. 
New York: Wiley, 1962. 
Ghiselli, E. E. Dr. Ghiselli comments on Dr. Tupes note. Personnel Psychology, 1964, 17, 
61-63. 
Glass, G. V., McGaw, B., & Smith, W. Meta-analysis in social research. Beverly Hills, CA: 
Sage, 1981. 
Graybill, F. A. An introduction to linear statistical models. Vol. 1. New York: McGraw-Hill, 
1961. 
Guilford, J. P ., & Fruchter, B. Fundamental statistics in psychology and education. (6th ed.) 
New York: McGraw-Hill, 1978. 
Haase, R. F. Power analysis of research in counselor education. Counselor Education and Su
pervision, 1914, 14, 124-132. 
Haase, R. F. A Basic program to compute atypical values of alpha. Educational and Psycho
logical Measurement, 1986,66, 629-632. 
Haase, R. F., Waechter, D. M., & Solomon, G. S. How significant is a significant difference? 
Average effect size of research in counseling psychology. Journal of Counseling Psychol
ogy, 1982,29,58-65. 
Hall, J. C. The other side of statistical signficance: A review of type II errors in the Australian 
medical literature. Australia and New Zealand Journal of Medicine, 1982, 12, 7-9.

556 REFERENCES 
Harrell, T. W., & Harrell, M. S. Army General Classification Test scores for civilian occupa
tions. Educational and Psychological Measurement, 1945, 5, 229-239. 
Harvard University Computation Laboratory. Tables of the cumulative binomial probability 
distribution. Cambridge, Massachusetts: Harvard University Press, 1955. 
Haynam, G. E., Govindarajulu, Z., & Leone, F. C. Tables of the cumulative non-central 
chi-square distribution. Cleveland: Case Institute of Technology Statistical Laboratory, 
1962. (Case Statistical Laboratory, Publication No. 104.) 
Hays, W. L. Statistics. (3rd ed.) New York. Holt, Rinehart, & Winston, 1981. 
Hedges, L. V. Distribution theory for Glass's estimator of effect size and related estimators. 
Journal of Educational Statistics, 1981,6, 107-128. 
Hedges, L. V., & Olkin, I. Statistical methods for meta-analysis. Orlando: Academic Press, 
1985. 
Hotelling, H. The generalization of Student's ratio. Annals of Mathematical Statistics, 1931, 2, 
360-378. 
Hunter, J. E., Schmidt, F. L., & Jackson, G.B. Meta-analysis: Cumulating research findings 
across studies. Beverly Hills, CA: Sage, 1982. 
Husen, T. Psychological twin research. Uppsala: Almquist & Wiksell, 1959. 
Jensen, A. R. Review of the Maudsley Personality Inventory. In 0. K. Buros (Ed.), Sixth men
tal measurement yearbook. Highland Park, NJ: Gryphon, 1965. 
Jones, B. J ., & Brewer, J. K. An analysis of the power of statistical tests reported in the Re
search Quarterly. Research Quarterly, 1972,43, 23-30. 
Judd, C. M., & Kenny, D. A. Estimating the effects of social interventions. Cambridge, En
gland: Cambridge University Press, 1981. 
Katzell, R. A., & Dyer, F. J. Differential validity revived. Journal of Applied Psychology, 1977, 
62, 137-145. 
Katzer, J., & Sodt, J. An analysis of the use of statistical testing in communication research. 
Journal of Communication, 1973,23, 251-265. 
Koele, P. Calculating power in analysis of variance. Psychological Bulletin, 1982,92,513-516. 
Kraemer, H. C. Theory of estimation and testing of effect sizes: Use in power analysis. Journal 
of Educational Statistics, 1982, 8, 93-101. 
Kraemer, H. C. A strategy to teach the concept and application of power and statistical tests. 
Journal of Educational Statistics, 1985, 10, 173-195. 
Kroll, R. M., & Chase, L. J. Communication disorders: A power-analytic assessment of recent 
research. Journal of Communication Disorders, 1975, 8,237-247. 
Laubscher, N. F. Normalizing the noncentral t and F distributions. Annals of Mathematical 
Statistics, 1960,31, 1105-1112. 
Lehmer, E. Inverse tables of probabilities of error of the second kind. Annals of Mathematical 
Statistics, 1944, IS, 388-398. 
Levenson, R. L. Statistical power analysis: Implications for researchers, planners, and practi
tioners in gerontology. Gerontologist, 1980,20,494-498. 
Levin, J. R., & Subkoviak, M. J. Planning an experiment in the company of measurement er
ror. Applied Psychological Measurement, 1977, 1, 331-338. 
MacKinnon, W. J. Compact table of twelve probability levels of the symmetric binomial cumu
lative distribution for sample sizes to 1,000. Journal of the American Statistical Associa
tion, 1959, 54, 164-172. 
MacKinnon, W. J. Concise table of three-place probabilities of the symmetric binomial cumu
lative distribution for sample sizes to 100. Psychological Reports, 1961, 10, 291-300. 
Mahalanobis, P. C. On the generalized distance in statistics. Proceedings of the National Insti
tute of Science, India, 1936, 12, 49-55. 
Maxwell, S. E. Dependent variable reliability and determination of sample size. Applied Psy
chological Measurement, 1980, 4, 253-260.

REFERENCES 557 
McNeil, K. A., Kelly, F. J., & McNeil, J. T. Testing research hypotheses using multiple linear 
regression. Carbondale, IL: Southern Illinois University Press, 1975. 
Milligan, G. W. A computer program for calculating power of the chi-square test. Educational 
and Psychological Measurement, 1979, 39,681-684. 
Milligan, G. W. Factors that affect Type I and Type II error rates in the analysis of multidimen
sional contingency tables using the loglinear model. Psychological Bulletin, 1980, 87, 
238-244. 
National Bureau of Standards. Tables of power points of analysis of variance tests, 1963. Pre
publication copy, not completely checked. 
The New Information Please Almanac for 1966. New York: Simon & Schuster, 1965. 
Neyman, J ., & Pearson, E. S. On the use and interpretation of certain test critieria for purposes 
of statistical inference. Biometrika, 1928, 20A, 175-240, 263-294. 
Neyman, J ., & Pearson, E. S. On the problem of the most efficient tests of statistical hypothe
ses. Transactions of the Royal Society of London Series A, 1933, 231, 289-337. 
Oakes, M. Intuiting strength of association from a correlation coefficent. British Journal of 
Psychology, 1982,73, 51-56. 
Oakes, M. Statistical inference: A commentary for the social and behavioral sciences. New 
York: Wiley, 1986. 
Olson, C. L. Comparative robustness of six tests in multivariate analysis of variance. Journal 
of the American Statistical Association, 1974,69, 894-908. 
Olson, C. L. On choosing a test statistic in MANOVA. Psychological Bulletin, 1976, 83, 
579-586. 
Orme, J. G., & Combs-Orme, T. D. Statistical power and type II errors in social work research. 
Social Work Research & Abstracts, 1986, 22, 3-10. 
Orme, J. G., & Tolman, R. M. The statistical power of a decade of social work education re
search. Social Service Review, 1986, 60, 620-632. 
Ottenbacher, K. Statistical power of research in occupational therapy. Occupational Therapy 
Journal of Research, 1982, 2, 13-25. 
Overall, J. E., & Dalal, S. N. Design of experiments to maximize power relative to cost. Psy
chological Bulletin, 1965, 64, 339-350. 
Overall, J. E., & Spiegel, D. K. Concerning least squares analysis of experimental data. Psycho
logical Bulletin, 1969,72, 311-322. 
Overall, J. E., Spiegel, D. K., & Cohen, J. Equivalence of orthogonal and nonorthogonal anal
ysis of variance. Psychological Bulletin, 1975,82, 182-186. 
Owen, D. B. Handbook of statistical tables. Reading, MA: Addison-Wesley, 1962. 
Owen, D. B. The power of Student's t-test. Journal of the American Statistical Association, 
1965,60,320-333. 
Ozer, D. J. Correlation and the coefficient of determination. Psychological Bulletin, 1985,97, 
307-315. 
Pearson, E. S., & Hartley, H. 0. Biometrika tables for statisticians. Vol. I. Cambridge: Univer
sity Press, 1964. 
Pedhazur, E. J. Multiple regression in behavioral research (2nd ed.). New York: Holt, Rinehart 
& Winston, 1982. 
Pennick, J. E., & Brewer, J. K. The power of statistical tests in science teaching research. Jour
nal of Research in Science Teaching, 9, 377-381. 
Peters, C. C., & VanVoorhis, W. R. Statistical procedures and their mathematical bases. New 
York: McGraw-Hill, 1940. 
Peterson, R. A., Albaum, G., & Beltramini, R. F. A meta-analysis of effect sizes in consumer 
research. Journal of Consumer Research, 1985, 12,97-103. 
Raju, N. S., Edwards, J. E., & LoVerde, M.A. Corrected formulas for computing sample sizes 
under indirect range restriction. Journal of Applied Psychology, 1985, 70, 565-566. 
Rao, C. R. Linear statistical inference and its applications (2nd ed.). New York: Wiley, 1975.

558 REFERENCES 
Reed, J. F., III, & Slaichart, W. Statistical proof in inconclusive 'negative' trials. Archives of 
Internal Medicine, 1981, 141, 1307-1310. 
Rosenthal, R., & Rubin, D. B. A simple, general purpose display of magnitude of experimental 
effect. Journal of Educational Psychology, 1982, 74, 166-169. 
Rossi, J. S., Rossi, S. R., & Cottrill, S.D. Statistical power of research in social and abnormal 
psychology. Journal of Consulting and Clinical Psychology, in press. 
Rothpearl, A. B., Mobs, R. C., & Davis, K. L. Statistical power in biological psychiatry. Psy
chiatry Research, 1981, S, 257-266. 
Rush, D., Stein, Z.A., & Susser, M. A randomized controlled trial of prenatal nutritional sup
plementation in New York City. Pediatrics, 1980, 65, 683-697. 
Sawyer, A. G., & Ball, A. D. Statistical power and effect size in marketing research. Journal of 
Marketing Research, 1981, 18,275-290. 
Scheffe, H. Theanalysisofvariance. New York: Wiley, 1959. 
Schmidt, F. L., Hunter, J. E., & Urry, V. W. Statistical power in criterion-related validity stud
ies. Journal of Applied Psychology, 1976,61,473-485. 
Sedlmeier, P., & Gigerenzer, G. Do studies of statistical power have an effect on the power of 
studies? Psychological Bulletin, in press. 
Siegel, S. Nonparametric statistics/or the behavioral sciences. New York: McGraw-Hill, 1956. 
Stevens, J. P. Applied multivariate statistics for the social sciences. Hillsdale, NJ: Lawrence 
Erlbaum Associates, 1986. 
Super, D. E. Appraising vocational fitness. New York: Harper & Row, 1949. 
Tang, P. C. The power function of the analysis of variance tests with tables and illustrations of 
their use. Statistical Research Memoirs, 1938,2, 126-149. 
Tiku, M. L. Tables of the power of the F-test. Journal of the American Statistical Association, 
1967,62, 525-539. 
Toft, C. A., & Shea, P. J. Detecting community-wide patterns: Estimating power strengthens 
statistical inference. The American Naturalist, 1983, 122, 618-625. 
Tversky, A., & Kahneman, D. Belief in the law ofsmall numbers. Psychological Bulletin, 1971, 
76, 105-110. 
Wald, A. Sequential analysis. New York: Wiley, 1947. 
Walker, H., & Lev, J. Statistical inference. New York: Holt, Rinehart & Winston, 1953. 
Ward, J .H., Jr., & Jennings, E. Introduction to linear models. Englewood Cliffs, NJ: Prentice-
Hall, 1973. 
Wechsler, D. The measurement and appraisal of adult intelligence. (4th ed.) Baltimore: 
Williams & Wilkins, 1958. 
Welkowitz, J., Ewen, R. B., & Cohen, J. Introductory statistics/or the behavioral sciences. 
(3rd ed.), New York: Academic Press, 1982. 
Wilks, S. S. Certain generalizations in the analysis of variance. Biometrika, 1932, 24, 471-494. 
Winer, B. J. Statistical principles in experimental design. New York: McGraw-Hill, 1971. 
Wooley, T. W. A comprehensive power-analytic investigation of research in medical education. 
Journal of Medical Education, 1983a, 58,710-715. 
Wooley, T. W. Efficiency in public health research. The importance of a priori sample size esti
mation. Proceedings of the 19th National Meeting of the Public Health Conference on 
Records and Statistics. Washington: U.S. Department of Health and Human Services, 
1983b. 
Wooley, T. W ., & Dawson, G. 0. A follow-up power analysis of the tests used in Journal of Re
search in Science Teaching. Journal of Research in Science Teaching, 1983, :W, 673-681. 
Zimmerman, D. W., & Williams, R. H. Note on the reliability of experimental measures and 
the power of significance tests. Psychological Bulletin, 1986, 100, 123-124.

Index 
Abelson, R. P., 534,535,553 
Albaum, G., xii, 557 
Alexander, R. A., 100,553 
Alliger, G. M., 100,553 
Alpha error, see Errors of statistical infer
ence 
Analysis of covariance (ANCOVA), 273, 
274,379-380,403,493-500 
determining sample size in set correlation 
and,523-526 
form of qualification used in, 539, 541 
F tests on means and, 379-380, 403 
F tests of variance proportions and, 429, 
432-436,438 
multiple regression/correlation approach 
to,408,429,432-436,438,458-460 
regression adjustment of, 539, 541 
Analysis of partial variance (APV), 493-500 
illustrative example, 494-496 
determing sample size in set correlation 
and,523-526 
Analysis of variance (ANOV A), 470, 473, 
487,489,521 
F tests on means and, 356-364 
with samples of equal size and, 356-359, 
391-393 
with samples of unequal size and, 356, 
359-364,393-396 
F tests of variance proportions and, 
426-427,432-433 
multiple regression/correlation approach 
to,426-427,432-433,457 
ANCOV A, see Analysis of covariance 
(ANCOVA) 
Anderson, R. B, xiii, 553 
Applebaum, M. I., 274, 554 
APV, see Analysis of partial variance (APV) 
Arcsine transformation of proportion, 
180-185,548 
Arkin, C. F., xiii, 553 
Association, chi-square tests and, see Chi
square tests 
Association in set correlation, 469,470,480 
bipartial, 469,480,498-500, 525 
partial, 469, 480, 493, 496, 523, 529 
semipartial, 469, 480, 516 
whole,469,480,482-493,515-523 
categorical with quantitative, 487-493, 
519-523 
quantitative with quantitative, 482-487, 
515-519 
Ball, A. D., xii, xiii, 558 
Bangert-Drowns, R. L., xi, xii, 553 
Baran, S. J ., xiii, xviii, 554 
Barcikowski, R. S., 274, 553 
Barrett, G. V., 100,553 
Bayesian, 456-457 
Beltramini, R. F., xii, 557 
Berelson, 286, 287, 553 
559

560 
Beta error, see Errors of statistical inference 
Binomial effect size display (BESD), 533, 534 
Bipartial analysis, 525-526 
Bipartial association, 469, 480, 498-500, 525 
Blalock, H. M., Jr., 75, 109, 180, 215, 223, 
226,379,553 
Boneau, C. A., 20, 553 
Bones, J ., xii, 553 
Borenstein, M., xiii, 553 
Brewer, J. K., xi, xiii, xviii, 553, 556, 557 
Budescu, D. V., 274,553, 554 
Campbell, J.D., 149,554 
Carson, K. P ., 100, 553 
Chalmers, T. C., xii, 555 
Chase, L. J ., xiii, xviii, 554, 556 
Chase, R. B., xiii, xviii, 554 
Chi-square tests, 175, 176, 180,215-271 
computational procedures for power and 
sample size for, 549 
contingency and effect size index and, 
216-217 
illustrative examples and, 250-252, 
270-271 
power tables for, 227-252 
sample size tables for, 252-271 
use of, 215-216 
degrees of freedom and, 217, 218, 221, 227 
goodness of fit and effect size index and, 
216-227 
illustrative examples and, 249-250 
power tables for, 227-252 
sample size tables for, 252-271 
use of, 215-216 
Christensen, J. E., xi, 554 
Christensen, C. E., xi, 554 
Cleary, T. A., 536,554 
Cliff, N., 489,554 
Coefficient of determination, 114, see also 
Correlation as proportion of variance 
Cohen, J ., xi, xii, xiii, xiv, xvii, xviii, xix, 
3-6, 14-16,20,23,41,43,44,52,56, 
68, 75, 78, 98, 109, 141, 146,202,274, 
282,286,363,393,403,405,407,408, 
411,413,424,425,426,429,432,433, 
435,437,438,440,443,444,456,460, 
467-474,477,478,487,488,491,493, 
494,496,497,500,507,517,519,521, 
523,532,537,540,542,551n, 552, 
553, 554, 555, 557, 558 
Cohen, P., xiv, xvii, 23, 75, 78, 109, 282, 
INDEX 
407,408,411,413,424-426,429,432, 
433,435,437,438,440,443,444,456, 
460,467,468,470,473,477,487,488, 
493,494,496,497,507,517,519,521, 
523,532,537,542,554 
Combs-Orme, T. D., xi, 557 
Contingency, chi-square tests for, see Chi-
square tests 
Contingency coefficient, 222-223 
Cooper, H. M., xii, 532,554 
Correlation 
effect size index and, see Effect size index 
product moment, 75-107,223,532 
computational procedures for power 
and sample size for, 545-546 
difference between means and, 23-24 
effect size index and, 77-83 
illustrative examples and, 96-107 
power tables for, 83-95 
proportion of variance and, 78-79, 
407-412 
sample size tables and, 99-105 
significance testing and, 76, 105-107 
use of, 75-77 
Correlation coefficients 
Cramer's, 223-224 
differences between, 109-143 
computation procedures for power and 
sample size for, 546-547 
effect size index for, 110-116 
illustrative examples and, 129-133, 
136-138 
power tables for, 116-129 
proportion of variance and, 114 
sample size tables and, 133-136 
significance testing and, 139-143 
use of tests for, 109-110 
fourfold point (phi), 184, 185, 223 
multiple, 407-414 
multiple partial, 411-413, 430, 457, 459 
multiple semipartial, 411-413,429,431 
partial, 429 
product moment, see Correlation 
semipartial, 430, 431 
transformation to z, table of, 112 
Correlation matrix, 470, 478-480 
Correlation ratio 
effect size index for F tests on means and, 
280-288 
multiple correlation and, 282, 411, 412, 
415

INDEX 
Costello, C. G., 175,555 
Cottril, S.D., xiii, xiv, 558 
Covariance, analysis of, see Analysis of 
covariance (ANCOV A) 
Covariance matrices, 470 
Cox, D. R., 8, 554 
Cramer, E. M., 468,554 
Crane, J. A., xi, 554 
Criterion, significance, see Significance crite-
rion 
Cronbach, L. J ., 27, 554 
Cureton, E. E., 282, 554 
Curvilinear relationship, 425,431,443-444 
Dalal, S. N., 56,557 
Dallal, G. E., xiii, 555 
Daly, J. A., xi, 555 
David, F. N., 545,546,555 
Davidson, P. 0., 175,555 
Davis, K. L., xii, 558 
Dawson, G. 0., xi, 558 
Degrees of freedom 
chi-square tests and, 217,218,221,227, 
252,268 
F tests on means and, 355, 367, 390 
F tests on proportion of variance and, 
408-409,414-415,444-445 
sample size tables and, 252, 268, 390, 
444-445 
Difference score, 538-539 
Discriminant analysis, 492-493, 519 
K-group, 487 
2-group, 491, 522 
Dixon, W. F., 544,555 
Dyer, F. J., xii, 556 
Eber, H., 468,470,478, 491,555 
Edwards, A. L., 19, 180,215,217,364,367, 
370,394,555 
Edwards, J. E., 100,557 
-Effect size, 8-14 
detectable, 1 S, 393 
equiprobability and, 224-226 
as function of significance criterion, sam-
ple size, and power, IS 
negligible, 16 
as percent nonoverlap, 21-27,66 
power analysis and, 531-535 
power and, 10-11,14-15 
power as a function of, 27-38, 83-95, 
561 
116-129,150-163,185-198,227-248, 
289-356,414-424 
"pure" measures of, 532 
reliability and, 536-537 
sample size as function of, 51-55,99-102, 
133-135,166-168,204-206,252-268, 
381-390,444-457 
setting, 478-481 
small, medium and large, 477-478 
Effect size index 
chi-square tests and, 216-227 
contingency tests and, 218-224 
goodness of fit and, 217-218 
size of values and, 224-227 
differences between correlation 
coefficients and, 110-116 
size of differences and, 113-116 
table for, 111 
differences between means and, 20-27, 
543-544 
correlation and, 23-24 
as percent nonoverlap, 21-23 
proportion of variance and, 23-24,45 
size of differences and, 24-27 
differences between proportions and, 
180-185 
size of differences and, 184-185 
table for, 181 
F tests on means and, 274-288 
correlation ratio and proportion of vari
ance and, 281-284 
size of values and, 284-288 
standardized range of means and, 
276-280 
F tests of variance proportions in multiple 
regression/correlation analysis and, 
410-414 
size of values and, 412-414 
operational effect size definitions, 480-481 
product moment correlation and, 77-83 
proportion of variance and, 23-27, 45, 
78-83,223,280-288,410-414 
sand, 474, 475 
set correlation and, 473-481 
significance testing and, 17,66-68, 105, 
139-140,209-210 
sign test and, 147-150 
size of values and, 78-81 
Equiprobability 
effect size and, 224-226 
test for, 217-218

562 
Error models 
association in set correlation and, 470, 480 
factorial design multivariate analysis of 
covariance and, 511 
factorial design multivariate analysis of 
variance and, 505 
Errors of statistical inference 
Typel,4-5, 19,53,56 
Type II, 5, 19, 51-53, 55-56, 99 
Ewen, R. B., xii, 141, 146,558 
Factorial design, 440-442 
F tests of variance proportions and, 
440-442, 463-464 
F tests on means and, 356, 364-367, 
396-403 
multiple regression/correlation approach 
and,463-464 
multivariate analysis of covariance 
for determining power, 511-514 
for determining sample size, 529-530 
multivariate analysis of variance 
for determining power, 505-511 
for determining sample size, 528-529 
Fagley, N. S., xiii, 555 
Findley, M., xii, 554 
Fisher, R. A., xii, 1, 10,482,489,555 
Fiske, D. W., 174,555 
Flury, B. K., 490,555 
Forecasting efficiency, 114-116 
Forsyth, R. A., 537,555 
Fowler, R. L., 16,555 
Freiman, J. A., xii, 555 
Friedman, H., xii, 282,555 
F tests of variance proportions in multiple 
regression/correlation analysis, 
407-465 
computation procedures for power and 
sample size for, 550-551 
effect size index and, 410-414 
correlation ratio and, 411-412 
multiple, multiple semipartial and multi
ple partial correlation and, 411-414 
size of values and, 412-414 
power tables for, 414-444 
analysis of covariance and, 429, 
432-436,438 
analysis of variance and, 426-427, 
432-433 
curvilinear regression and, 425, 431, 
443-444 
INDEX 
factorial design and, 440-442 
illustrative examples and, 424-444 
sample size from )1. tables for, 444-465 
analysis of covariance and, 458-460 
analysis of variance and, 457, 463-464 
curvilinear regression and, 458, 464-465 
factorial design and, 463-464 
illustrative examples and, 446-465 
significance testing and, 408-409 
use of, 407-409 
F tests on means, 273-406 
computational procedures for power and 
sample size for, 550-551 
effect size index and, 274-288, 355, 390 
correlation ratio and proportion of vari
ance and, 280-288 
size of values and, 284-288 
standardized range of means and, 
276-280 
power tables for, 289-354 
analysis of covariance and, 379-380 
analysis of variance with samples of 
equal size and, 356-359 
analysis of variance with samples of un-
equal size and, 356, 359-364 
degrees of freedom and, 355, 367 
effect size and, 348 
factorial and other complex designs and, 
356,364-367 
illustative examples and, 357-359 
sample size and, 355 
significance criterion and, 355 
tests of interactions and, 356, 369-379 
sample size tables for, 381-389 
analysis of covariance and, 403 
analysis of variance with samples of 
equal size and, 391-393 
analysis of variance with samples of un
equal size and, 393-396 
factorial and other complex designs and, 
396-403 
illustrative examples and, 391-403 
significance testing and, 403-406 
use of, 273-274 
weighting of means and, 359-362 
Fruchter, B., 80, 114, 180, 223,555 
Getzels, J. W ., 80, 555 
Ghiselli, E. E., 80, 555 
Gigerenzer, G., xii, xiii, xiv, 555 
Glass, G. V., xii, 555

INDEX 
Goodness of fit, chi-square test for, see Chi-
square tests 
Govindarajulu, Z., 549,551,552,556 
Graybill, F. A., 546, 555 
Guilford, J.P., 80, 114, 180,223,555 
Haase, R. F., xi, xii, xiii, 555 
Hall, J. C., xii, 555 
Harrell, M. S., 26, 556 
Harrell, T. W., 26, 556 
Hartley, H. 0., 546, 557 
Haynam, G. E., 549,551, 552,556 
Hays, W. L., II, 19, 75, 100, 109, 180,215, 
216,217,222,223,250,273,282,364, 
310,556 
Hedges, L. V ., xii, 66, 556 
Hexamer, A., xi, 555 
Hierarchical analysis, 500-505, 526-530 
Homoscedasticity, 75, 78, 99, 109 
Hotelling, H., 490, 522,556 
Hotelling's t2, 522-523 
Hunter, J. E., xii, 100,556,558 
Husen, T., 26, 556 
Interactions, 273, 274 
power tables for, 355, 356, 369-379 
sample size tables for, 396-403 
Jackson, G. B., xii, 556 
Jackson, P. W., 80,555 
Jennings, E., 407, 558 
Jensen, A. R., 80, 556 
Jones, B. J ., xi, 556 
Jones, L. V., 174,555 
Judd, C. M., xi, 556 
Kahneman, D., xv, 558 
Katzell, R. A., xii, 556 
Katzer, J., xviii, 556 
Kelly, F. J., 407,557 
Kenny, D. A., xi, 556 
Koele, P., 274,556 
Kraemer, H. C., xii, 66,556 
Kroll, R. M., xviii, 556 
Kuebler, R. R., xii, 555 
Laubscher, N. F., 550,551,556 
Lehmer, E., 550,551,556 
Leone,F.C.,549,55l,552,556 
Lev, J., 268,558 
Levenson, R. L., xii, 556 
Levin, J. R., 537, 556 
Lynn, R. L., 536, 554 
LoVerde, M.A., 100,557 
MacKinnon, W.J., 146,556 
McGaw, 8., xii, 555 
McNeil, J. T., 407,557 
McNeil, K. A., 407, 557 
563 
Mahalanobis, P. C., 490, 522, 556 
MANCOV A, see Multivariate analysis of 
covariance (MANCOV A) 
MANOV A, see Multivariate analysis of vari-
ance (MANOV A) 
Massey, F. J., Jr., 544,555 
Maxwell, S. E., 537, 556 
Mean difference, comparability of effect size 
for correlation with, 81-83 
Means 
F tests on, see F tests on means 
proportions as, 179 
standardized range of effect size index 
and, 276-280 
t test for, see t test 
weighting of, F tests and, 359-362 
Meta-analysis, 532 
Milligan, G. W., 549,557 
Mobs, R. C., xii, 558 
Multiple regression/correlation analysis, 
401-465 
computational procedures for power and 
sample size for, 55 l-552 
effect size index and, 410-414 
power tables for, 414-444 
analysis of covariance and, 429, 432-436 
analysis of variance and, 426-427, 
432-433 
curvilinear regression and, 425, 431, 
443-444 
factorial design and, 463-464 
illustrative examples and, 424-444 
sample size from >.tables for, 444-465 
analysis of covariance and, 458-460 
analysis of variance and, 457 
curvilinear regression and, 458, 464-465 
factorial design and, 463-464 
illustrative examples and, 446-465 
significance testing and, 408-409 
use of, 407-409 
Multivariate analysis, significance testing in, 
469-471 
Multivariate analysis of covariance 
(MANCOV A), 467, 493

564 
factorial design 
for determining power in set correlation, 
Sll-514 
for determining sample size in set corre
lation, 529-530 
K-group,496-498,524-S2S 
Multivariate analysis of variance 
(MANOVA), 467 
factorial design 
for determining power in set correlation, 
SOS-Sll 
for determining sample size in set corre
lation, 528-529 
K-group,487-493,Sl9-523 
2-group, 490-491 
Hotelling's T2 and, 522-523 
Nee, J. C. N., 468,470,472,478,491,552, 
554 
Neyman, J ., 10, 557 
Nicewander, W. A., 468,554 
Noncentrality parameter, 481 
Null hypothesis 
testing, in multivariate analysis, 469-471 
"proving,"l6-17, 58, 104, 208, 461 
rejection and nonrejection of, 2-6 
Oakes, M., xii, 533, 557 
Olkin, I., xii, 556 
Olson, C. L., 469-471,557 
Orme, J. G., xi, 557 
Ottenbacher, K., xi, 557 
Overall, J. E., 56,408,557 
Owen, D. B., 180,275,403,544,545,547, 
550,557 
Owen, P. W ., xi, xiii, 553 
Ozer, D. J., 100,532,557 
Partial association, 469, 480, 493, 496, 523, 
529 
Pearson, E. S., 10, 546, 557 
Pearson product moment correlation, see 
Correlation 
Pedhazur, E. J., 407,467,557 
Pennick, J. E., xi, xiii, 557 
Peters, C. C., 282, 557 
Peterson, R. A., xii, 557 
Power 
basis of .80 convention for, 53-56 
computation of tables for, 543-552 
desired, 14, 53, 77 
sample size tables and, 53-56, 99, 100, 
INDEX 
133,135-136,169-170,204,206,268, 
390, 444-445 
effect size and, 1 0-ll 
as function of significance criterion, effect 
size and sample size, 14 
in set correlation, determining, 482-514 
Power analysis, 1 
types of, 14-16 
issues in, 531-542 
effect size, 531-535 
"qualifying" dependent variables, effi
cacy of, 537-542 
reliability, role of, 535-537 
Precision, sample size and, 6-8 
Proportions 
as arithmetic means, 179 
chi-square tests and, see Chi-square tests 
differences between, 179-213 
computational procedures for power 
and sample size for, 548-549 
effect size index and, 180-185 
power tables for, 185-204 
sample size tables for, 204-209 
significance testing and, 209-213 
use oftests for, 179-180 
test that proportion is .SO, see Sign test 
transformation, arcsine, table of, 183 
variance, see F tests of variance 
proportions in multiple 
regression/ correlation analysis 
Qualification, 537-542 
difference score and, 538-539 
regression adjustment and, 539-541 
Raju, N. S., 100,557 
Rao, C. R., 470, 557 
Rao F test, 470-471 
Reed, J. F.III, xii, 558 
Regression, curvilinear, 425,431,443-444, 
447,458,464-465 
Regression adjustment, qualification and, 
539-541 
Regression coefficients, 76-77, 100, 430 
Reliability 
effect size and, 536-537 
power analysis and, 535-537 
size of correlational effects and, 79-81 
Riedwyl, H., 490, 555 
Rosenthal, R., 185, 533-534, 558 
Rossi, J. S., xiii, xiv, 558 
Rossi, S. R., xiii, xiv, 558

INDEX 
Rothpearl, A. B., xii, 558 
Rubin, D. B., 185, 533-534,558 
Rush, D., 500, 558 
Sample size 
computation procedures for tables of, 
544-551 
forms of qualification and, 538 
as function of effect size, significance cri
terion, and power, 14-15 
power and, 7-8 
power tables and 
chi-square tests and, 226, 249 
differences beween correlation coeffi-
cients and, 129 
differences between proportions and, 198 
F tests on means and, 355 
F tests on variance proportions in multi
ple regression/correlation analysis 
and,415 
product moment correlation and, 83 
sign test and, 151 
t tests for means and, 40 
precision of sample results and, 6-8 
in set correlation, determining, 514-530 
analysis of covariance and, 523-526 
analysis of partial variance and, 523-526 
factorial design MANCOV A and, 
529-530 
factorial design MANOV A and, 
528-529 
hierarchical analysis and, 526-528 
whole association and, 515-523 
small, and chi-square tables, 249 
unequal in difference between two correla
tion coefficients and, 130-131, 
137-138, 141-12 
in F tests on means and, 359-364, 
393-396,405-406 
between means and, 20, 42-43, 59-61, 
69-70 
between proportions and, 200-202, 
207-208,210-211 
Sample size tables 
chi-square tests and, 252-271 
differences between correlation 
coefficients and, 133-138 
between proportions and, 204-209 
F tests on means and, 380-403 
product moment correlation and, 99-105 
sign test and, 166-175 
t test for means and, 52-71 
Sawyer, A. G., xii, xiii, 558 
SC, see Set correlation (SC) 
Scheffe, H., 20, 43, 71,274,558 
Schmidt, F. L., xii, 100,556, 558 
Sedlmeier, P., xii, xiii, xiv 
Semipartial association, 469,480,516 
Set correlation (SC), 467-530 
association in, 469, 470, 480 
bipartial, 469, 480, 498-500, 525 
partial, 469,480,493,496, 523, 529 
semipartial, 469,480, 516 
whole, 469,480,482-493, 515-523 
determining power in, 482-514 
analysis of partial variance and 
covariance and, 493-500 
565 
factorial design multivariate analysis of 
covariance and, 511-514 
factorial design multivariate analysis of 
variance and, 505-511 
hierarchical analysis and, 500-505 
K-group multivariate analysis of 
covariance and, 493, 496-498 
K-group multivariate analysis of vari
ance and, 487-493 
whole association and, 482-493 
effect size index and, 473-481 
as multivariate generalization of multiple 
regression and correlation analysis, 
467-468 
sample and population values of R2 y •••• 
472-473 
sample size, determining, 514-530 
analysis of covariance and, 523-526 
analysis of partial variance and, 523-526 
factorial design multivariate analysis of 
covariance and, 529-530 
factorial design multivariate analysis of 
variance and, 528-529 
hierarchical analysis, 526-528 
whole association, 515-523 
Shea, P. J., xiii, 558 
Siegel, S., 146, 558 
Significance criterion, 2-6 
directionality of, 5-6 
as function of samples size, power and ef
fect size, 15-16 
Significance testing, 17,469-471 
power tables and differences between cor
relation coefficients and, 139-143 
F tests on means and, 403-406 
product moment correlation and, 76, 
105-107

566 
between proportions and, 209-213 
sign test and, 175-178 
t test for means and, 66-74 
Rao F test, 470-471 
of variance proportions in multiple 
correlation/regression analysis, 
408-409 
Wilks' L, 470, 523, 528 
Sign test, 145-178,202 
computational procedures for power and 
sample size for, 547-548 
effectsizeindexand,l47-150, 151 
size of values and, 147-150 
power tables for, 150-166 
effect size index and, 151 
illustrative examples and, 164-166 
sample size and, 151 
significance criterion and, 150-151 
sample size tables for, 166-175 
desired power and, 169 
effect size and, 169 
illustrative examples and, 170-175 
significance criterion and, 169 
significance testing and, 175-178 
use of, 145-147 
Slaichert, W., xii, 558 
Smith, H., xii, 555 
Smith, W ., xii, 555 
Sodt, J ., xviii, 556 
Solomon, G. S., xii, 555 
Spiegel, D. K., 408, 557 
Standard error 
assessment of precision and, 6-7 
of estimate, 114 
Stein, z. A., 500,558 
Steiner, G. A., 286,287,553 
Stevens, J. P ., 469, 558 
Struening, E. L., 363,554 
Subkoviak, M. J., 537,556 
Super, D. E., 26,558 
Susser, M., 500,558 
Symmetrical binomial cumulative distribu
tion, see Sign test 
Tang, P. C., 550, 558 
t distribution, 19-20, 43, 76 
Tiku, M. L., 551, 552, 558 
Toft, C. A., xiii, 558 
Tolman, R. M., xi, 557 
t test for a correlation coefficient, 76 
ttest for means, 19-74,75 
computation procedures for power and 
sample size for, 543-545 
effect size index for, 22-27 
INDEX 
relationship to correlation and propor
tion of variance, 23-24 
size of values and, 24-27 
power tables for, 27-52 
effect size and, 27, 40 
illustrative examples and, 38-52 
sample size and, 40 
significance criterion and, 27 
sample size tables and, 52-66 
effect size and, 53 
illustrative examples and, 56-66 
significance criterion and, 53 
significance testing and, 66-74 
use of, 19-20 
Tucker, R. K., xviii, 554 
Tversky, A., xv, 558 
Urry, V. W., 100,558 
Van Voorhis, W. R., 282, 557 
Variance 
analysis of, see Analysis of variance 
(ANOVA); F tests on means 
analysis of via multiple 
regression/ correlation analysis, 
426-427,432-433,440,457,463-464 
F test of, see F tests of variance propor
tions in multiple 
regression/ correlation analysis 
generalized, 469 
mean difference and, 81-83 
proportion of, 24, 472 
correlation coefficient and, 78-81 
correlation ratio and, 280-288 
differences between correlation coeffi-
cients and, 114 
effect size and, 532-533, 535 
effect size index and, 24, 25, 45, 223, 
280-288,408-414,474,478 
Waechter, D. M., xii, 555 
Wald, A., 174, 558 
Walker, H., 268, 379,558 
Ward, J. H., Jr., 407,558 
Wechsler, D., 26, 148, 149, 558 
Welkowitz, J., xii, 141, 146,558 
Whole association, 469, 480, 482-493, 
515-523 
categorical with quantitative, 487-493, 
519-523

INDEX 
quantitative with quantitative, 482-487, 
515-519 
Wilks, S. S., 470,471,473,477, 523, 528, 
558 
Wilks' L (lambda), 470, 523, 528 
567 
Williams, R. H., 537,558 
Winer, B. J., 273,364,367,370,379,558 
Wooley, T. W., xi, xii, 558 
Zimmerman, D. W ., 537, 558