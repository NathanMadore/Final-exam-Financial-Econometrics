# Financial Econometrics (MATH 60231A, HEC Montréal, Fall 2026): full lecture material

This file contains the text of all lecture slides of the course, in order, one Part per lecture topic. It is meant to give a complete picture of the course material.

**How to read it**
- `## headings` are the sections of a topic; `### headings` are slide titles. `[L7 · slide 8]` cites lecture 7, slide 8 (appendix slides: `A.6`).
- The text was extracted automatically from PDF slides. **Formulas are scrambled**: subscripts, superscripts and fractions are often split off and placed on the next lines (e.g. `y =it α +i β f +i t ε it` stands for y_it = α_i + β_i′ f_t + ε_it). Reconstruct them from context and standard econometric notation.
- Charts are reduced to their labels and captions; axis numbers were removed.
- Each Part opens with its reading list: the exam also covers these readings.

**Topics**
0. Course overview and why financial econometrics
1. Nonparametrics & Simulation
2. Modeling Risk
3. Elements of Machine Learning
4. Forecasting with ARs and VARs
5. Forecast Evaluation
6. Unit Roots and Cointegration
7. Factors and Principal Components
8. Pricing Financial Assets
9. Maximum Likelihood
10. GARCH
11. Causality

---

# Part 0: Course overview and why financial econometrics

### why financial econometrics?  
*[L0 · slide 7]*

why financial econometrics?

the idea is not complicated: many basic econometric models do not apply to financial data

much of our data violate the assumptions of those models

for example, time-series regressions on prices violate homoscedasticity and the absence of autocorrelation

### 1  
*[L0 · slide 8]*

reminder: assumptions for OLS inference.

why financial econometrics?

y = Xβ + ε

, linear in the parameters.  : the linearity: observations of the outcome,  : the regressors,  : the coefficients,  : the errors

X

β

y

ε

T

E[ε ∣ X] = 0 zero conditional mean: independence of the errors from

. this is weaker than X

no perfect collinearity: transpose of  . some collinearity is allowed

invertible, with   the

X

X X′

X ′

homoskedasticity and no autocorrelation: needed for the usual standard errors, not for unbiasedness

normality: needed only for exact small-sample inference. with large   the CLT applies

T

random sampling, or weak dependence in time series: what the LLN and CLT require

many of these are violated in finance

### why financial econometrics?  
*[L0 · slide 9]*

Apple stock example.

I am going to use Apple stock as an example. the data:

AAPL daily closing price in USD, adjusted for splits and dividends (Yahoo Finance) · 2012-01-03 to 2026-10-15 · 3,718 trading days, T = 3,717 daily log returns

### Apple stock example: price  
*[L0 · slide 10]*

adjusted close (USD)

why financial econometrics?

// AAPL daily closing price in USD, adjusted for splits and dividends (Yahoo Finance) · 2012-01-03 to 2026-10-15 · 3,718 trading days, T = 3,717 daily log returns

the series is adjusted for splits and dividends. the unadjusted price has jumps at the 2014 and 2020 splits that are not returns

### Apple stock example: price ACF  
*[L0 · slide 11]*

a u t o c o r r e l a t i o n   o f   P t

why financial econometrics?

lag (days)

15

20

//  : autocorrelation of the AAPL price   on day   at lag  , 1 to 20 trading days ·

k

t

ρ^k

P  t

the sample mean · dashed:

±1.96/

T

, the 5% band for zero autocorrelation

=ρ^k

∑t>k

(P   − t

Pˉ

)(P   − t−k

Pˉ ∑t ) /

(P   − t

)Pˉ 2 Pˉ ,

### Apple stock example: returns  
*[L0 · slide 12]*

daily log return

why financial econometrics?

// AAPL daily log returns

r   =t

ln(P  /P  ) t−1 t

, one point per trading day, same sample as the price chart

### Apple stock example: return ACF  
*[L0 · slide 13]*

a u t o c o r r e l a t i o n   o f   r t

why financial econometrics?

lag (days)

15

20

// autocorrelation of the AAPL daily log return   at lags of 1 to 20 trading days ·

r  t , the 5% band for zero autocorrelation

T

sample mean · dashed:

±1.96/

=ρ^k

∑t>k

(r   − t

rˉ )(r

t−k

−

rˉ ∑t ) /

(r   − t

)rˉ 2

,   the

rˉ

### Apple stock example: OLS regression  
*[L0 · slide 14]*

y   =t

c + ϕ   y

1

t−1

+

ϕ   y 2

t−2

+

ε  , t

y   = t

P   or r t

t

why financial econometrics?

//  : the price or the log return on day   ·  : the constant ·

t

c

y  t

ϕ  , ϕ 2 1

: the coefficients on the two lags ·  : the error

ε  t

lag 1

lag 2

constant

T

R2

price

P  t

1.022

(0.016)

-0.021

(0.016)

0.030

(0.055)

3,716

0.999

log return

rt

-0.035**

(0.016)

0.005

(0.016)

0.00092//*

(0.00029)

3,715

0.001

// OLS of   on only (//* p<0.01 ** p<0.05 * p<0.10); the price regression is close to a unit root, so its t-tests are not valid

, AAPL daily, same sample as the price chart. standard errors in parentheses. stars for the return regression

and

t−2

t−1

y  t

y

y

### Apple stock example: risk  
*[L0 · slide 15]*

how do we define risk in finance? it is often measured as the standard deviation of returns

what does the standard deviation of returns represent? is it a true representation of risk?

the standard deviation treats large positive and large negative movements in the same way

an investor would not call a stock with only large positive movements risky

so we use measures closer to what investors care about: value at risk, expected shortfall, coherent risk measures (lecture 02)

this is why financial econometrics has developed into a field of its own

why financial econometrics?

### Apple stock example: returns, again  
*[L0 · slide 16]*

daily log return

why financial econometrics?

// AAPL daily log returns

r   =t

ln(P  /P  ) t−1 t

, one point per trading day, same sample as the price chart

### course outline and website  
*[L0 · slide 17]*

let’s take a minute to look at the course outline and the course website on ZoneCours, so that we are all on the same page

specifics for this course

### readings and lectures  
*[L0 · slide 18]*

I expect you to do the readings before class

doing the readings before class means you can discuss the material and follow what I am talking about

I will not force discussions. if they happen, they happen, depending on how prepared you are

if nobody asks questions or discusses the material, this class is only lectures

a lot of discussion and questions is fine. I adjust the material and topics, and cut material if needed

each week’s slides indicate what the focus is and should be, for the readings too. this is why slides are posted before each lecture

specifics for this course

### old school: textbooks  
*[L0 · slide 19]*

HMPY

Hurn, Martin, Phillips & Yu (2020), Financial Econometric Modeling, OUP. used more than any other textbook. up to date, clear and comprehensive. ebook available, also on reserve at the library

Ruppert & Matteson

Statistics and Data Analysis for Financial Engineering (2015), Springer. slightly more technical than HMPY. full PDF available from the library

Tsay

Analysis of Financial Time Series (2010), Wiley. covers time series only. the most mathematical of the three. available online from the HEC library

specifics for this course

### specifics for this course  
*[L0 · slide 20]*

questions: four options.

ask me during the lecture

talk to the TA, Mohamed. he is your best resource for your Python code

send me an email. I usually reply quickly

book a meeting with me, in my office or online. don’t be shy

### specifics for this course  
*[L0 · slide 21]*

who to ask what.

the material in the readings and the lectures: generally me

the grading: generally the TA. I grade the final exam

the homework and the coding: Mohamed

the final exam: nobody. we do not answer questions once the exam has been released, so ask before

### specifics for this course  
*[L0 · slide 22]*

academic integrity.

I do not tolerate cheating. I report every case to the office of academic integrity, and the consequences can be severe

HEC’s Règlement sur les infractions de nature académique applies to text and code: cite code, text and ideas taken from others, including generative AI

do not share your solutions with other groups or with future cohorts, online or in a private repository, and do not use solutions from past cohorts

do not work in groups when an assignment is individual, and do not use answers found with search engines

do not resubmit work done for a previous course or professor, even in part

AI is allowed. you are responsible for everything you submit, whoever or whatever wrote it: cite it, and be ready to explain and reproduce it yourself

### specifics for this course  
*[L0 · slide 23]*

topics and material.

not every topic is covered in class. you need to read the books and the assigned readings

I cover as much as I can, but I cannot cover every detail

I can almost guarantee an exam question on a topic that is in the readings but was not covered in the lecture

using the slides alone will not be sufficient

this is a master’s course: you will need to do some of the legwork to understand the material

### specifics for this course  
*[L0 · slide 24]*

assignments.

homework · 4 · 40%

group assignments. get data, program the analysis, interpret the results. typeset report with runnable, annotated Python

case studies · 2 · 30%

individual. apply the material from the homework, with the focus on interpretation. no single correct answer

final exam · 30%

individual. date and time on ZoneCours. covers the slides, the lectures and the assignments

### specifics for this course  
*[L0 · slide 25]*

the exam.

I do not teach to the exam. the focus is on understanding and applying the material, which means understanding the intuition

practice questions, homework and in-class examples will not be identical to the exam questions

you will not see the same question with different numbers

### workload  
*[L0 · slide 26]*

specifics for this course

MSc guidelines: 1 credit hours course is

4 × 45 = 180

= 45

hours of work, so this 4-credit

lectures:

12 × 3 = 36

hours, which leaves

180 − 36 = 144

hours

at 20 hours per homework: notes and prepare for the final exam

144 − 4 × 20 = 64

hours to review the

### specifics for this course  
*[L0 · slide 27]*

risk and return.

finance is about risk and return. this course shows how to quantify both. quantifying them means

1.

measuring them

2.

predicting them

3.

decomposing them: understanding what contributes to them

4.

understanding what causes them

things get more sophisticated and complex as we move from 1 to 4

### specifics for this course  
*[L0 · slide 28]*

lectures 1 and 2: measuring risk.

lecture 01 · today

introduces the tools we will need: order statistics, some simple and robust statistical tests, and measuring uncertainty by simulation (shuffles, bootstrap)

lecture 02

sophisticated measures of risk. value at risk (VaR) and how it relates to the quantiles of a distribution. unconditional vs conditional VaR and how to estimate both. backtesting, our first example of diagnostic testing: diagnostic tests make sure that our data analysis does what it should. the case with only two outcomes (0 or 1), where we only need probability that the 0/1 outcome  , e.g. a VaR hit, is 0

Pr(x = 0)

, the

x

### specifics for this course  
*[L0 · slide 29]*

lectures 3 and 4: prediction.

lecture 03

basic elements of machine learning. overfitting, which grows with the number of series in the model, shrinkage to counteract it, and cross-validation as a kind of backtesting

lecture 04

tools to model time series. unlike cross-sectional data, time series have a natural ordering that gives rise to dynamics. AR models for a single variable, VAR models for systems of variables

### specifics for this course  
*[L0 · slide 30]*

lectures 5 and 6: prediction.

lecture 05

n

forecasts.  -period forecasts from a one-period model, forecast reliability and uncertainty, diagnostic tests for forecasts

lecture 06

unit roots, a hard problem we overlook in lecture 04. the problems they cause, how to test for them, and the VECM: how it relates to our other dynamic models, and the intuition behind it

### specifics for this course  
*[L0 · slide 31]*

lectures 7 and 8: factors.

lecture 07

two ways to construct factors: principal components replace many variables with a few linear combinations of them; cross- sectional regression builds them from repeated OLS regressions. application to movements in the yield curve

lecture 08

asset pricing. the role of factors in asset pricing models, ways of identifying factors, and how to test the resulting models

### specifics for this course  
*[L0 · slide 32]*

lectures 9 and 10: risk.

lecture 09

maximum likelihood. the likelihood function as a measure of fit, estimation by maximising it, and testing

lecture 10

GARCH. time-varying risk, which we do not observe directly, estimated by maximum likelihood. how AR and GARCH dynamics compare, and popular variations of GARCH, including multivariate ones

### specifics for this course  
*[L0 · slide 33]*

lectures 11 and 12: causality, review.

lecture 11

causal effects, the fourth type of quantifying, with a key role in corporate finance and in regulation. causation vs correlation, experiments vs observational data, a framework for what we want to measure, difference-in-differences and regression discontinuity. the 2021 Nobel prize (Card, Angrist, Imbens)

lecture 12

pre-exam review

### specifics for this course  
*[L0 · slide 34]*

notation.

I follow the notation of the textbooks or of the papers we read. when they differ, I usually use the paper’s

the differences are inconsequential to the models. mathematics is a language; Greek letters out of context mean nothing

time spent understanding the models is more useful than time spent memorising the symbols


## Appendix (technical details)

### A.1 the OLS estimator  
*[L0 · A.1]*

=β^

arg

min b

(y −

Xb) (y −′

Xb) ⇒ X X   =

′ β^ X y ⇒′

=β^

′

(X X) X y

−1

′

=β^

′

(X X) X (Xβ +

−1

′

′ ε) = β + (X X) X ε

−1

′

E[

∣β^ X] = β + (X X) X E[ε ∣

−1

′

′

X] = β

//  : a candidate coefficient vector ·

b

arg min  b

: the   that makes the sum of squared residuals smallest

b

assumption 3 makes line 3

′ (X X)

−1

exist, 1 gives line 2 and 2 gives

in finance, mostly 4 and 6 are violated. causal questions (lecture 11) violate 2

homoskedasticity and normality are not used here. they enter through the variance,   the error variance, and its distribution:

σ2

Var(   ∣β^ X) = σ (X X)

2

′

−1

### A.2 worked example: what does unbiasedness need?  
*[L0 · A.2]*

which assumption is needed for the OLS estimator   to be unbiased?

β^

a. normal errors

b. homoskedastic errors

c. E[ε ∣ X] = 0

d. no autocorrelation in the errors

answer: c, together with linearity and no perfect collinearity. assumptions 4 and 5 matter for the standard errors and for exact inference

### A.3 simple and log returns  
*[L0 · A.3]*

R   =t

t

P   − P t−1 P t−1

,

r   = t

ln

P  t P t−1

=

ln(1 + R  )t

ln(1 + R  ) =t

R   −t

2 ⋯ ≈ R   for small R 1 R   +2 t t

t

ln

P t+k P  t

=

r

+t+1

r

+t+2 ⋯ + r

t+k

log returns add over time: the return over a holding period of k

days is the sum of the   daily returns

k

simple returns add across assets: a portfolio return is the weighted sum of simple returns, not of log returns

at daily frequency the two are close. this course uses log returns unless stated otherwise

### A.4 reading the price and return charts  
*[L0 · A.4]*

price ACF: all autocorrelations are close to one. today’s price is the best forecast of tomorrow’s price, and the series is not stationary (lecture 06)

returns: no trend. large moves cluster in time: 2020, 2022, 2025

return ACF: a small negative autocorrelation at lag 1 and little after. returns are close to unpredictable from their own past

### A.5 worked example: price or return?  
*[L0 · A.5]*

y

y  t

regress   on the return. guess the lag-1 coefficient and the   of each regression

, once with the price and once with

and

R2

t−2

t−1

y

answer: price: lag 1 = 1.022,   = 0.999. return: lag 1 = −0.035,   = 0.001. the full table is on the main slide

R2

R2

y  t

with a lagged   as regressor, strict exogeneity fails: OLS is biased in finite samples, but consistent when the errors are serially uncorrelated

### A.6 reading the regression table  
*[L0 · A.6]*

the same regression for both series:   on

y  t

y

t−1

, y

t−2

R =2

R =2

0.999

for the price

0.001

for the return

the two fits mean different things

the price regression is not a good forecasting model. the lag- 1 coefficient is about one, a near unit root: the fit comes from persistence, and the usual standard errors do not apply (lecture 06)

the return regression says that almost nothing is predictable from yesterday’s return. this is what we expect at daily frequency (lectures 04 and 05)

levels and changes are different objects. a high in-sample on levels is not evidence of a useful forecast

R2

most of this course works with returns, not prices

### A.7 summary statistics  
*[L0 · A.7]*

statistic

observations

T

mean

standard deviation

skewness

excess kurtosis

minimum

maximum

mean, annualised (×252)

sd, annualised (×√252)

// AAPL daily log returns.

1 ∑t ≈ T adjusted). mean and sd per trading day, same sample as the price chart

, skewness

1 ∑t T −1

1 ∑t T

(r   − t

s =2

=rˉ

)rˉ 2

,

r t

3 z t

, excess kurtosis

value

1 ∑t ≈ T

4 z   − t

3

with

z   =t

(r   −t

)/srˉ

(scipy, small-sample

### A.8 absolute returns  
*[L0 · A.8]*

a u t o c o r r e l a t i o n   o f   |  | r t

lag (days)

15

20

// autocorrelation of the absolute AAPL return

∣r  ∣t , the 5% band for zero autocorrelation

dashed:

±1.96/

a   =t

T

at lags of 1 to 20 trading days ·

∣r  ∣t returns are not predictable, but their size is: autocorrelated at every lag. volatility clustering (lecture 10)

is

=ρ^k

∑t>k

(a   − t

aˉ

)(a

t−k

−

aˉ ∑t ) /

(a   − t

)aˉ 2

·

### A.9 homework 1  
*[L0 · A.9]*

HW1 is released this week

problem 1, a descriptive report on a stock of your choice, uses today’s material. the Apple example today is the template

problems 2 to 4 (value at risk, coverage and runs tests, simulation, bootstrap) use lectures 01 and 02

lecture 02 is next week. start the data pull and the report this week

dates and the case list are on ZoneCours

### A.10 why each OLS assumption matters  
*[L0 · A.10]*

one small example per assumption: what goes wrong when it fails. simulations and the Apple data, seed 60231. the numbers come from notebooks/ols_assumptions.py

A.11 linearity: a line through a kink

A.12 zero conditional mean: an omitted market factor

A.13 no perfect collinearity: the dummy trap, simple and log returns

A.14 homoskedasticity, no autocorrelation: naive and robust SE

A.15 normality: small samples, fat tails, skewness

A.16 weak dependence: spurious regression of random walks

A.17 which assumptions each result needs

### A.11 linearity: a line through a kink  
*[L0 · A.11]*

y = max(x, 0) + u,

x ∼ N (0, 1),

2 u ∼ N (0, 0.2 )

a call payoff on x

//  : the error term

u

true, below the strike (

x < 0

)

true, above the strike (

x > 0

)

OLS slope,   on

y

x

OLS slope,   on

y

max(x, 0)

// simulated data with a kink at the strike max(x, 0)

recovers the slope above the strike

effect of   on

x

y

x = 0

, T = 1,000, seed 60231. one straight line averages the two true slopes; the regression on

one line gives one slope, about halfway between the two true effects: wrong on both sides of the strike

linear means linear in the parameters.   on OLS and recovers the effect

y

max(x, 0)

is still

### A.12 zero conditional mean: an omitted factor  
*[L0 · A.12]*

r   =t

1.0 m   +t

0.5 s   +t

u  , t

corr(m  , s  ) = t

t

0.7

market m  ,  sector s t t

beta on the sector factor

s

true

OLS with the market  , mean

m

OLS without  , mean

m

formula:

0.5 + 1.0 × 0.7

T = 250

T = 2,500

// simulated returns, means of   over 1,000 samples per column, seed 60231. without the market  , the beta on the sector factor   also picks up the market’s effect; the last row is the omitted-variable formula

m

s

β^

without E[error ∣ s  ] =t  0

m  t

, the error contains

1.0 m  t

, which moves with  :

s  t

the bias does not shrink with  . more data gives a more precise wrong answer

T

### A.13 no perfect collinearity  
*[L0 · A.13]*

Var(

∣β^1 X) =

σ2 (x   −  ) xˉ1

1t

2

∑t

VIF,

VIF =

1 2 1 − R  1

//  : slope on the first regressor

β^1

market simple return

x  1t

, mean   ·  :   of

2 R2

xˉ1

R  1

x  1t

on the other regressors · VIF: variance inflation factor ·

R  m

: simulated

y

on a constant and

rank of

X X′

SE of the first slope

AAPL  : 5 weekday dummies

r  t

simulated:

R  m

simulated:

R  m ln(1 + R  )m

,

5 of 6

2 of 2

3 of 3

none, singular

0.031

4.61

// AAPL daily log returns on weekday dummies, T = 3,717. simulated T = 1,000, corr factor by which the near-collinearity inflates the SE. seed 60231

(R  , ln(1 +

m

R  ))m

= 0.99998, VIF = 21,978,

VIF

= 148, the

five weekday dummies add up to the constant: inverted. drop one day

X X′

cannot be

simple and log returns are almost the same variable: the SE grows by

VIF

### A.14 homoskedasticity and no autocorrelation  
*[L0 · A.14]*

y   =t

0 ⋅ x   +t

u t

(a) u   =

t

∣x  ∣ z t t

(b) x  , u   AR(1),  ρ =

t

t

0.9

//  : i.i.d. standard normal noise · AR(1): each value is   times the previous one plus noise, so   sets the persistence

ρ

ρ

z  t

(a) White

(b) Newey-West

// simulated regressions, true with 4 lags. seed 60231

β = 0

mean

β^

-0.001

-0.003

sd

β^

0.111

0.209

naive SE

robust SE

naive

robust

, T = 250, 1,000 samples. last two columns: how often the 5% t-test rejects the true null. Newey-West

is still unbiased. the naive SE is too small, so the test

β^ rejects a true null too often

the robust SE fixes (a). in (b), with regressors as persistent as a dividend yield, Newey-West helps but stays too small

### A.15 normality: small samples  
*[L0 · A.15]*

t =

β^ SE β^ (  )

∼

t

T −k

exactly only with normal errors,

a N (0, 1) by the CLT ∼

t

k

//  : number of estimated coefficients · large samples

t

T −k

,  : Student t with

t  3

T − k

and 3 degrees of freedom ·  : approximately distributed in

a ∼

t-test of a true null

slope, normal errors

slope,   errors (fat tails)

t  3

mean, lognormal data (skewed)

T = 10

T = 30

T = 1,000

// simulated data. each cell: how often the 5% t-test rejects a true null over 10,000 samples; 5% means the test has the right size. seed 60231

fat tails alone barely move the slope test, even at T = 10

skewness does: the test of a mean rejects three times too often at

the CLT takes over

T = 1,000

. with

T = 10

### A.16 weak dependence: spurious regression  
*[L0 · A.16]*

a P   =t

a P   +t−1

a ε  , t

b P   = t

b P   +t−1

b ε , t

a ε ⊥

εb

//

P  t

b a P  t ,  : the prices of assets a and b on day   ·  : independent ·

⊥

t

ΔP  t

: the price change from day

t − 1

to day

t

regression

prices

a P  t

on

b P  t

returns

a ΔP  t

on

b ΔP  t

median

R2

median

∣t∣

rejects

β = 0

// two independent random walks

a P  t

b P  t and  , true

β = 0

, T = 1,000, 1,000 samples, 5% test. seed 60231

the two prices are unrelated, yet the usual t-test finds a relation in most samples

random walks are not weakly dependent: no LLN, no CLT. in returns the test is fine. compare the Apple price regression (A.6)

### A.17 which assumptions each result needs  
*[L0 · A.17]*

assumptions 1 to 3

unbiased

+ 6

linearity, E[ε | X] = 0, no perfect collinearity

needs 1, 2, 3 E[b | X] = β for any T

consistent

1, 2, 3 + 6 b → β as T grows

+ 4

+ 4

exact t and F

1 to 4 + 5 any T, normal errors

+ 5

usual SE, BLUE

+ 6

asymptotic t and F

1 to 3 + 4 Var(b | X) = σ²(X'X)⁻¹

1 to 4 + 6 large T, CLT

′

=β^

(X X) X y

// · usual SE: assumption each result needs

−1

′

Var(   ∣β^ X) = σ (X X)

2

′

−1

· robust SEs drop 4 for the asymptotic tests · arrows: which numbered

### A.18 github vocabulary  
*[L0 · A.18]*

term

repo

clone

branch

commit

what it is

command

a project folder and its history

your group’s repo on github.com

your local copy of a repo

git clone <url>

a line of work kept apart from main

git switch -c hw1

a saved change, author and message

git add hw1.py

git commit -m "q2: bootstrap VaR"

push

sends your commits to github.com

git push -u origin hw1

pull request

asks to merge a branch, after review

github.com: Compare & pull request

merge

the branch’s commits join main

Merge pull request, then git pull

### A.19 the three places, and GitHub  
*[L0 · A.19]*

working folder

staging area

local repo

GitHub

your files on disk you and Claude edit

the next snapshot only what you add

the .git folder every commit, offline

github.com shared, backed up

git add hw1.py

git commit -m "q2"

git push

git pull: get the new commits git pull : get the new commits

git clone <url>: the first copy, once git clone <url> : the first copy, once

// the three places your work lives, and the git command that moves it along each arrow · git pull brings new commits from GitHub back to your folder

commit saves on your laptop. only push reaches GitHub

### A.20 commits: a chain of snapshots  
*[L0 · A.20]*

git restore / git revert: back to 3c9e1b2

e3b0c44

9f86d08

3c9e1b2

7d2a0f4

b5d1e2a

"load AAPL data" you

"plot returns" AI-assisted

"bootstrap VaR" you

"vectorise loop" AI-assisted

"new VaR idea" AI-assisted

// each dot is a commit, oldest on the left · filled: written by you · hollow: AI-assisted · labels: short hash, message, author

each commit: a checkpoint you can explain, whoever typed it

### A.21 branches: work off main  
*[L0 · A.21]*

main

hw1

main

ai-try

git switch -c hw1

merge via the PR

"q1"

"q2 VaR"

"q3 plot"

git switch -c ai-try

"try 1"

"try 2"

thrown away, main untouched

git branch -D ai-try

// top: branch hw1 leaves main and merges back · bottom: an AI experiment on its own branch, deleted without merging

a branch is cheap: try the AI idea there, keep main clean

### A.22 anatomy of a pull request  
*[L0 · A.22]*

hw1: bootstrap VaR for q2 #12

Open

title and number

you want to merge 3 commits into main from hw1

bootstrap VaR, 999 draws. Claude drafted the loop.

description: what, why

hw1.py

rng = np.random.default_rng(60231)

-    q = np.quantile(r, alpha)

+    s = rng.choice(r, size=(999, len(r)))

+    q = np.quantile(s, alpha, axis=1).mean()

teammate why 999 draws? say it in the report.

the diff: red out, green in

review comment

Merge pull request

merge: hw1 joins main

// schematic of a pull request page on github.com: title, description, the changed lines, a review comment and the merge button

a teammate reviews in your group’s repo, before the merge

### A.23 reading a diff  
*[L0 · A.23]*

$ git diff hw1.py

diff git a/hw1.py b/hw1.py

@@ -10,5 +10,5 @@

def var_boot(r, alpha=0.05, B=999):

rng = np.random.default_rng(60231)

-    s = rng.choice(r, size=len(r))

-    q = np.quantile(s, alpha)

-    return -q

+    s = rng.choice(r, size=(B, len(r)))

+    q = np.quantile(s, alpha, axis=1)

+    return -q.mean()

@@ lines 10 to 14 of hw1.py, before and after

no sign: unchanged context around the change

- red: 3 lines out what was there before

+ green: 3 lines in what Claude wrote

// what git diff prints after Claude changed 3 lines of hw1.py · red: lines removed · green: lines added

read every diff before you commit it

### A.24 a day in the course  
*[L0 · A.24]*

1 clone

git clone <url> your group's repo

2 branch

git switch -c hw1 your own line of work

3 with Claude

claude, in the repo read every change

4 commit often

git add, git commit small, explainable

5 push

git push -u origin hw1 a backup on GitHub

6 open a PR

in your group's repo hw1 into main

7 feedback

a teammate reviews fix, commit, push

8 merge

Merge pull request then git pull

9 submit

the PDF and the code on ZoneCours

// one homework day, step by step · hollow dot: where the AI works · steps 3 and 4 repeat · submission: ZoneCours, not GitHub

### A.25 github: first-time setup  
*[L0 · A.25]*

GitHub account

sign up at github.com. with the HEC address you can apply for the Student Developer Pack

git

macOS: xcode-select --install. Windows: Git for Windows. to check the install: git --version

sign in from the terminal

gh auth login with the GitHub CLI, or an SSH key: ssh-keygen -t ed25519, then add the .pub file on github.com under Settings, SSH keys

your name on commits

git config --global user.name "First Last"

git config --global user.email "you@hec.ca"

### A.26 new school: AI  
*[L0 · A.26]*

1.

you can use AI.

2.

I actually expect you to use AI.

3.

show me that you are worth more than the AI: be able to explain and reproduce it yourself.

AI won’t replace you unless you show you are useful.

### A.27 version control and AI  
*[L0 · A.27]*

AI writes and changes code fast. version control shows exactly what changed, and lets you undo a bad change

the history shows what you did yourself and what the AI did. every commit is a checkpoint you can explain

tools like Claude Code work inside a git repo. the history is how you show that you can explain and reproduce your work (rule 3)

### A.28 plan for today  
*[L0 · A.28]*

lecture 01 follows this lecture without a pause

a 15-minute break at about 10:00

the Apple returns come back in lecture 01 and in HW1

---

# Part 1: Nonparametrics & Simulation

### references  
*[L1 · slide 2]*

order statistics. a simple kind of non-parametric statistics that we use for descriptive and diagnostic tests

Mann, Introductory Statistics, 7th ed., ch. 15 (sign test, runs test)

Ruppert & Matteson, ch. 8.5

resampling and randomisation. simple, powerful methods for understanding risk and uncertainty

Ruppert & Matteson, ch. 6 and 7.11

James et al., ISL, section 5.2 (the bootstrap)

Zivot, Introduction to Computational Finance, sections 7.1– 7.4 and 8.6

some material in this lecture differs from the readings: it is my own interpretation of non-parametric and bootstrap models

### non-parametric statistics: the idea  
*[L1 · slide 3]*

non-parametric statistics

parametric inference requires distributional assumptions. we frequently assume

, and perhaps i.i.d. as well

x ∼ N (μ, σ )2

problem: financial data usually do not look normally distributed. return distributions have fatter tails

data on trading volumes are even worse

sometimes we can reasonably use the CLT to assume normality in large samples

non-parametric statistics: methods that avoid making many assumptions about distributions or functional forms (such as linearity)

### non-parametric statistics: Apple price and returns  
*[L1 · slide 4]*

days

data

fitted normal

days

data

fitted normal

non-parametric statistics

adjusted close (USD)

daily log return

// AAPL daily, Yahoo Finance, 2012-01-03 to 2026-10-15 · left: closing price in USD, adjusted for splits and dividends, 3,718 days · right: log returns

, T = 3,717 · bars: number of days in each bin · lines: fitted normal

, scaled to counts

ln(P  /P  ) t−1 t

and

r   =t

N (

Pˉ

2 rˉ r r   ∼t N ( , s  )

2 , s  ) P

T //  : the price on day   ·  : the number of returns ·

P  t

t

2 rˉ r , s

: sample mean and variance of the returns ·

Pˉ

2 , s P

: the same for the price

### np regression: the idea  
*[L1 · slide 5]*

non-parametric statistics

you have seen regressions that fit a line to a scatter plot. an alternative is the average value of   for different ranges of  , a moving local average

X

Y

this method does not impose a functional form on the relationship between   and  . it is called a non-parametric regression

X

Y

### np regression: a moving local average  
*[L1 · slide 6]*

non-parametric statistics

intensity

inequality

(x) =m^

1 n  x

y ∑ i

i: ∣x  −x∣≤5

i

(x)m^ ∣x   −i

x : estimated average of   at   ·  : number of points with x∣ ≤ 5

n  x

y

// example data: intensity ( ) against inequality ( ) · shaded: the window

X

Y

∣x   −i

x∣ ≤ 5

blue: their average at  , the local average · last frame: the local average at every  , the estimate of

x

, moved along   · dark: the points in the window · E[Y ∣ X = x] x

: the data points

(x  , y  ) i i

·

X

### np regression: in finance  
*[L1 · slide 7]*

non-parametric statistics

// implied volatility of S&P 500 index options as a function of moneyness and days to expiration, estimated non- parametrically · source: Aït-Sahalia, Y. and A. W. Lo (1998), Nonparametric estimation of state-price densities implicit in financial asset prices, Journal of Finance 53(2)

### bias-variance: the trade-off  
*[L1 · slide 8]*

non-parametric statistics

when we choose an estimator for the regression function that links   and  , we face a bias-variance trade-off: over- fitting vs under-fitting

X

Y

we can choose models with various levels of flexibility. a very flexible estimator lets the shape of the function vary a lot (non-parametric). a very inflexible estimator restricts it to a particular functional form

a less flexible estimator leads to more bias

a more flexible estimator leads to more variance

this cannot be “fixed”. in some circumstances linear regression does a decent job, in others it is not appropriate

### bias-variance: four cases  
*[L1 · slide 9]*

low variance

high variance

non-parametric statistics

low bias

high bias

// schematic after S. Fortmann-Roe, Understanding the bias-variance tradeoff (2012) · centre = true value  , dots =

θ

simulated estimates

=θ^

θ + b + s ε

s : shift   (the bias), spread  ,   with mean 0, sd 1 · bias

ε

b

= E[ ] −θ^

θ

, variance

θ^ 2 = E[( −θ^ E[ ]) ]

### bias-variance: two fits  
*[L1 · slide 10]*

higher bias, lower variance

lower bias, higher variance

non-parametric statistics

// schematic, simulated points, two fits · left: the OLS line

=y^

a + bx

, fitted value  , intercept  , slope  , higher bias

y^

a

b

and lower variance · right: a cubic spline through every point, lower bias and higher variance · mean squared error bias +2 Var

MSE =

### non-parametric methods: what they still assume  
*[L1 · slide 11]*

non-parametric statistics

non-parametric methods avoid assumptions about distributions (e.g. normality) or functional forms (e.g. linearity)

however, they usually assume independent observations, and sometimes i.i.d.

goodness-of-fit tests (Pearson, Kolmogorov–Smirnov) are non- parametric tests: they can be used for any distribution

### order statistics: ranks and indicators  
*[L1 · slide 12]*

order statistics

suppose we replace each observation   with its rank x whatever the distribution of  , the transformed data have a simple distribution: the numbers sample size

, with   the

1, 2, … , T

T

.

R(x  )i

x  i

suppose instead we replace each   with the indicator x   >i which is 1 if follow a Bernoulli distribution

and 0 otherwise. the transformed data

0

x  i

1(x   >i

0)

,

in both cases an unknown distribution becomes a simple, known one

ties need an explicit rule

### order statistics  
*[L1 · slide 13]*

sign test: the idea.

H   : 0 m = median(x),

s =

T

∑ i=1

1(x   >

i m)  ∼  Binomial(T ,

1 )2

z =

s − T /2 T /4

a N (0, 1) ∼

//  : the median under test ·  : the sign count ·  :   standardised ·  : approximately distributed in large samples

z

s

m

s

a ∼

T s

: the non-tied observations (ties with   dropped). under is Binomial if they are independent, whatever their distribution

m

H  0

,

two samples: count

x   >i

y  i H  0 .

: median of

x − y

is

0

PYTHON

//> nz = r[r /= 0]                                # drop ties

//> s = (nz > 0).sum()

//> scipy.stats.binomtest(s, len(nz), 0.5).pvalue  # exact, two-sided

### order statistics  
*[L1 · slide 14]*

sign test: a quantile (VaR).

H   : 0

q   =p

the p-th quantile of x,

s =

T

∑ i=1

1(x   ≤ i

q  )  ∼ p

Binomial(T , p)

z =

s − T p T p(1 − p)

a N (0, 1) ∼

p

: the probability level of the quantile, e.g.

p = 0.05

for the

5% VaR

count the observations below the quantile. the count above is Binomial(T , 1 − p)

, which gives the same test

with

1 p =  2

this is the median test

### sign test: direction of the indicator  
*[L1 · slide 15]*

I   ≡t

1(r   <t −

VaRt,α

),

I    ∼

∑ t t

Binomial(T , α)

the median test counts observations above  , with the null

m

1 p =  2

under

order statistics

I  t in lecture 02 and HW1 2e, the VaR hit   counts losses beyond , the VaR estimated for day   at level  , the threshold p = α with

VaRt,α

α

t

same machinery, opposite direction, different p

ties: the quantile test uses  , the hit indicator uses strict < . with continuous returns the difference is immaterial; with historical VaR set equal to an observed return, state the rule you use

≤

### Spearman: rank correlation  
*[L1 · slide 16]*

=ρ

σx,y σxσy

vs

ρS

=

σR(x),R(y) σR(x)σR(y)

=

1 −

6

2 d  ∑t t 2 T (T − 1)

,

t R(x  ) −t d   =

R(y  )t

order statistics

to test whether series   and   are correlated, the non- parametric version correlates their ranks

x

y

R(x  )t shortcut with

: the position of   in the sorted sample,

x  t

1, … , T

. the

2 d  ∑t t

holds without ties. for example:

x = (0.3, −1.2, 0.8) ⇒ R = (2, 1, 3)

it needs a monotone relationship, not a linear one, and is unchanged by monotone transformations of   or

x

y

it requires independent observations, however

PYTHON

>>> rho_s, p = scipy.stats.spearmanr(x, y)

### Spearman: large-sample distribution  
*[L1 · slide 17]*

Var(

) ≈ρS

1 T − 1

⇒

z =

T − 1 ρS ∼

a N (0, 1)

(T ≥ 20)

order statistics

the distribution under correlation, is non-standard but has a simple large-sample approximation

, with   the true rank

H   :0 ρ = 0

ρ

the standard error depends on the sample size. with one year of daily data,

se ≈ 0.032

se ≈ 0.063

T = 1000

; with

T = 251

,

,

the value “ variance above evaluated at

N (0, 0.06325 )2

T = 251

” in some versions of these notes is the

reject

H  0

at the 5% level when

∣z∣ > 1.96

the small-sample version compares this t statistic to the Student t with

degrees of freedom:

T − 2

ρS t =

T − 2 2 ρS 1 −

∼

t(T − 2)

t(T − 2)

,

### simulation  
*[L1 · slide 18]*

simulation: random data.

we often want to estimate models on simulated (artificial) data. uses:

testing code: whether we recover parameters that we know

finding critical values for non-standard distributions (Kolmogorov–Smirnov, Wilcoxon)

checking test size, e.g. in small samples or after repeated testing

calculating test power, which requires simulated data

parametric simulation

we specify all aspects of the distribution used to create the random data

non-parametric simulation

we leave some properties of the distribution unspecified and make them mimic a particular data set

### bootstrap: motivation  
*[L1 · slide 19]*

before modern computers, statistical analysis used mathematics and probability theory to derive formulas for standard errors and confidence intervals. these formulas are often approximations that rely on large samples

with modern computers, resampling methods such as the bootstrap produce standard errors and confidence intervals without these formulas, and are often more reliable

the bootstrap is a straightforward extension of Monte Carlo simulation

simulation

### simulation  
*[L1 · slide 20]*

bootstrap: advantages.

fewer assumptions

we resample from the observed data as if resampling from the population, e.g. Monte Carlo simulation

we do not need to assume a probability distribution for the data, e.g. normal

greater accuracy

it does not rely on very large samples, in contrast to the central limit theorem

generality

the same method applies to a wide variety of statistics

### simulation: an example  
*[L1 · slide 21]*

how non-normal does a distribution have to be before a Pearson or a Kolmogorov–Smirnov test rejects normality? a parametric simulation:

1.

choose   and

T

N < T

, the deviation from normality

2.

draw

x  , … , x T

1

i.i.d. from

N (0, 1)

3.

square the last   draws:

N

2 x   ∼t

2 χ (1)

, very non-normal

4.

test

H   :0 x ∼ N (0, 1)

on the   draws

T

5.

repeat steps 2 to 4   times

M

1 power(N ) = Pr(reject H   ∣0 N ) ≈ M

M

∑ j=1

1(p   < j

0.05)

//  : number of simulated samples ·  : p-value of sample   · at

M

p  j

j

N = 0

:

the size

not rejecting normality is weak evidence when   or   is small: the rejection rate barely moves for small

N

N

T

simulation

Kolmogorov–Smirnov

Pearson

5% level (the size)

rejection frequency at 5%

N of the T = 250 draws replaced by their square

// simulated, T = 250, 500 samples per N, seed 60231 · Pearson: 10 equiprobable bins under at N = 0: KS 0.07, Pearson 0.04 · at N = 5: KS 0.05, Pearson 0.07

· size

N (0, 1)

### non-parametric simulation  
*[L1 · slide 22]*

shuffles: the idea.

in the example above we assumed a particular distribution to compute the power of the test.

the power of a test usually varies with the distribution

we are mostly interested in the properties of the test with data like ours

non-parametric methods let us relax some assumptions about the distribution of our data

### shuffles: the problem  
*[L1 · slide 23]*

problem:

non-parametric simulation

suppose we want to test whether our data are i.i.d. by calculating a statistic

using some data

τ ({r  })t

{r  }t

=τ

H   :0

τ = τ  0

//  : the daily log return on day   ·

t

r  t

τ (⋅)

: the statistic, as a function of the data ·  : its value under the null

τ  0

however, we do not know what critical values we should use to test H  0

we do not know the distribution of   under the null

τ

how can we find it?

### shuffles: the test  
*[L1 · slide 24]*

non-parametric simulation

H  0

under suggests how to simulate the null distribution

every ordering of the sample is equally likely. this

1.

draw randomly without replacement from without replacement means that you reorder your sample

to create

{r  }t

{  }r~ t

.

2.

calculate

=τ~

τ ({  })r~ t

3.

4.

repeat steps 1 and 2   times to get

N

τ~ 1

τ~ N

, … , τ~ i

τ

compare   with the distribution of the  : e.g. reject if 2.5% τ~ q ( )

the  -th quantile

97.5% τ~ ( )

, with

or

q  (⋅)p

>τ

p

q

<τ

the reordered draws are exchangeable, not independent. the shuffle keeps the marginal distribution of the data and removes any time ordering

why it helps: it builds the null distribution of   from our own data, with no distributional assumptions

τ

### shuffles: Apple  
*[L1 · slide 25]*

count

1000 shuffles of |r|

observed = 0.199

non-parametric simulation

l a g - 1   a u t o c o r r e l a t i o n   o f   |  | r t

aˉ ∑t ) / ,   the sample mean · histogram:   in each of 1,000 shuffles, the null distribution · marked: the observed   ·

· statistic: the lag-1 autocorrelation

// AAPL daily log returns  , absolute returns )aˉ 2 aˉ seed 60231

− ρ^1

∑t>1

(a   − t

=ρ^1

a   =t

∣r  ∣t

)(a

ρ^1

t−1

r  t

aˉ

(a   − t

### why simulate: the question  
*[L1 · slide 26]*

we’ll start by discussing properties of estimators:

θ = parameter to be estimated,

=θ^

estimator of θ from a random sample

non-parametric simulation

θ^ is a random variable: its value depends on the realised random sample f ( )θ^ in the sample

= the pdf of  , which depends on the pdf of the variables

θ^

properties of   can be derived analytically (probability theory) or by Monte Carlo simulation

θ^

### non-parametric simulation  
*[L1 · slide 27]*

why simulate: bias.

θ^ error( , θ) =

−θ^

θ,

θ^ bias( , θ) =

E[ ] −θ^

θ

θ^ is unbiased if

E[ ] =θ^

θ

an unbiased estimator is on average correct, where on average means over many hypothetical samples

it will almost surely not be exactly correct for the sample at hand

### non-parametric simulation  
*[L1 · slide 28]*

why simulate: precision.

θ^ mse( , θ) =

E[( −θ^

θ) ] =2

θ^ bias( , θ) +

2 Var( )θ^

SE( ) =θ^

Var( )θ^

=

θ^ 2 E[( − E[ ]) ]

θ^

if the bias is approximately zero, precision is measured by the standard error

good estimators have small bias and small standard error

### why simulate: why this matters  
*[L1 · slide 29]*

non-parametric simulation

a large SE means an imprecise estimate, a small SE a precise T → one. precision increases with the sample size: SE ∞

as

→ 0

is generally a more precise estimate than   or  , the sample

σ^ standard deviation, mean and correlation

μ^

ρ^

σ^ the SE formulas for   and   are approximations based on the central limit theorem

ρ^

they depend on unknown parameters, so in practice we plug in estimates

they also assume normal i.i.d. data, which fat-tailed returns violate. this is a main motivation for the bootstrap

### CER example: constant expected return model  
*[L1 · slide 30]*

R   =t

μ + ϵ  , t

ϵ   ∼ t

i.i.d. N (0, σ ),

2

t =

1, … , T

non-parametric simulation

: the return in period  .  : its expected value.  : the

t μ

ϵ  t

R  t shock, with variance

σ2

observed sample SE μ^ (  ) errors

{R  , … , R  } SE σ^ ( )

1 and 95% confidence intervals

. goal: the estimated standard

,

T

analytic formulas:

SE μ^

(  ) =

σ^ , T

SE σ^

( ) ≈

σ^ , 2T

θ^

±

2

SE θ^ ( )

### CER example: bias of the usual estimators  
*[L1 · slide 31]*

non-parametric simulation

E[

] =μ^i

μ  , i

E[

2 σ^i

] =

2 σ  , i

E[

σ^ij

] =

σ  ij

E[

] =σ^i  σ  , i

E[

ρ^ij  ρ  ij ] =

: two assets.

i, j their returns

σ  ij

ρ  ij

,  : the covariance and the correlation of

ρ^ij

and   are biased, but the bias is very small except in

σ^i very small samples and disappears as   gets large

T

### CER example: a good estimator  
*[L1 · slide 32]*

being correct on average does not mean that the estimate is any good for your sample

non-parametric simulation

SE( )θ^ the value of typically will be θ^

good estimators   have a small bias and a small

tells you how far from   the estimate

θ

θ^

SE( )θ^

### non-parametric simulation  
*[L1 · slide 33]*

CER example: analytic standard errors.

SE(

) =μ^i

SE(

) ≈ρ^ij

σ  i , T

2 1 − ρ  ij T

,

SE(

2 σ^i

) ≈

2 σ  i T /2

,

SE(

σ^i

) ≈

σ  i 2T

SE(

σ^ij

) :

no easy formula

≈

“ ” means approximately equal, with an approximation error that goes to zero as

for normally distributed data

T → ∞

### CER example: recall  
*[L1 · slide 34]*

a large SE means an imprecise estimate, a small SE a precise one

non-parametric simulation

σ^i

is generally a more precise estimate than   or

μ^i

ρ^ij

the SE formulas for   and   are approximations based on the central limit theorem. Monte Carlo simulation and bootstrapping can give better approximations

ρ^ij

σ^i

the SE formulas depend on unknown parameters, so as they stand they are not practically useful

### non-parametric simulation  
*[L1 · slide 35]*

CER example: useful formulas.

the practically useful formulas replace the unknown values with estimated values:

SE μ^i (

) =

SE σ^i (

) ≈

σ^i , T

σ^i , 2T

2 SE σ^i (

) ≈

SE ρ^ij (

) ≈

2 σ^i T /2

2 ρ^ij 1 − T

σ^i

replaces  ,   replaces   and   replaces

ρ^ij

σ  i

2 σ^i

2 σ  i

ρ  ij

### bootstrap: the non-parametric bootstrap  
*[L1 · slide 36]*

non-parametric simulation

resample: create   bootstrap samples by sampling with replacement from the original data. each bootstrap sample has T

the  -th draw in sample

observations, with

b

t

∗ R  bt

B

{R  , … , R  },  … ,  {R  , … , R  }

∗ BT

∗ B1

∗ 1T

∗ 11

calculate the bootstrap distribution: for each bootstrap , with sample compute the statistic of interest, from sample

, … ,

θ^ ∗ B

θ^ ∗ 1

b

θ^ ∗ b

use the bootstrap distribution: it gives information about the shape, centre and spread of the unknown pdf

f ( )θ^

PYTHON

>>> rng = np.random.default_rng(60231)

>>> boot = [stat(rng.choice(r, size=T, replace=True)) for _ in range(B)]

### non-parametric simulation  
*[L1 · slide 37]*

bootstrap: bias and SE.

bias

boot θ^

( , θ) =

1 B

B

∑ b=1

θ^ ∗ b

−

θ^

bootstrap mean minus estimate

SEboot θ^

( ) =

1 B − 1

B

∑ b=1

1 θ^ ∗ (   − b B

B

∑ k=1

2

θ^ ∗ k

)

θ^ ∗ sample SD of the b

### non-parametric simulation  
*[L1 · slide 38]*

bootstrap: confidence intervals.

symmetric, normal-looking:

±θ^

2

SEboot θ^ ( )

otherwise, percentile:

[ q

∗ .025

,  q

∗ .975

] quantiles of {  }

θ^ ∗ b

if the bootstrap distribution is symmetric and looks normal, use the first; if not, use the percentile interval. plot the bootstrap distribution before choosing (HW1 4b)

### bootstrap: value at risk  
*[L1 · slide 39]*

VaR.05

=

q^.05 (e −

1)W  , 0

q^.05

=

+μ^

σ^

(−1.645)

non-parametric simulation

in the constant expected return (CER) model for continuously compounded returns, the 5% VaR on an investment estimated as above, where and the returns are

is the 5% quantile of

N (0, 1)

−1.645

is

W  0

r   =t

ln(P  /P  ) t−1 t

the bootstrap can be used to compute the bias, confidence intervals for recompute both   and

VaR

μ^

σ^

SE

and

. each bootstrap replication must

convention: this 02 reports the positive loss

VaR

is a (negative) wealth change. lecture

W  (1 −0

e ) q^

### bootstrap: summary  
*[L1 · slide 40]*

this was a lot for a first lecture. all of it comes back during the course

non-parametric simulation

### further reading  
*[L1 · slide 41]*

non-parametric statistics

Gibbons & Chakraborti, Nonparametric Statistical Inference; David & Nagaraja, Order Statistics

bootstrapping

Hesterberg (2015), “What teachers should know about the bootstrap”, The American Statistician 69(4)

Efron & Hastie (2016), Computer Age Statistical Inference,

ch. 10–11

shortfall, backtesting


## Appendix (technical details)

### A.1 reading the histogram  
*[L1 · A.1]*

more mass at the centre and in the tails than the normal

the worst day is mean, which has essentially zero probability under normality

, 7.7 standard deviations   below the

−7.7σ

σ

### A.2 sample moments  
*[L1 · A.2]*

PYTHON

//> r = np.log(close).diff().dropna()

//> len(r), r.mean(), r.std()   # 3,717, 0.00089, 0.0178

//> stats.skew(r)               # -0.19   normal: 0

//> stats.kurtosis(r)           # +6.49   normal: 0

//> r.min(), r.max()            # -0.138, +0.143  (-7.7σ, +8.0σ)

//

=rˉ

1 ∑t T

r t

·

s =2

1 ∑t T −1

(r   − t

)rˉ 2

· skewness

1 ∑t ≈ T

3 z t

· excess kurtosis

1 ∑t ≈ T

4 z   − t

3

·

z   =t

(r   −t

)/srˉ

(scipy, small-sample adjusted)

excess kurtosis of about 6.5, against 0 for the normal distribution

a histogram of the price level is not informative: prices trend, so the observations do not come from a single distribution

we work with returns. prices come back in lecture 06

### A.3 tail counts  
*[L1 · A.3]*

days with

observed

expected under normality

∣z∣ > 2

∣z∣ > 3

∣z∣ > 4

∣z∣ > 5

//

z = (r   −t

)/srˉ

, T = 3,717. expected under normality:

2T [1 − Φ(k)]

days with

∣z∣ > k

; compare it with the observed count in each row

N (0, 1)

Φ : the deviations

CDF.  : the threshold of each row, in standard

k

under normality, days beyond 4 or 5 standard deviations should almost never occur in a sample of this size

the excess kurtosis in A.2 measures the same feature of the data

### A.4 normality tests  
*[L1 · A.4]*

PYTHON

//> stats.jarque_bera(r), stats.kstest(z, "norm"), lilliefors(r)

Jarque-Bera (skew + kurtosis)          stat   6533.534   p 0.0000

KS on (r-mean)/sd vs N(0,1)            stat      0.078   p 0.0000

Lilliefors (KS, estimated mu, sigma)   stat      0.078   p 0.0010

//

T S^2 JB =  ( + 6

1 K^ ( − 4 squared with 2 degrees of freedom

3) )2 ∼

a χ (2) 2

·

D = sup  ∣

x F^T

(x) −

Φ(x)∣

,

F^T

the empirical CDF of

z   =t

(r   −t

)/srˉ

·  ,  : sample skewness and kurtosis ·

S^ K^

2 χ (2)

: chi-

Jarque–Bera tests skewness and kurtosis jointly against their 3 values under normality,   and

0

the KS test here compares the empirical CDF of the standardised returns with the tabulated p-value is not valid

. since

N (0, 1)

μ, σ

were estimated,

Lilliefors uses the same statistic with the null distribution corrected for estimated μ, σ

### A.5 reading the regression figure  
*[L1 · A.5]*

in the figure the local average is V-shaped: large moves tend to follow large moves of either sign, more so after negative returns. the linear regression imposes a straight line and finds a slope close to zero

### A.6 independence and volatility clustering  
*[L1 · A.6]*

volatility clustering violates independence. this matters when a coverage test passes and a runs test fails (lecture 02, HW1)

### A.7 sign test: mean and variance of  .s  
*[L1 · A.7]*

s =

T

∑ i=1

b  , i

i ∼i.i.d. Bernoulli(p) under H  0 b

E[s] = T p,

Var(s) = T p(1 − p)

z =

s − T p T p(1 − p)

a N (0, 1), ∼

1 p =   :2

z =

s − T /2 T /4

: the 0/1 indicator for observation  . median:

i

b   =i

1(x   >i m)

b  i and

1 p =  2

. quantile:

b   =i

1(x   ≤i

q  )p

the normal approximation is the CLT applied to a sum of independent Bernoulli variables

independence gives the variance indicators, such as the VaR hits, have a different variance

. clustered

T p(1 − p)

### A.8 worked example: the sign test by hand  
*[L1 · A.8]*

Apple, 2012-01-03 to 2026-10-15: 3,717 daily returns. 7 are exactly zero and 1,966 are positive. compute   and decide at the 5% level

z

T = 3,710,

z =

1966 − 1855 3710/4

=

111 30.45

≈

3.64

answer: reject, since is 0.0003

∣z∣ > 1.96

. the exact binomial p-value

### A.9 worked example: how many VaR hits?  
*[L1 · A.9]*

the normal VaR at 5% is applied to how many hits do you expect, and with what standard deviation? we observe 168

days. under

T = 3,717

H  0

,

E

[

I ∑ t t

]

=

T α = 185.85,

sd =

T α(1 − α)

≈

13.3,

z =

168 − 185.85 13.3

≈

−1.34

answer: about 186 hits, with a standard deviation of about 13. 168 hits do not reject hits are independent

at 5%. A.10 also tests whether the

H  0

### A.10 Apple: sign test, runs test, VaR coverage  
*[L1 · A.10]*

PYTHON

//> nz = r[r /= 0]; s = (nz > 0).sum(); stats.binomtest(s, len(nz), 0.5).pvalue

above zero: 1966 of 3710 (7 zero returns dropped)   p = 0.0003

//> runs_test(r > 0)

R = 1878   E[R] = 1853   z = +0.81   p = 0.416

//> hits = r < -normal_var(r, 0.05); stats.binomtest(hits.sum(), T, 0.05).pvalue

hits: 168 of 3717 = 4.520%   expected 5%   p = 0.188   runs z = -4.72

//> hits = r < -normal_var(r, 0.01); stats.binomtest(hits.sum(), T, 0.01).pvalue

hits: 62 of 3717 = 1.668%   expected 1%   p = 0.000   runs z = +0.03

//

s =

∑t

1(r   > t

0) ∼ Bin(n,

1 )2

· hits

∑t

1(r   <

t −

VaRα

) ∼

Bin(T , α)

,

VaRα −( +rˉ =

−1 s Φ (α))

· runs

z = (R − E[R])/

Var(R)

n

//  : the nonzero days ·   in rank

R(x)

s

Bin

: the sign count,   in

s

VaRα

: the sd of   ·

r  t

−1 Φ (α)

: the   quantile of

α

N (0, 1)

·  : the number of runs, not the

R

sign test: a zero median is rejected, not a zero mean

5% VaR: the right number of hits, but clustered

1% VaR: 1.7% breaches, the normal understates the tail

### A.11 worked example: count the runs  
*[L1 · A.11]*

sequence: 0 0 1 1 1 0 1 0 0 0. count  , then compute

ℜ

E(ℜ)

ℜ = 5 :

00 ∣ 111 ∣ 0 ∣ 1 ∣ 000,

T =0

6,  T   =1

4,  T = 10,

E(ℜ) = 1 +

2 ⋅ 6 ⋅ 4 10

=

5.8

answer: 5 runs against 5.8 expected, with   and   the numbers of zeros and ones. with approximation is poor; use exact critical values (Mann, ch. 15)

T  0 the normal

T = 10

T  1

### A.12 worked example: KS with estimated parameters  
*[L1 · A.12]*

you standardise the returns with the sample mean and standard deviation, then run the KS test against . the tabulated p-value is

N (0, 1)

a. valid, because   is large

T

b. not valid; use the Lilliefors correction

c. valid if the returns are independent

d. valid for the median but not for the mean

answer: b. the parameters were fitted to the same data, so the data sit closer to the hypothesised CDF than the tabulated null distribution assumes

### A.13 worked example: dependent data  
*[L1 · A.13]*

the hits of the normal VaR are clustered (runs test to bootstrap a statistic of these returns and keep the clustering, you use

z = −4.7

).

a. the i.i.d. bootstrap with a larger B

b. a block bootstrap

c. a shuffle

d. a longer sample with the i.i.d. bootstrap

answer: b. a larger   reduces simulation noise but does not address the dependence

B

### A.14 simulated power of the KS test  
*[L1 · A.14]*

rejection rate at 5%

N draws replaced by their square (T = 250)

size

OUTPUT

N =   0   reject 0.07

N =   5   reject 0.05

N =  10   reject 0.08

N =  25   reject 0.24

N =  50   reject 0.79

N = 100   reject 1.00

N = 150   reject 1.00

N = 250   reject 1.00

// sup  ∣

T = 250 x F^T (x) −

, 500 replications per  , 5% level, seed 60231 · 1 ∑j = 500

· rejection rate

1(p   < j

0.05)

p  j

N

,   the p-value in

D =

replication

Φ(x)∣ j

### A.15 shuffle: Apple absolute returns  
*[L1 · A.15]*

count

1000 shuffles of |r|

observed = 0.199

PYTHON

//> null = [lag1(rng.permutation(a)) for _ in range(N)]

//> np.quantile(null, [.025, .975]) # [-0.034, +0.033]

//> lag1(a)                         # +0.199

l a g - 1   a u t o c o r r e l a t i o n   o f   |  | r t

// statistic: lag-1 autocorrelation of aˉ ∑t ) /

(a   − t

)aˉ 2

aˉ

,   the sample mean · 1,000 shuffles · seed 60231

a   =t

∣r  ∣t

,

=ρ^1

∑t>1

(a   − t

aˉ

)(a

t−1

−

the observed statistic lies far outside the shuffle distribution. none of the 1,000 shuffles is as extreme, so p < 1/1001

the ordering of the observations carries information: volatility clustering (lecture 10)

### A.16 sampling with and without replacement  
*[L1 · A.16]*

shuffle (without replacement)

a permutation of the sample. the null is exchangeability; the test asks whether the ordering matters

bootstrap (with replacement)

a random sample from the empirical distribution  . it approximates the sampling distribution of a statistic

F

the shuffle is used to test for structure in time

the bootstrap is used to measure the uncertainty of an estimate

HW1 3b asks for both in one function, and for the difference between them

### A.17 worked example: which tool?  
*[L1 · A.17]*

you want the standard error of the 5% historical VaR of Apple. which tool do you use?

a. a shuffle

b. the sign test

c. the bootstrap

d. the runs test

answer: c. the shuffle, sign and runs tests give p-values for hypotheses. the bootstrap gives the standard error of an estimate

### A.18 bias-variance decomposition  
*[L1 · A.18]*

−θ^

θ = ( −θ^ E[ ]) +θ^

(E[ ] −θ^

θ)

E[( −θ^

θ) ] =2

E[( −θ^ E[ ]) ] +

θ^ 2

2 (E[ ] −θ^

θ) E[ −θ^ E[ ]] +θ^

(E[ ] −θ^

θ)

2

= Var( ) +θ^

0 + bias( , θ)

θ^

2

the cross term vanishes: and

E[ −θ^ E[ ]] =θ^

0

E[ ] −θ^

θ

is a constant

### A.19 standard error of the sample mean  
*[L1 · A.19]*

=μ^

1 T

T

∑ t=1

R  , t

μ^ Var( ) =

1 T 2

T

T

∑ t=1

∑ s=1

Cov(R  , R  ) s t

Cov(R  , R  ) = t

s

0  (t = s), Var(R  ) =t

2

σ

⇒

Var(  ) =μ^

T σ2 T 2

=

σ2 T

,

μ^ SE(  ) =

σ T

s

: a second time index, so the double sum runs over all pairs of periods

the derivation uses uncorrelated returns with a constant variance. it does not use normality

with autocorrelated returns the covariance terms do not is no longer the right standard error vanish, and

σ/

T

### A.20 bootstrap: Apple mean return  
*[L1 · A.20]*

PYTHON

//> boot = [rng.choice(r, T, replace=True).mean() for _ in range(2000)]

//> r.mean()                     # 0.000895

//> r.std(ddof=1) / np.sqrt(T)   # 0.000292   formula

//> np.std(boot, ddof=1)         # 0.000300   bootstrap

//> np.quantile(boot, [.025, .975])  # [0.000280, 0.001450]

∗ rˉ1 // formula: 95% CI: the 2.5% and 97.5% quantiles of the

· bootstrap:

=SE s/

sd(

T

, … , ∗ rˉb

∗ =SE

∗ rˉB

)

∗ rˉb , the bootstrap standard error, with   the mean return of bootstrap sample

b = 1, … , B

·

the formula and the bootstrap agree closely. for the sample mean the CLT approximation is adequate at fat tails

T ≈ 3,700

, even with

the 95% interval excludes zero, but only just, after 14 years of daily data

### A.21 bootstrap: Apple historical VaR  
*[L1 · A.21]*

2000 bootstrap resamples

point estimate = 0.0270

count

95% percentile CI [0.0257, 0.0288]

the point estimate is a single number. the bootstrap distribution describes its uncertainty

the distribution is right-skewed, so the percentile interval is preferable to ±2 SE

HW1 4c: report the interval, not only the point estimate

historical VaR at 5% (loss, as a fraction of wealth)

// historical up ·

B = 2,000

VaR   =.05 −x · seed 60231

(⌈0.05T ⌉)

,

x (k)

the  -th smallest return,   rounds

⌈⋅⌉

k

### A.22 bootstrap results for Apple  
*[L1 · A.22]*

estimate

SE, formula

SE, bootstrap

bias, bootstrap

mean return

historical VaR 5%

needs

f^ α (q  )

0.0008

+0.00007

95% percentile CI

[0.000280, 0.001450]

[0.0257, 0.0288]

skewness of bootstrap draws

-0.16

+0.62

// B = 2,000, seed 60231. SE formula

s/

T

·

∗ =SE

sd(

)θ^ ∗ b

·

bias

∗

=

−θˉ∗

θ^ · CI

[

θ^ ∗ (.025)

,

θ^ ∗ (.975)

]

. AAPL daily log returns, same sample

//  : the mean of the bootstrap draws   ·

θˉ∗

θ^ ∗ b

θ^ ∗ (p)

: their   quantile ·

p

f^ α (q  )

: an estimate of the return density   at the quantile

f

q  α

the VaR’s asymptotic SE needs

f (q  )α

, the bootstrap does not:

SE(

) ≈q^α

α(1 − α)/T

/ f (q  ) α

the VaR draws are right-skewed: use the percentile interval

### A.23 where this comes back  
*[L1 · A.23]*

ranks and indicators: lecture 02 uses the sign and runs tests to backtest VaR

the bootstrap: HW1 problem 4 bootstraps VaR. lecture 05 and HW3 use simulation for forecast bands

shuffles and simulation: whenever we need critical values that are not tabulated

### A.24 Shapiro-Wilk and QQ  
*[L1 · A.24]*

PYTHON

//> stats.shapiro(r)

W = 0.935   p = 1.5e-37

quantile

// QQ in numbers: quantiles of of the data lie beyond the normal quantiles

z = (r   −t

)/srˉ

against

standardised returns

normal

−1 Φ (p)

, T = 3,717.

W = (

∑i

2 a  z  ) / i (i)

∑i

(z   − i

)zˉ 2

. standardised AAPL daily log returns; the tails

Shapiro-Wilk’s   compares the sorted returns with a normal sample,   the normal weights.

: a perfect fit

W = 1

a  i

W

a QQ plot shows the same: both tails go beyond the normal

### A.25 sign test: AAPL vs the S&P 500  
*[L1 · A.25]*

PYTHON

>>> d = r_aapl - r_sp500                  # 2,480 common days, 2012-01-04 to 2021-11-09

>>> stats.binomtest((d > 0).sum(), (d >= 0).sum(), 0.5).pvalue

AAPL ahead on 1,258 of 2,480 days   p = 0.48

x the two-sample version, with   = AAPL and   = the S&P 500 on the same day:

y

s =

1(x   −

∑ i i

y   >i

0)

AAPL beats the index on about half of the days. the test does not reject a median difference of zero

data: the hw03 S&P 500 file, which ends in November 2021. the AAPL prices are adjusted for dividends, the S&P 500 is a price index without dividends

### A.26 the Kupiec test  
*[L1 · A.26]*

LR = −2 ln

n

(1 − α) (1 −  )

αT −n p^ T −n p^n

a χ (1), 2 ∼

n =

I  , ∑ t t

p^

=

n T

normal VaR

breaches

expected

LR

p,

2 χ (1)

p, binomial

// AAPL daily log returns, T = 3,717. the normal VaR is fitted on the same data, so this backtest is in-sample

: the likelihood-ratio version of the coverage test in

LR A.10. same verdict: the 5% VaR passes, the 1% VaR fails

in sample: the VaR was fitted on the same data. lecture 02 backtests out of sample

### A.27 two-sample KS: before and from 2020  
*[L1 · A.27]*

D =

sup F1 x

(x) −

F2

(x)

before vs from 2020

raw returns

standardised in each half

D

p, table

p, permutation

// split at 2020-01-01: T = 2,011 and 1,706, sd 0.0161 and 0.0196. permutation: 1,000 random splits, each part re-standardised, seed 60231. AAPL daily log returns

F1

F2

,  : the two empirical CDFs.

H  0

: same distribution

the raw returns differ in scale. standardised, the halves pass, which does not prove equal shapes

the p-values are approximate: each half uses its own estimates (so does the permutation), and returns are dependent

### A.28 Spearman: AAPL and the S&P 500  
*[L1 · A.28]*

PYTHON

//> stats.spearmanr(r_aapl, r_sp500)      # 2,480 common days

Spearman 0.589   se = 1/sqrt(T-1) = 0.020   z = 29.3

//> np.corrcoef(r_aapl, r_sp500)[0, 1]

Pearson  0.662

r   =S // rank(⋅) = R(⋅)

corr ( rank(x  ), rank(y  )) t t y  t

x  t

·  : AAPL,  : S&P 500 returns

· under independence

se = 1/

T − 1

,

z = r

S T − 1

· Pearson:

corr(x  , y  ) t t

r  S

·  : the Spearman correlation,   on slide 16 ·

ρS

AAPL and the index move together on the same day. both correlations are large and positive

Spearman uses only the ranks, so the largest days weigh less than in Pearson

### A.29 bootstrap: Apple log-return Sharpe ratio  
*[L1 · A.29]*

=SR

252

μ^ σ^

PYTHON

daily log returns, annualised, risk-free rate 0

>>> sharpe = lambda y: y.mean() / y.std(ddof=1) * np.sqrt(252)   # rf = 0, r = log returns

>>> boot = [sharpe(rng.choice(r, size=T)) for _ in range(B)]   # i.i.d. bootstrap

log-return Sharpe 0.80   SE 0.27   95% percentile CI [0.25, 1.29]

>>> sharpe(np.expm1(r))                     # simple returns

simple-return Sharpe 0.94

SR

: estimated Sharpe ratio, 252 trading days a year

this is a log-return Sharpe. on simple returns, the usual definition, it is higher (last line)

even with 14 years of daily data, the interval is wide

i.i.d. bootstrap as in A.20 ( interval). it ignores volatility clustering

B = 2,000

, seed 60231, percentile

### A.30 bootstrap, step by step (7/7)  
*[L1 · A.30]*

resample 2000: filled dots, line = its mean

×3

×2

×3

×2

×2

×2

bootstrap means, B = 2000

daily log return

// B = 2000 ·

SE

=boot

0.0022

against

s/

=n

0.0023

· 95% percentile CI

[−0.0041,  0.0048]

· seed 60231

//

∗ ∼iid x  , … , x bn

∗ b1

F^n

(draws with replacement from the sample) ·

=θ^ ∗ b

∗ =xˉb

1 ∑i n

∗ x bi

·

SE

=boot

1 ∑b θ^ B−1

θˉ∗ (   − )

∗ b

2

· 95% CI

= [

θ^ ∗ (2.5%)

,

θ^ ∗ (97.5%)

]

### A.47 bootstrap: why it works  
*[L1 · A.47]*

xˉ we want the spread of   across new samples from the true distribution  , but we have only one sample

F

the best stand-in for   is the empirical distribution, weight 1/n

on each observed return:

F

F^n

(x) =

1 n

n

∑ i=1

1(x   ≤ i

x)

drawing with replacement is drawing from  . so the spread of xˉ∗

around   mimics the spread of   around the true mean:

xˉ

xˉ

F^n

−xˉ∗

xˉ

under

F^n

≈

−xˉ E  [x]  under F

F

with replacement is key: without it every resample is the same n numbers reordered, with the same mean. that is the shuffle:

it tests ordering, not precision

F

//  : true distribution ·  : empirical distribution ·  : sample size, 20 returns in A.30 · resample

n

F^n

=xˉ

1 ∑i n

x i

: sample mean ·  : mean of one

xˉ∗

### A.31 Apple return distribution, built step by step  
*[L1 · A.31]*

daily AAPL returns

the fitted normal distribution

// T ≈ 3,717 AAPL daily log returns, 2012-01-03 to 2026-10-15 (Yahoo Finance adjusted close) · bars: number of days in each bin ·

line: fitted normal normal density

rˉ 2 N ( , s )

, density

rˉ ϕ((x − )/s)/s

,  : the standard

ϕ

### A.32 non-parametric regression: Apple  
*[L1 · A.32]*

t o m o r r o w ' s   a b s o l u t e   r e t u r n   |

r t + 1

|

data

local average (20 quantile bins)

OLS line

0.00 t o d a y ' s   r e t u r n   r t

// AAPL daily log returns, 8%

T ≈ 3,700

· each dot: today’s return   (across) and tomorrow’s absolute return

r  t

(up) · axes clipped at

±6%

and

∣r

t+1

∣

on  :

r  t

∣r

t+1

∣

, 20 quantile bins

∣r (x) =m^

∣ t+1 1 ∑r  ∈bin k n  k

t

, the fits use every observation · the local average is a non-parametric regression of r  t

of   with equal counts,   points in bin   · OLS line:

, intercept  , slope

a + b r  t

∣ =t+1

n  k

∣r

a

k

b

### A.33 bias-variance trade-off: a simulation  
*[L1 · A.33]*

too flexible (h = 0.01)

about right (h = 0.05)

too rigid (h = 0.3)

y

x

x

x

1.0

m(x) = sin 2πx // simulated: dashed = true function Gaussian kernel (the weight function), 100 points

, blue = local average with bandwidth  ,

h

flexible (small bandwidth): follows the noise, more variance

rigid (large bandwidth): cannot follow the function, more bias

m^ h

(x) =

∑i

K(

x−x  i h

)y  /

i ∑i

K(

x−x  i h

K ,   a

)

### A.34 bias-variance trade-off: mean squared error  
*[L1 · A.34]*

average over x, 300 samples

b i a s 2

variance

2 M S E   =   b i a s    +   v a r i a n c e

1 0 − 2

1 0 − 1

bandwidth h (left: flexible, right: rigid)

// same simulation, 300 samples:

MSE(h) = (E[

m^ h

(x)] −

2

m(x)) +

Var (

m^ h

(x))

, each term averaged over

x

the trade-off cannot be removed. the degree of flexibility has to be chosen; lecture 03 does this with cross-validation

### A.35 order statistics  
*[L1 · A.35]*

x   ≤(1)

x   ≤(2) ⋯ ≤ x (T )

order statistics: the sorted sample. empirical quantiles are order statistics

in this course integer. with

x =qp T = 250

(⌈T p⌉) and

, where p = 0.05

⌈T p⌉ , that is

rounds x

(13)

T p

up to an

historical VaR is an order statistic (lecture 02)

PYTHON

>>> np.quantile(r, 0.05, method="inverted_cdf")   # x_(ceil(Tp))

>>> np.quantile(r, 0.05)                          # default: linear interpolation

### A.36 the Wald–Wolfowitz runs test  
*[L1 · A.36]*

example: 1 = up day, 0 = down day, 39 days

0 0 0 0 0 0 0 0 0 0

1 1 1 1 1 1 1 1 1 1 1

0 0 0 0 0 0 0 0

1 1 1 1 1

R = 1 + number of changes from 0 to 1 or from 1 to 0

a test for serial independence. the data are first turned into a 0/1 sequence, e.g. hits

, or the VaR

1(x   >i

1(x   >i

1(r   >t

bench t

y  )i

,

,

0)

I  t

r

)

R

is the number of runs, the blocks of equal digits.   =

T  0

number of zeros,   = number of ones,

T  1

T = T   +0

T  1

too few runs means streaks or clustering; too many means alternation. either way, the observations are not independent

### A.37 runs test: distribution under the null  
*[L1 · A.37]*

E[R] = 1 +

2T  T 0 1 T

,

Var(R) =

0 1

2T  T   (2T  T   − T ) T (T − 1)

0 1

2

,

z =

R − E[R] Var(R)

a N (0, 1) ∼

observed R = 9

E[R]

10,000 shuffles of the string

shuffles

zeros (down days),

21

T   =0

// E[R] = 1 + 2 ⋅ 21 ⋅ 18/39 = 20.4 20.4)/3.06 = −3.72

, two-sided

·

Var(R) = 9.38 p = 0.0002

T   =1

18

ones (up days),

T = 39 R = 9 ,

·

, sd

= 3.06

·

z = (9 − R ≤ 9

· shuffles with

: 0.0000

(seed 60231)

R

the observed   is far in the left tail: reject independence. the up and down days come in streaks

large-sample approximation in HW1 2f; exact critical values in Mann, ch. 15

number of runs R

### A.38 the Kolmogorov–Smirnov test  
*[L1 · A.38]*

FT

(x) =

1 T

T

∑ t=1

1{x   ≤ t

x},

D   =T

sup FT

x

(x) −

F  (x)

0

cumulative share of days

e m p i r i c a l   C D F    ̂ F T

F 0 =  Φ

l a r g e s t   g a p      =   0 . 0 7 7 5

D T

// AAPL daily log returns, standardised (r   −t , T = 3,717 · the largest gap is 0.0775

)/srˉ , at

z = −0.58

z   =t D   =T

0 s t a n d a r d i s e d   d a i l y   l o g   r e t u r n   z t

1

F  0 D  T

is the largest

: the data are i.i.d. draws

H  0 from  , a fully specified CDF. vertical gap between the empirical and the hypothesised CDF; reject when it is large

### A.39 programming with random numbers  
*[L1 · A.39]*

all languages generate pseudo-random numbers using a random- number generator and a seed

the numbers look random but are controlled by the seed. change the seed, change the numbers; use the same seed, get the same numbers

if others are to replicate our results exactly, we need to seed the generator before we start

real numbers

usually from a specific distribution

integers

uniformly distributed over a range, e.g.

1, … , N

dummies

Bernoulli, Boolean or indicator variables, with a specified Pr(D = 1)

for the dummy

D

### A.40 random numbers from a given distribution  
*[L1 · A.40]*

. modern generators create uniformly distributed numbers, NumPy and SciPy can also simulate from dozens of distributions

U [0, 1)

if we want draws from a distribution with CDF   and cannot find a function for it: draw set

. then   has the desired distribution

, uniform on 0 to 1, and

x = G (u)

u ∼ U (0, 1)

−1

x

G

this assumes that we can compute

G−1

, the inverse of

G

PYTHON

>>> u = rng.random(T)

>>> x = scipy.stats.t.ppf(u, df=3)      # inverse CDF: Student-t draws

### A.41 random integers, permutations, dummies  
*[L1 · A.41]*

Python has functions for random integers with user-specified bounds, with or without replacement

a permutation randomly reorders the integers shuffle is a permutation of the rows of a vector, series, array or dataframe

. a

{1, … , N }

dummies are usually user-created: D = rng.random() < p equals True with probability p

PYTHON

>>> rng.integers(0, T, size=T)             # bootstrap indices

>>> rng.permutation(r)                     # shuffle

>>> rng.random(T) < p                      # dummies

### A.42 NumPy generators (HW1)  
*[L1 · A.42]*

PYTHON

>>> rng = np.random.default_rng(seed)      # once. a Generator over PCG64

>>> rng.standard_t(df, size=T)

>>> rng.choice(x, size=T, replace=True)    # bootstrap

>>> rng.permutation(x)                     # shuffle

create the generator once and pass it to your functions. HW1 3a: do not seed inside the function

do not reseed with the same seed inside a function or loop. every replication would reproduce the same sample, and every bootstrap SE would be zero

### A.43 runs test: two samples  
*[L1 · A.43]*

the runs test can also check whether two samples y  , … , y T  1 1

come from the same distribution

x  , … , x T  0

1

and

combine the samples, sort by size, replace each   by 0 and each   by 1, and count the runs

R

y  i

x  i

few runs means the two samples sit in different places; Var(R) sample sizes

and   are the same as on A.37, with   and   the two

T  0

T  1

z

E[R]

,

### A.44 KS with estimated parameters: Lilliefors  
*[L1 · A.44]*

D   =T

sup FT

x

(x) −

Φ

x −  μ^ σ^

)

(

samples

k n o w n   μ  σ

,

e s t i m a t e d    ̂ ,  ̂ μ  σ

// 2,000 normal samples of T = 250, seed 60231 · dashed:

95% quantiles, 0.087 with known parameters and 0.056 with estimated ones

the standard critical values assume with known parameters

F0

,μ^ σ^ estimating first moves   towards D  T the data, so and the standard test almost never rejects

is smaller under

H  0

F  0

the Lilliefors test uses the corrected critical values for normality. bootstrapping creates ties and has the same problem

0.02 D

0.04 H 0

T   u n d e r    ,   n o r m a l   s a m p l e s   o f   T   =   2 5 0

### A.45 KS: pitfalls and code  
*[L1 · A.45]*

on raw returns can reject because of location

N (0, 1)

testing or scale, not only because of the tail shape: standardise first

failing to reject does not prove normality

PYTHON

>>> scipy.stats.kstest(z, "norm")

>>> statsmodels.stats.diagnostic.lilliefors(r, dist="norm")

### A.46 bootstrap: limits  
*[L1 · A.46]*

the justification is asymptotic: the bootstrap distribution approaches the true sampling distribution only as the sample grows

it can fail for extreme quantiles, maxima and very heavy tails: the resamples can never go beyond the largest observed value

the i.i.d. bootstrap is invalid for dependent data, e.g. volatility clustering: resampling single days destroys the ordering. use a block bootstrap, which resamples blocks of consecutive days

more replications   add no information: they only reduce simulation noise. only the sample size   does

T

B

---

# Part 2: Modeling Risk

### references  
*[L2 · slide 2]*

quantifying value at risk

Ruppert & Matteson, ch. 19.1–19.4

Tsay, ch. 7.1, 7.3 and 7.4

HMPY, ch. 7.9 on simulating VaR

Christoffersen (2012), Elements of Financial Risk Management, 2nd ed., ch. 8.1–8.5 (backtesting)

quantifying binary risk

Ruppert & Matteson, ch. 11.2 and 11.6 (binary regression)

remark: a VAR is a vector autoregression; a VaR is a value at risk. this is a lesson about VaRs, not VARs

### introduction  
*[L2 · slide 3]*

introduction.

goal: model rare events for risk management.

conditional quantile models. fix the probability (e.g. 5%), model the loss and how it varies over time. this gives VaR (value at risk) and ES (expected shortfall), estimated parametrically and non-parametrically

conditional probability models. fix the event (e.g. a loss beyond 2%), model its probability and how it varies over time: probit and logit

backtesting, throughout. does the model do what it promises?

### risk measurement: goal and definitions  
*[L2 · slide 4]*

goal: make risk comparisons across a variety of assets to aid decision making of some sort. it is used for:

the determination of risk capital and capital adequacy

a management tool

insurance premiums

definition 1: risk measure

a mathematical method for capturing risk

definition 2: risk measurement

a number that captures risk. it is obtained by applying data to a risk measure

### risk measurement: three common measures  
*[L2 · slide 5]*

the three most common risk measures:

1.

volatility (vol, or  )

σ

2.

value at risk (VaR)

3.

expected shortfall (ES), also known as expected tail loss (ETL) or conditional VaR (CVaR)


## quantile models: estimation

### VaR basics: definitions  
*[L2 · slide 6]*

Definition (value at risk).  value at risk (VaR) is the smallest loss   such that the probability of losing more than V  α over a period of length   is no more than  . if   is the cdf of the change in value over   periods:

V  α

F  t

α

t

t

α = F  (−V  ) ⟺t

α

V   =α −F (α)

−1 t

Definition (expected shortfall).  expected shortfall (ES) is the expected loss conditional on a loss of at least VaR. if r ∼ F  t

′ F  t with density  :

S   ≡α −E(r ∣ r ≤ −V  ) =α

1 α

−V  α

∫−∞

−r ⋅

F  (r) dr

′ t

α //  : the tail probability, e.g. 5% ·  ,  : VaR and ES, reported as positive losses ·  : the return over the period ·  : divides by −V  ) =α

, which makes ES a conditional mean

S  α

V  α

α

r

1 α

Pr(r ≤

### VaR basics: a VaR example  
*[L2 · slide 7]*

days

− V 5 %   =   - 0 . 0 2 7 0

5% of the days are to the left

95% of the days are to the right

daily log return (axis clipped at ±10%; the estimates use every day)

// AAPL daily log returns width 0.25% · blue: the 5% of days with the lowest returns · line: the 5% quantile a loss of 2.70% of the position in one day

, Yahoo Finance adjusted close, 2012-01-04 to 2026-10-15, T = 3,717 · bars: number of days per bin of = 0.0270,

= -0.0270, so the historical 5% VaR is

−V  5%

V  5%

r   =t

ln(P  /P  ) t−1 t

### VaR basics: an ES example  
*[L2 · slide 8]*

days

− S 5 %   =   - 0 . 0 4 1 6 (mean of the blue days)

− V 5 % = -0.0270

daily log return, the worst 5% of days only

r   =t

ln(P  /P  ) t−1 t

, Yahoo Finance adjusted close, 2012-01-04 to 2026-10-15, T = 3,717 · bars: the 185 days with the

// AAPL daily log returns lowest returns, S  5% = 0.0416 >

= 0.0270

⌊0.05 T ⌋

V  5%

= 185 · solid line: the 5% quantile

−V  5%

= -0.0270 · dashed line: the mean return on those days,

−S  5%

= -0.0416 · so

### VaR basics: facts  
*[L2 · slide 9]*

facts about VaRs and ES:

1.

VaRs are just quantiles

2. S   ≥α

V  α

3. F  (x) t any

contains all the information needed to find   and   for α

S  α

V  α

4. F  (x) t

V  α

,   and   all depend on the horizon (the number of

S  α

periods) over which we measure changes in value

F  t

if   is the cdf of  -period returns, the VaR for any amount currently invested is

t

X

VaR = −X ⋅ F  (α)

−1 t

so how can we estimate   and  ?

S  α

V  α

### historical simulation: the method  
*[L2 · slide 10]*

the simplest way to estimate VaR and ES is by historical simulation.

1.

use a sample of   independent observations of returns (the last 500 days is 1 commonly used)

{x  , … , x  }

N

N

2.

order them from smallest to largest:

≤x~ 1

2 ⋯ ≤  x~ ≤x~

N

3.

V   =α −F  (α)

−1 our estimate of t quantile of the sample: x~ F^−1 αN

=V^α −

(α) =

−

is minus the

α

αN

when between the nearest order statistics

is not an integer, we interpolate

8%

−V = x̃3 = −0.0254

−Ŝ = mean of the 3 lowest = −0.0429

-8%

sorted, smallest to largest

// AAPL daily log returns, the last N = 60 days, 2026-07-23 to 2026-10-15 · one bar per day · −  x~ 3

= 0.0429, the mean of the 3 lowest

= 5% × 60 = 3:

= 0.0254,

=V^5%

S^5%

αN

### historical simulation: ES, and what it gives  
*[L2 · slide 11]*

4.

our estimate of   is the average loss over the

S  α worst days:

αN

=S^α

1 αN

αN

∑ j=1

x~ − j

the average of the least the smallest of them, so

αN

worst losses is at

≥S^α

V^α

this gives us unconditional estimates of VaR and ES.

they are very simple to calculate, but do not allow for changing conditions

8%

−x̃1 = 7.64% −x̃2 = 2.70% −x̃3 = 2.54%

−V = x̃3 = −0.0254

−Ŝ = mean of the 3 lowest = −0.0429

-8%

sorted, smallest to largest

// AAPL daily log returns, the last N = 60 days, 2026-07-23 to 2026-10-15 · one bar per day · −  x~ 3

= 0.0429, the mean of the 3 lowest

= 5% × 60 = 3:

= 0.0254,

=V^5%

S^5%

αN

//  : the  -th smallest return ·

j

x~ j

αN

: the number of returns in the tail, e.g. 25 of 500 at

α = 5%

·  : the empirical cdf

F^

### historical simulation: Tsay’s IBM example  
*[L2 · slide 12]*

Tsay (Example 7.5) looks at daily IBM log returns, observations, so the 5% quantile calls for the observation ranked

N = 9,190

αN = 0.05 × 9,190 = 459.5

taking the average of the observations ranked 459th and 460th, Tsay estimates this quantile to be X = $107

. on a position of

−0.021603

: =V^5% −X ⋅

F^−1

(5%) =

−$10 ×7

(−0.021603) = $216,030

he goes on to calculate a 1% VaR of 3.630% and a 1% ES of 5.097%

V^α these are estimates   and   of the true values   and  . how reliable are they?

S^α

S  α

V  α

### historical simulation: standard error of a quantile  
*[L2 · slide 13]*

N

with   i.i.d. observations, the standard error of an estimated quantile is

σ   = V^α

1 f (q  )α

⋅

α(1 − α) N

,

α −V  α q   =

f (q  )α

is the (unknown) true pdf at the true quantile

q  α

so

σ V^α

typically increases as

α → 0

, as long as the tails are

at least as fat as the normal’s. our estimated VaRs become less reliable as we worry about less frequent events

example: when our data are

N (0, 1)

,

σ

V^5%

≈

2.1 , N

σ

V^1%

≈

3.7 N

### historical simulation: why we need f  
*[L2 · slide 14]*

the standard error of   needs the true pdf   at the quantile:

f

V^α

σ   = V^α

1 f (q  )α

⋅

unknown

α(1 − α) N

,

α −V  α q   =

f we do not know  . two ways out:

estimate   with a kernel density, and plug it into the formula

f

skip  : bootstrap the standard error directly (next slide)

f

### historical simulation: the bootstrap  
*[L2 · slide 15]*

1.

N

draw   observations from the data, with replacement

2.

S^α compute   (and  ) from the new set

V^α

3.

repeat steps 1 and 2 hundreds or thousands of times, keeping each estimate

4.

the standard deviation of the simulated S^α σ values of   (and  ) is our S^α

(and

σ V^α

V^α

)

count

0.020

± σ  ̂ V 5 %   =   ± 0 . 0 0 3 3

0.028

0.024 * ̂ V 5 % ,   B   =   2 , 0 0 0   r e s a m p l e s

0.032

0.036

// AAPL daily log returns, the last 500 days, 2024-10-17 to 2026-10-15 · bars: the 2,000 bootstrap estimates the estimate

= 0.0270 · shaded: their mean 0.0279 ± one standard deviation,

= 0.0033

σ

V^ 5%

V^ 5%

V^ ∗ 5%

, seed 60231 · solid line:

//

σ   = V^α

1 ∑b=1 B−1

B V^ ∗ ( b

Vˉ ∗ 2 − )

, with

V^ ∗ b

the estimate from resample   and

b

Vˉ ∗

their mean

// Ruppert and Matteson (2015, sec. 19.3): works for most VaR and ES estimates, not just historical simulation

### parametric models: a regression with normal errors  
*[L2 · slide 16]*

parametric models require assumptions about the true distribution of returns or losses, but they allow us to incorporate additional variables.

example: for daily data, suppose

r   =t

Z  β + t−1

ε  , t

ε   ∼ t

i.i.d. N (0, σ )2

what is the one-period-ahead VaR for

α = 5%

? and 1%?

//  : the return on day   ·

r  t

t

Z t−1

: variables known at

t − 1

β

·  : their coefficients ·  : the error ·  : its standard deviation

ε  t

σ

### parametric models: the VaR of the regression  
*[L2 · slide 17]*

1.

N (0, σ )2

i.i.d. ε  V VaR,  , solves

errors give

F  (ε) =

t

Φ(ε/σ)

, so the error at the

α = Φ(ε  /σ) ⟺V

−1

Φ (α) =

ε  /σ ⟺V

ε   =V

−1 σ Φ (α)

2.

the normal quantiles:

−1

Φ (5%) =

−1.64485363,

−1

Φ (1%) =

−2.32634787

3.

so the VaRs move with

Z t−1

:

−V

=t,5%

Z  β − t−1

1.64485363 σ,

−V

=t,1%

Z  β − t−1

2.32634787 σ

//  : the

Φ

N (0, 1)

cdf ·

Φ−1

: its inverse, the quantile function

### parametric models: where −1.645 comes from  
*[L2 · slide 18]*

s t a n d a r d   n o r m a l   d e n s i t y   ϕ  z (  )

z

α

−1 Φ (α)

//

Pr(Z ≤ Φ (α)) =

−1

α

// the standard normal density

· shaded: the lowest 5% (blue) and 1% (navy) of the probability · dashed lines:

values a z-table gives · table:

, the   quantile of

α

N (0, 1)

, from scipy.stats.norm.ppf

ϕ(z) −1 Φ (α)

−1

Φ (5%)

and

−1

Φ (1%)

, the

### parametric models: Tsay’s AR(2)-GARCH(1,1)  
*[L2 · slide 19]*

Tsay’s Example 7.3: IBM daily log returns.

mean equation. 6.6 × 10−4

r   =t

− 0.0247 r

t−2

+

a  t

constant

AR(2) term

shock

variance equation.

2 σ   =t

3.89 × 10−6 ω

+

0.0799 a

2 t−1

+

0.9073 σ

2 t−1

ARCH: yesterday’s surprise

GARCH: yesterday’s variance

the last observed values (day

N = 9,190

), which we feed in to forecast day 9,191:

r

=9189 −0.00201,

r

=9190

0.0128,

σ

2 9190

−4 = 3.3455 × 10 ,

a

2 9190

= 1.7112 × 10

−4

next: plug these in to get

r^9191

and

2 σ^9191

, then the VaR.

σ  ϵt t

a   =t

// shocks fade slowly

,

ϵ   ∼t

i.i.d.

N (0, 1)

·  : the variance given information to

2 σ  t

t − 1

·

α   +1

β  1

= 0.0799 + 0.9073 = 0.9872: high persistence, volatility

### parametric models: the one-day VaR  
*[L2 · slide 20]*

how can we calculate equations:

V^9191,5%

? plug the values into the

1.

2.

the mean equation, with

r^9191

=

6.6 × 10 −−4

r

=9189 −0.00201

: 0.0247 × (−0.00201) = 7.1 × 10−4

the variance equation, with 3.89 × 10 +−6

and 0.0799 × 1.7112 × 10 +−4

=

:

2 σ^9191

σ

2 9190

a

2 9190

0.9073 × 3.3455 × 10 =−4

3.211 × 10−4

3.

the 5% quantile and the VaR:

−

V^ 9191,5%

=

7.1 × 10 −−4

1.64485363 ×

3.211 × 10−4 −0.02876, =

V^ 9191,5%

= 0.0288

this is larger than the 2.16% from historical simulation. the GARCH VaR conditions on today’s volatility; historical simulation does not. the difference comes from conditioning, not from one method being worse

### quantile regression: the check function  
*[L2 · slide 21]*

problem: how can we use information from additional variables like

without the need for distributional assumptions?

Z t−1

solution: consider an alternative way to estimate the quantile of  :

r  i

α

≡x^α

argmin β

N

∑ i=1

w  (r   − α i

β),

w  (z) =

α

α ⋅ z (α − 1) ⋅ z

{

z ≥ 0 z < 0

N → ∞ as quantile of

r  i

, the   that minimises this sum converges to the

β

α

: the check function, an asymmetric absolute value: weight   on observations above  ,

α

β

w  α

// α

·   is chosen (5%, 1%); what we estimate is the quantile

x  α

1 − α

on those below ·  : the estimated quantile

x^α

### quantile regression: conditional quantiles  
*[L2 · slide 22]*

if we replace that sum with =x^α

′β β   +0 X i

converges to the conditional quantile of  .

argmin

N 0 β ∑i=1 β  ,

w  (r   −

α

i

′β β   −0 X , then )i r  i

Definition (conditional quantile).  the conditional quantile of   given   is simply the quantile of the conditional distribution

f (y ∣ X)

X

:

y

q  (X) = α

F  (α),

−1 y∣X

i.e. P (y ≤

q  (X) ∣ α

X) = α

in plain words: fix  , look only at the  ’s with that  , take their   quantile.

α

X

X

y

for VaR:

y = r  t

and

X = Z t−1

, so

−V   =t,α

q  (Z  ) t−1 α

remark: the estimates of although convergence may be slow for

β  ,

0 β

α → 0

or

1

are asymptotically normal,

X  i //  : a

K × 1 α conditional   quantile ·

vector of variables ·  : their coefficients ·  : the intercept · t

: the VaR for day

β  0

β

V t,α

F y∣X

: the cdf of   given  ,

y

−1 X F y∣X

its inverse ·

q  (X) α

: the

### conditional quantiles: a picture  
*[L2 · slide 23]*

q u a n t i l e   r e g r e s s i o n   l i n e ,      =   0 . 0 5

τ

5 %   q u a n t i l e   o f   t h e      i n   t h a t   g r o u p

r t

y

r =

t ,   t o d a y ' s   r e t u r n

calm third N = 1,239

mid third N = 1,238

top 10% N = 372

0.02 t − 1  ,   y e s t e r d a y ' s   a b s o l u t e   r e t u r n r =  | X

0.04

0.03

|

0.05

0.06

y

X

fix  , take the  ’s with that  , shade their lowest 5%: the dots are after a big move (  large), the 5% quantile, and so is lower

, and the quantile regression line joins them.

(X)

−V

t,5%

0.05

X

,

q

X

// AAPL daily log returns middle third, top 10% · 5% quantile of   in each: -0.0237, -0.0254, -0.0377 · line:

ln(P  /P  ) t−1 t

r   =t

r  t

, Yahoo Finance adjusted close, 2012-01-04 to 2026-10-15, T = 3,717 · groups by

t−1 , at the group medians -0.0237,

: calm third,

∣

∣r

q^0.05 −0.0227 − 0.36 ∣r

=

t−1

∣

-0.0259, -0.0356 · curves: kernel densities, drawn sideways

### quantile regression: an example  
*[L2 · slide 24]*

Modeling systemic house price risk · François-Michel Boire (HEC Montréal, U. Western Ontario) and Simon van Norden (HEC Montréal, CIRANO and CIREQ) · Bank of England, September 2018

question: does more mortgage debt shift every house-price outcome the same way, or mostly the bad ones?

reading it: one regression per  ; a flat line would mean debt moves all quantiles alike, as OLS assumes

τ

// source: Boire and van Norden (2018), slide 23 · horizontal:

the quantile   · dash-dot and grey: the coefficient on mortgage debt/GDP, 95% band · red: OLS

τ

τ = 0.10

−0.04 at , OLS about

takeaway: about τ = 0.90 0 near   at debt mostly worsens the low quantiles, the risk, which OLS averages away

, −0.02

:

### quantile regression: the estimates  
*[L2 · slide 25]*

c o e f f i c i e n t   o n   |

r t − 1

|

95% CI

quantile regression slope

OLS slope

q u a n t i l e   τ

a big move yesterday spreads today’s distribution: low quantiles fall, high ones rise, the mean (OLS) barely moves.

// AAPL daily log returns ∣r constant and t−1 lines: 95% confidence intervals

τ

∣

r   =t

ln(P  /P  ) t−1 t

, Yahoo Finance adjusted close, 2012-01-04 to 2026-10-15, T = 3,717 · quantile regressions of   on a

r  t

for   = 0.05, 0.10, …, 0.95 · slope -0.36 at   = 0.05, -0.03 at 0.50, 0.41 at 0.95; OLS slope -0.01 · band and dashed

τ

// the line compares the estimated slopes q  (r   ∣ τ

β  (τ ) +

β  (τ ) ∣r

t r

) =

∣

t−1

t−1

0

1

β (τ ) 1

to their OLS counterpart (horizontal line), as in Boire and van Norden (2018) · regression:

### quantile models: backtesting  
*[L2 · unnumbered]*

>_ section

1.

backtesting

2.

conditional coverage

3.

comparing risk models

### quantile models: backtesting  
*[L2 · slide 26]*

backtesting: definition.

backtesting is the process of validating our VaR (or ES) models using diagnostic tests.

backtesting requires that our models are validated out of sample, i.e. on data that were not used to estimate, calibrate or select the model

financial institutions are continually checking their VaRs

there are two main types of tests: coverage tests and independence tests

Christoffersen (2012) has a nice introduction to both types

### backtesting: a picture  
*[L2 · slide 27]*

−  ̂ V t , 5 %

−  ̂ V t , 1 %

daily return

loss beyond the 5% VaR

daily log return

quantile models: backtesting

// AAPL, the last 250 trading days, 2025-10-17 to 2026-10-15 · bars: daily log return · lines: minus the historical VaR for each day, from

the 500 previous days (out of sample) · blue bars: the 6 days with a loss beyond the 5% VaR (expected 12.5); 3 beyond the 1% VaR

(expected 2.5)

// hit:

I   =t

1(r   <t −  )V^t,α

· Anthony’s slide shows the same kind of chart from RBC’s 2019 annual report: daily trading revenue as bars and the

market-risk VaR as a line

### backtesting: VaR coverage  
*[L2 · slide 28]*

quantile models: backtesting

on average, losses should exceed their   only a fraction   of the time. an estimated VaR with this property has the correct coverage: like a correctly-sized test, which under the null exceeds its   critical value only a fraction   of the time.

α

α

V  α

α

I   =t

1(r   <t −V  ),

t,α

H   :

0 E(I  ) =t

α

I  t

hits  : a dummy, 1 on days when the loss exceeds the VaR and 0 otherwise. think about what estimate of market risk

implies for RBC’s

E(I  ) =t

α

is binary, so we can use a sign test:

I  t has an exact binomial distribution in finite samples, and in large samples

I  ∑t t

s   ≡1

s   − αT 1 α(1 − α)T

∼

N (0, 1)

### backtesting: ES coverage  
*[L2 · slide 29]*

S  α when losses exceed their  , the average loss should equal  . an estimated ES with this property has the correct coverage.

V  α

quantile models: backtesting

C  t

exceedance   is the amount by which the loss exceeds the ES. it is defined only on days with dropped from the sample:

; all other days are

−V   −α

r   >t

0

C   =t −r   −t

S  , α

H   :

0 E(C  ) =t

0

//  : the exceedance on a hit day · if the ES has correct coverage, the exceedances average zero

C  t

### backtesting: VaR independence  
*[L2 · slide 30]*

quantile models: backtesting

a coverage test detects whether   has correct coverage on average. but the true distribution might still change over time; if so, we would like to know when our VaR is higher and when it is lower.

F  (x) t

V  α

if changes in will not be independent

F  (x) t

are persistent, then the realisations of

I  t

is relatively more common we should expect periods when (higher risk) and others when it is less common (lower risk)

I   =t

1

that amounts to testing the null hypothesis of independence for the outcomes of Bernoulli trials: the Wald–Wolfowitz test, a.k.a. the runs test

### conditional coverage: the question  
*[L2 · slide 31]*

quantile models: backtesting

can we improve our   or  ? a test of conditional coverage tests ex post whether a given variable   could have improved V t,α

or

S t,α

Z  t

.

S  α

V  α

//  : a variable known when

Z  t

V t,α

is set, at

t − 1

(e.g. yesterday’s absolute return); a same-day variable would use information the forecaster

did not have

### conditional coverage: theorem and proof  
*[L2 · slide 32]*

quantile models: backtesting

Z  t

Theorem.  if   is correlated with correct coverage after conditioning on  . if   is correlated with conditioning on  .

does not have correct coverage after

does not have Z  t

, then Z  t

, then

S t,α Z  t

C t,α

t,α

V t,α

I

Proof.  suppose coverage is correct after conditioning: Z  ) =t

for all values of  . then

Z  t

α

E(I

∣

t,α

Cov(I t,α E(I

, Z  ) t Z  ) t,α t )t,α , Z  ) t

t,α

t,α t

) E(Z  ) t

Z  ) − E(I

= E(I = E[E(I = E[E(I = α E(Z  ) − α E(Z  ) = 0

Z   ∣ Z  )] = E[Z   E(I t ∣ Z  )] = α

t,α t

t,α

t

t

t

t

∣ Z  )] = α E(Z  ) t

t

t,α

E(I

so  Cov(I

t,α

so correct conditional coverage   zero correlation. contrapositive: correlation argument for

t,α Z  ) =t  α ∣ t,α Z  ) =t E(C   ∣

with target 0:

⇒ ⇒ E(I

for some  . same 0 ⇒ Cov(C  , Z  ) =

C t,α

Z  t

t,α

t

0. ■

// law of iterated expectations: fix   first, then average; once   is fixed it is just a number · intuition: if the hit rate were   on

Z  t

Z  t

α

every kind of day,   could not predict hits ·

Z  t (ES coverage) ·  : a variable known at

Z  t

I

t,α

: the hit indicator, 1 on a day with

r   <t −V t,α

·

C t,α

: the exceedance

−r   −t

S t,α

on a hit day

t − 1

### conditional coverage: the test  
*[L2 · slide 33]*

quantile models: backtesting

H   :0 corr(C  , Z  ) = to test to the few days with a that   is binary:

I  t

t,α

t

0 C t,α

, apply any test for zero correlation

. to test

H   :0 corr(I

t,α

, Z  ) = t

0

, note

corr(I

t,α

, Z  ) = 0

t,α t

t ⟺ E(I ⟺ Pr(I ⟺ E(Z   ∣ I

t,α

t

) E(Z  ) = 0 t

Z  ) − E(I = 1) E(Z   ∣ I

t,α

t

= 1) = E(Z   ∣ I

t,α

t,α

= 1) = E(I = 0)

t,α

t

) E(Z  ) t

t,α

so we test whether the mean of   is the same on hit days and on the other days

Z  t

e.g. regress   on a constant and

Z  t

I

t,α

, then test

H   :0 β   =I

0

### comparing risk models: right or better?  
*[L2 · slide 34]*

quantile models: backtesting

suppose two models (A and B) give two different VaR estimates {V  , V  }

and two different ES estimates

{S  , S  }

.

A t,α

B t,α

A t,α

B t,α

problem: how can we tell which one is right?

solution: both could simultaneously be right. if they condition on two different information sets, both may have correct coverage, and both VaRs may also satisfy independence

problem: how can we tell which one is better?

solution: can only one help to improve the other?

### comparing risk models: an example  
*[L2 · slide 35]*

example: model A might be the VaR from a correctly specified GARCH(1,1); model B might be the VaR from a historical simulation. assume both have correct coverage rates:

E(I

A ) =t,α

α = E(I

B )t,α

quantile models: backtesting

key concept: check for correlation between one model’s forecasts and the other model’s forecast errors. for VaRs, test for correlation between one model’s and the other model’s

(the hits)

V t,α

I

t,α

### comparing risk models: VaR  
*[L2 · slide 36]*

H   : 0 Cov (I

A t,α

B , V  ) = t,α

0 ⟺ E(V   ∣

B I t,α

A =t,α

0) = E(V   ∣

B I t,α

A =t,α

1)

quantile models: backtesting

rejecting improve model A.

H  0

rejects the null hypothesis that model B cannot

H   : 0 Cov (I

B t,α

A , V  ) = t,α

0 ⟺ E(V   ∣

A I t,α

B =t,α

0) = E(V   ∣

A I t,α

B =t,α

1)

rejecting improve model B.

H  0

rejects the null hypothesis that model A cannot

the question: on the days model A fails ( VaR higher than on A’s quiet days?

I =A

1

), is model B’s

if yes, B saw the danger A missed: B carries information about A’s failures, reject H  0

if no, B’s VaR looks the same either way: B adds nothing to A

bottom line: if my VaR fails exactly on the days your VaR is high, your model knew something mine did not.

// why the

⟺

holds: the same steps as on “conditional coverage: the test.”, with

Z   =t

B V t,α

: for a 0/1 indicator, zero covariance means

equal means on hit days and on the other days

### comparing risk models: ES  
*[L2 · slide 37]*

for ESs, test for correlation between one model’s (the exceedance): other model’s

C t,α

S t,α

and the

quantile models: backtesting

H   : 0 Cov (S  , C  ) =

H   : 0 Cov (S  , C  ) =

B t,α

A t,α

A t,α

B t,α

0

0

rejecting it rejects that B cannot improve A

rejecting it rejects that A cannot improve B

we might reject one again when we introduce forecast encompassing

, or both, or neither. we will see this

H  0

in our example of a GARCH(1,1) (model A) and a historical simulation (B), we would expect that A can improve B, because it uses more information (past squared returns)

### quantile models: backtesting  
*[L2 · slide 38]*

backtesting: general comments.

backtests lack power. inference about rare events requires many observations.

the lower  , the more data required

α

if VaRs are frequently updated, we should not expect to identify bad VaR models before they are replaced (with newer bad VaR models)

many methods have been proposed to address this. most rely, to some degree, on assumptions linking the performance of higher- α VaRs to lower-  VaRs: e.g. fat-tailed GARCH models, extreme

α

value theory, multiple-  tests

α

how do we backtest the assumptions?

### probability models: estimation  
*[L2 · unnumbered]*

>_ section

1.

probability forecasts

2.

probits and logits

### probability forecasts: fix the event  
*[L2 · slide 39]*

think of risk as a cdf

F  (r  ) t t

that varies over time.

1.

VaRs characterise part of that risk by picking a quantile moves over time and showing how

−1 F  (α) t

α

probability models: estimation

2.

an alternative is to pick an amount, say a loss of  , and show how the probability

moves over time

F  (ζ) t

ζ

both show us movements in (the lower tail of) principle we could use either one to measure and manage risk. however, regulators often require the VaR approach: it is easy to calculate and interpret.

, so in

F  (r ) t t

### probability forecasts: where they are used  
*[L2 · slide 40]*

in many other situations, we simply need to estimate or forecast the probability that a specific event will occur:

probability models: estimation

loan default?

convertible bonds exchanged?

option exercise?

a change in the bank rate?

death before pensionable age?

claims against the personal liability part of auto insurance?

### probability models: estimation  
*[L2 · slide 41]*

probability forecasts: binary events.

we can model these events with a binary indicator variable  :

I  t

I   =t

1 0

{

if the event occurs at t

otherwise

E(I  ) =t

Pr(event occurs),

E(I   ∣t Ω  ) =t

Pr(event occurs ∣ Ω  )t

//  : the information set used for the forecast

Ω  t

problem: how do we estimate a model when our dependent variable is binary?

how do we backtest a model when our dependent variable is binary?

### probits and logits: why not OLS  
*[L2 · slide 42]*

what if we just estimate

E(I   ∣t Ω  )t

with OLS?

probability models: estimation

E(I   ∣t X  ) ≈t

′β^ X , t

β^

≡

′

′ (X X) X I

−1

OLS is BLUP, the best linear unbiased predictor

but

X

′β^ <t

0

or

> 1

is possible!

and the regression errors are non-normal and heteroscedastic: each error takes one of two values, ′β^ ′β^ ′β^ −X X =t t t

or 1 −

I   −t X

ε   ≡t

therefore OLS is inefficient

### probits and logits: a model for probabilities  
*[L2 · slide 43]*

probability models: estimation

the common solution is to estimate a probit or a logit by maximum likelihood (MLE):

I   =t

′ F (X  β) +t

ε  , t

F (⋅) :

(−∞, ∞) → [0, 1]

probit F (z) ≡ Φ(z)

: the standard normal cdf

logit

F (z) ≡ Λ(z) =

ez 1 + ez

: the logistic cdf

X  t

//  : the explanatory variables, known when the forecast is made ·  : the true coefficients, estimated by   ·  : a cdf, so the fitted probability stays between 0 and 1

β

β^

F

### probability models: estimation  
*[L2 · slide 44]*

probits and logits: the two cdfs.

F(z)

F(z), log scale

p r o b i t   Φ (  ) z

z / ( 1 + l o g i t   e

z e )

1 0 0

1 0 − 1

1 0 − 2

1 0 − 3

1 0 − 4

1 0 − 5

1 0 − 6

1 0 − 7

z

z

// left: the two cdfs on a linear scale · right: the same on a log scale, where the lower tails differ: at z = -5, logistic cdf is 6.7e-03

Φ(z)

= 2.9e-07 and the

// probit:

Φ(z) =

z ∫−∞

ϕ(u) du

· logit:

Λ(z) = e /(1 +

z

e )z

bottom line: probit and logit agree in the middle but differ in the tails; the logit gives rare events far higher z = −5 probability (at for tail events like

, about 20,000×), so the choice matters r < −2%

.

### probability models: estimation  
*[L2 · slide 45]*

probits and logits: likelihood.

while they look similar, the logistic distribution puts significantly more weight in the tails, so the models may give different results if large outliers are present. estimation is by MLE, treating each   as an independent Bernoulli draw:

I  t

L(β ∣ I, X) =

[1 −

′ F (X  β)] ⋅ t

∏ I  =0t

T

′ F (X  β) = ∏ t I  =1t

∏ t=1

(1 −

′ F (X  β)) t

1−I  t

′ F (X  β) t

I  t

∴  L(β ∣ I, X) =

T

∑ t=1

I   ln F (X  β) +

t

′ t

(1 − I  ) ln (1 − t

′ F (X  β)) t

all the usual inference methods for MLE estimation apply.

//  : the likelihood, a function of   given the data ·

L

β

L = ln L

: the log-likelihood ·   maximises it

β^


## probability models: backtesting

### probability forecasts: backtesting  
*[L2 · slide 46]*

what diagnostic tests can we use to backtest a set of probability forecasts  ?

p^t

unconditional coverage: I   −t E(I  ) =t simulated critical values or HAC standard errors

p^t is not normal, so test with

should have mean zero under

. under

I   −t p^t

E(

H  0

)p^t

,

H   :0

I   −t

p^t

independence: should not be autocorrelated. test with simulated critical values or HAC standard errors. the runs test is misspecified here:   is not constant

p

conditional coverage: y ∈ Ω values or HAC standard errors

H   :0 E(I   −t t−1  0 ) =

Cov(I   −t

with

, y

p^t

∣p^t Ω) = 0

. is there any variable

? test with simulated critical

think: how to simulate under

?H  0

### further reading: optional  
*[L2 · slide 47]*

extreme value theory

HMPY 18.4; Tsay 7.5 and 7.6

quantile regressions

Koenker, R. and K. Hallock (2001), “Quantile regression”, Journal of Economic Perspectives 15(4), 143–156

Davino, C., M. Furno and D. Vistocco (2014), Quantile Regression: Theory and Applications, Wiley

Chernozhukov, V. and L. Umantsev (2000), “Conditional value- at-risk: aspects of modeling and estimation”, in Fitzenberger, Koenker and Machado (eds.), Economic Applications of Quantile Regression

backtesting probability models

see lecture notes 2A


## Appendix (technical details)

### A.1 risk measures: coherence  
*[L2 · A.1]*

a risk measure   is subadditive if merging two positions never adds risk:

ρ

ρ(L   +A L  ) ≤B

ρ(L  ) +A

ρ(L  )B

5% risk measure

one loan

two loans, VaR or ES of the sum

sum of the two single-loan numbers

VaR

ES

// two independent loans, each loses 100 with probability 4%, else 0. Pr(at least one loss) = 0.0784 > 5%. ES of one loan:

(0.04 × 100)/0.05

VaR fails here: each loan alone has a 5% VaR of 0, the two together have 100. diversification looks risky

ES passes. this is one reason regulators (Basel’s FRTB) moved trading-book capital from VaR to ES

### A.2 ES: why divide by α  
*[L2 · A.2]*

ES is a conditional mean. the condition, probability  :

α

r ≤ −V  α

, has

E(r ∣ r ≤ −V  ) =α

E(r ⋅ 1(r ≤ −V  ))α Pr(r ≤ −V  )α

=

1 α

−V  α

∫−∞

′ r F  (r) dr t

without the  , the integral is too small, and smaller than

V  α

1 α

α ⋅ S  α

: at

α = 5%

, twenty times

with it,

S   ≥α

V  α

always holds, as the facts slide says

the historical estimate does the same: it divides the sum of the

worst losses by

αN

αN

### A.3 VaR: signs and units  
*[L2 · A.3]*

the quantile the sign and report a positive loss:

−1 F  (α) t

of returns is negative; VaR and ES flip

−1 V   =α −F  (α) > t

0

many texts and banks quote the confidence level VaR” is our

V  5%

1 − α

: a “95%

units: a fraction of the position (0.027 = 2.7%), or currency once multiplied by the amount invested X

with log returns, the exact dollar loss is (A.6) slightly below

X V  α

X (1 − e

)−V  α

,

### A.4 VaR and ES, step by step (4/4)  
*[L2 · A.4]*

days

− V 1 %

− S 1 %

daily log return (axis clipped at ±10%; the estimates use every day)

// 1%: the 37 worst days ·

V  1%

= 0.0492,

S  1%

= 0.0688 · a smaller   moves both further left

α

//

−V   =α

−1 F  (α) t

: the   quantile ·

α

−S   =α E(r ∣ r ≤ −V  )α

: the mean beyond it

### A.5 VaR: the horizon  
*[L2 · A.5]*

if daily returns are i.i.d. N (0, hσ )2

, so

N (0, σ )2

, the  -day log return is

h

V

(h) =α

(1)

h α V

PYTHON

>>> r10 = r[-3710:].reshape(371, 10).sum(1)   # 371 non-overlapping 10-day log returns

5%: 1-day VaR 0.0270 x sqrt(10) = 0.0854   10-day historical VaR 0.0794

1%: 1-day VaR 0.0492 x sqrt(10) = 0.1556   10-day historical VaR 0.1493

Basel’s market-risk rules used a 10-day horizon, often scaled up from 1-day VaR this way

on Apple the square-root rule overstates the 10-day historical VaR a little; with fat tails and volatility clustering it can err either way

### A.6 Apple: VaR in dollars  
*[L2 · A.6]*

the VaR of any amount   invested is returns, a fall of   in the log price loses

V

. with log )−V

X(1 − e

:

−1 −X ⋅ F  (α) t

X

exact dollar loss: X(1 − e

V^ 5% )−V^ linear approximation: XV^

= 0.0270 with X = $1,000,000

= $26,634

= $26,995

// AAPL, all 3,717 days from 2012-01-04 to 2026-10-15, the 5% historical VaR of A.7 ·  : the amount invested · the two dollar figures differ because

1 − e <−V

V

X

### A.7 Apple: historical and normal VaR and ES  
*[L2 · A.7]*

all 3,717 days, 5%

all 3,717 days, 1%

last 500 days, 5%

last 500 days, 1%

αN

185.85

HS VaR

0.0270

HS ES

normal VaR

normal ES

// AAPL daily log returns 17. VaR and ES as positive losses, fraction of the position. HS, historical simulation: = mean of

, Yahoo Finance adjusted close, 2012-01-04 to 2026-10-15, T = 3,717; the last 500 days start 2024-10- S^ is not an integer,

worst days. normal:

, interpolated when

−1 s ϕ(Φ (α))/α

=V^ −( +rˉ

over the

=S^ − +rˉ

−1 s Φ (α))

=V^ −

⌊αN ⌋

−  x~ j

x~ αN

αN

,

r   =t

ln(P  /P  ) t−1 t

at 5% the two methods nearly agree; at 1% the normal VaR is too small: Apple’s left tail is fatter than the normal’s

### A.8 historical simulation: αN not an integer  
*[L2 · A.8]*

with all of Apple’s 3,717 days, the 5% quantile falls between two order statistics:

αN = 0.05 × 3,717 = 185.85,

=x~ 185 −0.02704,

=x~ 186 −0.02699

=V^5% −(

+x~ 185

0.85 (

−x~ 186

x~

185

)) =

0.02700

linear interpolation between the step

x~ 185

and

x~ 186

, weight 0.85 on

Tsay averages the two neighbours, weight 0.5, because αN = 459.5

NumPy’s np.quantile uses a slightly different rule by default; with thousands of days the difference is negligible

### A.9 quantile SE: the normal constants  
*[L2 · A.9]*

N (0, 1)

for the standard error is a constant over

data the true density at the quantile is known, so

N

:

σ   = V^α

c  α , N

c   = α

α(1 − α) −1 ϕ(Φ (α))

α

5%

1%

−1 Φ (α)

−1 ϕ(Φ (α))

α(1 − α)

c  α

2.11

3.73

//

N (0, 1)

data:

c   =α

α(1 − α)

−1 / ϕ(Φ (α))

, so

σ   ≈ V^α

α N c  /

·  : the

ϕ

N (0, 1)

density

the 1% constant is 3.7 (3.73), not 3.8. the SE grows quickly as   falls: the density at the quantile shrinks faster than

α

α(1 − α)

### A.10 kernel density: the idea  
*[L2 · A.10]*

a histogram with the bins replaced by a smooth bump   around each observation:

K

f^ (x) =

1 N h

N

∑ i=1

K

x − x  i

( h

)

K

: the kernel, a density such as the

N (0, 1)

;  : the bandwidth,

h

how wide each bump is

h

small  : a noisy estimate; large  : a smooth but biased one (the bias-variance trade-off of lecture 01)

h

f^ q^α (

)

plug observations, so   is imprecise there, and so is the SE

into the SE formula. in the far tail there are few

f^

### A.11 Apple: bootstrap of the VaR  
*[L2 · A.11]*

2,000 bootstrap VaRs

estimate 0.0270

95% CI [0.0219, 0.0344]

count

0.0200 0.0225 0.0250 0.0275 0.0300 0.0325 0.0350 0.0375

historical 5% VaR, last 500 days

// AAPL daily log returns, the last 500 days, 2024-10-17 to 2026-10-15 · bars: the 2,000 bootstrap estimates

V^ ∗ 5%

, each from 500 draws with

replacement · seed 60231 ·

σ  V^

: their standard deviation

1 ∑b V^ ( B−1

∗ b

Vˉ ∗ 2 − )

### A.12 Apple: SE of VaR and ES  
*[L2 · A.12]*

last 500 days

estimate

SE, formula f^

with kernel

f^ q^α (

)

SE, bootstrap

95% CI

VaR 5%

VaR 1%

ES 5%

ES 1%

[0.0219, 0.0344]

0.0117

[0.0381, 0.0764]

0.0047

[0.0345, 0.0526]

0.0106

[0.0497, 0.0888]

// AAPL daily log returns, the last 500 days, 2024-10-17 to 2026-10-15. formula: Scott’s bandwidth). bootstrap: B = 2,000 resamples with replacement, seed 60231, percentile interval

α(1 − α)/N f^ q^α /  (

)

with a Gaussian kernel density   (scipy,

f^

the kernel formula and the bootstrap agree on the order of magnitude, not on the digits

the 1% VaR is far less precise than the 5% one: with 500 days, only 5 observations lie beyond it

### A.13 GARCH(1,1) in one slide  
*[L2 · A.13]*

today’s variance is a weighted mix of a constant, yesterday’s squared shock and yesterday’s variance:

2 σ   =t

ω + α  a

2 1 t−1

+

β  σ

2 1 t−1

,

a   = t

σ  ϵ t t

a big shock raises tomorrow’s variance;   close to 1 makes the effect last: volatility clusters

β  1

β  1 in Tsay’s IBM model volatility die out slowly

α   +1

is close to 1, so shocks to

RiskMetrics’ EWMA is the special case with model in the Apple backtests

β   =1 for daily data. we use it as the “conditional”

ω = 0 α   =1 ,

λ = 0.94

1 − λ

,

λ

GARCH is lecture 10

,

### A.14 VaR: conditional or unconditional  
*[L2 · A.14]*

historical simulation estimates the unconditional quantile; a GARCH or EWMA model the quantile given today’s volatility:

=V^t,α −

−μ^t

σ^t

−1 Φ (α)

VaR for the next day

5%

1%

sd used

historical, last 500 days (unconditional)

normal, EWMA sd (conditional)

// AAPL, the day after 2026-10-15. EWMA:

2 =σ^t+1

2 λ   +σ^t

2 (1 − λ)r  t

,   = 0.94, mean 0,

λ

=V^α −

σ^t+1

−1 Φ (α)

neither is “worse”: they answer different questions. after a calm stretch the conditional VaR is lower; after a turbulent one, higher. backtests (independence, conditional coverage) tell us which one tracks risk

### A.15 check function: it gives the quantile  
*[L2 · A.15]*

move   up by a small  , without crossing any  :

β

r  i

ε

ε each point below   is now   further away, at weight per point loss rises by

β (1 − α)ε

1 − α

: the

each point above   is   closer, at weight  : the loss falls by αε

per point

β

ε

α

at the minimum the two cancel:

β) ≈ ε (1 − α) ⋅ #{r   < β} − α ⋅ #{r   > β} =

[

]

i

i

0 ⟺

#{r   < β} i N

≈

α

Δ   w  (r   − ∑ α i i

PYTHON

//> sm.QuantReg(r, np.ones(N)).fit(q=0.05).params   # -0.02694, rank 26

//> b = sorted r; argmin of sum(w_alpha(r - b))     # -0.02696, rank 25

//> np.sort(r)[24:26]                          # -0.02696, -0.02694  (ranks 25, 26; alpha N = 25)

// AAPL, the last 500 days ·

αN = 25

is an integer, so the sum is flat between the 25th and 26th smallest returns: any   in between

β

minimises it ·

#{⋅}

N : the number of observations ·  : the sample size · last step:

#{r   >i

β} = N − #{r   <i

β}

### A.16 quantile regression: location and scale  
*[L2 · A.16]*

three cases for

y = β   +0 X β +′

ε

(Anthony’s notes):

1. y

i.i.d.:

f (y ∣ X) = f (y)

, so the conditional quantile is the

unconditional one, and   should be 0

β

2. ε

i.i.d.:   shifts every quantile by the same amount, so should be the same for all

α

X

β

3. ε ∼ N (0, γ   +0 X γ)′

:   moves both the location and the scale, so

X

β

generally varies with  :

α

q  (y ∣ α

X) = β   +0 X β +′

γ   + X γ 0

′

−1 Φ (α)

Apple’s slopes on positive in the high ones: a big move yesterday widens today’s distribution, case 3

are negative in the low quantiles and

t−1

∣

∣r

### A.17 rolling backtest, step by step (4/4)  
*[L2 · A.17]*

daily log return

// dots: the 169 hits expected in a year

I   =t

1

, days with

r   <t −

V^t,5%

· expected

αT

= 160.9 · most hits in a year: 30 in 2018 and 24 in 2015, against 12.6

//

V^t,5% − =

F^

−1 t−500:t−1

(5%)

: the 5% historical VaR of the 500 days before   ·

t

I   =t

1(r   <t −

V^t,5%

)

### A.18 Apple: VaR coverage  
*[L2 · A.18]*

VaR model

HS

normal

EWMA

HS

normal

EWMA

α

hits

s1

αT

z

pbin

LRuc

pLR

// AAPL, out of sample: T = 3,217 days, 2013-12-31 to 2026-10-15, each VaR from data up to the day before. HS: historical simulation, previous 500 days · normal: p

with the 500-day mean and sd · EWMA: normal VaR with EWMA sd,   = 0.94 · LR   ∼uc

−1 s Φ (α)) : exact two-sided binomial p · Kupiec

z = (s   −1 αT )/

−( +rˉ

2 χ (1)

α(1 − α)T

λ

bin

·

α

H   :0 E(I  ) =t . all three pass at 5%. at 1% only HS passes: the normal VaRs are hit about twice as often as they should be, because Apple’s tail is fatter than the normal’s

### A.19 coverage tests: Kupiec and Christoffersen  
*[L2 · A.19]*

the likelihood-ratio versions of these tests carry names you will meet in Christoffersen (2012) and in practice:

LR   =uc −2 ln

T −s  1

(1 − α) (1 − )π^ T −s  1π^s  1

α

s  1

∼

2 χ (1),

π^

=

s  1 T

LR   =ind −2 ln

(1 − )π^ n +n n  01 n  00π^01 π^01 (1 −  )

10 π^n  +n π^11 (1 −  )

n  11 n  10π^11

∼

2 χ (1),

LR   = cc

LR   +uc LR   ∼ind

2 χ (2)

// Kupiec (1995): unconditional coverage, a large-sample version of the sign test · Christoffersen (1998): independence and conditional coverage, in a first-order Markov chain of the hits ·

: the number of days with

n  /(n   +

and

=π^ij

I   =t

·

n  ij

=t−1

n  )i1

I

i0

j

ij

i

// “conditional coverage” in Christoffersen’s sense is coverage and independence together; on the main slides it means coverage given a variable

Z  t

### A.20 backtesting in Python  
*[L2 · A.20]*

the hits and the three tests for the 5% historical VaR, with the functions in live/l02_live/risk.py:

I   =t

1(r   <t −

V^t,5%

),

s   = 1

I ∑ t t

PYTHON

//> roll = risk.rolling(r)                        # 3,217 one-day forecasts from 2013-12-31

//> I = (roll.r < -roll.hs_var5).to_numpy()     # hits, 1 when the loss beats the VaR

//> risk.coverage(I, 0.05)                        # s1 = 169, alpha T = 160.9, binomial p = 0.4918

//> risk.kupiec(I, 0.05)                          # LR_uc = 0.43, p = 0.5130

//> risk.christoffersen(I, 0.05)                  # LR_ind = 18.17, LR_cc = 18.60

// AAPL daily log returns, Yahoo Finance adjusted close · risk.rolling: for each day, VaR and ES from the 500 days before it · the live beats 6 and 7 (uv run l02-core) run the same calls

### A.21 Apple: ES coverage  
*[L2 · A.21]*

C   =t −r   −t

S^t,α

on hit days,

H   :

0 E(C  ) =t

0

ES model

historical

historical

EWMA

EWMA

// exceedance on few hit days

C   =t −r   −t

α

hit days

mean

C  t

sd

C  t

t

p

S^t,α

on the hit days only,

H   :0 E(C  ) =t

0

,

Cˉ t = /(s  /

C

n

)

with   hit days. EWMA: normal ES with EWMA sd · the 1% rows rest

n

the historical ES passes; the normal EWMA ES is too small: on hit days, losses exceed it on average

### A.22 Apple: independence of the hits  
*[L2 · A.22]*

H   : 0 Pr(I   =t

1 ∣ I

=t−1

1) = Pr(I   =t

1 ∣ I

=t−1

0)

VaR model

historical

historical

EWMA

EWMA

α

R

E[R]

z

π^01

π^11

LR ind

p

LR  cc

p

// same hits as A.18, T = 3,217.  : the number of runs, as in lecture 01 A.37 · EWMA: normal VaR with EWMA sd · LR   ∼ind day without a hit,

: after a hit · Christoffersen

LR   +uc LR   ∼ind

LR   =cc

2 χ (1)

2 χ (2)

,

π^11

R

the 5% historical VaR passes coverage (A.18) but fails independence: fewer runs than expected, and a hit is far more likely after a hit. the EWMA VaR, which reacts to volatility, passes the test

π^01

: share of hits after a

### A.23 independence: a caveat  
*[L2 · A.23]*

volatility clustering in returns does not by itself mean clustered hits:

if the VaR rises as soon as volatility rises, hits stay rare and independent even in turbulent periods (the EWMA rows of A.22)

if the VaR barely moves, as with 500 days of history, turbulent weeks produce bunches of hits (the historical rows)

so independence tests check whether the VaR tracks changing risk, not whether risk changes

the runs test needs a constant hit probability under : fine for VaR hits, wrong for probability forecasts with a changing p^t

H  0

### A.24 Apple: conditional coverage  
*[L2 · A.24]*

∣r Z   =t the hits:

t−1

∣

, known when

V t,α

is set. regress it on a constant and

Z   =t

β   +0

β   I I

t,α

+

u  , t

H   : 0

β =I E(Z   ∣t

I = 1) − E(Z   ∣t

I = 0) = 0

PYTHON

//> z = np.abs(r).shift(1)            # Z_t = |r_{t-1}|, known when V_t is set

//> sm.OLS(z, sm.add_constant(I)).fit(cov_type="HAC", cov_kwds={"maxlags": 5})

historical 5%: E(Z | I=0) = 0.0120   E(Z | I=1) = 0.0183   t = +3.30   p = 0.0010

EWMA       5%: E(Z | I=0) = 0.0123   E(Z | I=1) = 0.0129   t = +0.60   p = 0.5478

// AAPL, T = 3,217 out-of-sample days, 2013-12-31 to 2026-10-15 · HAC (Newey–West) standard errors, 5 lags (A.31) · yesterday’s absolute return predicts the historical VaR’s hits: it could have improved that VaR. it does not predict the EWMA hits

### A.25 Apple: EWMA against historical  
*[L2 · A.25]*

model A: normal with EWMA volatility; model B: historical simulation, both 5%:

H   : 0 E(V ∣B I =A

0) = E(V ∣B I =A

1),

H   : 0 E(V ∣A I =B

0) = E(V ∣A I =B

1)

PYTHON

//> mean_diff(V_B, I_A)   # H0: Cov(I^A, V^B) = 0, B cannot improve A

E(V^B | I^A=0) = 0.0277   E(V^B | I^A=1) = 0.0268   t = -2.23   p = 0.0256

//> mean_diff(V_A, I_B)   # H0: Cov(I^B, V^A) = 0, A cannot improve B

E(V^A | I^B=0) = 0.0268   E(V^A | I^B=1) = 0.0329   t = +4.36   p = 0.0000

// AAPL, T = 3,217 out-of-sample days · OLS of one model’s VaR on a constant and the other’s hits, HAC standard errors, 5 lags · both nulls are rejected at 5%: each model has information the other lacks, but the evidence that EWMA improves the historical VaR is much stronger

### A.26 backtests: one year at 1%  
*[L2 · A.26]*

true rate 2%

true rate 1%: not rejected

true rate 1%: rejected

probability

number of hits in T = 250 days

//

Pr(s   =1

k)

,

s   ∼1

Binomial( ,  ): the number of hits in T = 250 days, a 1% VaR · exact two-sided binomial test at 5%: 0 to 5 hits are not

T

p

rejected (expected 2.5) · at a true hit rate of 2% the test rejects with probability 0.38 · size at the 1% rate: 0.041

### A.27 extreme value theory in one slide  
*[L2 · A.27]*

model only the tail. beyond a high threshold  , losses   are approximately generalised Pareto:

L

u

ξy Pr(L > u + y ∣ L > u) ≈ 1 + β

(

)

−1/ξ

,

y ≥

0

ξ

: the tail index,

ξ > 0

for fat tails;  : the scale

β

ξ

fit   and   on, say, the worst 5% of days, then read off a 1% or 0.1% VaR that historical simulation could not estimate

β

this is the kind of assumption linking higher-  to lower- VaRs, and it must itself be backtested

α

α

reading: HMPY 18.4, Tsay 7.5 and 7.6

### A.28 Apple: OLS, probit and logit  
*[L2 · A.28]*

Pr (I   =t

1 ∣ X  ) =t

′ F (X  β), t

F =

identity (OLS),  Φ (probit) or Λ (logit)

OLS (linear probability)

probit

logit

intercept

slope on

∣r

∣

t−1

p^ at 0%

at 5%

at 10%

// AAPL, event ∣r = 35%

t−1

∣

I   =t

1(r   <t −2%)

: 338 of 3,716 days.

X   =t

(1, ∣r

t−1

∣)

. logit slope / probit slope = 1.85 · the linear probability model passes 1 at

the three agree near the middle of the data and part in the tail, where the linear model has no reason to stay below 1

### A.29 maximum likelihood in one slide  
*[L2 · A.29]*

choose the parameters that make the observed data most probable:

=β^

argmax β

L(β ∣

I, X),

β^ ∼

a N (β,  I(β)

)−1

I(β) = −E(∂ L/∂β ∂β ) ′ the standard errors

2

: the information matrix; its inverse gives

t

tests:   on one coefficient, likelihood ratio for   restrictions

q

2(L   −1 L  ) ∼0

2 χ (q)

there is no closed form for a probit or logit: the software climbs   numerically

L

maximum likelihood is lecture 09

### A.30 probit and logit: scale and tails  
*[L2 · A.30]*

3 the logistic cdf has standard deviation coefficients are not comparable one for one:

π/

, not 1, so the

Λ(z) =

ez 1 + ez

,

sd =

π

3

⇒

standard deviation

F (−3)

F (−3 × 1.814)

, same number of sds

β^

logit

≈

π

3

β^

probit

probit

Φ

logit

Λ

2.87e-07

1.15e-04

F (−5 × 1.814)

// logistic sd fatter tail

= π/

3

= 1.814, so logit coefficients are about 1.8 times the probit ones · in sd units the logistic still has the

### A.31 HAC standard errors: the idea  
*[L2 · A.31]*

p^t

u   =t s/

when usual with declining weights:

I   −t T

is heteroscedastic and autocorrelated, the is wrong. Newey–West adds the autocovariances  ,

γ^j

Var uˉ

( ) =

1 T

+

2

γ^0 (

m

(

∑ j=1

1 −

j m + 1

γ^j )

)

HAC: heteroscedasticity and autocorrelation consistent

m

: the number of lags, e.g. 5 for daily data in A.24 and A.25

in statsmodels: .fit(cov_type="HAC", cov_kwds={"maxlags": 5})

### A.32 probability forecasts: simulate under H0  
*[L2 · A.32]*

H  0

under draw with probability  . simulate that world many times:

the forecasts are right, so each   is a Bernoulli

p^t

I  t

I

(b) ∼t

p^t Bernoulli(

),

(b) m =

1 T

PYTHON

(b)

(I ∑ t

t

−

p^t

),

b =

1, … , B

//> p = logit.fit(before 2020).predict(from 2020)   # 1,706 forecasts

//> (I - p).mean()                                  # +0.0176   hits 176, sum of p 146.0

//> sims = [(rng.random(T) < p).mean() - p.mean() for _ in range(2000)]

//> np.quantile(sims, [.025, .975])                 # [-0.0129, +0.0129]   p = 0.0075

// AAPL, event: a loss of more than 2% in a day · logit on observed mean lies outside the simulated 95% band: more large losses than the model predicted

t−1

∣r

∣

fit before 2020-01-01, forecasts from 2020 · B = 2,000, seed 60231 · the

### A.33 introduction: the intuition  
*[L2 · A.33]*

one distribution of Apple daily returns, read two ways:

quantile view: on the worst 5% of days, how much do I lose?

probability view: how likely is a loss beyond 2% tomorrow?

backtesting: a weather forecast check. when it said 30% rain, did it rain on 30% of those days?

days

days

0 −10% −8%

fix the probability: 5% read the loss: 2.70%

fix the event: below -2% read the probability: 9.1%

−10% −8%

daily log return (axis clipped at ±10%)

daily log return (axis clipped at ±10%)

// AAPL daily log returns  , 2012-01-04 to 2026-10-15, T = 3,717 · the same histogram twice · left: the line is the 5% quantile, a loss of

r  t

2.70% · right: the blue days have

r   <t −2%

, 338 of 3,717 or 9.1%

### A.34 backtesting: a forecaster’s report card  
*[L2 · A.34]*

a VaR is a forecast, checked like a weather forecast: a 5% VaR promises “rain on 5% of days”, a hit on about 5% of them.

1 T

T

∑ t=1

I   ≈ t

α

line: forecast chance of rain · ticks: rain

line: promised chance of a hit · ticks: hits

5% every day

day of the year (illustrative, simulated)

AAPL trading day, 2025-10-17 to 2026-10-15

//  : 1 on a hit day (rain, or a loss beyond the VaR) ·  : days ·  : the promised share, 5% · left, illustrative: 250 simulated days, mean

T

α

I  t

forecast 30%, rain on 28% of days · right: AAPL, historical 5% VaR, 2025-10-17 to 2026-10-15: hits on 6 of 250 days (2.4%),

αT

= 12.5

### A.35 probability forecasts: a calibration plot  
*[L2 · A.35]*

k

per bin   of days: mean forecast against how often the event happened

=pˉk

1 n  k

∑ t∈k

p^t

against

Iˉk

=

1 n  k

I ∑ t t∈k

45-degree line: forecast = frequency

probit

logit

OLS

o b s e r v e d   f r e q u e n c y   o f   t h e   e v e n t   i n   t h e   b i n ,   ̄ I k

n=542

n=212

n=51

n=32

30% m e a n   p r e d i c t e d   p r o b a b i l i t y   i n   t h e   b i n ,    ̄ p k

p^t

//  : predicted checked this way, and lecture 2A’s Brier score averages

·  : 1 if it happened ·  : days in bin   · calibrated forecasts sit on the dashed line; weather forecasts are , in sample · probit  : 689,

· AAPL, 338 event days of 3,716,

(1, ∣r

∣)

2

−p^t (

I  )t

X   =t

n  k

P (r   <t −2%)

n  k

I  t

k

t−1

1125, 1065, 542, 212, 51, 32

### A.36 independence: hits that clump  
*[L2 · A.36]*

if the hits are independent, a hit today says nothing about π  01 tomorrow, so

should equal

π  11

:

#{t : I = 1,  I   = 1}

t−1 #{t : I

t−1

t = 1}

,

π^01

=

#{t : I

t−1 #{t : I

= 0,  I   = 1} t = 0}

t−1

COVID crash

=π^11

historical

EWMA

I o n e   t i c k   p e r   h i t   d a y , t

=  1

r : t

<  −  ̂ , 5 % V t

π^11

: share of hits on the day after a hit ·

// spread out · AAPL, 5% VaR, out of sample: T = 3,217 days, 2013-12-31 to 2026-10-15, same hits as A.18 and A.22 · shaded: 2020-02-20 to 2020-

: after a day without one · historical hits bunch in calm-to-crash switches, EWMA hits

π^01

04-30 · historical: 169 hits,

π^01

= 0.048,

π^11

= 0.136 · EWMA: 162 hits,

π^01

= 0.049,

π^11

= 0.080

### A.37 coverage: the traffic light  
*[L2 · A.37]*

Basel counts the hits of a 1% VaR over the last 250 days. if the VaR is right:

s   =1

250

∑ t=1

I   ∼ t

Binomial(250,  0.01),

E(s  ) =1

2.5

p r o b a b i l i t y   u n d e r   H 0

green: 0 to 4

yellow: 5 to 9

red: 10 or more

s 1   =   3 :   H S ,   n o r m a l

s 1   =   5 :   E W M A

n u m b e r   o f   h i t s      i n   2 5 0   d a y s   a t      =   1 %

α

s 1

//  : hits in 250 days ·  : 1 if

s1

r   <t −

· bars: the Binomial(250, 0.01) pmf · yellow: a higher capital multiplier · red: the model is

presumed wrong ·

Pr(s   ≤1

4)

I  t = 0.892,

V^t,1% 9)

Pr(s   ≤1

= 0.9997 · AAPL, 2025-10-17 to 2026-10-15: HS 3, normal 3, EWMA 5

### A.38 VaR: reading it off the cdf  
*[L2 · A.38]*

F  (x) =

t

P (r ≤ x) =

x

∫−∞

F  (u) du,

′ t

V   =

−1 α −F  (α) t

is the area under the density to the left of  ; the cdf

F  (x) t only goes up, so each   picks exactly one point

α

x

read across at height  , then down: that point is the average of the shaded tail

α

−V  α

. ES is

d e n s i t y   o f   r

c d f   F  x

t (  ) =

P r

(  ≤

x )

a r e a      =   5 % α

α   =   5 %

−

V α

=

− 1 F  α (  ) t

=   - 0 . 0 2 7 0

d a i l y   l o g   r e t u r n   r

d a i l y   l o g   r e t u r n   x

//  : the cdf of the return  , empirical (right) ·  : its density, kernel estimate (left) ·  : tail probability · AAPL daily log returns,

α

F  t

2012-01-04 to 2026-10-15 ·

= 0.0270,

S  5%

r V  5%

′ F  t = 0.0416

### A.39 historical simulation: the empirical cdf F  
*[L2 · A.39]*

F^

(x) =

1 N

#{t :

r   ≤t

x},

=V^α −

F^−1

(α)

( ̂  ) F x  ,   a l l   N   =   2 5 0   d a y s

zoom: ranks 8 to 17

zoom

α   =   5 %

each step is 1/N = 1/250 = 0.4% high

midpoint of ranks 12 a = -0.0213

5% quantile = -0.0213

d a i l y   l o g   r e t u r n   x

d a i l y   l o g   r e t u r n   x

F^

uses no model: it just counts days.

//  : the empirical cdf ·

F^

#{⋅}

for illustration; Tsay’s IBM data are not public here, his

: the number of days ·  : the return on day   ·  : the number of days ·  : the  -th smallest return · AAPL

x~ j averages ranks 459 and 460 in the same way · AAPL daily log returns,

N

j

t

r  t

the last N = 250 days, 2025-10-17 to 2026-10-15 ·

αN

αN = 459.5 = 5% × 250 = 12.5, so

F^−1

(5%) =

+x~ 12

(

x~

)/2

13

= (-0.0217 - 0.0209)/2 = -0.0213

### A.40 standard error of a quantile: why the formula holds  
*[L2 · A.40]*

1. counting. each day is below   or not, with probability  :

α

q  α

2. delta method. near   the cdf is a line with slope

f (q  )α

:

q  α

1{r   ≤ q  }

α

t

F^ α (q  )

Var

F^ α (q  )

=

∼ Bernoulli(α) N

1 = N

∑ t=1 α(1 − α) N

1{r   ≤ q  }

α

t

F^ q^α α = (

)

q^α ≈ (q  ) + f (q  ) (

F^ α

− q  ) α

q^α

− q α

≈ −

F^ α

α (q  ) − α f (q  )α

q^α σ   = sd(

V^α

)

≈

1 f (q  )α

α(1 − α) N

r  t

//  : the return on day   ·  : the number of days · the empirical cdf ·  : the true density, the slope of the true cdf ·

α : the true   quantile · σ V^α

q   =α −V  α

N

f

t

: the standard error · the result is Bahadur (1966)

=q^α −V^α

: its estimate ·

1{⋅}

: 1 if true, 0 if not ·  :

F^

### A.41 standard error of a quantile: steep middle, flat tail  
*[L2 · A.41]*

−q^α

q   ≈α −

F^ α

(q  ) − α f (q  )α

,

F^ α

(q  ) ∈

[α − δ,  α + δ]

c d f

F q (  )

,   N ( 0 , 1 )

100%

80%

flat tail: small f = 0.10, so a big shift in q̂ (0.65 wide)

60%

α   =   5 0 %      3 %

±

α   =   5 %      3 %

±

−3

−2

steep middle: big f = 0.40, so a small shift in q̂ (0.15 wide)

−1 0 q u a n t i l e      ( s t a n d a r d   d e v i a t i o n s )

1

q

2

3

so a 1% VaR is noisier than a 5% VaR: the tail is flatter, and fewer days fall in it.

//  : the true cdf, here

F

N (0, 1)

·  : the sampling error in

δ

F^ α (q  )

·

f (q  )α

: the slope of   at   · Bahadur, R. R. (1966), “A note on quantiles

F

q  α

in large samples”, Annals of Mathematical Statistics 37(3) · N(0,1) cdf · band

α ± δ

with   = 3% · middle,   = 50%:

α

δ

f (q  )α

= 0.399,   band

q^

[-0.075, 0.075], 0.151 wide · tail,   = 5%:

α

f (q  )α

= 0.103, band [-2.054, -1.405], 0.649 wide, 4.3 times wider

### A.42 bootstrap: a worked example  
*[L2 · A.42]*

x∗(b)

= (x  , … , x  ),

i

N

i  1

i   uniform on {1, … , N } j

V^ ∗(b) α

= −

x~

∗(b) αN

,

S^ ∗(b) α

=

1 αN

αN

∑ j=1

−

x~

∗(b) j

steps 1 and 2: draw   days with replacement, then compute and   as on the original

S^

N

resample

b

distinct days

worst day drawn

original

317 of 500

302 of 500

313 of 500

500 of 500

0 times

0 times

0 times

1 time

V^

∗(b) V^ 5%

S^

∗(b) 5%

// AAPL, the last N = 500 days, 2024-10-17 to 2026-10-15 · worst day 2025-04-03, -0.0970 · seed 60231: the first 3 of the B = 2,000 on A.43

//  : the return on day   ·  : the number of days ·

i

N

x  i

x∗(b)

: resample   ·

b

x~

∗(b) j

: its  -th smallest return ·

j

αN = 25

### A.43 bootstrap: the spread of B estimates  
*[L2 · A.43]*

=σ^ V^α

1 B − 1

B

(

∑ b=1

2

∗(b)

V^α

Vˉ ∗ − α

)

vs.

1 f^ q^α (

)

α(1 − α) N

steps 3 and 4: repeat   times, take the standard deviation of the   estimates

B

B

lumpy, because each kernel   smooths that away, so its SE is smaller

is one of the original days; the

f^

V^ ∗(b)

resamples

original estimate = 0.0270

bootstrap: mean ± 1 sd, sd = 0.0033

delta method with a kernel density: ± 0.0026

//  : the number of resamples ·

B

: their mean ·  : a Gaussian kernel density · AAPL, last N = 500 days to

bootstrap estimates of the 5% VaR B = 2 000 V^α

: the VaR of resample   ·

∗(b)

b

Vˉ ∗ α

f^

2026-10-15 · seed 60231 ·

= 0.0270: bootstrap   = 0.0033, delta method

σ^

0.0047 · mean of the

V^ ∗

V^ 5% = 0.0279

0.05 × 0.95/500

/ 3.74

= 0.0026, ratio 1.28 ·

S^ 5%

: bootstrap   =

σ^

### A.44 parametric VaR: the statistics recap  
*[L2 · A.44]*

r  t α

−V t,α

t

t,α

t−1

2 ε   ∼ N (0, σ ) t

= Z  β + ε  , t = P (r   ≤ −V   ∣ Z  ) t−1 = P (ε   ≤ −V   − Z  β) −V   − Z  β σ = Z  β + σ Φ (α) = Z  β + σz α

t ε  t ( σ

= Φ )

= P

≤

t−1

t−1

(

t,α

t,α

−1

t−1

t−1

t,α

−V   − Z  β σ

t−1

N ( 0 , 1 )   p d f   ϕ  z (  )

z 5 %   =   - 1 . 6 4 5

z 1 %   =   - 2 . 3 2 6

)

a r e a   l e f t   o f   z α =   p r o b a b i l i t y   α

z

symmetry:

−1 z   =α Φ (α) =

−Φ (1 −−1

α)

, so

z

=5% −z

95%

z

−1 =5% Φ (5%)

// light: the left 5%, dark: the left 1%

= -1.6449 ·

−1 =1% Φ (1%)

z

= -2.3263 ·

//  : the return on day   · Φ

r  t : the

cdf ·  : its pdf ·

N (0, 1)

: the regressors known at

t − 1 : the quantile function ·

Z t−1

Φ−1

ϕ

t

β

ε  t ·  : their coefficients ·  : the error ·  : its sd · z   =α Φ (α)

−1

σ

V t,α

: the VaR for day   ·

t

### A.45 parametric VaR: the VaR moves with the mean  
*[L2 · A.45]*

r   ∣t Z   ∼t−1 N (Z  β,  σ ),

t−1

2

−V   = t,α

Z  βt−1

+

σzα

the mean

a fixed shift

the conditional density of   is the Z  βt−1

and stretched by

σ

r  t

N (0, 1)

density, moved to

the VaR sits VaR moves with it

σz  α

below the mean. when

Z c o n d i t i o n a l   d e n s i t y   o f      g i v e n

r t

t − 1

Z t−1

moves the mean, the

s o l i d :      =   - 0 . 0 0 4 ,      =   - 0 . 0 3 3 6 V − V − d a s h e d :      =   + 0 . 0 0 4 ,      =   - 0 . 0 2 5 =   - 0 . 0 2 9 6 ,   t h e   s a m e a r r o w s :

Z β Z β σ z 5 %

daily log return rt

: the conditional mean ·  : the conditional sd ·  : the

quantile ·   = 0.0180, the sd of AAPL daily log returns over the last

Z  βt−1

// 500 days (2024-10-17 to 2026-10-15) ·

σ

Z  βt−1

N (0, 1) = -0.004 and +0.004: two illustrative values ·

z  α

σ

-0.0256: the VaR line moves by 0.008, exactly as the mean

z

= -1.6449 ·

5%

−V

=t,5%

Z  β + t−1

σz

= -0.0336 and

5%

### A.46 AR(2)-GARCH(1,1): the one-step forecast, step by step  
*[L2 · A.46]*

the inputs: β   =1 0.9073

c = 6.6 × 10−4

,

ϕ   =2 −0.0247 ω = 3.89 × 10−6 α   =1

, and the day-9,190 values of the main slide

r^9191 2 σ^9191

= c + ϕ   r = ω + α  a

2 9189 2 1 9190

= 6.6 × 10 + (−0.0247)(−0.00201) = 0.000710 + β  σ

= (0.0389 + 0.1367 + 3.0354) × 10 = 3.2110 × 10

−4

2 1 9190

−4

−4

σ^9191

=

2 σ^9191

= 0.017919

−V^ −V^

9191,5%

9191,1%

=

=

r^9191 r^9191

+ z

+ z

5% σ^9191 1% σ^9191

= 0.000710 − 1.64485363 × 0.017919 = −0.02876

= 0.000710 − 2.32634787 × 0.017919 = −0.04098

c

//  : the constant ·  : the AR(2) coefficient ·  ,  ,  : the GARCH constant, ARCH and GARCH coefficients · surprise · 0.040977 · with the rounded

quantile · no rounding between steps · exact:

: yesterday’s variance ·

z   =α Φ (α)

3.211 × 10−4

7.1 × 10−4

ω α  1 : the

β  1 N (0, 1)

and

2 9190

ϕ  2

−1

σ

2 a 9190 V^9191,5%

of the main slide: 0.028765 · main slide: 0.0288 · Anthony’s slide: 0.02877 · on

: yesterday’s squared = = 0.028765,

V^9191,1%

X = $107

:

5% VaR $287,649, 1% VaR $409,768

### A.47 quantile regression: the fan, intuitively  
*[L2 · A.47]*

r t ,   t o d a y ' s   r e t u r n

τ   =   0 . 9 5

τ   =   0 . 5 0 OLS

τ   =   0 . 0 5

r t − 1  ,   y e s t e r d a y ' s   a b s o l u t e   r e t u r n |

|

volatility clustering: big moves follow big moves, in either direction. the 5% and 95% lines fan out, the median and OLS lines stay flat. modelling this spread directly is what GARCH does (A.13, lecture 10)

// AAPL daily log returns 0.0012 − 0.03 ∣r 0.36 ∣r the plot, all used in the fits)

·   = 0.50:

t−1

τ

∣

r   =t

ln(P  /P  ) t−1 t τ ∣

t−1

·   = 0.95:

, Yahoo Finance adjusted close, 2012-01-04 to 2026-10-15, T = 3,717 · fitted lines:   = 0.05:

τ

−0.0227 −

0.0218 + 0.41 ∣r

t−1

∣

· OLS:

0.0011 − 0.01 ∣r

t−1

∣

· axes cut at

∣r

∣ ≤t−1

0.10 and

∣r  ∣ ≤t

0.15 (6 points off

### A.48 probits and logits: OLS versus the S-curve  
*[L2 · A.48]*

days, 0 or 1

OLS line

probit

logit

a n d   t h e   f i t t e d    ̂ p I t t

O L S   r e s i d u a l   ε t

0.00 0.05 0.10 0.15 0.20 0.25 0.30 0.35 0.40 0.45 r t − 1 ,   y e s t e r d a y ' s   a b s o l u t e   r e t u r n |

|

0.03 r t − 1 | |

0.06

the OLS line is not bounded: extended far enough it passes 1, and its residuals take only two values for each  , so their variance moves with  . the probit and logit curves bend to stay in

[0, 1]

X

X

// AAPL, event

I   =t

1(r   <t −2%)

: 338 of 3,716 days · OLS   = 0.057 + 2.71

p^t

∣r

t−1

∣

· largest

∣r

∣

t−1

in the data: 14.3%; shaded: beyond the data · the

= 35% (dot), beyond the data: on the 3,716 days, 0 fitted values are above 1 and 0 below 0 · probit and logit stay

OLS line passes 1 at in [0, 1] · right: OLS residuals for

t−1

∣

∣r

∣r

∣ ≤t−1

6%, two bands,

p^t −

(no event) and

p^t 1 −

(event): their variance

(1 −p^t

)p^t

changes with

X

### A.49 VaR independence: the intuition  
*[L2 · A.49]*

a 5% VaR over 1,000 days, 50 hits in both cases:

good model: 50 hits scattered at random

bad model: 50 hits, 40 in one crisis period

shaded: the crisis, days 601 to 660

d a y      ·   o n e   t i c k   p e r   h i t ,

t

I t =  1

both pass the coverage test (50 of 1,000 = 5%). only the top

one tracks risk. independence asks: do hits come in bunches? the runs test counts streaks of 0s and 1s; too few runs = clustering.

coverage: the right number of bad days. independence: spread out at random.

// a hit: both (5%) · runs: top 95 (expected 96.0, p = 0.74), bottom 49 (expected 96.0, p = 1.1e-55) · shaded: days 601 to 660

· runs: maximal streaks of equal   · simulated, seed 60231: T = 1,000 days, 5% VaR, 50 hits in

, else

when

t,5%

I   =t

1

r <t −V

I   =t

0

I  t

---

# Part 3: Elements of Machine Learning

### references  
*[L3 · slide 2]*

1.

Hastie et al. (2009), Elements of Statistical Learning ( download

from their web site)

free

sections 2.1 to 2.3 for supervised learning

section 3.4 for shrinkage methods

2.

James et al. (2021), An Introduction to Statistical Learning (

from their web site)

free download

sections 5.1.1 to 5.1.4 for cross-validation

section 6.2 for shrinkage methods

3. SciKit-Learn.org: Linear Models


## machine learning

### ML vocabulary: two languages  
*[L3 · slide 5]*

most of the methods that we’ve talked about so far were developed by statisticians and econometricians. the terms we’ve used have reflected the language used by those communities.

machine learning (as well as statistical learning and artificial intelligence) has a different language whose terms reflect those used by engineers and computer scientists.

### ML vocabulary: quantitative data  
*[L3 · slide 6]*

quantitative data

example: Apple’s monthly return

real-valued data series. (almost all series we’ve used so far!)

monthly log return

month

### ML vocabulary: qualitative data  
*[L3 · slide 7]*

qualitative data

example: a credit rating,

K = 4

discrete-valued data series: categorical variables, or factors, such as credit ratings, geographic regions, or any dummy variables. if we have series that can take on   discrete values, we can always represent them as a set of variables

dummy

K − 1

K

rating

D  1 D  2 D  3

AAA

AA

A

BBB

dummies: BBB is the row of

K − 1 = 3 zeros, so with an intercept a fourth dummy would be redundant.

### ML vocabulary: unsupervised learning  
*[L3 · slide 8]*

unsupervised learning

example: no labels, it finds groups

seeks to describe the data with simplified models. distribution functions, covariances, principal components, cluster analysis are all examples of methods for unsupervised learning

X 2

X 1

### machine learning  
*[L3 · slide 9]*

ML vocabulary: supervised learning.

supervised learning

example: the labels are the target

seeks to relate one or more target variables to other data, a.k.a. prediction. OLS, panel data, ARMA, GARCH, and VECM models are all examples of methods for supervised learning

label: green

label: red

X 2

X 1

### ML vocabulary: variables  
*[L3 · slide 10]*

target variable

a.k.a. dependent, left-hand side (LHS), endogenous, response, output variable

predictor variables

a.k.a. independent, right-hand side (RHS), exogenous, feature, input variable

Y

=

f (

X

) +

ε

target

predictors

### ML vocabulary: training sample  
*[L3 · slide 11]*

training sample

example: Apple, keep the earlier months

data used for estimation or calibration of model. forecasting “in-sample”

monthly log return

month

### ML vocabulary: validation sample  
*[L3 · slide 12]*

validation sample

example: Apple, the later months

data used to validate model. forecasting “out-of-sample”

training sample

validation sample

monthly log return

month

### ML vocabulary: regression  
*[L3 · slide 13]*

regression

example: predict the number

prediction of quantitative variables

month

return

### ML vocabulary: classification  
*[L3 · slide 14]*

classification

example: same months, predict the direction

prediction of qualitative variables

month

return

direction

2026-06

-0.076

down

up

up

up

### ML vocabulary: forecasting  
*[L3 · slide 15]*

forecasting is a supervised learning problem.

statisticians and econometricians forecast using tools they’ve developed for estimating “true” models and testing hypotheses

engineers and computer scientists forecast using tools designed to approximate unknown relationships in the data

### prediction: choosing f  
*[L3 · slide 16]*

both approaches try to relate a target (or LHS) variable   to some function of predictor (or RHS) variables   so that

X

Y

Y ≈ f (X) = f (X, β)

question: how should we choose

f (X)

β (or   in

f (X, β)

)?

that depends on what kind of fit we want.

//  : the target ·  : the predictors ·  : the prediction function ·  : its parameters, when   has a parametric form

X

Y

β

f

f

### prediction: squared error loss  
*[L3 · slide 17]*

suppose we care about squared error loss.

Definition (squared error loss).  the loss of predicting   by f (X) is its mean:

is the squared prediction error, and the expected loss

Y

2 L(Y , f (X)) ≡ (Y − f (X)) ,

E(L(Y , f (X))) =

E((Y − f (X)) )2

question: which expected loss?

f (X)

should we use to minimize the

E //  : the loss function · the expectation   is over the joint distribution of   and

L

Y

X

### prediction: squared error loss, a picture  
*[L3 · slide 18]*

one

f (X)

: mean area 3.85

another

f (X)

: mean area 0.29

Y

Y

X

X

// each square’s side is one prediction error, so its area is that loss; a miss twice as big costs four times as much · the mean area is the

sample version of

E(L(Y , f (X)))

· simulated points

### prediction: the conditional mean  
*[L3 · slide 19]*

Theorem (conditional mean).  to minimize the expected squared we should use error loss

E((Y − f (X)) )2

f (X) = E(Y ∣ X)

which is just the conditional mean of  .

Y

Proof.  write

m(X) = E(Y ∣ X)

f E((Y − f ) )2 = E((Y − m) ) + E((m − f ) ) + 2 E((m − f ) E(Y − m ∣ X)) 2 = E((Y − m) ) + E((m − f ) ) ≥ E((Y − m) )

. for any  ,

since

E(Y − m ∣ X) = 0

. equality holds only for

f = m ■

.

//

m(X)

: the conditional mean · the cross term vanishes by the law of iterated expectations: fix   first, then

X

m − f

is just a number

### prediction: linear or non-linear  
*[L3 · slide 20]*

the prediction function linear function.

E(Y ∣ X)

could be a linear or a non-

β

OLS fits a function linear in the chosen regressors, with the parameters   that minimize the in-sample mean squared error; this estimates the best linear predictor, the   that minimizes the expected loss linear in those regressors, it estimates that mean

β E(Y ∣ X)

E((Y − f (X)) )2

. if

is

Hastie et al. (2009), section 2.3, show one of many non-linear alternatives: a nearest neighbour estimator

we’ll see more non-linear models later in the course, but for today we’ll focus on linear models (such as OLS).

### ML in finance: what does it mean?  
*[L3 · slide 21]*

what does machine learning mean for finance?

jobs!

hype!

what does machine learning really mean for finance? consider the view of

Campbell Harvey

.

expert on empirical methods and model validation

also former president of the American Finance Association and editor of the Journal of Finance

here’s a brief introduction to his views ….

the video: Harvey, A Research Protocol in the Era of Machine Learning, youtube.com/watch?v=FlJM-IezsBY

we’ll be exploring this further as the course progresses…

### ML in finance: applications  
*[L3 · slide 22]*

much of the “rule”-based decision making can and has been (to a certain extent) replaced by machine learning algorithms in finance. these include, but are not limited to:

algorithmic trading

fraud detection and prevention

portfolio management (robo-advisors)

loan underwriting

### a neural network example: choosing a portfolio  
*[L3 · slide 23]*

back to choosing  , now for portfolio management:

f

how much should we put in each asset before the next return arrives? two ways to go from past returns to portfolio weights:

estimate, then optimize

learn an allocation rule

what we fit

expected returns and covariances

the parameters of a rule

judged by

how well they describe returns

how the portfolio performs

the weights

solve an optimization

apply the rule

same data, same goal. the difference is what we fit, and what we judge it by.

here: learn the rule on simulated returns built to be predictable, then test it on later returns. the rule is a f neural network, a non-linear   that learns its regressors.

### machine learning  
*[L3 · slide 24]*

a neural network example: start from OLS.

start with a fitted linear regression on the inputs  :

x  n

=y^

θ   +0

θ  x ∑ n n n

we can also choose regressors in advance, for example   or an interaction:

x2

=y^

θ   +0

θ  ϕ  (X)

∑ m m m

we choose each collects the inputs, and   is the fitted value.

and estimate the coefficients  .

y^

ϕ  m

θ  m X

### a neural network example: building regressors  
*[L3 · slide 25]*

a neural network has the same form: a constant plus a weighted sum of regressors.

=y^

θ   +0

M

∑ m=1

θ  ϕ(z  ) m

m

combines the inputs, with a fitted intercept

θ

0,m

and

z  m coefficients

θ

n,m

for each  :

m

z   =m

θ

+0,m

x θ ∑ n,m n n

ϕ

is one fixed curved function, here

tanh compute  , then bend it. its output is number of units, the width.

z  m

. hidden unit  : ϕ(z  )m M

.   is the

m

// source: Fernández-Villaverde (2025), Deep Learning for Solving Economic Models, VIMM slides, slides 8–10 and 13

### a neural network example: why  ?  
*[L3 · slide 26]*

z  m

lets us learn which combination of inputs each

z  m hidden unit uses.

without  , the regressors are fixed functions we choose, as on the “start from OLS” slide; we fit only their coefficients

z  m

z  m

with  , each unit builds a regressor curved function  , but fit the inner coefficients outer coefficients   together. with a linear  , this would reduce to a linear function of the original inputs

: we choose the θ and

θ  m

n,m

ϕ

ϕ

ϕ(z  )m

a deep network feeds one hidden layer’s outputs into another hidden layer, so later regressors are built from earlier ones. our example has just one hidden layer

// more width: more units in a layer · more depth: more layers

### a neural network example: why hidden units?  
*[L3 · slide 27]*

a regression on   alone gives a straight line. hidden units learn curved regressors from the data.

x

no hidden unit

1 hidden unit

4 hidden units

x

x

x

// simulated data · least squares; the curved fits add a small penalty on the parameters

### a neural network example: returns to weights  
*[L3 · slide 28]*

our network has the structure of  : the last 10 returns of one asset, 4 hidden units, one score.

y^

last 10 returns, one asset

4 hidden units

one asset's score

20 scores: same parameters for every asset

convert to portfolio shares

20 weights

the same network scores all 20 assets. the scores convert together into positive shares that add to one: a higher score gets a larger share.

the score is not a predicted return and has no target to fit: the next slide says how it is judged. the parameters belong to the rule; portfolio weights are its outputs.

### a neural network example: learning the rule  
*[L3 · slide 29]*

earlier returns

returns that followed

trial parameters

portfolio weights

portfolio returns

training Sharpe

adjust parameters

repeat

start with trial parameters. at each training date, earlier returns choose the portfolio weights.

those weights and the returns that followed give the portfolio return: r   =p,t

w   r i,t i,t

20 ∑i=1

over the whole training sequence: Sharpe ratio = mean portfolio return / its standard deviation.

the optimizer adjusts the parameters to increase training Sharpe, then repeats. nobody supplies “correct” weights.

### a neural network example: testing on later dates  
*[L3 · slide 30]*

20 simulated assets: repeating waves plus noise. the pattern continues into the test.

what the network sees: the noisy return

the wave underneath

simulated return, one asset

training: fit the parameters

test: parameters stay fixed

t i m e   s t e p   t

the fitted parameters stay fixed. each test step uses the last 10 returns to choose weights before the next return arrives.

// steps 11 to 800 fit the parameters · steps 801 to 1,000 test them

### a neural network example: what the test shows  
*[L3 · slide 31]*

sum of portfolio returns

network

rule

train

test

t i m e   s t e p t

( t e s t   s a m p l e )

random equal weight

network

1.56

1.14

no hidden units

1.18

1.09

equal weight

0.03

-0.04

random

0.08

0.01

the network beats equal and random weights because the pattern persists by construction. the hidden units raise the training Sharpe and barely move the test Sharpe.

forecasting: will a relationship learned from past data hold up on new data?

// Sharpe ratio per step, not annualized · network test Sharpe across 5 starting values: 1.06 to 1.18 · the plot sums returns, without

compounding; no trading costs · equal weight: the same share in every asset · random: new random shares each step


## forecasting

### forecasting 101: what is the problem?  
*[L3 · slide 32]*

the problems with machine learning, however, are very often related to overfitting, which is a central concern in forecasting.

so, what’s the problem? we’ll start with a bit of forecasting 101…

so, what is forecasting?

### a perfect world: the forecasting regression  
*[L3 · slide 33]*

in a perfect world (perfect meaning we knew everything about everything), we would have returns and variables that tell us where returns are heading and/or how they behave (we’ll talk about “how they behave” next class):

R

t+1,i

=

β   +0

β  X   + t,i

1

ϵ  i

which would imply, again, in a perfect world, that we could β   =1 find   such that “forecasting” asset pricing model.

. this would be a perfect

and

β   =0

X

1

0

//

R

t+1,i

: the return of asset   from   to

t

i

t + 1

·

X  t,i

: a variable known at   ·  ,  : the intercept and the slope ·  : the forecast error

t

β  0

β  1

ϵ  i

### a perfect world: the portfolio problem  
*[L3 · slide 34]*

a perfect forecast would imply that we would know exactly (without uncertainty) the expected return and risk in the model, so that we could perfectly optimize the problem:

max w

subject to

′

μ w − γ w Σw

′

i

all perfectly known w   ≥ 0, N ∑i=1

w   = 1 i

i = 1, … , N

// the mean-variance problem: maximize expected return minus a risk penalty ·   the weights,   the expected returns,   their covariance μ matrix,   risk aversion; here   and   are known, not estimated

Σ

γ

Σ

w

μ

### asset pricing: the basic model  
*[L3 · slide 35]*

one of the more basic models of asset prices in finance (prices here, because the equation is easier to understand) is:

p   =t E  (m   x t

t+1

t+1

∣

I  )t

in other words, the price of our asset at time   depends on period-  expectations about the uncertainty and the cash flows.

t

t

m t+1

: the

p  t

//  : the current price of the asset · uncertainty about the future (the stochastic discount factor) ·

E  (⋅ ∣ t

I  )t

: the current expectation, which itself depends on the information   at time   ·

I  t

t

// source: Cochrane (2001), Asset Pricing, chapter 1

x

t+1

: the future cash flows

### asset pricing: too much uncertainty  
*[L3 · slide 36]*

problem: too much uncertainty.

p   =t E  (m   x t

t+1

t+1

∣

I  )t

E  t

: uncertainty about what we expect to happen

I  t

: uncertainty about information

m t+1

: uncertainty about preferences and risk tolerances

x

t+1

: uncertainty about cash flows

thus, we have errors in our forecast because we need to make assumptions in order to construct our forecasts.

### forecast regressions: lagged returns  
*[L3 · slide 37]*

here’s an example of a returns forecast with a lag of itself as an independent variable (we’ll talk more about this next class). regression of returns on lagged returns, annual data 1927 to 2008:

R   =t+1

a + b R   +t

ε

t+1

b

t(b)

R2

E(R)

σ(E  (R  ))

t+1

t

stock

T bill

excess

R  t //  : the annual return in percent · forecast

· excess: stock minus T bill

a + bR  t

t(b)

: the t-statistic of   ·

b

E(R)

: the mean return ·

// source: John H. Cochrane, lecture notes on return predictability

σ(E  (R  ))

t+1

t

: the standard deviation of the fitted

### forecast regressions: the dividend yield  
*[L3 · slide 38]*

R

t→t+k

=

a + b (D  /P  ),

t

t

D  /D   =

t+k

t

a + b (D  /P  ) t

t

horizon k

returns: b

σ(b)

R2

dividend growth: b

σ(b)

R2

(2.0)

(3.1)

(4.0)

(5.8)

(1.1)

(2.1)

(2.1)

(2.4)

amber: return   rises with  ; overlapping windows inflate it

k

R2

red: dividend growth:   is 1 to 2

b

σ(b) R ≤2 ,

0.12

so the yield forecasts returns (with a caveat), not dividends

// OLS on the dividend yield ·   in years · percent, NYSE minus t-bill · GMM standard errors · 1947 to 1996 · source: Cochrane (2001), Asset

k

Pricing, table 20.1

### extrapolation: beyond the data  
*[L3 · slide 39]*

we also need to be careful assuming that relationships identified within the support of our data hold beyond our sample (discussed by Harvey in the video).

extrapolation

interpolation

extrapolation

OLS line fitted on the data

data

y

x

x // 25 simulated points with   between 13 and 36 · line:

=y^

24.2 + 1.24 x

· inside the range of the data the line interpolates; outside it, the

line extrapolates a relationship we never observed

### forecasting  
*[L3 · slide 40]*

extrapolation: outside our sample.

the relationships outside our sample can differ

when we do not have values of our explanatory variable at certain levels, we are also extrapolating

E  Y  X ∣ )

(

data

model 1: linear

model 2: quadratic

quadratic

linear

treatment group data

control group data

treatment: linear

treatment: 95% CI

treatment: quadratic

control: linear

Y

X

Z

// simulated · left: 30 points with   between 1 and 2; the linear and the quadratic fits agree on the data, but at and 17.7 · right: the treatment group is only observed for

, the control group up to

; the 95% band

Z = 4.6

Z ≤ 2

±y^

t

0.975

X = 6 they predict 12.7 y^ SE(  ) widens away from

X

the data

### the temptation: overfitting  
*[L3 · slide 41]*

as such, since we don’t do a very good job with forecasting models, there is a temptation to:

include too many variables

overfit our nonparametric models

use machine learning

use big data

which, in turn, implies that we might try to overfit our sample. this is especially true with machine learning and big data.

what is overfitting, and what are some ways that we can address it?


## overfitting

### in-sample fit: the MSE of OLS  
*[L3 · slide 42]*

again, suppose we estimate a linear model by OLS for and get

(X X) X y

≡β^

−1

:

′

′

t = 1, … , T

y   =t X   ⋅t β + e  t

the MSE of the regression residuals in-sample is given by

M SE =   ⋅

1 T

(y   − X   ⋅

t β^ 2 )

t

T

∑ t=1 T

=

1 (   ⋅ T

− (   − β) ⋅

β^

′

2 t

e  )

∑ t=1

1 (   ⋅ T

T

∑ t=1

X   ⋅ X  )

t

′ t

⋅ (   − β)

β^

the second (quadratic) term is entirely due to estimation error in  . it reduces in-sample MSE to less than that of the true errors.

β^

//  : the target ·  : the   regressors at   (row   of  , written as a column) ·  : the true coefficients ·  : the true errors ·  : the OLS

t

t

X

β

k

X  t

e  t

β^

y  t estimate

### in-sample MSE proof: three terms  
*[L3 · slide 43]*

e  t

true error ·

(   −β^

β)

estimation error ·   regressors

X  t

1 M SE = T

∑ t X   ⋅t (y   −

t

)β^ 2

substitute

y   =t X   ⋅t β + e  t

, then factor out  :

X  t

y   −t X   ⋅t

=β^ X   ⋅t β + e   −t X   ⋅t

β^ = e   −t X   ⋅t (   −β^

β)

put this in the bracket:

1 M SE = T

∑ t X   ⋅t (   −β^

(e   −

t

2

β))

expand the square,

(a − b) =2

a −2

2ab + b2

, one term per click:

1 M SE = T

2 − 2 ⋅

e ∑ t t

1 T

e   X   ⋅

t (   −β^

∑ t t

β) +

1 T

∑ t (   −β^ (X   ⋅

t

2

β))

//

∑t

runs over

t = 1, … , T

·   is a column of   regressors (A.6), and

X  t

k

X   ⋅t b

means

′ X  bt

, a number

### in-sample MSE proof: the cross term  
*[L3 · slide 44]*

the middle term is the one to rewrite:

1 T

e   X   ⋅

t (   −β^

∑ t t

β)

OLS residuals are orthogonal to  ; substitute as before:

X  t

1 T

X  (y   −

t X   ⋅t

∑ t t

) =β^

0 ⇒

1 T

X  (e   −

t X   ⋅t (   −β^

∑ t t

β)) = 0

split the sum and move the second part across:

1 T

X   e   = t

∑ t t

1 ( T

X  X  )

∑ t t

′ β^ t

(   −

β)

multiply both sides on the left by

(   −β^

β)′

:

1 T

e   X   ⋅

t (   −β^

∑ t t

β) = (   −β^

′

β)

1 ( T

X  X  )

∑ t t

′ β^ t

(   −

β)

### in-sample MSE proof: collect terms  
*[L3 · slide 45]*

1 M SE = T

2 e − ∑ t t

2 ⋅

1 T

e   X   ⋅

t (   −β^

∑ t t

1 β) + T

∑ t (   −β^ (X   ⋅

t

2

β))

substitute the cross term from the previous slide:

1 M SE = T

2 e − ∑ t t

2 ⋅ (   −β^

′

β)

1 ( T

X X  )

∑ t t

′ β^ t

(   −

1 β) + T

∑ t (   −β^ (X   ⋅

t

2

β))

third term:

(X   ⋅t b) =2

′ ′ b X  X  b t t

, and

b = (   −β^

β)

has no  :

t

1 M SE = T

2 e − ∑ t t

2 ⋅ (   −β^

′

β)

1 ( T

X X  )

∑ t t

′ β^ t

(   −

β) + (   −β^

′

β)

1 ( T

collect the two quadratic terms,

−2 + 1 = −1

:

X  X  )

∑ t t

′ β^ t

(   −

β)

1 M SE = T

2 e − ∑ t t

(   −β^

′

β)

1 ( T

X  X  )

∑ t t

′ β^ t

(   −

β)

■

### out-of-sample fit: the MSFE  
*[L3 · slide 46]*

out of sample, the mean squared forecast error (MSFE) has the same two pieces as the in-sample MSE, with the opposite sign:

M SE

=

M SF E

=

1 ( T

1 ( T

T

∑ t=1 T

∑ t=1

2 t

e  )

2 t

e  )

β^ − (   − β)

′

β^ + (   − β)

′

1 ( T

1 ( T

T

∑ t=1 T

∑ t=1

X  X  )

t

′ β^ t

(   − β)

X  X  )

t

′ β^ t

(   − β)

in sample

out of sample, on average

β^ in sample, minus. OLS chooses   to make these very residuals small, so   partly fits this sample’s noise  . the residuals look smaller than the true errors.

e  t

β^

out of sample, plus. the errors are new and   never saw them. , is now a mistake, and the part that chased old noise, on average it can only add to the error.

(   −β^

β)

β^

// out of sample,   are new errors, independent of  ; the cross term

e  t

β^

2 ∑t − T

t β^ e  X  (   −

t

β)

averages to zero (A.8) · same design  , new errors

X  t

### out-of-sample fit: how big is the gap?  
*[L3 · slide 47]*

X Theorem (the cost of estimation).  if   has full column rank Var(e ∣ X) = σ I2 and the errors satisfy zero, same variance, uncorrelated over time), then

E(e ∣ X) = 0

(mean

and

(   −β^

β) ⋅′

E

[

1 (   ⋅ T

T

∑ t=1

X   ⋅

t X  )

′ t

(   −β^

⋅

β)

= σ ⋅2

]

k T

where   is the number of regressors in  .

X

k

this means that

the effects of overfitting increase linearly with k

the effects of overfitting decrease with T

### out-of-sample fit: proof of the gap  
*[L3 · slide 48]*

to show:

E[(   −β^

′ β^ X  X  )(   − t

t

, with   of size

X

T × k

.

1 ∑t ′ β) ( T =β^

in

2

k β)] = σ T −β^

:

′

1. put

y = Xβ + e

′

(X X) X y

−1

−1 β = (X X) X (Xβ +

′

′

′ e) − β = (X X) X e

−1

′

2. the sum is a matrix product:

∑t

′ X X′ X  X   = t

t

3. substitute both: (   −β^

′

β)

1 T

′

X X (   −

β^

1 ′ β) =   e X T

′ (X X)

−1

′ (X X)

I  k

−1 (X X) X e =

′

′

1 ′ T

′ ′ e X(X X) X e

−1

4. mean given  : a scalar is its trace, cyclic,

X

E(ee ∣′ X) = σ I : T

2

1 T

′

′

−1

′

E[e X(X X) X e ∣ X]

=   E[tr(e X(X X) X e) ∣ X] = E[tr(X(X X) X ee ) ∣ X]

′

−1

′

′

′

−1

′

′

′ =   tr (X(X X) X E[ee ∣ X]) =   tr (X(X X) X )

−1

−1

′

′

′

′

1 T 1 T

5. cyclic again, now

k × k

:

σ2 T

′ tr (X(X X) X ) =

−1

′

−1 tr ((X X) X X) =

′

′

σ2 T

tr(I  ) = k

2

σ

k T

1 T σ2 T σ2 T

no   is left, so the law of iterated expectations removes the conditioning.

X

■

//

E(ee ∣′ X) = Var(e ∣ X)

because

E(e ∣ X) = 0

·

′ (X X)

−1

exists because   has full column rank, and it is symmetric

X

### degrees of freedom: what T − k counts  
*[L3 · slide 49]*

the residuals of OLS must satisfy the normal equations:

T

X =′e^

0 ⟺   X   ⋅

t,j

∑ t=1

=e^t

0 for each j = 1, … , k

that is   linear restrictions on   residuals. once them are known, the other   are determined.

k

T

k

T − k

of

example: a constant only (

k = 1

),

T = 5

, so

=∑t e^t

0

:

=e^

(2,  −1,  3,  −3,  ?) ⇒ ? = −1

Definition (degrees of freedom). fitted coefficients. it is the number of residuals not determined by the others.

: data points minus

T − k

//  : the number of observations ·  : the number of regressors, constant included · the determined   need linearly independent rows of  ;

X

T

k

k

full column rank guarantees such a set exists

### overfitting  
*[L3 · slide 50]*

overfitting: the fundamental problem.

with

2 E(e  ) =t

σ2

, the theorem’s

σ k/T2

moves the two fits apart:

E[M SE] = σ ⋅2

T − k T

E[M SF E] =

σ ⋅2

T + k T

T − k is the data left to check the fit. at through two points) the fit is exact: every nothing left to check it.

k = T =e^t

(a line 0 M SE = 0 ,

,

the fundamental problem is that OLS chooses   to minimize the M SF E in-sample T k when   is large relative to  .

, and the two are far apart

and not the

M SE

β^

we can only optimize using things we observe:   and  , not or

β

X

y

that means our optimization problem isn’t aligned with our objective of accurate forecasts.

//

E[M SF E]

: new errors at the same   ·

X

2 1 ∑t e^t T −k

has mean  , the usual correction for

σ2

T − k

e  t

### overfitting  
*[L3 · slide 51]*

OLS: best linear unbiased predictor.

OLS is BLUE and BLUP: best linear unbiased predictor.

but a biased (but consistent) estimate of β

might give a lower MSFE!

or a non-linear estimate might improve on OLS!

a misspecified model may also forecast better than the “true” model!

OLS b i a s 0 . 0 0 2 + var 1.00 = MSE 1.00

t r u e   β

biased 0 . 1 6 b i a s 2 + var 0.25 = MSE 0.41

e s t i m a t e   o f β

a c r o s s   s a m p l e s

// illustrative curves: a smaller model that drops a weak regressor adds a little bias and removes variance.

### model selection: adjusted R² and information criteria  
*[L3 · slide 52]*

there are lots of methods that try to compensate for overfitting. one way is through the use of model selection tools.

they don’t directly prevent   from overfitting

β^

instead, they help us avoid overfit models

examples:

1.

2.

R2

adjusted  : penalizes   for each variable added to the regression. use it by choosing variables to maximize adjusted R2

instead of

R2

R2

information criteria (IC): penalize for each parameter fit in-sample. examples include BIC, AIC, HQIC, etc. later, we’ll use them to select lags in AR and VAR models


## shrinkage

### shrinkage: definition  
*[L3 · slide 53]*

Definition (shrinkage estimator).  a shrinkage estimator is one which is designed to reduce the magnitude of another estimator (usually OLS) to avoid overfitting.

β^

why shrink.   partly fits this sample’s noise, which costs β^ σ k/T2 little bias; the trade can lower the MSFE.

out of sample. pulling   in removes variance and adds a

why zero. zero says “this predictor adds nothing”: with every slope at zero, the forecast is the historical mean, our Apple benchmark. the bias is small if the true slopes are small. zero is a default: Bayesian shrinkage, next, can pull toward any prior mean.

β^OLS

=

′

(X X) X y ⟶

−1

′

β^Ridge

=

(X X +′

−1 λ ⋅ I) X y

′

ridge, below:

λ = 0

λ gives OLS; a larger   pulls   toward zero.

β^

### shrinkage: four estimators  
*[L3 · slide 54]*

just as there are many IC, there are many shrinkage estimators:

1.

Bayesian shrinkage

2.

ridge regression

3.

LASSO: least absolute shrinkage and selection operator

4.

elastic-net

the last three can be understood as solutions to a slight modification of the in-sample MSE problem of OLS, as we’ll see below.

### shrinkage  
*[L3 · slide 55]*

Bayesian shrinkage: updating beliefs.

in Bayesian estimation, data are used simply to update our “prior” beliefs about model parameters  .

θ

we start with a set of beliefs f (θ)

looking next at the data  , we examine the joint distribution of data and parameters

X g(X, θ)

we then use Bayes’ rule to update our beliefs by calculating h(θ ∣ X) the posterior distribution

, conditional on the data

the difference between learned from the data

f (θ)

and

h(θ ∣ X)

measures what we

the tighter the prior distribution will be to it, and the more shrinkage is applied.

, the closer

f (θ)

h(θ ∣ X)

### shrinkage  
*[L3 · slide 56]*

Bayesian shrinkage: in practice.

Bayesian estimation has become very popular among macroeconomic forecasters:

BVARs: Bayesian vector autoregressions

“Minnesota priors”: everything is a martingale

also great for state-space models, stochastic volatility

the Bayesian approach is very general, and several other methods (such as ridge regression) are just special cases of Bayesian estimators.

however, we leave this technique for PhD courses due to its mathematical complexity and computational cost.

### ridge regression: the penalized problem  
*[L3 · slide 57]*

ridge regression is an old technique, originally introduced to deal with problems of multicollinearity in OLS.

like LASSO and elastic-net, ridge regression modifies the OLS optimization problem and instead considers the problem

min β

(y   − X   ⋅ β) + t

λ ⋅ g(β)

2

∑ t t

fit: the in-sample error of OLS. it wants   to match the data

β

penalty: it wants   small

β

λ

: the exchange rate between the two. how much fit we give up

for each unit of size

for all of these models, as approach those of OLS, and as

, our regression coefficients , they shrink towards 0.

λ → ∞

λ → 0

//

g(β)

: a general penalty function, increasing in the size of   ·

β

λ ≥ 0

: a scalar that determines how much shrinkage will occur

### ridge regression: an example  
*[L3 · slide 58]*

one regressor,

g(β) = β2

, no intercept:

∑t

x  y t t 2 x   + λ t

=

β^OLS

⋅

2 x  ∑t t 2 x   + λ t

∑t

∑t

min β

(y   −

∑ t t

2 x  β) +

t

λ β ⇒2

=β^

λ

shrinkage factor

β^

β why it matters: a smaller   adds some bias and removes variance, which is the overfitting result again.   is the one number we must choose, and cross-validation does that later.

λ

// illustrative numbers, not data:

2 x   =∑t t

100

,

β^OLS

=

0.5

· shrinkage factor

= 100/(100 + λ)

### ridge regression: the estimator  
*[L3 · slide 59]*

in the case of ridge regression

g(β)

≡

k

∑ j=1

2 β j

⇒

β^Ridge

≡ (X X + λ ⋅ I)

′

−1

′ ⋅ X y

note that the penalty is proportional to the square of each coefficient.

as some coefficients approach zero, the gains to shrinking them further also approach zero

puts relatively more emphasis on shrinking larger coefficients

makes ridge regressions avoid shrinking coefficients all the way to 0

//  : the

I

k × k

identity matrix ·  : the  -th of the   coefficients · with centred   and  ,   holds the slopes only (A.14)

X

y

β

β  j

k

j

### ridge regression: a picture  
*[L3 · slide 60]*

size against weight · training: OLS fits better

new data: ridge predicts better

OLS: fits the training data exactly

r i d g e , λ training data

=   1 . 6 :   a   f l a t t e r   l i n e

new data

weight

weight

// simulated · two training points and eight new points · slope: OLS 1.61, ridge 0.81, from

=β^

x  y  ∑ t t 2 x  +λ∑ t

on centred data · mean squared error

on the new points: OLS 0.88, ridge 0.05 · dotted: the ridge prediction errors · after the ridge figure on Andrea Perlato’s website on ML and AI

the main idea behind ridge regression is to find a new line that doesn’t fit the training data as well: we introduce a small amount of bias into how the new line is fit to the data. by starting with a slightly worse fit, ridge regression can provide better long-term predictions.

### ridge regression: scaling  
*[L3 · slide 61]*

OLS does not care about the units of  . ridge does.

x

x

OLS. measure   in a unit 10 times bigger: the numbers are 10 times smaller. the coefficient becomes 10 times bigger, and the forecast does not move: ~ x~ =β t

(10  )(x  /10) = t

10   ⇒β^

x  /10,

=x~ t

x  β^ t

=

~ β

β^

t

same forecast, same fit. (km instead of mm: the factor is 1,000,000 instead of 10.)

### ridge regression: units change shrinkage  
*[L3 · slide 62]*

one predictor, a return of 2%, written two ways. in decimals the unit is bigger (1 = 100%), so the number is smaller. ridge adds the penalty

, here with

λ = 1

λ  β^2

:

unit of

x

decimals

percent

x

0.02

2

OLS

β^

forecast

xβ^

penalty

λ  β^2

same predictor, same forecast, very different penalty: for no economic reason. ridge flattens the decimal version hard and barely touches the percent version.

// illustrative numbers, not data ·

10 × 0.02 = 0.1 × 2 = 0.2

· penalty ratio

100/0.01 = 10,000

### ridge regression: standardizing  
*[L3 · slide 63]*

the penalty needs all regressors on the same scale.

before estimation, standardize every regressor: subtract its mean and divide by its standard deviation, so it has unit sample variance. with   observations, every regressor then has

T

2 x   = ∑ jt

t

T ⇒ shrinkage factor =

T T + λ

for all j

the penalty now treats the regressors alike: the amount of shrinkage no longer depends on the units. (the common factor is exact when the regressors are uncorrelated.)

the same applies to LASSO and elastic-net: their penalties also charge the size of   in whatever units it comes.

β  j

### LASSO: the absolute-value penalty  
*[L3 · slide 64]*

in the case of LASSO, the penalty function becomes

g(β) ≡

k

∑ j=1

∣β  ∣ j

unlike ridge regression, there is usually no closed-form solution for

β^LASSO

.

note that the penalty is now proportional to the coefficient.

the gains to shrinking a coefficient further stay constant as we change its size

unlike ridge regression, LASSO tends to shrink some coefficients to zero, effectively eliminating them

for this reason, LASSO performs both “shrinkage and selection”

### LASSO example: the problem  
*[L3 · slide 65]*

objective: demonstrate how LASSO regression can select relevant predictors for forecasting stock returns.

LASSO helps handle large sets of potential predictors by shrinking some coefficients to zero, effectively performing model selection

goal: predict a stock’s monthly return   based on factors X  , X  , X 3 2

:

1

y

X  1

: market factor (e.g., market return)

X  2

: size factor (e.g., firm size)

X  3

: value factor (e.g., book-to-market ratio)

hypothesis: only the market factor significantly influences returns; LASSO should identify this.

### LASSO example: the objective function  
*[L3 · slide 66]*

LASSO modifies ordinary least squares (OLS) by adding a penalty on the sum of the absolute values of the coefficients:

n

min β  ,β0

{

(

∑ i=1

y   − i

β   −0

3

∑ j=1

β  X  )

ij

j

2

+

λ

3

∑ j=1

∣β  ∣ j

}

λ

controls the penalty strength: larger values lead to more

coefficients shrinking to zero.

y  i

//  : the return in month  , the penalty weight

i

i = 1, … , n

·

X  ij

: factor   in month   ·  : the intercept, not penalized ·  : the coefficient on factor   ·

j

j

i

β  0

β  j

λ ≥ 0

:

### LASSO example: one predictor  
*[L3 · slide 67]*

focus on a single predictor β  j objective with respect to  :

X  j

, minimizing the LASSO

min β  j

{

n

∑ i=1

(y   − X  β  ) + ij

j

i

2

λ ∣β  ∣

}j

β^OLS,j

let squared error term

β  j be the OLS estimate for  , which minimizes only the

we’ll see how the penalty term final LASSO solution

λ∣β  ∣j

modifies

β^OLS,j

to give the

// one predictor at a time, no intercept:

β^OLS,j

=

∑i

X  y  / ij

i ∑i

2 X ij

### LASSO example: the derivative for β_j > 0  
*[L3 · slide 68]*

β   >j case 1: assume β  j positive  , where

0 ∣β  ∣ =j

β  j

:

. rewrite the objective function for

n

∑ i=1

(y   −

i X  β  ) + ij

j

2

λ β  j

differentiate with respect to   and set to zero:

β  j

∂ ∂β  j

n

(

∑ i=1

(y   − X  β  ) + λ β  )

ij

j

j

i

2

= −2

n

∑ i=1

X  (y   − X  β  ) + λ = 0 ij

ij

j

i

### LASSO example: solving for β_j > 0  
*[L3 · slide 69]*

expand the derivative:

divide both sides by

2 ∑ ij

X  β   +

j

i

λ = 0

β   =j

X  y ∑i i ij 2 X  ∑i ij

−

2

2

2 X  ∑i : ij λ 2 X  ∑i ij

−2

X  y   + i

∑ ij i

2

isolate  :β  j

2

2 ∑ ij

X  β   = j

i

2

X  y   − i

∑ ij i

λ

substitute

β^OLS,j

:

β   =j

β^OLS,j

−

λ 2 X  ∑i ij

2

from here on,   stands for the threshold

λ

λ 2 X  ∑i ij

2

, so

β   =j

β^OLS,j

−

λ

// the sums run over

i = 1, … , n

· the threshold has the units of

β  j

### LASSO example: β_j < 0  
*[L3 · slide 70]*

β   <j case 2: assume β  j negative  , where

0 ∣β  ∣ =j

−β  j

:

. rewrite the objective function for

n

∑ i=1

(y   −

i X  β  ) − ij

j

2

λ β  j

differentiate with respect to  :β  j

∂ ∂β  j

n

(

∑ i=1

(y   −

i X  β  ) − ij

j

2

=j

λ β  )

−2

n

∑ i=1

X  (y   −

i X  β  ) − ij

ij

j

simplifying, we get:

β   =j

β^OLS,j

+

λ n ∑i=1

2

,

2 X ij

that is, β   =

j

β^OLS,j

+

λ

λ = 0

### LASSO example: soft thresholding  
*[L3 · slide 71]*

Theorem (soft-thresholding rule).  combining the cases, the LASSO solution for one predictor is β^OLS,j max (∣ ) ⋅

β^OLS,j

sign(

λ, 0)

β   =j

∣ −

Proof.  case 1 is consistent ( β^OLS,j −λ < only when minimum is at the kink,

∣ β   =j

. when

β^OLS,j 0

(A.19).

■

β   >j ∣ ≤

β^OLS,j 0 ) only when λ neither case is, and the

, case 2

>

λ

interpretation:

if

∣

if

∣

β^OLS,j β^OLS,j

∣ >

λ

: the coefficient is adjusted by

λ

∣ ≤

λ

: LASSO sets

β   =j

0

### shrinkage  
*[L3 · slide 72]*

LASSO example: with values.

assume

λ = 0.1

and the OLS estimates

β^OLS,1

=

0.3,

β^OLS,2

=

0.05,

β^OLS,3

=

0.02

applying LASSO with

λ = 0.1

:

β  1 β  2 β  3

= 0.3 − 0.1 = 0.2

(kept)

= max(0.05 − 0.1,  0) = 0 = max(0.02 − 0.1,  0) = 0

(zeroed)

(zeroed)

// all three OLS estimates are positive, so sign = +1 · orthogonal predictors, so the rule applies one coefficient at a time ·  : market, β  2

β  3 : size,  : value

β1

### LASSO example: takeaways  
*[L3 · slide 73]*

X  1

(market factor) is selected: its OLS estimate (0.3)

only is the only one above the threshold (0.1)

LASSO performs model selection by removing predictors with minimal explanatory power

this example demonstrates how LASSO can help simplify models by focusing on the most relevant factors

### elastic-net: two penalties  
*[L3 · slide 74]*

elastic-net just uses a combination of the penalty functions of ridge regression and LASSO, replacing

λ ⋅ g(β)

with

λ   ⋅1 (

k

∑ j=1

∣β  ∣ j

+

λ   ⋅2 (

)

k

2 j

β  )

∑ j=1

the ridge-regression penalty helps keep coefficients from being reduced to zero.

//

λ   ≥1

0

: the weight on the LASSO penalty ·

λ   ≥2

0

: the weight on the ridge penalty ·

λ   =2

0

gives LASSO,

λ   =1

0

gives ridge

### bridge estimator: between ridge and LASSO  
*[L3 · slide 75]*

another method that attempts to find a middle ground between ridge regression and LASSO is the bridge estimator, which uses

g(β) ≡

k

∑ j=1

ν

∣β  ∣ j

ν = 1

where regression.

gives the LASSO and

ν = 2

gives the ridge

like LASSO, it will perform variable selection when

ν ≤ 1

.

//

ν > 0

: the power of the penalty


## choosing λ

### how much shrinkage: the problem  
*[L3 · slide 76]*

shrinkage methods require us to choose the amount of shrinkage to use:

choosing the tightness of the prior distribution for Bayesian methods

choosing   for the other methods we saw

λ

min β

∑ t X   ⋅t β) +2

(y   −

t

λ ⋅ g(β)

problem: to minimize data snooping, we want to minimize researcher degrees of freedom. shrinkage adds two:   and the method. and there’s no formula that gives us the “best” choice λ∗ ( ).

λ

so let the data choose. first idea: the   that fits best in sample.

λ

### how much shrinkage: why not in sample?  
*[L3 · slide 77]*

choose the   with the lowest in-sample error?

λ

λ = 0 it always picks squared errors. any raise the in-sample error.

. OLS already minimizes the in-sample λ > 0

moves away from OLS: more   can only

λ

why. in-sample error rewards fitting noise: for OLS the residuals look smaller than the true errors, by on average. removing that fit counts as a loss.

σ k/T2

Apple, the two ends:

λ = 0

is OLS; a large   is the mean.

λ

forecast

OLS, 24 predictors

historical mean

in- sample MSE

0.00564

0.00638

R2

adj.

R2

test MSFE

2 ROS

-7.3%

0.0%

// compare within a column: the test months were calmer for every forecast

### held-out data: two jobs  
*[L3 · slide 78]*

so we need errors on held-out data, which the fit did not see. may we use the test column? held-out data can do two jobs:

choosing settings. compare candidate   on held-out data. the winner’s score is flattered: it’s the lowest of many noisy numbers.

λ

final assessment. one forecast, on data that played no part in any choice.

so first we lock away the final test period. everything before it is the development data: every choice of   happens there. for Apple, the development data are the training months and the final test is the test months.

λ

r

t−1

, … , r

t−12

and the monthly

// AAPL monthly log returns   from the daily adjusted close, 2013-01 to 2026-09, T = 165 ·   = 24 predictors:

k

realized volatility 2 R   =OS

mean ·

1 − M SF E/M SF E

rv

t−1

r  t , … , rv

t−12

· training 2013-01 to 2021-03 (99 months), test 2021-04 to 2026-09 (66 months) · benchmark: the training

mean

### validation: one split  
*[L3 · slide 79]*

the basic move, before any named method. fix one   and split the development data in two:

λ

1.

fit: estimate

(λ)β^

on the training part only

2.

3.

predict: for each   in the validation part,

t

=y^t X   ⋅t

(λ)β^

y   −t score: in the fit

y^t

is a held-out prediction error:   played no part

y  t

MSE  (λ) = val

1 T val

(y   −

∑ t t∈val

2

)y^t

no formula for the gap is needed: this works for ridge, the LASSO or a misspecified model.

//

T val

: the number of held-out observations

### validation: a picture  
*[L3 · slide 80]*

training: estimate the model

validation: measure the errors

all T

one split

one split has two costs:

the fit uses part of the data: less precise, so the measured error overstates a full-sample fit

the score depends on which observations land in which part

// the validation set approach (ISLR, figure 5.1): a set of   observations is randomly split into a training set and a validation set; the

T 1 ∑t∈validation T /2 independent observations: returns come at the end of this section

model is fit on the training set, and its performance

(y   − t

)y^t

2

is evaluated on the validation set · a random split assumes

### choosing λ  
*[L3 · slide 81]*

cross-validation: one fixed λ.

k

-fold cross-validation rotates the validation block. for one

candidate  :

λ

1.

cut the development data into   equal blocks ( popular choices)

k

k = 5, 10

are

2.

hold out one block. on the other (λ)β^

k − 1

, refit the scaler and

3.

predict the held-out block with them, and square its errors

4.

rotate: repeat until each block has been held out once

5.

average all the held-out squared errors

CV  (λ) = (k)

1 k

k

∑ j=1

MSE  (λ) j

// scaler: the means and standard deviations used to standardize the predictors · computed on all the data, they would leak the held-out block into the fit · here   counts blocks, not regressors

k

### cross-validation: a picture  
*[L3 · slide 82]*

one candidate  , five fits: each row refits on its light blocks and scores its dark block.

λ

observations, shuffled once:

training: estimate the model

validation: measure the errors

fold 1

fold 2

fold 3

fold 4

fold 5

// 5-fold CV (ISLR, figure 5.5): the observations are randomly split into five non-overlapping groups; each fifth acts as a validation set

once, and the test error is estimated by averaging the five validation errors, observations

CV   =(k)

k 1 ∑j=1 k

MSE j

· shuffling assumes independent

### cross-validation: every candidate λ  
*[L3 · slide 83]*

that is one number for one  . to choose:

λ

1.

compute blocks each time, and perhaps for different shrinkage methods

for each candidate on a grid, with the same

CV(λ)

2.

select

λ =∗

arg min   CV(λ) λ

, the lowest average held-out error

3.

refit at   on all the development data, scaler included

λ∗

4.

evaluate once on the untouched final test data

what this does not do: remove overfitting. we picked the lowest of many noisy scores, so tuning can overfit the validation results and step 4.

tends to be optimistic. hence

CV(λ )∗

### cross-validation: reading the λ curve  
*[L3 · slide 84]*

CV estimate of the test MSE

10-fold CV error of the LASSO

λ *   =   2 1 . 7 ,   t h e   l o w e s t   p o i n t

1 0 0

1 0 1

1 0 2

λ   ( l o g   s c a l e ) :   m o r e   s h r i n k a g e   t o   t h e   r i g h t

small  : little shrinkage, and the curve is flat

λ

large  : all coefficients shrunk to zero, and a steep rise

λ

λ∗

is the lowest point of the curve

// the simulated factor data of A.15 ·

CV  (λ) = (10)

10 1 ∑j=1 10

MSE  (λ) j

on a grid of 40 values · at   the LASSO keeps 5 of 10 predictors: market,

λ∗

size, value, noise 4, noise 6 · independent draws, so random folds apply

### how many folds: LOOCV  
*[L3 · slide 85]*

the extreme is one observation per block, cross-validation (LOOCV).

k = T

: leave-one-out

training: estimate the model

validation: measure the errors

fit 1

fit 2

fit 3

fit T

each fit uses almost the whole sample, so we avoid almost all of the bias of a smaller fit.

// LOOCV (ISLR, figure 5.3): each fit leaves out one observation and predicts it; the estimate of the test error is the average of the

T

squared errors,

CV   =(T )

T 1 ∑t=1 T

2 e^t

· for independent observations: on returns, each fit would use the future

### choosing λ  
*[L3 · slide 86]*

how many folds: bias and variance.

choosing  , we face a bias-variance tradeoff in the estimated error:

k

smaller  : each fit uses less data, so more bias in the estimated performance. the fits overlap less, so less variance

k

k

larger  , up to LOOCV: almost no bias. but the fits overlap almost perfectly, so their errors are highly correlated and the average has a higher variance

balance the two, with only   refits per  , not  . that

k = 5, 10 can be important for complicated models or big data

T

λ

k

### choosing λ  
*[L3 · slide 87]*

another setting: polynomial degree.

the degree of a polynomial is another tuning setting: the same procedure, with the degree in place of  .

λ

estimated test MSE · LOOCV

10-fold CV, nine random fold assignments

LOOCV

run 1

runs 2 to 9

degree of the polynomial in horsepower

degree of the polynomial in horsepower

flexibility increases from left to right: here, the degree of the polynomial. for ridge or the LASSO, the same axis is less shrinkage (a smaller  )λ

the two CV methods give very similar results here. both show that the performance is not very sensitive to the degree, so long as we don’t go all the way down to degree 1!

// ISLR Auto data, n = 392 cars · regression of mpg on a polynomial of degree   in horsepower · LOOCV

d

1 ∑i n

(

i y^i 2 y  − ) 1−h  i

: degree 1 24.23, degree 2

19.25, lowest at degree 7 (18.83) · 10-fold: degree 1 from 24.08 to 24.40, degree 2 from 19.14 to 19.39 across the nine runs

### returns: validate after training  
*[L3 · slide 88]*

random k-fold: trains on the future

expanding window: trains on the past only

fold 1

fold 2

fold 3

fold 4

fold 5

training: estimate the model

validation: measure the errors

not used: the future

time →

time →

random folds and LOOCV need independent observations (cross- sections). on returns they train on the future: look-ahead bias (leakage)

expanding window: the scaler and

(λ)β^ only, and each later block is scored

come from earlier blocks

the rest is unchanged: same blocks for each  , lowest average, refit on the development data, one final test

λ

### further reading: optional  
*[L3 · slide 89]*

James, Witten, Hastie, Tibshirani (2021, 2nd ed.), An Introduction to Statistical Learning (with applications in R)

free download

from their web site (with

R code

)

also offered as

a free online course

(via edX)

Hastie, Tibshirani and Friedman (2009), The Elements of Statistical Learning: Data Mining, Inference, and Prediction

free download

from their web site

more topics! more math! more rigour and theory!

Muller and Guido (2016), Introduction to Machine Learning with Python: A Guide for Data Scientists (available via O’Reilly)

SciKit-Learn.org

Cimadomo, Giannone, Lenza, Monti, Sokol (2020), Nowcasting with Large Bayesian Vector Autoregressions


## Appendix (technical details)

### A.1 nearest neighbours: the idea  
*[L3 · A.1]*

a nearest neighbour estimator predicts   at   by the average of the   observations whose   are closest to  :

x  i

x

k

y

x

f^ (x) =

1 k

y ∑ i

x  ∈N  (x) k

i

data

OLS: a straight line

10 nearest neighbours

1 nearest neighbour

k = 10 k = 1

OLS

y

x

8

10

: the   observations nearest to   · simulated, 80 points ·

x

k

//

N  (x) k cannot bend

k = 1

follows every point (overfits),

k = 10

follows the shape, OLS

### A.2 portfolio rules: Sharpe ratio and drawdown  
*[L3 · A.2]*

Definition (Sharpe ratio).  the mean return of the portfolio per unit of its standard deviation:

rˉp SR =  , s  p

r   = p,t

N

∑ i=1

w   r i,t i,t

Definition (maximum drawdown).  the largest peak-to-trough fall of the cumulative return

C   =t

r

:

∑u≤t p,u

M DD =

max t

(

max s C  )t C   −

s≤t

: the portfolio return ·  ,  : its sample mean and standard deviation (the simulated returns have no risk-free rate) · coded so that

r  p,t

// lower is better, A.29 shows

rˉp

s  p M DD −SR ,

and

−  rˉp

### A.3 the network: what it is  
*[L3 · A.3]*

one small network, shared by all 20 assets, turns each asset’s into a score, and the scores into weights: last 10 returns esi,t N e∑j=1

′ v tanh(W x   +

w   =i,t

s   =i,t

c),

x i,t

s  j,t

i,t

the weights are positive and sum to one, so the constraints of the portfolio problem hold by construction

W c

,   and   are chosen to increase the Sharpe ratio on the

v

training steps; they then stay fixed during the test

why it does so well here: the sine waves persist into the test by construction. that does not establish predictability in real returns

//

x i,t

: the last 10 returns, each divided by 0.05 ·  : 4 × 10 parameters ·  : 4 intercepts ·  : 4 output parameters · 48 parameters in all, U (0, 2π),

U (1/40, 1/8), ϕ   ∼i

0.05 sin(2πf  t +i

with

ϕ  ) +i

f   ∼i

0.05 ε  ,i,t

r   =i,t

fitted by L-BFGS on steps 11 to 800 one of the 20 simulated assets, 1,000 steps · ε   ∼i,t N (0, 1),

seed 60231

W

v

c

### A.4 the pricing equation: each symbol  
*[L3 · A.4]*

p   =t E  (m   x t

t+1

t+1

) ⟺

1 = E  (m   R ),

t+1

t+1

t

R   = t+1

x t+1 p  t

x

t+1

: the payoff; for a stock, next period’s price plus

dividend,

p

+t+1

d

t+1

m t+1

: the stochastic discount factor. in the consumption

m   =t+1

model, extra dollar is worth more

′ )/u (c  ) t

′ δ u (c

t+1

: it is high in bad times, when an

: the expectation given what investors know at  , the

t

E  t information

I  t

a risk-free asset pays

x

=t+1

1

, so

R   =f

1/E  (m  ) t+1

t

δ

//  : the subjective discount factor ·  : marginal utility ·  : consumption · to forecast uncertainties of the next slide

c  t

u′

// source: Cochrane (2001), Asset Pricing, chapter 1

R t+1

we would need  ,  ,

I  t m t+1

E  t

and

x

t+1

, the four

### A.5 the dividend yield: reading the table  
*[L3 · A.5]*

returns: the slope   grows about in proportion to the horizon, and   rises from 0.15 at one year to 0.60 at five

R2

b

dividend growth:   is small against its standard error and R ≤2

does not forecast low dividend growth

. a high

b D  /P t t

0.12

so, in sample, a high dividend yield forecasts high returns, not low dividends. this is how Cochrane reads the table

t

;

the caveats: overlapping  -year returns inflate long-horizon R2 D  /P t and out of sample the dividend yield rarely beats the historical mean (Goyal and Welch, 2008)

is very persistent, which biases   in small samples;

b

k

bottom line: strong in sample, weak out of sample: the gap between the two is the subject of this lecture.

// source: Cochrane (2001), Asset Pricing, chapter 20; Goyal and Welch (2008), Review of Financial Studies

### A.6 overfitting proof: notation  
*[L3 · A.6]*

β^ (   − the claim: in sample, sample, the sign of the second term flips. let

M SE =  e e −

(   −β^

1 ′ T

β)

′

X X′ T

β)

; out of

T × k X = [X  , … , X  ] , a T 1 T vector of length

′

matrix, and

y = [y  , … , y  ] T 1

′

, a column

′

Z   ≡X X(X X) X I − Z  X

−1

′

, the projection on the columns of  , and

X

P   ≡X

then the OLS coefficients, the predicted values and the residuals are

=β^

′

−1 (X X) X y,

′

X   =

β^ Z   y,

X

y −

X   =β^

P   yX

Z  X

// ′ Z   =X

is often called the hat matrix (  in some texts), and Z  X Z  Z   =

′ Z  X P  P   = X

P  X

X X

,

,

X

P

P  X

the residual maker (  in some texts) · both are symmetric and idempotent:

M

### A.7 overfitting proof: the in-sample MSE  
*[L3 · A.7]*

M SE =  (y −

1 T

β^ ′ X  ) (y −

X  ) =β^

1 ′ T

y P  P   y =

X

′ X

1 ′ T

y P   y X

with

y = Xβ + ϵ

and

P  X =X

0

, the

Xβ

part drops out:

1 M SE =  (Xβ + T

′

ϵ) P  (Xβ +

X

1 ′ ϵ) =   ϵ P   ϵ = T

X

1 T

′ [ϵ ϵ −

′ ϵ Z   ϵ] X

and since

−β^

′ ′ β = (X X) X ϵ

−1

,

′ ϵ Z   ϵ = X

′ ϵ X(X X)

′

−1

′

′ (X X)(X X) X ϵ =

−1

′

which is the claim, with

X X =′

∑t

′ ■ X  X . t t

(   −β^

′

′ β) X X (   −

β^

β)

### A.8 overfitting proof: out of sample  
*[L3 · A.8]*

=β^

0 , but we forecast

out of sample, [X  , y  ] 0 0 independent of  . the forecast errors are

′ 0 y   =1 X  β +1

(X  X  ) X  y 0

ϵ  1

β^

−1

′ 0

comes from the training sample , whose errors   are

ϵ  1

y   −1 X

=1β^

ϵ   −1 X  (   −1 β^

β)

so, over the   forecasts,

T  1

1 M SF E =  [T  1

′ ′ ϵ  ϵ   − 2 ϵ  X  (   − β) 1 1

1 β^

1

′ + (   − β) X  X  (   − β) 1

1 β^

β^

′

]

the cross term has mean zero, since   and β^ independent. the projection trick of A.7 no longer applies: was not fitted to  . on average the estimation error now adds to the MSFE.

are

ϵ  1

ϵ  1

−β^

β

### A.9 overfitting: the gap in a simulation  
*[L3 · A.9]*

2 ( 1 + σ

/  ) k  T

2 ( 1 − σ

/  ) k  T

out of sample: MSFE

in sample: MSE

mean squared error

MSFE

σ 2   =   1 :   t h e   t r u e   e r r o r s

MSE

n u m b e r   o f   r e g r e s s o r s k

( n o n e   o f   t h e m   m a t t e r s :

β =  0

)

// simulated, T = 100, X

· at

k = 40

: MSE 0.59, MSFE 1.40, against

1 ∓ 40/100

σ =2

1

, 400 samples per   · in sample: the mean of

k

1 ∑t T

(y   −

t X

)tβ^ 2

; out of sample: the same with new errors and the same

bottom line: every useless regressor buys fit and costs

out of sample.

σ /T2

σ /T2

of in-sample

### A.10 model selection: adjusted R², AIC, BIC  
*[L3 · A.10]*

each criterion trades the fit, per parameter. maximize the first, minimize the others:

, against a penalty

2 =σ^k

1 ∑t e^t 2 T

Rˉ2

2 = 1 − (1 − R )

T − 1 T − k − 1

AIC

= ln

BIC

= ln

2 σ^k

2 σ^k

2k + T k ln T T

+

HQIC

= ln

2 σ^k

+

2k ln ln T T

k

//  : the number of estimated parameters ·  : the sample size · BIC has the largest penalty once none of them shrinks  : each one picks a model, then OLS fits it

β^

T

T ≥ 8

, so it picks the smallest models ·

### A.11 Bayesian shrinkage: a picture  
*[L3 · A.11]*

h(θ ∣ X) =

g(X, θ) g(X, ϑ) dϑ

=

∫

∫

ℓ(X ∣ θ) f (θ) ℓ(X ∣ ϑ) f (ϑ) dϑ

density · loose prior: little shrinkage (sd 1.0)

tight prior: more shrinkage (sd 0.25)

posterior mean 1.03

posterior mean 0.34

θ p r i o r   f  θ (  )

the data alone

θ p o s t e r i o r   h  θ X (  |  )

//

ℓ(X ∣ θ)

: the likelihood of the data ·  : the prior ·  : the posterior · one coefficient   · prior

h

f

θ

N (0, τ )2

· the data alone give   = 1.2

θ^

with standard error   = 0.4 · posterior mean

s

=

τ 2 τ +s2

2

θ^ : the tighter the prior (smaller  ), the closer the posterior to the prior

τ

### A.12 Bayesian shrinkage: ridge as a posterior mean  
*[L3 · A.12]*

suppose the errors are normal and the prior on every coefficient is normal, centred at zero:

y ∣ β ∼ N (Xβ, σ I),

2

β ∼

N (0, τ I)2

then, with ridge estimator:

λ = σ /τ2

2

, the posterior mean of   is the

β

E(β ∣ y, X) =

X X +′

(

−1

σ2 τ 2

I

)

′ X y =

β^Ridge

a tighter prior (smaller  ) is a bigger  : more shrinkage

λ

τ 2

with a Laplace (double exponential) prior instead, the posterior mode is the LASSO

//  : the error variance ·  : the prior variance of each coefficient · derivation: the log posterior is

σ2

τ 2

objective divided by

−2σ2

−  ∥y −

1 2σ2

Xβ∥ −2

1 2τ 2

∥β∥

2

, the ridge

### A.13 Minnesota priors: everything is a martingale  
*[L3 · A.13]*

a VAR has many coefficients. the Minnesota prior (Litterman, 1986) centres all of them on a random walk for each variable:

y   =i,t

y

i,t−1

+

ε   ⟹i,t

E  (y t

i,t+1

) =

y i,t

prior mean 1 on each variable’s own first lag, 0 on every other coefficient: the best forecast of tomorrow is today, a martingale

tighter priors for longer lags and for the other variables’ lags: they are shrunk harder towards 0

one tightness parameter plays the role of  , and it is chosen by fit, much like cross-validation

λ

//

y i,t

: variable   of the VAR at   · for returns, which are close to unpredictable, the prior mean is usually 0 rather than 1

t

i

### A.14 ridge: deriving the estimator  
*[L3 · A.14]*

in matrix form, with centred data (the intercept is not penalized):

(y −

Xβ) (y −′

Xβ) + λ β β′

min β

the first-order condition, and its solution:

′

−2X (y − Xβ) + 2λβ ′ ⟹ (X X + λI) β β^Ridge

⟹

= 0 = X y′ ′ = (X X + λI) X y

−1

′

λ > 0 X X +′ ,

for regressors than observations: the original motivation (multicollinearity)

is always invertible, even with more

λI

one predictor, : shrinks by the same factor, and none reaches 0

/(1 +

=

2 x   =∑t t

λ)

1

β^Ridge

β^OLS

. every coefficient

### A.15 ridge and LASSO: coefficient paths  
*[L3 · A.15]*

coefficient · ridge: all shrink, none reach 0

LASSO: they reach 0 one by one

0.8market

0.6

0.4

size

value

market

size

value

seven noise predictors

0.8

market

size

value

1 0 − 1

1 0 0

1 0 1 1 0 2 λ   ( l o g   s c a l e )

1 0 3

1 0 4

1 0 − 1

1 0 0

1 0 1

1 0 2

λ   ( l o g   s c a l e )

// simulated, n = 120: t X  β) + min t

λ g(β)

(y   −

β ∑t

2

· LASSO keeps 10 of 10 at   = 0.5 and 6 at   = 15

λ

λ

y = 0.9 market + 0.3 size + 0.1 value + ε

, plus seven predictors with coefficient 0, all correlated 0.3 · paths of

(λ)β^

for

### A.16 LASSO: why corners give zeros  
*[L3 · A.16]*

the penalized problem is the same as a constrained one: for every   there is a budget   with

λ

s

min β

∑ t X  β) (y   −

t

t

2

subject to g(β) ≤

s

| +  | β | L A S S O : 1 β 2

β 2

| ≤

s ,   a   c o r n e r

2 β r i d g e : 1 β 2

+

2 β 2

≤

2 ,   n o   c o r n e r s

β 1

β 1

contours of the sum of squared errors

OLS estimate

solution: first contour that touches the region

// ellipses: contours of

around the OLS estimate · shaded: the budget

touches a corner, where

(y   −∑t β   =2 0

t X  β)t ; the disc has no corners

2

g(β) ≤ s

· the first contour to touch the diamond usually

### A.17 ridge and LASSO in sklearn  
*[L3 · A.17]*

the penalty weight we call   is the argument named alpha in Ridge, Lasso and ElasticNet. (ElasticNet then uses l1_ratio for the mix of the two penalties, not for the penalty size)

λ

the objective is also scaled differently: Lasso minimizes 1 2n compare paths of  , never a single number across packages

, so alpha is

alpha ⋅ ∥β∥  1

Xβ∥ +2

of our slides (A.20).

λ/(2n)

∥y −

λ

the intercept is not penalized (by any of them, or by us). shrinking it toward zero would pull all the predictions

toward zero

Ridge and friends do not standardize for you: fit StandardScaler on the training fold only, inside the CV loop, or you leak the validation data into the scaling

### A.18 soft thresholding: a picture  
*[L3 · A.18]*

L A S S O

O L S :    ̂ β L A S S O ,   t h r e s h o l d λ

=

O L S ̂ β

O L S ̂ r i d g e : β the example: market 0.3 → 0.2, size 0.05 → 0, value 0.02 → 0

, λ λ )

/ ( 1 +

=   2

=   0 . 1

shrunk coefficient

set to zero

0.0 O L S ̂ β

β   =j // instead:

sign( β^OLS

β^OLS,j

) max(∣ λ)

β^OLS,j with

/(1 +

λ, 0) ∣ − 2 x   =∑i i

with 1

· the dots: market 0.3, size 0.05, value 0.02

λ = 0.1

: inside the band the LASSO sets the coefficient to 0, outside it subtracts   · ridge multiplies

λ

### A.19 soft thresholding: the zero case  
*[L3 · A.19]*

has no derivative at 0, but it has a subgradient: any is the minimum when 0 is one of the

∣β  ∣j slope in . slopes of the objective there:

[−1, 1]

β   =j

0

0 ∈ −2

n

∑ i=1

X  y   + i ij

λ [−1, 1] ⟺  2

n

∑ i=1

X  y i ij

≤

λ ⟺ ∣

β^OLS,j

∣ ≤

λ 2 X  ∑i ij

2

in words: at ∑i λ as   moves away from 0, and the penalty rises at rate

, the squared error falls at rate

β  j

β   =j

0

2∣

X  y  ∣ i ij

when the penalty rises faster, moving away from 0 in either direction makes things worse, so   stays at 0

β  j

ridge has slope never sets a coefficient to 0

2λβ   =j

0

at 0: it never wins there, so ridge

### A.20 soft thresholding: the scale of λ  
*[L3 · A.20]*

the exact threshold of the example is depends on the scale of

X  j

.

λ/(2

2 X  )∑i ij

, not  . it

λ

with standardized predictors, λ/(2n)

∑i

2 X   = ij

n

, so the threshold is

that is why sklearn’s Lasso divides the squared error by  : its alpha is the threshold,

alpha = λ/(2n)

2n

β^OLS,j

β   =j

so “ threshold, as in sklearn

−

λ

” reads:   measured in the units of the

λ

bottom line: the same   shrinks a coefficient more when its predictor is measured in bigger units. standardize first.

λ

### A.21 bridge and elastic-net: the penalty shapes  
*[L3 · A.21]*

β 1

=   0 . 5

b r i d g e , ν ν   =   1 :   L A S S O b r i d g e , ν ν   =   2 :   r i d g e elastic-net, half and half

=   1 . 5

each curve is one penalty:

g(β) = 1

for

ν = 2

: a circle, no corners (ridge)

: a diamond, corners on the

ν = 1 axes (LASSO)

: sharper corners, more zeros,

ν < 1 but not convex

elastic-net: corners like LASSO, sides bent like ridge

// bridge:

∑j

ν ∣β  ∣ = j

1

· elastic-net:

1 ∑j 2

∣β  ∣ + j

1 ∑j 2

2 β   = j

1

· corners on the axes are what set coefficients to 0 (A.16)

### A.22 LOOCV: a shortcut for OLS  
*[L3 · A.22]*

for OLS (and polynomial regression), LOOCV needs one fit, not T

:

CV   =(T )

1 T

T

∑ t=1

(

y^t y   − t 1 − h  t

)

2

,

h   =

′ t X  (X X) X t

−1

′ t

y^t

is the fitted value from the fit on all   observations

T

is the leverage of observation  , between

h  t much it pulls the fit towards itself

t

1/T

and 1: how

dividing by points by exactly the amount they bias their own fit

inflates the residuals of high-leverage

1 − h  t

the Auto curve on the

polynomial degree

slide uses it

// ISLR, equation 5.2 · it does not hold for most other methods, which must be refit   times

T

### A.23 bias-variance: the learning curve  
*[L3 · A.23]*

e x p e c t e d   t e s t   e r r o r   o f   a   m o d e l   f i t t e d   o n n

o b s e r v a t i o n s

t h e   t a r g e t :   f i t t e d   o n   a l l   T

expected test MSE

half: T/2: 1.256

LOOCV: T − 1: 1.114

5-fold: 0.8T: 1.145

10-fold: 0.9T: 1.127

o b s e r v a t i o n s   u s e d   t o   e s t i m a t e   t h e   m o d e l ,   n

// OLS with k = 10 Gaussian regressors and   = 1: expected test MSE estimate: large for a half split, small for 10-fold, almost zero for LOOCV · T = 100

σ (1 +2

k n−k−1

)

σ2

· the gap above the dashed line is the bias of the CV

the variance side has no closed form: LOOCV averages   errors from almost the same fit, so they move together and their average stays noisy.

T

### A.24 k-fold CV: time series and leakage  
*[L3 · A.24]*

random k-fold: trains on the future

expanding window: trains on the past only

fold 1

fold 2

fold 3

fold 4

fold 5

training: estimate the model

validation: measure the errors

not used: the future

time →

time →

splitting a return series into random blocks trains the model on the future and validates it on the past: look-ahead bias (leakage). the CV error can look far better than anything you could have achieved in real time

it also ignores the serial dependence that makes nearby observations non-independent

lecture 05 replaces random  -fold with rolling and expanding windows, which only ever train on the past. so: random  -fold

k

k

is the textbook (i.i.d.) procedure. use it on cross-sections, not on returns ordered in time

### A.25 how much shrinkage: a LASSO CV curve  
*[L3 · A.25]*

what the lowest point keeps: some true factors and some noise predictors. CV picks a model that forecasts well, not necessarily the true one.

CV estimate of the test MSE

10-fold CV error of the LASSO

λ *   =   2 1 . 7 ,   t h e   l o w e s t   p o i n t

1 0 0

1 0 1

1 0 2

λ   ( l o g   s c a l e ) :   m o r e   s h r i n k a g e   t o   t h e   r i g h t

// the simulated factor data of A.15 ·

CV  (λ) = (10)

10 1 ∑j=1 10

MSE  (λ) j

on a grid of 40 values · at   the LASSO keeps 5 of 10 predictors: market,

λ∗

size, value, noise 4, noise 6

### A.26 Apple: the kitchen sink  
*[L3 · A.26]*

OLS with every predictor we could think of, against the historical mean:

forecast

OLS, 24 predictors

historical mean

in- sample MSE

0.00564

0.00638

R2

adj.

R2

test MSFE

2 ROS

-7.3%

0.0%

// AAPL monthly log returns   from the daily adjusted close, 2013-01 to 2026-09, T = 165 ·   = 24 predictors: realized volatility 2 R   =OS mean ·

and the monthly · training 2013-01 to 2021-03 (99 months), test 2021-04 to 2026-09 (66 months) · benchmark: the training

1 − M SF E/M SF E

mean

t−12

t−12

rv

t−1

t−1

r  t , … , rv

, … , r

k

r

bottom line: in sample, OLS beats the mean; out of sample, the mean beats OLS. the adjusted   saw it coming.

R2

### A.27 Apple: ridge and LASSO  
*[L3 · A.27]*

the same 24 predictors and training months, four values of  :

λ

method

ridge

ridge

ridge

ridge

LASSO

LASSO

LASSO

LASSO

λ

nonzero

∣∑j β^j ∣

largest coefficient

rv lag 3: +0.0138

0.1610

rv lag 3: +0.0134

0.1257

rv lag 3: +0.0109

0.0478

r lag 2: -0.0045

0.1286

rv lag 3: +0.0119

0.0220

rv lag 3: +0.0048

0.0000

none (all zero)

0.0000

none (all zero)

// predictors standardized on the training months ·   in the units of the slides’ objective g(β) =

(y   −∑t (LASSO) · ridge keeps all 24 and shrinks them together; the LASSO drops them one by one

λ

∣β  ∣∑j j

t X  β) + t

2

λ g(β)

, with

g(β) =

2 β  ∑j j

(ridge) or

### A.28 Apple: λ by CV, and the verdict  
*[L3 · A.28]*

chosen by 10-fold CV on the training months only, then one

λ∗ forecast of the test months:

forecast

folds

historical mean

λ∗

0

nonzero

test MSFE

2 R  OS

random

100,000

expanding

100,000

random

expanding

3.16

2.51

OLS

ridge

ridge

LASSO

LASSO

// random: 10 shuffled folds · expanding: 10 blocks in time order, each validated by a fit on the blocks before it (A.24; the first block has none before it, so nine are validated) · grid: 71 values of   from 0.01 to 100,000 ·

1 − MSFE/MSFE

λ

mean

2 R   =OS

bottom line: cross-validation shrinks back to the historical mean. LASSO keeps no predictors; ridge keeps all 24, close to zero. these fitted models do not materially beat the mean: the LASSO reproduces it, and ridge’s gain rounds to 0.0%.

### A.29 neural network example: the three panels  
*[L3 · A.29]*

max drawdown over the last 30 steps (lower is better)

1/N

network

random

minus Sharpe ratio over the last 30 steps (lower is better)

minus mean return over the last 30 steps (lower is better)

random 1/N

network

1/N random

network

random 1/N

network

t i m e   s t e p t

( t e s t   s a m p l e )

// test steps 801 to 1000, rolling windows of 30 steps · each line is one rule: 1/N puts · Sharpe ratio over the random each step, network is a one-hidden-layer network trained on steps 11 to 800 to maximize the Sharpe ratio whole test sample: network 1.14, 1/N -0.04, random 0.01 drawdown: a peak-to-trough decline during a specific period for an investment (A.2)

in every asset, random draws weights at

/s p

rˉp

w   =i

1/N

### A.30 tanh: what the bend does  
*[L3 · A.30]*

z

tanh(z) small  : little changes

is close to  , so

z

output

n o   b e n d :   z

t a n h (  ) z

z large  : the output flattens near 1 −1 almost nothing

or  , so more   adds

z

the fixed shape is what lets add something a linear regression cannot

ϕ(z  )m

//

tanh(z) = (e −z

e

−z

z )/(e +

e

)−z

z

### A.31 Bayes’ rule: a normal example  
*[L3 · A.31]*

one observation   of a parameter  , with a known error variance  :

σ2

x

θ

x ∣ θ ∼ N (θ, σ ),

2

θ ∼

2 N (μ  , τ ) 0

multiply likelihood and prior, and complete the square in  : the posterior is normal, with

θ

E(θ ∣ x) = w x + (1 − w) μ  , 0

w =

τ 2 τ + σ

2

2

∈

(0, 1)

in precisions: a weighted average of data and prior mean.

E(θ ∣ x) =

2

2

x/σ + μ  /τ 2 1/σ + 1/τ

V ar(θ ∣

x) =

1 1/σ + 1/τ

2

2

μ  0 the posterior mean sits between   and  , pulled towards  : shrinkage. a tighter prior (smaller  ) makes   smaller and the shrinkage larger.

μ  0

τ 2

w

x

---

# Part 4: Forecasting with ARs and VARs

### this week: deadlines and the final exam  
*[L4 · unnumbered]*

Homework 1: due Friday 6 November, 11:59 p.m.

Homework 2: due Friday 13 November, 11:59 p.m.

Case study 1: due Monday 16 November, 11:59 p.m.

final exam: a take-home exam, available from Thursday 3 December, due Thursday 17 December, 11:59 p.m.; format and rules on ZoneCours

office hours: Tuesdays 08:30 to 10:30

### references  
*[L4 · slide 2]*

1.

HMPY, chapter 4.2 to 4.6

2.

Ruppert and Matteson, chapter 12.1 to 12.6 (no VAR)

3.

Tsay (2010), chapter 2.1 to 2.4 (AR) and 8.2 (VAR, harder)

### stationarity: the working assumption  
*[L4 · slide 4]*

throughout this lecture we assume that our series are x  t stationary. for a series  , at every date   and every lag  :

j

t

E(x  ) =t

E(x

t−j

),

Var(x  ) =

t

Var(x

t−j

),

Cov(x  , x  ) = Cov(x t−l

t

t−j

, x

t−j−l

)

the mean, the variance and the autocovariances do not depend on the date, so the history we observe tells us about the future.

lecture 06 relaxes this assumption (unit roots and cointegration). for now, some examples build the intuition.

only the gap matters, not the date

//  : the series at date   ·  ,  : any whole numbers · this is covariance (or weak) stationarity

t

j

l

x  t

### introduction  
*[L4 · slide 5]*

stationarity: four examples.

Gaussian white noise

stationary AR(1), φ = 0.8

random walk: φ = 1

trend-stationary: trend + AR(1)

t

t

// white noise

x   =t

· stationary AR(1)

x   =t

ϕx

+t−1

ε  t

with

∣ϕ∣ < 1

· random walk

x   =t

x

+t−1

ε  t

· trend-stationary

x   =t

a + b t + u  t

,   a stationary

u  t

ε  t AR(1) ·   i.i.d.

ε  t N (0, 1)

· simulated, seed 60231

### stationarity: two ways to fail  
*[L4 · slide 6]*

a trend. the mean moves with the date:

x   =t

a + b t + u   ⇒t

E(x  ) =t

a + b t

remove the trend and what is left is stationary.

a random walk. the variance grows with the date:

x   =t

x   +0

t

∑ s=1

ε   ⇒ s

Var(x  ) =t

t σ2

shocks never die out. the differences Δx   =t

are stationary.

ε  t

a

b

//  ,  : the intercept and slope of the trend ·  : a stationary series with mean zero ·  : a fixed starting value ·  : the variance of each shock   ·

Δx   =t

x   −t

ε  s

x

t−1

x  0

u  t

σ2


## AR models

### autocorrelation: the definition  
*[L4 · slide 7]*

time series models are intended for series where observations across time are not independent.

Definition (autocorrelation function).  the autocorrelation of x  t

at lag   is

l

ρ(l) ≡

Cov(x  , x ) t−l t Var(x  )t l

the same series, l periods earlier

plotted against  , it is the autocorrelation function (ACF), also called the correlogram.

it is symmetric around

l = 0

:

ρ(l) = ρ(−l)

, and

ρ(0) = 1

under the usual conditions it is estimated consistently by the sample autocorrelation x t−l

(close to the OLS slope of   on

(l)ρ^

x  t

)

l

//  : the lag, in periods · stationarity makes T

the sample size

ρ(l)

the same at every date   ·

t

(l) =ρ^

T ∑t=l+1

(x   − t

xˉ

)(x   − t−l

T

xˉ ∑t=1 )/

(x   − t

)xˉ 2

, with   the sample mean and

xˉ

### white noise: the definition  
*[L4 · slide 8]*

Definition (white noise).  a series   is white noise if it has mean zero, a constant variance, and no autocorrelation:

ε  t

E(ε  ) =t

0,

Var(ε  ) =t

2 σ ,

ρ(l) =

0 for all l = 0

at lag 0 the autocorrelation is always 1

ε  t

if   is i.i.d. with mean zero and variance  , then it is white noise

σ2

the reverse need not be true: uncorrelated is weaker than independent. a white noise can still be predictable in other ways, for example in its variance

// i.i.d.: independent and identically distributed ·  : the variance, the same at every date

σ2

### white noise: uncorrelated, not independent  
*[L4 · slide 9]*

σ  z t t

ε   =t

example: past, and a serially correlated volatility   determined by past shocks (here a GARCH(1,1)):

, independent of the

z  t , with   i.i.d.

N (0, 1)

σ  t

Cov(ε  , ε

t

t−l

) = 0,

Cov(ε  , ε

2 t

2  t−l

) = 0 for l ≥ 1

squares: big shocks follow big shocks

simulated GARCH(1,1) shocks: mean zero, uncorrelated, calm and wild spells, T = 1000

A C F   o f    :   i n s i d e   t h e   b a n d

ε t

A C F   o f    :   f a r   o u t s i d e   i t

ε 2

t

5

10

lag

lag

15

20

// the levels have no autocorrelation, the squares do: calm and turbulent periods cluster ·   uncorrelated, but not independent · here

ε  t

σ  t

follows a GARCH(1,1), the model of lecture 10 · simulated, seed 60231

### autocorrelation: Apple’s monthly returns  
*[L4 · slide 10]*

sample autocorrelation, AAPL monthly log return

band ±1.96/√T, T = 176

all 24 bars inside the band

lag (months)

//

r   =t

ln(P  /P  ) t−1 t

, the monthly log return from adjusted closing prices · bands

±1.96/

T

: where

(l)ρ^

falls about 95% of the time if   is i.i.d.

r  t

white noise

### autocorrelation: Apple’s realized volatility  
*[L4 · slide 11]*

lag 1 clearly outside; next nine positive

sample autocorrelation, AAPL monthly realized volatility

band ±1.96/√T, T = 176

//

rv   =t

lag (months)

2 r ∑d∈t d

, the realized volatility of month  , from the daily log returns   in that month · bands

t

r  d

hard to forecast; their size is not

±1.96/

T

, as before · returns are

### testing autocorrelation: one lag at a time  
*[L4 · slide 12]*

to test

H   :0 ρ(l) = 0

, use that in large samples

(l)ρ^

−1

T (1 + 2

l−1 ρ^

∑i=1

(i) ) 2

∼

N (0, 1)

if the series is white noise, every ±1.96/ is

: that gives the bands

1/

T

ρ(i) = 0

and the denominator

T

on the ACF plots.

but with many lags, about one bar in twenty crosses the band by chance. we need a joint test.

// Bartlett’s standard error: can change the bands ·  : the sample size

ρ(i) = 0

T

from lag   on, i.i.d. innovations; for i.i.d. white noise it is

l

1/

T

· volatility clustering (slide 9)

### testing autocorrelation: the Ljung–Box test  
*[L4 · slide 13]*

to test statistic

H   :0 ρ(1) = ⋯ = ρ(m) = 0

jointly, use the Ljung–Box

Q(m) = T (T + 2)

m

∑ l=1

2

(l)ρ^ T − l

∼

2

χ (m)

a large H  0 when

Q(m) Q(m)

signals some autocorrelation up to lag  : reject critical value exceeds the

χ (m)

2

m

χ (m −2 on the residuals of an estimated AR( ), use estimated coefficients use up   degrees of freedom

p

p

p)

: the

p

m

//  : the number of lags tested · the limit under i.i.d. white noise

(l)ρ^

: the sample autocorrelation at lag   ·

l

2

χ (m)

: the chi-squared distribution with   degrees of freedom,

m

### AR models  
*[L4 · slide 14]*

testing autocorrelation: Apple.

Q(m) = T (T + 2)

m

∑ l=1

2

(l)ρ^ T − l

squared: signs cannot cancel

series

log return

r  t

realized vol

rv  t

Q(6)

4.7

37.2

p > 0.5: consistent with white noise

p-value

0.579

< 0.001

Q(12)

10.8

42.6

p-value

0.544

< 0.001

// AAPL monthly, 2012-02 to 2026-09, T = 176; nothing estimated)

Q(m) = T (T + 2)

m ρ^l

∑l=1

2

/(T −

2 l) χ (m)

,

under

H  0

for i.i.d. white noise (raw series,

reject: rv has memory, so we can forecast it

returns: no evidence of autocorrelation, at either m

realized volatility: overwhelming evidence. this is the series we will forecast

### AR(1): the definition  
*[L4 · slide 15]*

Definition (AR(1)).  a series   follows a first-order autoregressive process,

y   ∼t AR(1)

, if

y  t

y   =t

α + ϕ y ε  t

+t−1

ε  t

where   is white noise and

E(ε   ∣t y

t−1

, y

t−2

, … ) =

0

.

fact: an AR(1) is stationary if and only if

∣ϕ∣ < 1

.

φ = 1: a random walk, not stationary

//  : the intercept ·  : the autoregressive coefficient ·

α

ϕ

y

t−1

: last period’s value ·  : the shock, unpredictable from the past

ε  t

### AR(1): why   must be below 1  
*[L4 · slide 16]*

∣ϕ∣

y   =t

ϕ y

+t−1

ε  t

each period,   keeps a fraction   of last period’s value, plus a new shock.

ϕ

y

: old values shrink away, so the

∣ϕ∣ < 1 series keeps coming back to its mean: stationary

: nothing shrinks, shocks pile up:

ϕ = 1 the random walk of slide 6

: old values grow: the

∣ϕ∣ > 1 series explodes

φ = 0.5: comes back

φ = 1: random walk

φ = 1.05: explodes

t

( t h e   s a m e   s h o c k s ε t

i n   a l l   t h r e e )

// the same shocks  , i.i.d. vertical scale · simulated, seed 60231 ·  : the autoregressive coefficient ·

ϕ

N (0, 1)

ε  t

ϕ

T

, in all three panels ·   = 100 periods,   = 0.5, 1, 1.05 (illustrative) · each panel has its own

mean is zero

y

t−1

: last period’s value ·  : the shock · no intercept, so the

ε  t

### AR(1): the mean  
*[L4 · slide 17]*

take expectations of both sides; stationarity gives E(y

E(y  )t

) =

:

t−1

E(y  )t E(y  ) (1 − ϕ)

t

= α + ϕ E(y = α

) + E(ε ) = α + ϕ E(y  ) t

t

t−1

E(y  )t

=

α 1 − ϕ

≡ μ

the mean, not the intercept α

ϕ = 1 the formula breaks down at stationary): a first sign that

(and the series is no longer ϕ = 1

is special.

//  : the unconditional mean, the level the series keeps returning to

μ

### AR(1): variance and autocorrelation  
*[L4 · slide 18]*

the shock   is uncorrelated with

ε  t

y

t−1

, so the variances add:

Var(y  ) =t

2

ϕ Var(y

) +

t−1

σ ⇒2

Var(y  ) =t

σ2 1 − ϕ2

today’s shock plus what remains of older ones

for the covariance, demean first: ϕ

+y~ t−1

, so

ε  t

≡y~ t

y   −t

μ

satisfies

=y~ t

Cov(y  , y

t

) =

t−1

y~ E( t−1

y~ (ϕ t−1

+

ε  )) =t

ϕ Var(y  ) ⇒t

ρ(1) = ϕ

repeating the step   times gives

l

ρ(l) = ϕl

.

each lag multiplies by φ again

//

σ =2 Var(ε  )t

· the variance is positive and finite only if

∣ϕ∣ < 1

·  : the deviation from the mean

y~ t

μ

### AR(1): why old shocks linger  
*[L4 · slide 19]*

variance. substitute back: each past shock still ϕj counts, with weight  , and the shocks are uncorrelated, so their variances add:

y   − μ t

= ε   + ϕ ε t

t−1

2

+ ϕ ε

+ ⋯

t−2

Var(y  )t

= σ (1 + ϕ + ϕ + ⋯ ) =

σ2 1 − ϕ2

today’s shock gives  , and every older shock adds exceeds   (top). a little more: that is why

Var(y  )t

σ2

σ2

autocorrelation. the decay is geometric: one more period back multiplies the link by the same ρ(l) = ϕl again (bottom), so

φ = 0.5: it halves each period

ϕ

.

φ = 0.9

φ = 0.5

b a r s :

2 2 ;   l i n e :   t h e i r   r u n n i n g   t o t a l j ϕ  σ

s h o c k   f r o m j

p e r i o d s   a g o

ρ  l

( ) =

l ϕ

l a g   l

// top: the bars are the contributions σ /(1 − many periods ago the shock hit · slide 21 writes the sum for any intercept

: 5.26  for   = 0.9, 1.33  for   = 0.5 · bottom:

of the shock from   periods ago to

j ρ(l) = ϕl

ϕ )2

σ2

σ2

ϕ

ϕ

ϕ σ2j 2 ϕ

·   illustrative,   = 1 in the figure ·  : the mean ·

, the line their running total, which levels off at σ2

σ =2 Var(ε  )t

μ

j

Var(y  )t

·  : how

### AR(1): recursive substitution  
*[L4 · slide 20]*

substitute the equation into itself, again and again:

y  t = α + ϕ y

t−1

= α (1 + ϕ + ϕ ) + ε   + ϕ ε

t

+ ε   = α + ϕ (α + ϕ y t−2 2 + ϕ ε

2

t−1

t

t−2

+ ε

t−1 3 + ϕ y

t−3

) + ε t

= α

n−1

∑ j=0

j ϕ +

n−1

∑ j=0

j ϕ ε

t−j

n

+ ϕ y

t−n

when

∣ϕ∣ < 1 ϕ y

:

n

→

0

as

n → ∞

, and

t−n

∞ j

ϕ =

∑j=0

1/(1 − ϕ)

.

//  : how many times we substitute · the last term vanishes when

n

∣ϕ∣ < 1

and   is stationary

y  t

### AR(1): the moving-average form  
*[L4 · slide 21]*

for a stationary AR(1):

y   =t

α 1 − ϕ

+

∞

∑ j=0

j ϕ ε

t−j

a very useful result:   is a weighted sum of past white noise shocks, a moving average of infinite order, MA( )

∞

y  t

reading off the weight on each lagged shock tells us how much a shock from   periods ago still affects  :

ϕj

y  t

j

//

α/(1 − ϕ) = μ

: the mean ·  : the weight on the shock

ϕj

ε

t−j

from   periods ago

j

### AR(1): simulated paths  
*[L4 · slide 22]*

y   =t

ϕ y

+t−1

ε  , t

ϕ ∈

{0.9, 0.5, −0.5}

φ = 0.9

φ = 0.5

φ = -0.5

t

( t h e   s a m e   s h o c k s ε t

i n   a l l   t h r e e )

// the same shocks   in every panel, so only   differs ·

ϕ

ε  t

period · simulated, seed 60231

ϕ = 0.9

: long swings ·

ϕ = 0.5

: short ones ·

ϕ = −0.5

: the sign tends to flip each

### AR(1): how shocks die out  
*[L4 · slide 23]*

the effect of a shock   periods later is its weight in the moving-average form:

j

∂y t+j ∂ε  t

=

ϕj

0 < ϕ < 1 geometric decay

: shocks die away with

−1 < ϕ < 0 : they die away geometrically in magnitude, with alternating signs

r e s p o n s e   o f y + t

j

t o ε t

=  1

j : ϕ

φ = 0.9

φ = 0.5

φ = -0.5

p e r i o d s   a f t e r   t h e   s h o c k   j

// the same three values of   · a unit shock

ϕ

ε   =t

1

, all other shocks zero

### AR(p): the definition  
*[L4 · slide 24]*

Definition (AR(p)).

y   ∼t AR(p)

if

y   =t

ϕ  y

1 t−1

+

ϕ   +0 ε  t

ϕ  y

+

2 t−2 ⋯ + ϕ  y p t−p , y

E(ε   ∣t y

t−1

t−2

+

ε  t , … ) =

0

.

where   is white noise and

if it is stationary, the steps we used for the AR(1) give the mean E(y  ) =t

ϕ   −1 ⋯ − ϕ  )p

ϕ  /(1 −

0

stationarity now depends on all the   jointly, not on one coefficient. the companion form, below, gives the condition

ϕ  i

//  : the order, the number of lags ·  : the intercept ·  : the coefficient on lag

p

ϕ  i

ϕ  0

i

### AR(p): richer dynamics  
*[L4 · slide 25]*

, the model can capture non-monotonic dynamics

p = 2

even with and cycles longer than two periods. the AR(2) autocorrelations follow

ρ(l) = ϕ   ρ(l −

1

1) + ϕ   ρ(l − 2

2),

l ≥ 2,

ρ(1) =

ϕ  1 1 − ϕ  2

AR(1), φ = 0.9

AR(1), φ = 0.5

AR(1), φ = -0.5

AR(2), φ₁ = 1, φ₂ = -0.5: complex roots

a damped wave: no AR(1) makes this

l a g   l

l a g   l

15

20

// theoretical ACFs · the three AR(1)s:

ρ(l) = ϕl

· the AR(2) has complex roots, so its ACF is a damped wave

### IRFs: the definition  
*[L4 · slide 26]*

the graphs of the weights   are impulse-response functions.

ϕj

Definition (impulse-response function).  the IRF of   gives

y  t

ψ   ≡j

∂y t+j ∂ε  t

,

j =

0, 1, 2, …

the impact of a purely temporary unit shock on current and future values of  .

y

for an AR(1),

ψ   =j

ϕj

: the weights of the moving-average form

for a stationary AR( ) with finite  , the IRF eventually decays geometrically

p

p

p the IRF and the ACF of an AR( ) follow the same recursion in ϕ  , … , ϕ p

, so they decay and cycle at the same rates

1

//  : the response after   periods, with

ψ  j

j

ψ   =0

1

· purely temporary:   moves by one unit, every other shock stays at zero

ε  t

### forecasting: one step ahead  
*[L4 · slide 27]*

under squared error loss the best forecast is the conditional mean (lecture 03). for an AR( ), at date  :

p

t

y^t+1∣t E  (y ≡

t

t+1

) =

ϕ   +0

ϕ  y   +1 t

ϕ  y

2 t−1 ⋯ + ϕ  yp t−p+1

+

everything on the right is known at date  . the forecast error is the next shock:

t

y

−t+1

y^t+1∣t

=

ε

,

t+1

Var(ε

) =

t+1

σ2

the shock at t+1: unknown at date t

: the expectation given what is known at date  , here

t

E  (⋅)t // estimates

ϕ^i

y  , y t

t−1

, …

·

y^t+1∣t

: the forecast of

y

t+1

made at   · in practice we plug in the

t

### forecasting: h steps by iteration  
*[L4 · slide 28]*

two steps ahead, t+1 forecast, and so on.

y

is not known yet: replace it by its

unknown yet: use earlier forecasts

known: data up to date t

y^t+h∣t

=

ϕ   +0

ϕ

1 y^t+h−1∣t ⋯ + ϕ +

p y^t+h−p∣t

,

y^t+j∣t

= y

t+j

for j ≤

0

for an AR(1) with of the gap to the mean (with oscillates):

0 < ϕ < 1

, each step closes a fraction

1 − ϕ

ϕ < 0

the forecast overshoots and

y^t+h∣t

=

μ + ϕ (y   −h

t

μ) → μ as h → ∞

the forecast error collects the shocks still to come:

Var(y

−t+h

y^t+h∣t

) =

2

σ

h−1

∑ j=0

2 ψ   → j

Var(y  )t

//  : the horizon ·  : the IRF · far ahead, the forecast is the unconditional mean and its error variance the unconditional variance

ψ  j

h

### companion form: an AR(p) as a VAR(1)  
*[L4 · slide 29]*

p

any AR( ) can be stacked into a first-order vector autoregression,

a + F Y

Y   =t

+t−1

e  t

:

=

y  t y t−1

⋮

y

t−p+1

Y  t

ϕ  1 1 0

⋮ 0

ϕ  2 0 1

0

+

ϕ  0 0

⋮ 0

a

ϕ

p−1 0 0

1

ϕ  p 0 0

⋮ 0

⋯ ⋯ ⋯

⋱ ⋯

F

+

y y

t−1

t−2

⋮

y

t−p

Y

t−1

εt 0

⋮ 0

e  t

// y =t−1

Y  t a e  t

,  ,  : y

t−1

, and so on · Hamilton (1994), section 1.2

p × 1

vectors ·  : the

F

p × p

companion matrix, and this is the companion form · row 1 is the AR( ); the other rows only say

p

### companion form: the AR(2) case  
*[L4 · slide 30]*

y  t y t−1]

=

ϕ  0 0 ]

+

ϕ  1 1

[

[

[

ϕ  2 0 ] [

y y

t−1 t−2]

+

ε  t 0 ] [

row 1:

y   =t

ϕ   +0

ϕ  y

1 t−1

+

ϕ  y

2 t−2

+

ε  t

, the AR(2)

row 2:

y

=t−1

y

t−1

, an identity that carries the lag forward

why bother? companion forms are handy for forecasting and for IRFs, because many nice properties of AR(1) models carry over F i to VAR(1) models: the powers   play the role of  .

ϕi

### companion form: IRFs from powers of the matrix  
*[L4 · slide 31]*

substitute recursively, as for the AR(1):

Y   =t

n

∑ i=0

i

F (a +

e  ) +t−i

F

n+1

Y

t−n−1

Y  t

to

e is  , so the IRF of   is the response of t−i F i the top-left element of F →n

stationarity needs eigenvalue of   lies inside the unit circle:

∣λ∣ < 1

F

0

y

, which holds if and only if every

F i

ψ   =i

i [F ]

,

1,1

this is the AR( ) version of

p

∣ϕ∣ < 1

; for

p = 1 F = ϕ ,

//  : how many times we substitute ·  : an eigenvalue of  , possibly complex ·

n

F

λ

[⋅]

: row 1, column 1

1,1

### forecasting: the companion form  
*[L4 · slide 32]*

the same recursion gives every horizon in one formula:

E  (Y t

t+h

) =

(I + F + F +2 ⋯ + F

h−1

) a +

h F Y t

its first element is

y^t+h∣t

: the same number as the iteration

h → ∞ F →h ,

as first element is the mean

and the forecast tends to ϕ   −1 ⋯ − ϕ  )p ϕ  /(1 −

0

0

(I − F ) a−1

, whose

//  : the

I

p × p

identity matrix ·

E  (Y t

t+h

)

: the forecasts of

y

t+h

, … , y

t+h−p+1

made at

t

### forecasting: Apple’s realized volatility  
*[L4 · slide 33]*

y^t+h∣t

=

+μ^

ϕ^h

(y   − t

μ^

),

band:

y^t+h∣t

±

2

σ^

h−1 ψ^ 2 j

∑j=0

±2 s.e.

realized vol

AR(1) forecast

from 2025-04

mean 7.46%

AAPL monthly realized volatility (%)

gap to the mean shrinks by this factor

forecast climbs fast to the dashed mean

// AR(1) on AAPL monthly realized volatility, 2012-02 to 2026-09 (T = 176), p chosen by BIC from 1 to 12 ·   = 4.71%,   = 0.368 (s.e.

ϕ^0

ϕ^1

σ^

0.070),   = 3.14% · last value 2026-09: 6.79% · forecasts h = 1: 7.21%, h = 2: 7.37%, h = 3: 7.42%, h = 6: 7.46%, h = 12: 7.46%, h = 24: 7.46% · unconditional mean

= 7.46% · gray: the same coefficients iterated from 2025-04 (21.85%), h = 1: 12.76%, h = 2: 9.41%,

∑j≥1 ϕ^j h = 3: 8.18% · band: ±2 forecast s.e.,

/(1 −

ϕ^0

)

σ^

ψ^ 2 0

ψ^ 2 + ⋯ + h−1

(coefficients treated as known, constant conditional variance, normal approximation)


## VAR models

### VAR(p): the definition  
*[L4 · slide 34]*

y  t Definition (VAR(p)).  a vector   of   series follows a vector autoregression of order   if

N

p

y   =t Φ   +0

p

∑ j=1

Φ   y j

t−j

+

e  , t

E(e   ∣

t y

, y

t−2

t−1

, … ) =

0

e  t

where   is a vector white noise with covariance matrix ′ Ω ≡ E(e  e  ) t

.

t

equation 1, variable N, lag j

y   =t

y  1,t

⋮

y

N ,t

, Φ   =

0

ϕ  1,0

⋮

ϕ

N ,0

, Φ   =

j

ϕ

11,j

⋮

ϕ

N 1,j

⋯

⋱ ⋯

ϕ

1N ,j

⋮

ϕ

N N ,j

,

e   = t

e  1,t

⋮

e

N ,t

: the effect of variable   at lag   on variable   ·  : an

Ω

k

j

i

ϕ

ik,j

// but not over time

N × N

matrix; the shocks may be correlated with each other at the same date,

### VAR(p): one equation at a time  
*[L4 · slide 35]*

equation   of the VAR is an ordinary regression on lags of every variable:

i

y   =i,t

ϕ   +i,0

p

N

∑ j=1

∑ k=1

ϕ

ik,j

y

k,t−j

+

e i,t

every equation has the same regressors: a constant and   lags of all   variables

N

p

an AR( ) is the special case

p

N = 1

question: do the lags of variable   help forecast variable  ? that is the question of Granger causality.

k

i

//

y i,t

i : variable   at date   ·

t

e i,t

: its shock

### VAR example: returns and dividends  
*[L4 · slide 36]*

a natural first try is a VAR in asset prices   and cash flows D  t . but both trend upward, so a VAR in levels breaks our stationarity assumption (lecture 06). a stationary version:

P  t

r  t d   − p t t Δd  t

=

Φ   +0 Φ 1

d

it may be that

r t−1 − p t−1

t−1 Δd

t−1

+

e  r,t e dp,t e  d,t

past dividend yields help predict future returns: ϕ

r dp 

= 0

row r, column d − p of Φ₁

past returns or yields help predict dividend growth: ϕ

=d dp  0

ϕ   = 0 d r 

or

d means Δd, dp means d − p

or both, or neither

// lower case: logs ·  : the log return ·

r  t

d   −t

element of   in the equation for  , on variable   · we treat

Φ  1

i

p  t

: the log dividend-price ratio (the dividend yield) ·

Δd  t as stationary here; lecture 06 tests this, and the answer is less clean

: log dividend growth ·

: the

d   −t

ϕ  ik

p  t

k

than we’d like · another example: HMPY table 4.1

### VAR example: the data  
*[L4 · slide 37]*

r   =t

ln

P   + D t t P t−1

,

d   − t

p   =t

ln

D  t P  t

,

Δd   = t

ln

D  t D t−1

r t :   r e a l   l o g   r e t u r n   w i t h   d i v i d e n d s

−  :   l o g   d i v i d e n d - p r i c e   r a t i o d t

p t

Δ d t :   r e a l   l o g   d i v i d e n d   g r o w t h

year (S&P composite, Shiller data, 1872 to 2025)

d − p: slow and persistent

// annual, S&P composite, Shiller’s data, in real terms ·  : the December average of the S&P composite in year   ·  : the dividends paid

t

D  t

P  t

during year

t

### Granger causality: the definition  
*[L4 · slide 38]*

Definition (Granger causality).    Granger-causes   if past values of   improve our one-step forecasts of  , given the past values of   (and of the other variables in the model).

y

y

z

y

z

in a VAR,   does not Granger-cause   if and only if every coefficient on lagged   in the equation for   is zero:

y

z

y

z

ϕ

=yz,1

ϕ

=yz,2 ⋯ = ϕ

=yz,p

0

example: if some returns. if some dividend growth.

ϕ ϕ

r dp,j  0 = =d r,j  0

, the dividend yield Granger-causes , returns Granger-cause

// only past values count: the current   is not used to forecast   ·

y  t

z  t

ϕ

yz,j

: the coefficient on

z

t−j

in the equation for

y  t

### Granger causality: the intuition  
*[L4 · slide 39]*

does the past of   help forecast  , once we use the past of  ? compare two regressions:

y

y

z

restricted: y  t unrestricted: y  t

= c + = c +

p ∑j=1 p ∑j=1

ϕ

ϕ

y

y

yy,j

yy,j

+ u t

t−j

the only difference: the lags of z

t−j ∑j=1

+

p

ϕ

yz,j

z

t−j

+ e t

if the past of   carries news about  , the residuals shrink: SSR  U

falls well below

SSR  R

y

z

but any extra regressor, even pure noise, lowers the SSR a little: does it fall by more than noise would?

forecast

y

add lags of

z R2

without

z R2

with

z

SSR falls by

Δd

r

r

d − p

big fall: past returns carry news

small fall, close to pure noise

// two equations of our VAR(1), annual, T = 153 · SSR falls by: (SSR   −R

SSR  )/SSR R

U

// y

t−j

SSR  R and

, z

t−j

SSR  U

: the sums of squared residuals of the two regressions ·  : the constant ·  ,  : the errors ·

u  t

e  t

c

ϕ

yy,j

,

ϕ

yz,j

: the coefficients on

· with a third variable, as in our VAR, both regressions keep its lags: only the lags of   are dropped

z

### Granger causality: the test  
*[L4 · slide 40]*

H   :0 ϕ

test equation for  . under

=yz,1 ⋯ = ϕ

y

=yz,p

0 jointly, with an   test in the H  0 F ,   is approximately

F (p, T − k)

:

F

F =

R

(SSR   − SSR  )/p SSR  /(T − k)

U

U

the fall in SSR, per lag of z dropped

the noise left, per degree of freedom

in our data,

Δd

on the lags of  :

r

F =

(1.816 − 1.443)/1 1.443/149

=

38.51

a joint test, not   separate   tests: the lags of   are often correlated with each other, so each   can be small while together they matter

t

p

z

t

with

p = 1 F (1, T − k)

,

is the square of the   statistic

t

T //  : the observations used · 2 χ (p)

, the Wald test · statsmodels’ test_causality reports

k = 1 + N p

: the coefficients per equation · in large samples   times the

p

F (p, T − k)

statistic is approximately

F (p, N (T − k))

: same statistic, slightly different p-value

### VAR models  
*[L4 · slide 41]*

Granger causality: in our VAR.

H   :0 ϕ

=yz,1 ⋯ = ϕ

=yz,p

0

(row y, column z)

caused ↓ / causing →

r

d − p

Δd

r

d − p

Δd

large p-values: no evidence

1.50 (p = 0.222)

2.49 (p = 0.117)

7.21 (p = 0.008)

4.66 (p = 0.032)

largest F in the table

38.51 (p < 0.001)

5.72 (p = 0.018)

// Granger F tests from the VAR(1), annual, T = 153: entry (row  , column  ) tests p = 2 (the lag all three criteria choose) the same pairs are significant at 5% · statsmodels test_causality reports F(1, N(T−k)) = F(1, 447): same statistic, slightly different p-value

: the lags of   do not help forecast  , F(1, 149) · at

z

H  0

y

y

z

returns: in this sample, neither the yield nor dividend growth helps forecast them one year ahead

dividend growth: past returns forecast it strongly, and so does the yield

// VAR(1), as in the standard Campbell–Shiller exercise; the table note gives the VAR(2) check · an applied example: Sanford and Yang (2022)

### Granger causality: not true causality  
*[L4 · slide 42]*

Granger causality does not, by itself, establish true causality.

the intuition: if   changes today and   reacts in the future, then the change in   caused

y

z

y

z

that intuition is wrong! it is known as the post hoc fallacy: post hoc, ergo propter hoc, “after this, therefore because of this”

Granger causality is about forecast content, not structure.

### Granger causality: hospitals and deaths  
*[L4 · slide 43]*

example: with an infectious disease, we see clear lead-lag patterns.

1.

first, the number of detected cases rises

2.

then, the number of hospitalisations rises

3.

then, the number of deaths rises

so the number of hospitalisations helps predict future deaths: it Granger-causes deaths.

that does not mean that sending people to hospital causes their death

similarly, detecting more cases will not cause more deaths

exercise: give two more examples where   Granger-causes  , but does not cause  .

y

y

z

### Granger causality: prices and dividends  
*[L4 · slide 44]*

a finance version of the same trap:

suppose prices and later dividends respond to the same earnings news: the price at once, the dividend later, with no feedback from prices to dividends

then lagged returns help forecast dividend growth. in our VAR they do:   Granger-causes with that story

), which is compatible

table

Δd

(

r

yet in that story raising the price alone would not change dividends. the test alone does not establish a causal effect of prices

a Granger test answers “does   help forecast  ?”, never “what happens to   if we change  ?”

y

z

y

z

### Granger causality: more than two variables  
*[L4 · slide 45]*

testing for Granger causality with trickier.

N > 2

variables is

example: in a VAR for still help forecast  :

x

(x, y, z)

, suppose every

ϕ

=xz,j

0

.   can

z

z

Granger-causes  , and   Granger-causes

y

y

x

z

so   can improve forecasts of   two or more periods ahead, through its effect on

y

x

N > 2

fact: with forecasts. we also have to check the indirect paths by which x could help forecast   at longer horizons.

test is about one-step-ahead

, the

F (p, T − k)

z

### estimation: OLS, one equation at a time  
*[L4 · slide 46]*

fact: we estimate VARs by OLS, one equation at a time. equation   is a regression on the same vector  :

x  t

i

y   =i,t

′

x  β   +t i

e  , i,t

x   = t

(1, y

′ t−1

, … , y

′ t−p

′

)

in our VAR: regress   on a constant and the lags of all three variables, then

r  t p  t on the same regressors, then

d   −t

Δd  t

every equation has the same regressors, so OLS one equation at a time is as efficient as estimating the system jointly

each equation is an OLS regression, so we test restrictions on any one equation with the usual   tests, and for   restrictions

F (q, T − k)

tests

q

t

//  : the

β  i

k = 1 + N p

coefficients of equation  ;   is row   of

i

′ i β  i

[Φ  , Φ  , … , Φ  ] p

0

1

·  : the observations used

T

### estimation: biased, but consistent  
*[L4 · slide 47]*

“OLS is BLUE” needs lagged  ’s break this:   is a regressor at contains  .

y  t

e  t

y

E(e   ∣t all the regressors, past and future) = 0

t + 1

, and it

.

in finite samples, OLS is biased. for an AR(1):

E(  ) −ϕ^

ϕ ≈ −

1 + 3ϕ T

in large samples, under stationarity, the usual regularity conditions, OLS is consistent and asymptotically normal; the usual standard errors also assume a constant conditional covariance of

and

, … ) =

E(e   ∣t y

, y

t−1

t−2

e  t

0

the bias matters most for persistent series with few observations, like annual d   −t

p  t

// BLUE: best linear unbiased estimator (lecture 03) · the bias formula: Kendall (1954), AR(1) with an estimated intercept

### estimation: counting parameters  
*[L4 · slide 48]*

fact: each equation has so a VAR has

N (1 + N p) = N + pN 2

1 + N p

coefficients,

N

p N + pN 2

coefficients to estimate, plus the distinct elements of  .

Ω

N (N + 1)/2

unless   is small, things can quickly become difficult:

N

getting precise estimates of the   requires a large

Φ  j

T

imprecise estimates lead to wide confidence intervals and bad forecasts. shrinkage (lecture 03) is one answer

### lag length: three approaches  
*[L4 · slide 49]*

problem: how should we choose the number of lags   in an AR( ) or VAR( )?

p

p

p

1.

general to specific: start with many lags and test down

2.

specific to general: start with one lag and add lags until the residuals look like white noise

3.

information criteria: trade off overall fit against the number of estimated parameters

the different methods may give very different results.

### lag length: testing down or up  
*[L4 · slide 50]*

general to specific

1.

start with a large

p

specific to general

1.

start with

p = 1

2.

test against

H  0 Φ   =p : H  A Φ   =p  0 :

(order at most (order  )

p

0

p − 1

)

2.

3.

if we cannot reject and repeat

H  0

, reduce   by one

p

4.

stop at the first rejection

3.

this may select larger values of  .

p

e^t

test the residuals   for autocorrelation (Ljung–Box with degrees of freedom; for a VAR, its multivariate version, Tsay 8.1.4)

m − p

H  0

: no autocorrelation is rejected,

if increase   by one and repeat

p

4.

stop as soon as

H  0

is not rejected

this may select smaller values of  .

p

### lag length: information criteria  
*[L4 · slide 51]*

p = 1, … , p estimate the model for p each  , and choose the   that minimizes it:

max

p

, compute a criterion for

AIC(p)

= ln∣

Ω^ p

∣ + 2 ⋅

pN 2 T

BIC(p)

= ln∣

Ω^ p

∣ + ln T ⋅

pN 2 T

slope coefficients per observation

HQIC(p)

= ln∣

Ω^ p

∣ + 2 ln ln T ⋅

pN 2 T

different criteria use different trade-offs. for 2 ln ln T < ln T in between

, so BIC picks the fewest lags, AIC the most, HQIC

T ≥ 16

:

2 <

// AIC: Akaike · BIC: Bayes, also called the Schwarz criterion (SIC, as in HMPY) · HQIC: Hannan–Quinn · covariance matrix of the VAR( ); for an AR,

and it is   · use the same   for every   · software reports these on a different scale

N = 1

T

p

p

∣Ω^ p

∣

: the determinant of the residual

2 σ^p

(totals, with constants); the minimizing   is the same

p

### lag length: realized volatility  
*[L4 · slide 52]*

p

AIC

HQIC

BIC

// AR on AAPL monthly realized vol, T = 164, N = 1 ·

ln ∣

∣ +Ω^

c   pN /T T

2

,   = 2 (AIC),

c  T

ln T

(BIC),

2 ln ln T

(HQIC); every   fitted with a constant

p

on the same  ; minimum in bold

T

the three criteria agree: one lag.

### lag length: log realized volatility  
*[L4 · slide 53]*

p

BIC and HQIC: fewer lags

AIC’s minimum: more lags

AIC

BIC

HQIC

// AR on log realized vol, T = 164, N = 1 ·

ln ∣

∣ +Ω^

c   pN /T T

2

,   = 2 (AIC),

c  T

ln T

(BIC),

2 ln ln T

(HQIC); every   fitted with a constant on the

p

same  ; minimum in bold

T

same data in logs: AIC keeps more lags than BIC and HQIC.

### lag length: fit versus penalty  
*[L4 · slide 54]*

an extra lag lowers criterion picks the   where the gain beats the cost most.

a little and costs

. each

ln p

c  /TT

2 σ^p

the gain beats AIC’s price, not the others

ln T keeps rising with T; 2 stays flat

s i n c e p

=   1 :   f i t   g a i n   ( b l a c k )   a n d   p e n a l t y   ( l i n e s )

p r i c e   p e r   p a r a m e t e r   c T

BIC: ln T

AIC: picks p = 3

BIC: picks p = 1

HQIC: picks p = 1

fit gain

HQIC: 2 ln ln T

AIC: 2

l a g s   p

1 0 1

1 0 2 s a m p l e   s i z e T

1 0 3 ( l o g   s c a l e ) ,   o u r s :   1 6 4

1 0 4

AIC

, price  : aims at forecasting; may keep a lag too many

2

BIC

, price

ln T

: the strictest; consistent, true   as

p

T → ∞

HQIC

, price

2 ln ln T

: in between; still consistent

// AR on log realized vol, T = 164, p = 1 to 12 · black:

2 ln −σ^1

ln

2 σ^p

· lines:

c   (p −T

1)/T

, so

IC(p) − IC(1)

is the line minus the black curve ·

chosen: AIC p = 3, BIC p = 1, HQIC p = 1 · right, log scale; at T = 164:   = AIC 2.00, HQIC 3.26, BIC 5.10

c  T

### lag length: the returns VAR  
*[L4 · slide 55]*

p

all three criteria agree

AIC

BIC

HQIC

// VAR in ( , the same  ; minimum in bold

d − p Δd ,

T

r

), annual, T = 148, N = 3 ·

ln ∣

∣ +Ω^

c   pN /T T

2

,   = 2 (AIC),

c  T

ln T

(BIC),

2 ln ln T

(HQIC); every   fitted with a constant on

p

// AR on realized vol: all three choose p = 1 · annual VAR: all three choose p = 2 · the criteria agree on both models · for comparison, AR on log realized vol: AIC p = 3, BIC p = 1, HQIC p = 1

### companion form: a VAR(p) as a VAR(1)  
*[L4 · slide 56]*

the companion form that we saw for AR( ) models turns any VAR( p +t−1

) into a VAR(1),

a + F Y

Y   =t

ϵ  t

:

p

Y   =t

y  t y t−1

⋮

y

t−p+1

, a =

Φ  0 0

⋮ 0

, F =

Φ  1 I  N

⋮ 0

Φ  2 0

⋱ ⋯

⋯ ⋯

⋱ I  N

Φ  p 0

⋮ 0

,

ϵ   = t

e  t 0

⋮ 0

Y  t a ϵ  t N p × 1

,  ,  :

// unit circle

vectors ·  : an

F

N p × N p

matrix ·  : the

I  N

N × N

identity · stationary if every eigenvalue of   lies inside the

F

### forecasting: h steps with a VAR  
*[L4 · slide 57]*

the companion form lets us forecast   periods ahead with the same formula as for an AR, with bold symbols:

h

E  (Y t

t+h

) =

(I + F + ⋯ + F

h−1

) a +

h F Y t

known today: last p values of each variable

the first   elements are the forecasts variables

N

y^t+h∣t

of all

N

each variable’s forecast uses the past of every variable: this is where Granger causality pays off

next lecture: how to evaluate these forecasts

//  : the

I

N p × N p

identity ·

y^t+h∣t

: the forecast of

y

t+h

made at

t

### IRFs: reduced-form shocks  
*[L4 · slide 58]*

things are not as straightforward when it comes to IRFs. for Ψ  i an AR, F i

. for a VAR,   is the top-left

N × N

block of

ψ   =i

i [F ]

1,1

:

[Ψ  ]

=i kj

∂y k,t+i ∂e  j,t

k: the responding variable, i periods later

j: the shocked variable, at date t

the response of a vector of variables to a vector of shocks: one IRF for each variable and each shock,

IRFs in all

N 2

each IRF takes into account every variable’s dynamics, and how they feed into each other

′ Ω = E(e  e  ) t

problem: t comes with shocks to the other an experiment the data identify.

is not diagonal. a shock to e  k,t

e  j

, so “move   alone” is not

e  j,t

usually

// the   are called reduced-form shocks ·

e  t

Ψ   =0

I  N

k

·  : the responding variable ·  : the shocked one

j

### IRFs: structural shocks  
*[L4 · slide 59]*

think of the reduced-form shocks as linear combinations of structural shocks  , which we assume uncorrelated with one another, with unit variances:

u  t

e   =t C u  , t

E(u  u  ) = t

′ t

I   ⇒N

Ω = C C ′

there are many ways to define and identify structural shocks. all of them choose an

matrix   with

CC =′ Ω

N × N

C

Ω gives N (N − 1)/2 identification

N (N + 1)/2 equations and   has extra assumptions. that choice is the

C

N 2

unknowns: we need

the response to structural shock  ,   periods later, is column j of

Ψ  Ci

j

i

//  : an invertible

C

N × N

matrix · unit variances: each

u  j,t

is measured in standard deviations · equivalently

Hamilton (1994), 11.4 to 11.6

−1

C Ω(C ) =

′ −1

I  N

· Tsay 8.2.1;

### IRFs: the Cholesky decomposition  
*[L4 · slide 60]*

the oldest and simplest approach uses the decomposition

of  .

Ω

Cholesky

Definition (Cholesky decomposition).  for a positive definite Ω positive diagonal such that

, there is a unique lower-triangular matrix   with a

P

Ω = P P ′

set

C = P

. the orthogonalised IRF

∂y t+i Ψ   Pi = ′ ∂u  t

gives the impact on each element of deviation structural shock,   periods later.

i

y t+i

of a one-standard-

### IRFs: the ordering is an assumption  
*[L4 · slide 61]*

with

N = 3

,

e   =t

P u  t

reads

e  1,t e  2,t e  3,t

=

p  11 p  21 p  31

0 p  22 p  32

0 0 p  33

u  1,t u  2,t u  3,t

three zeros: the three assumptions

on impact, variable 1 moves only with  ; variable 3 moves with all three shocks

u  1

the variable listed first absorbs the effects of all the shocks correlated with it: the common part of   and   is credited to

e  2

e  1

u  1

so the results depend on the order in which we list the variables. the order is the identification assumption: within the period, earlier variables do not respond to later ones

the order does not matter only when   is (close to) diagonal

Ω

//

p  kj

: the elements of   · on impact:

P

i = 0

, where

Ψ  P =0

P

· the three zeros are the

N (N − 1)/2 = 3

assumptions

### IRFs: our VAR, first ordering  
*[L4 · slide 62]*

∂y t+i Ψ   P , ′ ∂u  t

=

i

order: r  , d   −

t

t

Cholesky order: r → d−p → Δd (one-s.d. shocks, ±2 s.e.)

r shock → r

r shock → d−p

r shock → Δd

d−p shock → r

d−p shock → d−p

d−p shock → Δd

p  , Δd t t

Δd shock → r

Δd shock → d−p

Δd shock → Δd

this row, left panel: r shock lowers d − p

Δd last: own shock close to zero

years after the shock

years after the shock

years after the shock

// orthogonalised impulse responses from the annual VAR(1), one-standard-deviation shocks, ±2 asymptotic s.e. · order 1:   →

r

d − p

→

order 2:

Δd

→

d − p

r

→   · a variable earlier in the order may move every later one on impact, never the reverse · the last variable,

, has

an own shock close to zero: given this year’s other two values and last year’s

d − p

, the return identity (slide 64) pins it down

·

Δd Δd  t

### IRFs: our VAR, second ordering  
*[L4 · slide 63]*

∂y t+i Ψ   P , ′ ∂u  t

=

i

order: Δd  , d   −

t

t

Cholesky order: Δd → d−p → r (one-s.d. shocks, ±2 s.e.)

r shock → r

r shock → d−p

r shock → Δd

d−p shock → r

d−p shock → d−p

d−p shock → Δd

p , r t t

Δd shock → r

Δd shock → d−p

Δd shock → Δd

d − p shock now lowers r on impact

years after the shock

years after the shock

years after the shock

// same VAR and scales as the first ordering: compare the impact responses at year 0 · whichever variable is ordered last has an own shock

close to zero (

Δd  t

in the first ordering,   here): given this year’s other two values and last year’s

r  t

d − p

, the return identity pins it down


## Campbell–Shiller

### present value: the return identity  
*[L4 · slide 64]*

start with the identity

R   ≡t+1

t+1

P   + D t+1 P  t

⇒

P   =t

t+1

P   + D t+1 R t+1

substitute for

P t+1

, then for

P   =t

n

∑ k=1

D t+k R

t,t+k

+

P t+n R

t,t+n

P t+2

, and so on,   times:

n

P  t

//  : the price · many times we substituted

D t+1

: the dividend paid in period

t + 1

·

R t+1

: the gross return ·

R

t,t+k

≡

k ∏j=1

R t+j

: the compounded  -period return ·  : how

n

k

### present value: what the identity says  
*[L4 · slide 65]*

the current price   of an asset can always be expressed as the present value of its future cash flows only that

, provided

D t+k

P  t

1.

we use its future rates of return

R

t,t+k

as discount rates

2.

P  /R t+k

the limit of R slowly than “transversality” condition

t,t+k

t,t+k

is zero, so eventually

P t+k

grows more

. this is sometimes called a “no bubble” or a

P   =t

∞

∑ k=1

D t+k R

t,t+k

no model and no expectations yet: so far this is accounting.

### Campbell–Shiller  
*[L4 · slide 66]*

present value: in logs.

in logs, with a first-order Taylor approximation, the identity becomes linear:

p   −t

d   =t

k 1 − ρ

+

∞

∑ j=0

j

ρ (Δd

t+1+j

−

r

t+1+j

)

still an identity, up to a close approximation: it holds in every sample path

a high price-dividend ratio today must be followed by high dividend growth, or by low returns, or both

ln P  t

·

p   =t // in A.16

d   =t

ln D  t

·

r

=t+1

ln R t+1

·

ρ = 1/(1 + e

d−p

)

, just below one, with

d − p

the mean log dividend-price ratio ·  : a constant, given

k

a discount factor, not an autocorrelation

### Campbell–Shiller  
*[L4 · slide 67]*

Campbell–Shiller: take expectations.

the identity holds ex post, so it also holds in expectation:

p   −t

d   =t

k 1 − ρ

+

∞

∑ j=0

j

ρ E  (Δd t

t+1+j

−

r

t+1+j

)

if

P /D

is high, it must be because of some combination of

higher expected dividend growth (as in a simple Gordon model of stock prices), or

lower expected returns (for example because the risk-free rate is expected to fall)

this split of price movements into expected cash flows and expected discount rates is the Campbell–Shiller decomposition.

//  : the expectation at date   · the no-bubble condition rules out a third reason

E  t

t

### Campbell–Shiller: a variance decomposition  
*[L4 · slide 68]*

multiply the identity by drops out), take expectations and divide by

d   −t

p  t

(demeaned, so the constant

− Var(d   −t

p  )t

:

1 =

j ρ r Cov (d   − p  , t ∑j t Var(d   − p  ) t t

t+1+j

)

−

Cov (d   − p , t

j ρ Δd

t+1+j

)

t ∑j Var(d   − p  ) t t

return share

dividend-growth share

the dividend yield varies only because it forecasts returns or dividend growth: the two shares add up to one

the sums run to infinity and are never observed. we need forecasts of them, which a VAR provides

//

∑j

:   from 0 to   · since

∞

j

d   −t

p  t

is known at  , the covariance with the realized sum equals the covariance with its forecast   · return

t

E  t

share: the slope of the discounted return sum on

d   −t

p  t

; dividend-growth share: minus the slope for dividend growth

### Campbell–Shiller: VARs and present values  
*[L4 · slide 69]*

this is exactly the kind of problem that we can model with VARs.

the identity is linear in  ,

r

d − p

and

Δd

a VAR(1) in t decomposition needs:

z   =t

(r  , d   −

t

p  , Δd  ) t t

′

makes the forecasts the

E t

∞

∑ j=0

jz~

ρ

t+1+j A (I − ρA)

=

−1 z~

t

one matrix A covers every horizon

the VAR allows very general lead-lag relationships between the three variables (prices can Granger-cause dividends, for example)

//  :   minus its mean ·

z  t

z~ t

A = Φ  1

, the slope matrix of the VAR(1) · from

tz~ E

t+1+j A =

j+1z~

t

### Campbell–Shiller: our VAR(1)  
*[L4 · slide 70]*

z   =t Φ   +0 Φ   z

1

t−1

+

e  , t

z   = t

(r  , d   −

t

t

p  , Δd  ) t t

′

equation

constant

r

t−1

(d − p)

t−1

Δd

t−1

r  t

(d − p)  t

Δd  t

0.189 (0.099)

0.044 (0.084)

0.037 (0.030)

-0.191 (0.121)

-0.188 (0.113)

0.257 (0.096)

0.952 (0.035)

0.300 (0.139)

-0.142 (0.057)

0.297 (0.048)

-0.042 (0.017)

0.092 (0.069)

// VAR(1) by OLS, equation by equation, annual 1872 to 2025 (T = 153 after the lag) · coefficient (s.e.)

R2

is very persistent: its own lag has a coefficient close

p  t

d   −t to one

shocks to d − p fade slowly

R2 the return equation has a low  : one year ahead, returns are hard to forecast

small slope on d − p, low R²

// each row is one OLS regression · VAR(1), as in the standard Campbell–Shiller exercise (Cochrane); the criteria choose

p = 2

, and the

decomposition table reports the VAR(2) check

### Campbell–Shiller: the decomposition in our data  
*[L4 · slide 71]*

1 = return share + dividend-growth share

share of

var(d   −t

p  )t

expected returns: j ρ E  r p  , t ∑j≥0

t t+1+j

Cov(d   −t p  )t

t

)/ Var(d   −

expected dividend growth: p  )t p  , t ∑j≥0

)/ Var(d   −

ρ E  Δd t

t+1+j

j

t

− Cov(d   −t

VAR(1)

returns: the larger share

54.4%

dividend growth: a sizeable share

40.8%

residual (log-linearization remainder)

+4.9%

// annual 1872 to 2025 · all three criteria choose): returns 60%, dividend growth 29%, residual +12%

= 0.963 ·

t+1+j A(I − ρA)

ρ = 1/(1 + e

t ∑j≥0

=

E

ρ

)

t

d−p

−1z~

jz~

· persistence of

d − p

in the VAR 0.952 · from the VAR(2) (the lag

2 lags: returns still the larger share

// residual row: the VAR-implied contribution of the log-linearization remainder, amplified by the long sum · forecasts from

A(I − ρA)

−1z~

t

pt

d   −t

returns take the larger share, dividend growth a sizeable one. yet persistent that a small one-year effect adds up over the long sum.

barely forecasts next year’s return: it is so

### Campbell–Shiller: the main finding  
*[L4 · slide 72]*

the literature usually finds that

1. Δd

movements are not very forecastable, so the expected

changes are small

2.

most of the changes in changes in returns

P /D

appear to be due to expected

the long-horizon predictability of stock (and other asset) returns was originally very surprising. Robert Shiller shared the 2013 Nobel Prize in Economics with Eugene Fama and Lars Peter Hansen, in part for their empirical analysis of asset prices.

in our sample: dividend growth is more forecastable than R2 usual (the Granger table, the   of its equation) and takes a sizeable share of the decomposition.

d   −t caveat: with a persistent matters; the shares depend on the sample and lag length.

and short samples, OLS bias

p  t

### further reading: optional  
*[L4 · slide 73]*

Hamilton (1994), Time Series Analysis (more mathematical, but a classic)

chapters 1 and 2 for lag operators

chapter 3 for AR (and MA) models

chapter 11 for VARs

the Campbell–Shiller decomposition: chapter 5 of John Campbell (2017), Financial Decisions and Markets: A Course in Asset Pricing

Robert Shiller’s 2013 Nobel Prize lecture

watch it

(scroll to the bottom)

read it

read his slides

Diebold–Mariano test and forecast encompassing. unit roots come in lecture 06


## Appendix (technical details)

### A.1 stationarity: strict and weak  
*[L4 · A.1]*

Definition (strict stationarity).  the joint distribution of (x  , x t

is the same for every date   and every length  .

, … , x

k

)

t

t+k

t+1

Definition (weak, or covariance, stationarity).  only the first two moments are constant:

E(x  ) =t

μ,

Cov(x  , x  ) = t

t−l

γ(l) for every t

strict stationarity with a finite variance implies weak stationarity, not the reverse; for a Gaussian series the two coincide

this lecture needs only weak stationarity: means, variances and autocovariances

//

γ(l)

: the autocovariance at lag   ·

l

γ(0)

is the variance, and

ρ(l) = γ(l)/γ(0)

### A.2 white noise: i.i.d. and martingale differences  
*[L4 · A.2]*

three degrees of “unpredictable”, from the strongest to the weakest (all with mean zero and a finite variance):

ε   i.i.d. ⇒ t

E(ε   ∣t ε

t−1

, ε

t−2

, … ) =

0 ⇒ ρ(l) = 0 for all l = 0

i.i.d.: nothing about the past helps predict anything about ε  t

martingale difference: the past does not help predict the σ  z level of  , but it may predict its variance, as in t t

ε   =t

ε  t

white noise: the past does not help predict the level linearly

the AR and VAR definitions ask for white noise and past) = 0

: a martingale difference with a constant variance

E(ε   ∣t

### A.3 Ljung–Box: residuals and m − p  
*[L4 · A.3]*

the residuals   of an AR( ) are not the true shocks: OLS chooses

to make them uncorrelated with

, … , y

, … ,

y

ϕ^1

t−1

t−p

ε^t ϕ^p

p

.

Q(m) = T (T + 2)

m

∑ l=1

2

ρ^ε^ (l) T − l

∼

χ (m −2

p)

this pushes the first sample autocorrelations of the residuals towards zero, so true shocks

is smaller than it would be for the

Q(m)

p

the   estimated coefficients use up   degrees of freedom: compare

, and choose

χ (m −2

with

m > p

Q(m)

p)

p

//

ρ^ε^

(l)

: the sample autocorrelation of the residuals at lag   · an approximation, from Box and Pierce (1970) and Ljung and Box (1978)

l

### A.4 lag operator: the definition  
*[L4 · A.4]*

the lag operator   shifts a series back one period:

L

L y   =t

y

,

t−1

n

L y   = t

y

t−n

,

L k =

k,

(1 − L) y   =t Δy  t

an AR( ) in lag-polynomial form:

p

A(L) ≡ 1 − ϕ  L −1

ϕ  L −2

p 2 ⋯ − ϕ  L ,

p

A(L) y   =

t

ϕ   +0

ε  t

also called the backshift operator,   (Tsay)

B

we can do algebra on p polynomial: that makes the AR( ) mean, variance and IRF much less tedious than recursive substitution

as if it were an ordinary

A(L)

//  : a constant ·

k

Δy   =t

y   −t

y

t−1

· Hamilton (1994), chapters 1 and 2

### A.5 lag operator: inverting a polynomial  
*[L4 · A.5]*

for the AR(1), showed that

(1 − ϕL) y   =t

α + ε  t

, and recursive substitution

(1 − ϕL) =−1

∞

∑ i=0

i

i

ϕ L for ∣ϕ∣ <

1,

(1 − ϕL) k =−1

k 1 − ϕ

the same for an AR( ):p

y   =t A(L) ϕ   +

0 A(L)

−1

ε   =−1 t

ϕ  0 A(1)

+

A(L)

−1

ε  , t

A(1) =

1 −

p

ϕ i

∑ i=1

A(L)

ε   =−1 t

∑j

ψ  ε

j t−j

: the moving-average form, whose weights are

the IRF

to find

A(L)−1

, we can factor the polynomial

### A.6 roots: factoring the polynomial  
*[L4 · A.6]*

p fact: any polynomial of order   can be written as a product of p

first-order factors:

A(z) = 1 − ϕ  z −1 ⋯ − ϕ  z =p

p

p

∏ i=1

(1 −

a  z) ⇒

i

A(L) =−1

p

∏ i=1

(1 −

a  L)i

−1

a root of   is a value   with beware: Tsay calls the   the roots

z a  i

A

A(z) = 0

: the roots are

z   =i

1/a  i

.

each factor inverts as in A.5 when

∣a  ∣ <i

1

, that is when

∣z  ∣ >i

1

some roots may occur more than once, if some may be complex, and complex roots come in conjugate pairs

is a factor;

(1 − a  z)i

2

the   are exactly the eigenvalues of the companion matrix

a  i

F

//  : a number, possibly complex, in place of   · the roots are sometimes called characteristic roots

L

z

### A.7 roots: from roots to behaviour  
*[L4 · A.7]*

the behaviour of an AR( ) is best understood through the roots z  i λ   =i

, or equivalently the companion eigenvalues

A(z) = 0

of

1/z  i

:

p

roots of

A(z)

eigenvalues of

F

behaviour

∣z  ∣ >i all unit circle

1

, outside the

all

∣λ  ∣ <i

1

, inside

stationary: shocks die out

some

∣z  ∣ =i

1

, on the circle

some

∣λ  ∣ =i

1

nonstationary; root, a stochastic trend (lecture 06)

z   =i

1

is a unit

some

∣z  ∣ <i

1

, inside

some

∣λ  ∣ >i

1

explosive

a complex pair

a complex pair

oscillation (cycles), damped if stationary

AR(1):

A(z) = 1 − ϕz

has the root

z = 1/ϕ

, so

∣z∣ > 1 ⟺ ∣ϕ∣ < 1

.

### A.8 roots: our estimated models  
*[L4 · A.8]*

det(λI − ) =F^

0,

stationary if every ∣λ∣ < 1

imaginary part

real part

inside the unit circle: stationary

AR(1) on realized vol: |λ| = 0.37

annual VAR(1): |λ| = 0.96, 0.26

//  : the estimated companion matrix ·  : its eigenvalues, plotted in the complex plane

λ

F^

### A.9 AR(2): when does it cycle?  
*[L4 · A.9]*

the companion eigenvalues of an AR(2) solve

λ −2

ϕ  λ −1

ϕ   =2

0 ⇒ λ =

ϕ   ± 1

2 1

ϕ   + 4ϕ 2 2

4ϕ   <2 , which needs complex when the IRF and the ACF are damped waves

0

2 ϕ   +1

ϕ   <2

0

: when stationary,

λ = ∣λ∣e±iθ

write one cycle lasts

: the modulus

∣λ∣ =

2π/θ

periods, with

−ϕ  2

sets the damping, and −ϕ  2 )

cos θ = ϕ  /(2

1

stationary when

ϕ   +1

ϕ   <2

1 ϕ   −2 ,

ϕ   <1

1

and

∣ϕ  ∣ <2

1

//  : the angle of   in the complex plane · the AR(2) in the ACF figure has complex roots

λ

θ

### A.10 forecasting: the error variance  
*[L4 · A.10]*

from the moving-average form

y

=t+h

μ +

∞ ∑j=0

ψ  ε

j t+h−j

:

y

−t+h

y^t+h∣t

=

h−1

∑ j=0

ψ   ε j

t+h−j

⇒

Var(y

−t+h

y^t+h∣t

) =

2

σ

h−1

∑ j=0

2 ψ j

, … , ε the shocks ones are, and enter the forecast

t+h

t+1

ε

are not yet known at  ; all the earlier

t

h = 1

gives  ; as

σ2

h → ∞ σ

,

2 Var(y  )t ψ   = j

for an AR(1): σ (1 −2

2h

ϕ )/(1 −

2 ∑j ϕ )2

ϕ^

±2

s.e. band treats   as known and the shock variance as

the constant: it omits the estimation error in

ϕ^

### A.11 OLS with lags: the finite-sample bias  
*[L4 · A.11]*

α + ϕ y

in but  , the regressor of the next observation, contains  .

is uncorrelated with  ,

, the regressor

y   =t y  t

+t−1

t−1

ε  t

ε  t

ε  t

y

the usual proof of unbiasedness needs every  , the whole path of the regressor, future included. this fails

E(ε   ∣t y  , … , y 0

) =

T −1

0

t

for

consistency needs usual regularity conditions. these are assumed here

, stationarity and the

, … ) =

E(ε   ∣t y

, y

t−2

t−1

0

E(  ) −ϕ^

ϕ ≈ −

1 + 3ϕ T

is very persistent and the samples are short. in

p  t

d   −t annual r a regression of t+1 d   −t persistence of between the return shock and the up (Stambaugh, 1999).

on p  t

d   −t

p  t

, the downward bias in the

, combined with a negative correlation

d   −t

p  t

shock, biases the slope

// Kendall (1954), with an estimated intercept · Stambaugh (1999), Journal of Financial Economics

### A.12 OLS one equation at a time: why it is enough  
*[L4 · A.12]*

N

the   equations have correlated errors, on the whole system (seemingly unrelated regressions, SUR) would use those correlations.

Cov(e  , e  ) = i,t

ω  ik

k,t

. GLS

when every equation has the same regressors, GLS on the system gives exactly the equation-by-equation OLS estimates (Zellner, 1962)

a VAR has the same regressors in every equation, so OLS one equation at a time loses nothing

the residuals then estimate  :Ω

=Ω^

1 T

T

∑ t=1

′ e^t e^t

//

ω  ik

: element

(i, k)

of   · with restrictions (some lags dropped in some equations) the regressors differ, and SUR can be more efficient

Ω

### A.13 Granger causality: an indirect channel  
*[L4 · A.13]*

a VAR(1) for enter the equation for  :

(x  , y  , z  ) t t x

v   =t

t

′

, with no constant, where   does not

z

v   =t Φ  v

1 t−1

+

e  , t

Φ   = 1

ϕ  xx 0 0

ϕ  xy ϕ  yy 0

0 ϕ  yz ϕ  zz

two steps ahead,

E  (v t

) =

t+2

2 Φ   v t 1

, and the element for   on   is

x

z

2 [Φ  ] =1 xz

ϕ   ⋅xx 0 + ϕ   ϕ   +

xy

yz

0 ⋅ ϕ   =zz

ϕ   ϕ yz

xy

nonzero whenever y through

t+1

ϕ   =xy  0

and

ϕ   =yz  0

:   helps forecast

z  t

x

t+2

the one-step null “  does not Granger-cause  ” holds here, yet z

has forecast content for   at

h = 2

x

x

z

### A.14 information criteria: the penalties  
*[L4 · A.14]*

all three are a fit term plus a penalty:

IC(p) =

ln∣

∣Ω^ p

+

c   ⋅ T

pN 2 T

fit: falls with p

penalty: rises with p

c   =T

2

: estimates how far the fitted model is from the

AIC, truth, in expected out-of-sample log-likelihood. it aims at forecasting, and keeps some extra lags even in large samples

c   =T

ln T

: approximates minus twice the log marginal

BIC, likelihood, up to scale, so with equal priors the lowest BIC has the highest approximate posterior probability. its penalty grows with  , so under the usual assumptions it picks the true   with probability approaching one

T

p

c   =T

HQIC, consistency under the usual assumptions

2 ln ln T

: its penalty grows slowly and still gives

//  : the weight on the number of slope coefficients

c  T

pN 2

· see also lecture 03, A.10

### A.15 Cholesky: a 2 × 2 example  
*[L4 · A.15]*

Ω =

2 σ  1 σ  12

[

σ  12 = 2 ] σ  2

′ P P ,

P =

σ  1 σ  /σ 1 12

[

0 2] 2 σ   − σ  /σ 1 12

2 2

e   =1,t

σ  u 1 1,t

: structural shock 1 is  , rescaled to unit variance

e  1

(σ  /σ  ) u   + 1

e   =2,t credited to shock 1, and shock 2 is what is left

: the part of   predicted by   is

p   u 2,t

e  2

e  1

1,t

22

12

reverse the order and the common part is credited to shock 2 instead. if

, the order does not matter

σ   =12

0

//  ,  : the variances of   and   ·

e  2

e  1

2 σ  1

2 σ  2

σ  12

: their covariance ·

p  22

: the bottom-right element of

P

### A.16 present value: the log return  
*[L4 · A.16]*

in logs, with

p   =t

ln P  t

,

d   =t

ln D  t

and

r

=t+1

ln R t+1

:

r

=t+1

ln(P   +t+1 D  ) −

t+1

p   =t Δp

+t+1

ln (1 + e

d

t+1

−p

t+1

)

a first-order Taylor approximation around the mean

d − p

gives

ln (1 + e

d

t+1

−p

t+1

) ≈

k + (1 − ρ)(d

−t+1

p

t+1

)

ρ =

1 1 + e

,

d−p

k =

− ln ρ − (1 − ρ) ln

1 (   − ρ

1

)

//

1 − ρ

is the slope of

ln(1 + e )x

at

x =

d − p

· the approximation is close because

d − p

moves in a narrow range

### A.17 present value: solving forward  
*[L4 · A.17]*

substituting the approximation into the log return:

r

≈t+1

k + ρ p

+t+1

(1 − ρ) d

−t+1

p  t

solve for   and substitute forward, with

p  t

lim

j→∞

j

ρ p = t+j

0

:

p   =t

k + ρ p

+t+1

(1 − ρ) d

−t+1

r

=t+1

k 1 − ρ

+

∞

∑ j=0

j

ρ ((1 −

ρ) d

t+1+j

−

r

t+1+j

)

these are the log-linear versions of the return identity and the present-value identity.

### A.18 present value: the dividend-price ratio  
*[L4 · A.18]*

subtract   from both sides of the one-period equation, using d =t+1

d  t d   +t Δd

t+1

:

p   −t

d   =t

k + ρ (p

−t+1

d

t+1 Δd ) +

−t+1

r

t+1

iterate forward, with

lim

j ρ (p

j→∞

t+j

−

d

t+j

) =

0

:

p   −t

d   =t

k 1 − ρ

+

∞

∑ j=0

j

ρ (Δd

t+1+j

−

r

t+1+j

)

until now, we have used only identities and a (close) Taylor approximation. taking expectations   gives the Campbell– Shiller equation.

E  t

### A.19 Campbell–Shiller: the VAR forecasts of the sums  
*[L4 · A.19]*

the demeaned VAR(1),

t+1 A   +z~ =z~

t

e

t+1

, gives

tz~ E

t+1+j A =

j+1z~

, so

t

E t

∞

∑ j=0

jz~

ρ

t+1+j

=

∞

∑ j=0

j ρ A

j+1z~

t A (I − ρA) =

−1 z~

t

the geometric series converges when every eigenvalue of lies inside the unit circle

ρA

pick out returns with

ι   =r

dividend growth with

ι   =d

(1, 0, 0)′ E (0, 0, 1)′

:

t ∑j

ρ

jr~

t+1+j

=

′ ι  A(I − r

ρA)

−1z~

;

t

the shares then use

Cov(d   −t

p  , E t

t ∑j

j ρ r

t+1+j

)

, which equals the

covariance with the realized sum

//  :   minus its mean ·  : the VAR(1) slope matrix ·  : the

A

I

z~ t

z  t

3 × 3

identity

### A.20 Gordon model: constant growth, constant returns  
*[L4 · A.20]*

if dividends grow at a constant net rate   and the expected : net return is a constant

>rˉ

g

g

P   =t

∞

∑ k=1

k

D  (1 + g) t (1 + )rˉ k

=

D  (1 + g) − g

t rˉ

⇒

P  t D  t

=

1 + g − g rˉ

a high price-dividend ratio means a high expected growth  , or a low expected return

rˉ

g

Campbell–Shiller is the same idea with growth and returns allowed to change over time: discounted sums of expected and   replace the constants

r

Δd

//  ,  : net rates per period · the sum is a geometric series in

g

rˉ

(1 + g)/(1 + ) <rˉ

1

· Gordon (1962)

### A.21 ergodicity: one long sample is enough  
*[L4 · A.21]*

Definition (ergodicity).  a stationary series   is ergodic when averages over one long path converge to the population moments, for example about the distribution: that is what lets us estimate from a single sample.

. so one history teaches us

T 1 ∑t=1 T

E(y  )t

y   → t

y  t

or

Z = +1

not ergodic. at the start, a coin flip sets a level noise is added: E(y  ) =t stationary, with ever shows one level: its time average Z converges to  , not to zero.

that stays forever, and Z + ε  t . the series is 0 , but one path only

−1 y   =t

E  y (  ) =  0 t

Z = +1

Z = -1

t

in this course, we assume ergodicity whenever we assume stationarity.

// two simulated paths, E(y  ) =t

0

· simulated, seed 60231 ·  :

Z = +1

and

Z = −1 Z +1

ε  t or

−1

,   i.i.d.

N (0, σ )2

with   = 0.5,   = 200 (illustrative) · time averages

+0.98

T

σ

with probability 1/2 each, drawn once ·  : i.i.d. noise, independent of

ε  t

and Z

−0.99

· dashed:

### A.22 Bartlett: where 1/√T comes from  
*[L4 · A.22]*

demeaned, the sample autocorrelation is close to an average of T

products:

(l) ≈ρ^

1 γ(0)

⋅

1 T

x   x t−l

∑ t t

one product per date

white noise: each product has mean 0 and variance different products are uncorrelated, so

γ(0)2 1/T

, and . by the

central limit theorem, the bands are

ρ^ Var(  (l)) ≈ T

±1.96/

earlier lags not zero: products   periods apart are correlated,

Cov(x  x  , x  x t−l

for

∣i∣ < l

i γ(i)2

) =

t−i−l

t−i

t

. adding them up:

ρ^ Var (  (l)) ≈

1 T

(

1 +

2

l−1

∑ i=1

2

ρ(i)

)

correlated products carry less information: the band widens.

x  t

//  : the demeaned series · processes with i.i.d. shocks) · Bartlett (1946)

γ(i)

: the autocovariance at lag   · assumes

i

ρ(i) = 0

from lag   on and Gaussian shocks (the same holds for linear

l

### A.23 Ljung–Box: why chi-squared  
*[L4 · A.23]*

under i.i.d. white noise, the N (0, 1)

m

(A.22), and a sum of   of them squared is

T ρ^

(l)

are about independent

2

χ (m)

:

Q  (m) =

BP

m

(

∑ l=1

T ρ^

2 (l)) =

T

m

∑ l=1

2 ρ^ (l) ∼

2

χ (m)

this is Box–Pierce. in small samples it is too small: lag (l)ρ^ has only

divides by all   squares

products, but

T − l

T

l

Ljung–Box uses a finer variance for Gaussian white noise, (T − l)/(T (T + 2))

, a little below

1/T

:

Q(m) =

m

∑ l=1

2

(l)ρ^ (T − l)/(T (T + 2))

=

T (T + 2)

m

∑ l=1

2

(l)ρ^ T − l

2

χ (m)

same fewer pairs, get more weight.

limit, closer in small samples. longer lags, with

//

Q  BP

: Box and Pierce (1970) ·  : Ljung and Box (1978) · under white noise the products for different lags are uncorrelated, so the

Q

(l)ρ^

are about independent

---

# Part 5: Forecast Evaluation

### references  
*[L5 · slide 2]*

1.

HMPY, chapter 7 (skip section 6)

2.

Ruppert and Matteson, section 12.12 on prediction intervals

### introduction: why forecast?  
*[L5 · slide 3]*

“forecasting is hard… particularly when forecasting the future!”

in finance we try to buy low and sell high. that means trying to forecast future prices or returns:

calculating a present value by forecasting expected cash flows

deciding whether to buy via futures or forwards, or wait and buy spot

evaluating proposed capital expenditures by forecasting future demand, interest rates and macroeconomic conditions

showing confidence bounds around our forecasts to understand risk

pricing derivatives by forecasting future volatility

lecture 10 models hidden volatility (GARCH). today: realized volatility, and the rest.

### introduction  
*[L5 · slide 5]*

outline: two running examples.

both data sets come from lecture 04: the AR(1) that all three criteria chose for Apple, and the of the Campbell–Shiller VAR. today we re-estimate them as a forecaster would have, in real time.

d − p

1.

Apple’s monthly realized volatility. forecast by the mean of the last five years, by no change, and by an AR(1) and an AR(6), all re-estimated on a rolling 60-month window

2.

the annual S&P return and the dividend-price ratio d − p

beat the historical mean out of sample?

d − p

. can

// AAPL monthly realized volatility , expanding to 12 · first 1-step target 2017-02 ·   = 116,   = 111, window, first forecast 1927 (estimation 1873 to 1926) · 99 out-of-sample years, 1927 to 2025 · benchmark: the historical mean over the same estimation years as the regression · real log returns with dividends, not excess returns (no T-bill rate in Shiller’s file)

, 2012-02 to 2026-09, T = 176 months · first window 2012-02 to 2017-01, R = 60 months · h = 1

= 105 · S&P composite, annual, 1872 to 2025 (Shiller) ·

on

d   −t

τ  12

τ  6

p  t

t+1

r

rv   =t τ  1

2 r  ∑d d


## construction

### building forecasts: the conditional forecast  
*[L5 · slide 6]*

Definition (conditional forecast).  our problem is to calculate the conditional forecast

y^t+h∣t E(y ≡

t+h X  )t ∣

y

is the series (or vector of series) of interest

h

is the number of periods ahead we’re trying to forecast

X

is the set of series we use to make our forecasts

y^t+h∣t

: the forecast of

// conditional mean is the best forecast (lecture 03)

t+h

y

t

made at date   · the unconditional forecast would be the mean of  ,

y E(y  )t

· under squared error loss the

### building forecasts: the information set  
*[L5 · slide 7]*

is often called the conditioning information or the

X  t information set:

we assume that   includes

X  t

we assume that   includes series itself

X  t

X  , X  , …

t−1

t−2

: nothing is forgotten

y , y t

t−1

, y

t−2

, …

: the past of the

sometimes we replace   with   to indicate “all available information”

Ω  t

X  t

in practice: only what was known at date  . series that are revised later, like GDP or restated earnings, must enter as they were published then: a real-time data set.

t

### building forecasts: iterating the companion form  
*[L5 · slide 8]*

we’ve seen how to do this for ARs and VARs (lecture 04). write Y   =t the model in companion form,

a + F Y

. then

+t−1

e  t

E(Y

t+h X  ) =t

∣

(I + F + F +2 ⋯ + F

h−1

) a +

h F Y t

Y  t

p AR( ): first element

stacks

y  , … , y t

t−p+1

, and the forecast of

y

t+h

is its

p VAR( ):

Y  t

stacks the vectors

y  , … , y

t

t−p+1

: the same formula

F

//  : the companion matrix (lecture 04) ·  : the intercepts ·  : the identity matrix · the sum of powers multiplies   from the left · for a stationary model

, so the forecast tends to the mean

F →h

0

a

a

I

### building forecasts: two remarks  
*[L5 · slide 9]*

remark 1. the formula is valid for stationary and nonstationary variables, as algebra. with a unit root, does not die out: the forecast does not return to a mean, and its error variance grows without bound. estimation and inference change too: lecture 06.

F h

remark 2. if our model for y

h ≥ 2

for

requires forecasts of

t+h

y

t+1

X  t !

X

t+h−1

requires  , then forecasting

y

=t+1

β X   +′ t

ε

⇒

t+1

y^t+2∣t

=

′

β E(X   ∣

t+1 X  )t

a VAR solves this by forecasting every variable it uses.

### direct projection: the definition  
*[L5 · slide 10]*

an alternative to iterating is the direct projection method.

Definition (direct projection).  the direct projection method calculates

′ β^h

y^t+h∣t X ≡ t β^h

using   from an OLS regression of   on

y  t

X t−h

:

y   =t X   β   + t−h

h

′

u  t

one regression per horizon, and no model of how   moves: we never need forecasts of   (remark 2).

X

X

h //  : a new set of coefficients for each   ·  : the  -step forecast error · also called a local projection

h

β  h

u  t

### direct projection: pros and cons  
*[L5 · slide 11]*

pros

cons

trivial to calculate: one OLS per horizon

we need to re-estimate   for every

β^h

h

OLS estimates the best linear predictor of

from

X  t

t+h

y

robust to misspecification of the AR or VAR: no dynamics are imposed

forecast intervals from  , the spread of the  -step residuals

h

σ^h

h

as   increases, fewer observations to estimate

β^h

h

u  t the  -step errors overlap:   is h − 1 autocorrelated up to lag standard errors of   need HAC

β^h

, so

2 =σ^h

2 1 ∑t u^t

// “Local projection inference is simpler and more robust than you think”

· HAC: heteroskedasticity and autocorrelation consistent (Newey–West) · see also Montiel Olea and Plagborg-Møller (2021), , Econometrica

T −h−k

### direct projection: iterate or project?  
*[L5 · slide 12]*

for an AR(1), both forecasts are linear in  :

y  t

iterated:

y^t+h∣t

=

+μ^

ϕ^ h

(y   − t

μ^

),

direct:

y^t+h∣t

=

+α^h

β^h t y

β^h the direct slope   estimates without imposing it

ϕh

if the AR is right, iterating uses its structure: more precise

if it is wrong, iterated errors compound with  , and the direct projection is safer

h

RMSFE, rolling window (% points)

AR(1) iterated

DP(1) direct projection

horizon h (months)

// rolling window of 60 months · RMSFE in % points, AR(1) iterated vs DP(1) (OLS of 3.57, h = 3: 3.86 vs 3.94, h = 6: 3.89 vs 3.92, h = 12: 4.04 vs 4.17 · at h = 1 the two are the same regression

on

t+h

rv

(1, rv  )t

, one regression per h): h = 1: 3.57 vs

### construction  
*[L5 · slide 13]*

direct projection: an example.

John Campbell and Samuel Thompson (2008, RFS), excess stock returns out of sample: can anything beat the historical average?”

“Predicting

idea: find some lagged variable   that explains a future

X  t

value of  ,

y

y

t+h

think about the economic intuition for the relationship (Campbell Harvey’s video, lecture 03)

Campbell and Thompson posit that variables like the dividend yield and the smoothed earnings yield might be useful predictors

they compare their results to simply using the historical average (if it does better, why bother?)

our version, with Shiller’s annual data from lecture 04:

r

=t+1

α + β (d   −t

p  ) +t

u

t+1

r

t+1

: the real log return with dividends in year

// use excess returns; Shiller’s file has no T-bill rate, so ours are real returns

·

d   −t

p  t

t + 1

: the log dividend-price ratio at the end of year   · Campbell and Thompson

t

### direct projection: the forecasts  
*[L5 · slide 14]*

at each year  , estimate on the data up to   only (an expanding window), then forecast

t + 1

:

t

t

mean:    =rˉt

1 t

r  , ∑ s s≤t

regression:

r^t+1∣t

=

+α^t

β^t

(d   − t

p  )t

historical mean

DP: OLS on d − p

DP-CT: where it differs

forecast of next year's real log return (%)

the mean barely moves; the regression swings around it.

// S&P composite, annual, 1872 to 2025 (Shiller) ·

r

t+1

on

d   −t

p  t

, expanding window, first forecast 1927 (estimation 1873 to 1926) · 99 out-

of-sample years, 1927 to 2025 · benchmark: the historical mean over the same estimation years as the regression · real log returns with

dividends, not excess returns (no T-bill rate in Shiller’s file) · restricted: slope set to zero when it has the wrong sign, forecast

floored at zero

### direct projection: out-of-sample R²  
*[L5 · slide 15]*

did the predictor beat the historical mean? compare their squared errors out of sample:

2 R   =OS

1 −

∑t

(r ∑t

t+1 (r

−

r^t+1∣t ) 2 rˉt −  )

t+1

2

cumulative out-of-sample R² vs the historical mean (%)

DP

DP-CT

: the predictor beat the mean. predictors can be

2 R   >OS richer: Martin and Wagner (2019, JF) build theirs from option prices.

// out-of-sample

2 R  OS

over 1927 to 2025 (99 years): DP -1.64%, DP-CT -1.53% · cumulative

2 R  OS

of DP highest in 1984 (3.58%), lowest in

1932 (-5.79%) · the value at year   uses the forecasts up to

t

t

### forecast uncertainty: never a naked point  
*[L5 · slide 16]*

remark. when you give people a forecast, they focus too much on the number you give them, and not enough on the range of likely outcomes.

5-95%

25-75%

realized vol

median

point forecast

Gaussian ±1.645 s.e.

AAPL monthly realized volatility (%)

pro tip: never give a forecast without showing its degree of uncertainty.

// a fan chart: at each horizon   the band covers the middle of the simulated outcomes,

h

Pr(q

≤0.05

y

≤T +h

q

0.95

) =

0.90

· central banks publish them

too, the Bank of England since 1996 · how we simulate: next slides

### forecast uncertainty: estimated coefficients  
*[L5 · slide 17]*

coefficient uncertainty contributes to forecast errors. remember this equation from lecture 03?

M SF E =

1 ( T

T

2 t

e  )

∑ t=1

+

(   −β^

′

β)

1 ( T

T

∑ t=1

X  X  )

t

′ β^ t

(   −

β)

Fact.  a more precisely estimated but misspecified model may forecast better than estimates of the “true” model.

e  t

//  : the true errors · k number of coefficients

−β^

β

: the estimation error ·  : the regressors · on average the second term is about

X  t

σ k/T2

: it grows with the

### forecast uncertainty: a precise but wrong model  
*[L5 · slide 18]*

suppose   depends on   and  , but

X

Z

Y

Var(Z)

is small:

Y = β  X +x

β  Z +z

ε

that makes   hard to estimate precisely

β  z

a model that omits   and forecasts using only   might perform better

X

Z

omitting costs 2 σ  /Tε costs about 2 σ  /Tε β   Var(Z) <

2 z

2 β   Var(Z) z . omit while

; estimating

// simulated: observations, 4,000 replications per T · omitting z costs

y = 1 x + 1 z + ε

ε ∼ N (0, 1) 2 z

z ∼ N (0, 0.02)

x ∼ N (0, 1)

β   Var(z)

T ≈ 53 · left of the crossing, the wrong model forecasts better

out-of-sample MSFE / σ²

true model: x and z

omits z

cross at T ≈ 53

estimation sample size T (log scale)

, independent · OLS with a constant on T observations, MSFE on 50 new

= 0.02 for ever; estimating it costs about

σ /T2

· the curves cross at

### construction  
*[L5 · slide 19]*

simulating uncertainty: what packages assume.

most forecasting packages calculate the  -period-ahead forecast uncertainty for ARs or VARs. they typically assume

h

i.i.d. Gaussian errors

model coefficients   known with certainty

β

y^T +h∣T

±

z

σ^

h−1 ψ^ 2 j

∑j=0

problem: what if these assumptions are unrealistic? returns β^ have fat tails, and   is only an estimate.

z

//  : a standard normal quantile ·  : the estimated IRF (lecture 04) · with direct projection, we just look at the  -step residuals: their quantiles give the band

h

ψ^j

### simulating uncertainty: two ingredients  
*[L5 · slide 20]*

we can bypass either or both of those assumptions with our own stochastic simulations. we need two things:

1.

the residuals T − p

of them

ε^p+1

, … ,

ε^T

from our estimated AR( ) or VAR( ):

p

p

2.

≡Σ^ (optional) estimated coefficients

β^

the variance-covariance matrix of the

drawing future shocks from our own residuals keeps their shape, fat tails and skew included, instead of assuming normality: a residual bootstrap (lecture 01).

// the steps: HMPY 7.9, or Ruppert and Matteson 12.12.2

### simulating uncertainty: step 1 of 6  
*[L5 · slide 21]*

for each simulated path

s = 1, … , N

:

β   ∼s step 1 (optional). draw β^ without this step, .

∗ β   =s

∗ N (  ,

β^ Σ^

)

once for the whole path.

AAPL realized volatility (%), months from T

residual draws (%)

−5 −4 −3 −2 −1 T +1 +2 +3

T − p //  : the last observation, the forecast origin ·  : a draw with replacement from the if   is explosive, draw again · chart: the AR(1) behind the fan chart, one simulated path

T ∗ β  s

ε~

residuals

{

ε^p+1

, … ,

ε^T

}

·  : the AR coefficients ·

β

### construction  
*[L5 · slide 22]*

simulating uncertainty: step 2 of 6.

step 2. forecast one step with   and add a residual drawn at random:

∗ β  s

y~ T +1 E(y =

T +1 y  , … , y T

∣

T −p+1

∗ ; β  ) + s

ε~ T +1

realized vol

forecast

simulated ỹ

AAPL realized volatility (%), months from T

residual draws (%)

ε ̃ T + 1

ε ̃ T + 1

−5 −4 −3 −2 −1 T +1 +2 +3

T − p //  : the last observation, the forecast origin ·  : a draw with replacement from the if   is explosive, draw again · chart: the AR(1) behind the fan chart, one simulated path

T ∗ β  s

ε~

residuals

{

ε^p+1

, … ,

ε^T

}

·  : the AR coefficients ·

β

### construction  
*[L5 · slide 23]*

simulating uncertainty: step 3 of 6.

step 3. the next step starts from the simulated value:

y~ T +2 E(y =

T +2

∣

y~ T +1

, y  , … , y

T

T −p+2

∗ ; β  ) + s

ε~ T +2

realized vol

forecast

simulated ỹ

AAPL realized volatility (%), months from T

residual draws (%)

ε ̃ T + 2

ε ̃ T + 2

−5 −4 −3 −2 −1 T +1 +2 +3

T − p //  : the last observation, the forecast origin ·  : a draw with replacement from the if   is explosive, draw again · chart: the AR(1) behind the fan chart, one simulated path

T ∗ β  s

ε~

residuals

{

ε^p+1

, … ,

ε^T

}

·  : the AR coefficients ·

β

### simulating uncertainty: step 4 of 6  
*[L5 · slide 24]*

step 4. the same again, one step further: T +2 y~ y~ ,

y~ T +3 E(y =

, y  , … , y

T −p+3

T +3

T +1

∣

T

∗ ; β  ) + s

ε~ T +3

realized vol

forecast

simulated ỹ

AAPL realized volatility (%), months from T

residual draws (%)

ε ̃ T + 3

ε ̃ T + 3

−5 −4 −3 −2 −1 T +1 +2 +3

T − p //  : the last observation, the forecast origin ·  : a draw with replacement from the if   is explosive, draw again · chart: the AR(1) behind the fan chart, one simulated path

T ∗ β  s

ε~

residuals

{

ε^p+1

, … ,

ε^T

}

·  : the AR coefficients ·

β

### simulating uncertainty: step 5 of 6  
*[L5 · slide 25]*

step 5. continue in this manner until you have the path y~ , … , [ T +1 step is

. record it. for the AR(1) of the chart, every

y~ T +h

]

y~ T +k

=

∗ ϕ   +0,s

∗ y~ ϕ 1,s

T +k−1

+

ε~ T +k

,

k =

1, … , h

realized vol

forecast

simulated ỹ

AAPL realized volatility (%), months from T

T+12: this path

−5 −4 −3 −2 −1 T +1 +2 +3

this path

T − p //  : the last observation, the forecast origin ·  : a draw with replacement from the if   is explosive, draw again · chart: the AR(1) behind the fan chart, one simulated path

T ∗ β  s

ε~

residuals

{

ε^p+1

, … ,

ε^T

}

·  : the AR coefficients ·

β

### simulating uncertainty: step 6 of 6  
*[L5 · slide 26]*

step 6. repeat steps 1 to 5 hundreds or thousands of times, and stack the paths. column   is the distribution of potential outcomes at horizon  : its quantiles are the fan, column  .

band   =j

of

, q

[ q

0.05

0.95

]

j

j

j

y~ (1) T +1

⋮ y~ (N ) T +1

⋯

⋯

y~ (1) T +h

⋮ y~ (N ) T +h

realized vol

forecast

simulated ỹ

AAPL realized volatility (%), months from T

T+12: 10,000 paths

−5 −4 −3 −2 −1 T +1 +2 +3

T − p //  : the last observation, the forecast origin ·  : a draw with replacement from the if   is explosive, draw again · chart: the AR(1) behind the fan chart, one simulated path

T ∗ β  s

ε~

95%

5%

residuals

{

ε^p+1

, … ,

ε^T

}

·  : the AR coefficients ·

β

### simulating uncertainty: three paths  
*[L5 · slide 27]*

each path iterates the AR(1) with fresh residual draws: ε~ T +k

y~ T +k

T +k−1

y~ T

y  T

∗ ϕ   +0,s

∗ y~ ϕ 1,s

=

=

+

,

AAPL monthly realized volatility (%)

realized vol

simulated paths

AR(1) point forecast

// three of the   paths behind the fan chart ·

N

∗ (ϕ  , ϕ  ) = 1,s

∗ 0,s

picked at random with replacement · seed 60231

∗ β  s

: the coefficients of path  , drawn once (step 1) · each draw is a past residual,

s

### simulating uncertainty: what each step adds  
*[L5 · slide 28]*

Gaussian, β known

bootstrap, β̂

bootstrap, one β* per path

width of the 90% band (% points)

horizon h (months)

Gaussian against bootstrap: the shape of the residuals instead of a normal

with and without   draws: coefficient uncertainty widens the the gap is within simulation noise band from

β∗ on; at

h = 1

h = 2

the width levels off: a stationary series’ band tends to its unconditional distribution. for an I(1) series it keeps growing, like a random walk (lecture 06)

// AR(1) on 2012-02 to 2026-09 (T = 176):   = 4.71%,   = 0.368,   = 3.14% · last value 2026-09: 6.79% · N = 10000 paths, shocks drawn with replacement from the 175 fitted residuals · width of the 90% band in % points at h = 1, 6, 12, 24: Gaussian,   known 10.33, 11.11, 11.11, h

11.11; bootstrap with   8.65, 9.43, 9.60, 9.40; bootstrap with one

per path 8.38, 9.67, 9.62, 9.48 · width

β ∼∗ N (  ,

at each

β^ Σ^

= q

β^

β

q

)

−0.95

0.05

σ^

c^

ϕ^1

### simulating uncertainty: what the bootstrap assumes  
*[L5 · slide 29]*

drawing residuals one at a time, with replacement, treats them as i.i.d.:

Pr(

ε~ T +k

=

) =ε^t

1 T − p

for every t and k

no autocorrelation left in the residuals: check their ACF (lecture 04)

no volatility clustering: a turbulent month is as likely after a calm month as after a turbulent one. for returns and volatility this fails (lecture 10)

the fixes: draw blocks of consecutive residuals (a block bootstrap), or standardize the residuals by a volatility model and rescale them by its forecast (a filtered bootstrap).


## measuring performance

### measuring performance: errors and loss  
*[L5 · slide 30]*

as we saw in our discussion of machine learning, when evaluating forecasts

we focus on the forecast errors e   ≡t y   −t

y^t

we need to choose a loss function L(e  )t

loss L(e)

squared e²

absolute |e|

lin-lin slopes 1 and 3

forecast error e = y − ŷ (e > 0: the forecast was too low)

y^t

//  : the forecast of   made   periods earlier · squared another for over-prediction, as for a bank that pays more for understating its risk

, absolute

L = ∣e∣

y  t

h

L = e2

· asymmetric (lin-lin): one slope for under-prediction,

### measuring performance: four statistics  
*[L5 · slide 31]*

over the   scored targets reported measures of loss include

t ∈ T

τ

of one horizon, commonly

mean error

MSE

1 = τ

1 = τ

e ∑ t t∈T

2 e ∑ t t∈T

MAE

1 = τ

∣e  ∣ ∑ t t∈T

RMSE

=

MSE

the mean error measures bias, not accuracy: positive and negative errors cancel

any of these may be expressed relative to the mean of   over the forecast period

y

each is computed for one horizon   at a time

h

T

//  : the target dates scored, squared error · RMSE: root mean squared error, in the units of

t = R + h, … , T

in the windows below ·  : the number of forecasts · MAE: mean absolute error · MSE: mean

τ

y

### measuring performance: benchmarks  
*[L5 · slide 32]*

a loss means little on its own. compare it with a simple, popular benchmark:

for I(0) series: the mean of the series

for I(1) series: the random walk,

y^t+h∣t

=

y  t

(no change)

in either case, an AR(1)

two ratios against a benchmark:

U =

RMSE

model

RMSE  RW

,

2 R   = OS

1 −

MSE

model

MSE

mean

beats no change;

U < 1 Theil’s   in its simplest form.

2 R   >OS

U

0

beats the mean. this   is

U

### measuring performance: Apple, one month ahead  
*[L5 · slide 33]*

the four forecasts of lecture 04’s realized volatility, scored on the same targets, with

U = RMSE/RMSE  RW

:

forecast

mean error

mean

RW

AR(1)

AR(6)

// h = 1, rolling window of 60 months,   = 116 forecasts · errors ∑ 2 ∑ mean

e /

e

2

τ

MAE

RMSE

Theil’s U

2 ROS

e = rv − rv^

in % points · Theil’s U = RMSE / RMSE of RW ·

2 R   =OS

1 −

read the columns: which forecast has the lowest RMSE? is it also the least biased?

// AAPL monthly realized volatility

2 r  ∑d d

, 2012-02 to 2026-09, T = 176 months · first window 2012-02 to 2017-01, R = 60 months · h = 1

to 12 · first 1-step target 2017-02 ·   = 116,   = 111,

τ  6

rv   =t τ  1

τ  12

= 105

### measuring performance: Apple, a year ahead  
*[L5 · slide 34]*

the four forecasts of lecture 04’s realized volatility, scored on the same targets, with

U = RMSE/RMSE  RW

:

forecast

mean error

mean

RW

AR(1)

AR(6)

MAE

RMSE

Theil’s U

2 ROS

// h = 12, rolling window of 60 months,   = 105 forecasts · errors ∑ 2 ∑ mean

e /

e

2

τ

e = rv − rv^

in % points · Theil’s U = RMSE / RMSE of RW ·

2 R   =OS

1 −

read the rows: a year ahead, the AR(1) forecast is almost the mean. what happens to no change?

+μ^

ϕ^12

(y   − t

)μ^

### cross-validation: why not?  
*[L5 · slide 35]*

why not use cross-validation (lecture 03) to measure performance? it typically assumes i.i.d. data, but time series are autocorrelated:

random folds put later observations in the training set: the fit has seen the future (leakage), and the test errors look too good

LOOCV is the extreme case: each fit uses every other observation, the later ones included

random assignment to folds destroys the dependence we’re modeling

k

-fold averages over a whole block, mixing forecasts at

different horizons

a nuance: for a pure autoregression with uncorrelated errors, k

-fold CV still works (Bergmeir, Hyndman and Koo, 2018).

### pseudo out-of-sample: the idea  
*[L5 · slide 36]*

there’s a better way: evaluate as if we had forecast in real time. at each date  , estimate on the past only, forecast, record the error, move on:

t

e

t+h∣t

=

y

−t+h

y^t+h∣t

,

y^t+h∣t

uses y  , … , y   only

t

1

shuffled k-fold CV: uses the future

pseudo out-of-sample: validate after

fold 1

fold 2

fold 3

fold 4

fold 5

step 1

step 2

step 3

step 4

time →

time →

estimate

validate

not used

// left, shuffled  -fold: it trains on the future · right, pseudo out-of-sample: the forecast never sees its target · scikit-learn’s

k

TimeSeriesSplit does the right panel

### measuring performance  
*[L5 · slide 37]*

pseudo out-of-sample: the expanding window.

we have observations j = 0, 1, … , T − R − 1

:

1, … , T

and start with the first  . for

R

1.

estimate the model over

t = 1, … , R + j

2.

forecast

t = R + j + 1, … , R + j + H

3.

calculate the forecast errors whose targets are at most

T

estimate the model

forecast h = 1H, score the errors

not used

j = 1

j = 2

j = 3

j = 4

j = 5

j = 6

j = 7

j = 8

h=1

h=2

h=1

h=3

h=2

h=1

h=3

h=2

h=1

h=3

h=2

h=1

h=3

h=2

h=1

h=3

h=2

h=1

expanding: 1 to R + j − 1, R = 6

h=3

h=2

h=1

h=3

h=2

h=3

time →

for horizon   the targets run from

h

R + h

T to  , so

τ   =h

T − R − h + 1

//  : the first estimation sample ·  : the longest horizon · the expanding window is also called recursive estimation · the window ending

H

R T

at   has no target to score, so there are

T − R

forecast windows (the stability slides use all

T − R + 1

)

### pseudo out-of-sample: the rolling window  
*[L5 · slide 38]*

the same loop, but each estimation sample keeps a fixed length R

j = 0, 1, … , T − R − 1

. for

:

1.

estimate the model over 1, … , R + j

t = j +

2.

forecast

t = R + j + 1, … , R + j + H

3.

calculate the forecast errors whose targets are at most

T

estimate the model

forecast h = 1H, score the errors

not used

j = 1

j = 2

j = 3

j = 4

j = 5

j = 6

j = 7

j = 8

h=1

h=2

h=1

h=3

h=2

h=1

h=3

h=2

h=1

h=3

h=2

h=1

h=3

h=2

h=1

h=3

h=2

h=1

rolling: always the last R = 6 observations

h=3

h=2

h=1

h=3

h=2

h=3

time →

each step adds one new observation and drops the oldest. the number of forecasts is the same,

T − R − h + 1

τ   =h

.

// the window ending at   has no target to score, so there are

T

T − R

forecast windows (the stability slides use all

T − R + 1

)

### measuring performance  
*[L5 · slide 39]*

pseudo out-of-sample: which window?

expanding

rolling

uses all the past: more precise estimates if the model is stable. but an old regime stays in the sample forever.

forgets old data: adapts after a structural break, at the cost of noisier estimates. its fixed   also suits tests of forecasting methods.

R

h

mean, rolling

mean, expanding

AR(1), rolling

AR(1), expanding

// RMSFE in % points · rolling: the last 60 months; expanding: every month since 2012-02 (from 60 to 175 months) · same targets in both columns

//

RMSFE   =h

1 ∑t τ  h

e

2 t+h∣t

, the root mean squared forecast error at horizon

h

### measuring performance  
*[L5 · slide 40]*

pseudo out-of-sample: one horizon at a time.

we evaluate the performance for each forecast horizon separately:

h

MSFE   =h

1 τ  h

T −h

∑ t=R

(y

t+h

−

y^t+h∣t

)

2

RMSFE, rolling window (% points)

mean

RW

AR(1)

AR(6)

horizon h (months)

// rolling window · pooling all horizons into one number would mix easy and hard forecasts · AAPL monthly realized volatility

rv   =t

2 r  ∑d d ,

2012-02 to 2026-09, T = 176 months · first window 2012-02 to 2017-01, R = 60 months · h = 1 to 12 · first 1-step target 2017-02 ·   = 116, τ  6

= 111,

= 105

τ  12

τ  1

### measuring performance  
*[L5 · slide 41]*

validating models: the problem.

Problem.  how do we guard against data mining and overfitting when building forecasting models?

cross-validation may not be applicable when data are not i.i.d. (financial data are not i.i.d.!)

what about data mining? and the influence of past data mining?

what about structural changes?

are financial data sets big enough for machine learning?

### validating models: two warnings  
*[L5 · slide 42]*

Goyal and Welch (2008, RFS)

reexamine

… the performance of variables that have been suggested by the academic literature to be good predictors of the equity premium. We find that by and large, these models have predicted poorly both in-sample (IS) and out-of-sample (OOS) for 30 years now; these models seem unstable, as diagnosed by their out-of-sample predictions and other statistics; and these models would not have helped an investor with access only to available information to profitably time the market.

Harvey, Liu and Zhu (2016, RFS)

Hundreds of papers and factors attempt to explain the cross- section of expected returns. Given this extensive data mining, it does not make sense to use the usual criteria for establishing significance. … We argue that most claimed research findings in financial economics are likely false.

### validating models: Harvey’s protocol  
*[L5 · slide 43]*

Harvey’s research protocol the video linked his talk ( two highlights.

is the gold standard. lecture 03 ), which you were asked to watch.

highlight 1. out of sample means new data. Harvey refers to “out-of-sample” testing, rather than a “validation” or “holdout” sample:

he means (1) choose your model, and then (2) wait and record new market data to test it

this avoids running many models on the validation sample and showing only the best one, which would bias the results

our pseudo out-of-sample windows are a compromise: the data already exist. they are honest only if we don’t go back and tweak the model after seeing the results.

### validating models: keep the abnormal periods  
*[L5 · slide 44]*

highlight 2. Harvey argues against dropping “abnormal” periods from the analysis.

“abnormal” periods are a regular thing: COVID (2020), the 2008 crisis, SARS (2003), 9/11, the dot-com bubble, the Asian financial crisis (1997), the Gulf War (1990 to 1991), the attack on the US Capitol (6 January 2021), …

they matter! they are exactly when forecasts are needed most

dropping periods gives researchers too much freedom to bias their results

### stability: does the model change over time?  
*[L5 · slide 45]*

to understand whether structural change might be a problem, econometricians check whether model fit or forecast performance varies over time:

there’s an actively evolving literature on formal tests for structural breaks in sample. it’s very complicated (further reading)

early contributions were very general tests for instability, like the CUSUM and CUSUMSQ

later contributions provided explicit tests for one or several structural breaks at specific dates

a less formal approach is to compare results from rolling estimation: do they differ by more than the usual confidence intervals would lead you to expect?

// HMPY 7.8, and Zivot and Wang chapters 9.4 and 9.5, look at stability in the CAPM; we look at our two forecasting models

### stability: rolling coefficients  
*[L5 · slide 46]*

re-estimate the AR(1) for Apple’s realized volatility each rolling window:

rvt

on

rv   =t

c + ϕ rv

+t−1

ε  , t

c^

±

2

se c^

( ),

ϕ^

±

se ϕ^ (  )

2

rolling AR(1) on realized vol, ±2 s.e.; dashed: full sample

7.5 ĉ (%)

φ̂

last month of the 60-month window

// rolling AR(1) on ϕ^

rv  t

, AAPL monthly realized volatility, windows of R = 60 months, 117 windows ending 2017-01 to 2026-09, OLS standard

errors ·   from 0.11 (2018-08) to 0.60 (2025-04) ·   from 2.22% (2018-09) to 4.00% (2021-06) · full sample 2012-02 to 2026-09:   = 0.37

σ^

(s.e. 0.07),   = 3.16% · this   divides the sum of squared residuals by its degrees of freedom (rows minus 2); the fan chart’s   divides by the number of residuals, hence the small gap between the two full-sample values

σ^

σ^

ϕ^ σ^

### measuring performance  
*[L5 · slide 47]*

stability: rolling scale.

the same windows, now the standard deviation of the residuals:

=σ^2

1 R − 3

2 ε^t

∑ t∈window

R // a window of   months gives

R − 1

AR(1) rows (the first month is the lag), and two coefficients are estimated:

R − 3

degrees of freedom

residual s.d. σ̂ of the AR(1) (%)

rolling σ̂

full sample

last month of the 60-month window

a band computed from the full-sample   is too wide in calm windows and too narrow in turbulent ones.

σ^

### stability: a famous predictor  
*[L5 · slide 48]*

re-estimate the Shiller’s annual data:

d − p

regression on rolling windows of

r

=t+1

α + β (d   −t

p  ) +t

u

t+1

,

β^

±

2

se β^ (  )

slope of r(t+1) on d(t) − p(t)

±2 s.e.

rolling slope

full sample

last year of the 30-year window

// OLS of

r

t+1

on

(1, d   −t

p  )t

, rolling windows of 30 years, 124 windows ending 1902 to 2025, OLS standard errors · slope from -0.05 (1999) to

0.38 (2024) ·

t > 2

in 26% of the windows · full sample 1873 to 2025: 0.036 (s.e. 0.029) · Goyal and Welch’s diagnosis: “these models seem

unstable”


## testing forecasts

### testing accuracy: the question  
*[L5 · slide 49]*

Problem.  suppose we have two forecasts, A and B, and a loss measure can we test whether B is significantly better?

. if the average loss of A is above that of B, how

L(⋅)

a difference over   forecasts may be luck. we need a standard error for it.

τ

### testing forecasts  
*[L5 · slide 50]*

testing accuracy: the loss differential.

for each target date, the difference between the two losses, and its average:

d   ≡t

A L(e  ) −t

B L(e  ), t

dˉ

≡

1 τ

d ∑ t t∈T

Definition (Diebold–Mariano test).  the DM test tests equal expected loss,

H   :0 E(L(e  )) =t

A

E(L(e  )),  i.e. E(d  ) =

t

B t

0,

H   :A E(d  ) =t  0

it works for a broad range of losses (MAE, MSE, …), though it is typically used to compare MSEs. sign: A did worse.

when

d   >t

0

//  ,  : the errors of the two forecasts of the same   · Diebold and Mariano (1995), Journal of Business and Economic Statistics

y  t

A e  t

B e  t

### testing accuracy: the DM statistic  
*[L5 · slide 51]*

a  -ratio for the mean loss differential:

t

DM ≡

dˉ se dˉ ( )

,

se dˉ

( ) =

2 /τσ^d

,

under H   :

0 DM ∼ N (0, 1) in large samples

divide by the standard error of the mean  , not by the standard deviation of

d  t

dˉ

is the long-run variance of   (next slide). for

d  t

2 σ^d just the sample variance of

d  t

h = 1

it is

σ^d dividing by   alone makes would almost never reject

DM

too small by a factor

τ

: it

### testing forecasts  
*[L5 · slide 52]*

testing accuracy: DM, step 1 of 4.

step 1. Apple, one month ahead: the errors of the AR(1) (A) and of the historical mean (B), month by month:

A e   =t

y   −t

A y^t

,

B e   = t

y   −t

B y^t

forecast error e_t (% points)

B: mean

A: AR(1)

// Apple, h = 1, rolling window,   = 116 target months, AR(1) (A) against the historical mean (B), squared loss, % points squared

τ

### testing forecasts  
*[L5 · slide 53]*

testing accuracy: DM, step 2 of 4.

step 2. the loss of each error, here squared:

A L(e  ) =t

A 2 (e  ) , t

B L(e  ) = t

B 2 (e  )t

the means on the right are the two MSFEs.

squared error e_t² (% points squared)

mean loss

B: mean

A: AR(1)

B 14.4

15 A 12.8

// Apple, h = 1, rolling window,   = 116 target months, AR(1) (A) against the historical mean (B), squared loss, % points squared

τ

### testing forecasts  
*[L5 · slide 54]*

testing accuracy: DM, step 3 of 4.

step 3. subtract, month by month, and average:

d   =t

A 2 (e  ) −t

B 2 (e  ) , t

dˉ

=

1 τ

d ∑ t t

d   <t

0

: A did better that month.

d_t = e²(A) − e²(B) (% points squared)

mean d̄

d_t

mean d̄ = -1.67

// Apple, h = 1, rolling window,   = 116 target months, AR(1) (A) against the historical mean (B), squared loss, % points squared

τ

### testing forecasts  
*[L5 · slide 55]*

testing accuracy: DM, step 4 of 4.

step 4. is   far from zero? scale it by its standard error:

dˉ

DM =

dˉ se dˉ ( )

,

se dˉ

( ) =

2 /τσ^d

d_t = e²(A) − e²(B) (% points squared)

mean d̄

d_t

mean d̄ = -1.67

DM = -1.93

−6

// Apple, h = 1, rolling window,   = 116 target months, AR(1) (A) against the historical mean (B), squared loss, % points squared ·   = -1.67,

= 0.86, DM = -1.93, two-sided p = 0.053 · the bar on the right:

, a 95% interval for

se dˉ ( )

se dˉ ( )

E(d  )t

±dˉ

1.96

τ

dˉ

### testing accuracy: the long-run variance  
*[L5 · slide 56]*

h

-step forecasts made one period apart share

h − 1

future

shocks. for optimal forecasts the overlap stops at lag with estimated or misspecified models, check the ACF: the minimum.

h − 1

; is

h − 1

≡γ^k

1 τ

τ

∑ t=k+1

(d   − t

dˉ )(d

t−k

−

dˉ ),

2 σ^d

≡

+γ^0

2

h−1

(

∑ k=1

1 −

k h

γ^k )

in practice: regress   on a constant with Newey–West (HAC) standard errors, the DM statistic.

d  t lags. the  -statistic on the constant is

h − 1

t

γ^k

//  : the sample autocovariance of   at lag   · the weights them · Harvey, Leybourne and Newbold sum the   with weight 1

k γ^k

d  t

1 − k/h

are Newey–West’s: they keep   positive, and the homework 2 code uses

2 σ^d

### testing accuracy: the loss differential over time  
*[L5 · slide 57]*

Apple, AR(1) against the historical mean, squared loss:

d   =t

(e

AR(1) 2 t

) −

(e

mean 2 ) t

d_t = e²(AR(1)) − e²(mean), % points squared; dashed: mean d̄

h = 1

h = 6

target month

// AR(1) vs mean, rolling window,   in % points squared (  in its square) · h = 1:   = 116,   = -1.67,   = 86.48, first-order

d  t

γ^0

γ^0

τ

dˉ

autocorrelation 0.08 · h = 6:   = 111,   = -0.20,   = 2.68, first-order autocorrelation 0.10 · a few large months dominate both panels; whether the overlap shows up is a question for the ACF, next slide

γ^0

τ

dˉ

### testing accuracy: the autocorrelation of d  
*[L5 · slide 58]*

=ρ^k

γ^k γ^0

,

can be nonzero for k ≤

h − 1 even for optimal forecasts

autocorrelation of d_t; band ±1.96/√τ

h = 1: no lag enters the LRV

h = 6: lags 1 to 5 enter the LRV

10 11 12

10 11 12

lag

lag

h = 6

at the overlap can make the first five lags nonzero. for optimal forecasts it stops there; ours are estimated, so look at the ACF: its band at both horizons, so

lags is the minimum. here every bar is inside

lags is enough.

h − 1

h − 1

// bands:

±1.96/

τ

· lags up to

h − 1

in the accent colour

### testing accuracy: three denominators  
*[L5 · slide 59]*

dˉ the same  , three ways to scale it. only statistic. dropping the overlap can overstate it, here −1.27 against −1.21:

hides almost any difference; ignoring

dˉ DM = /

2 /τσ^d

is a DM

τ

quantity

τ

dˉ (% points squared)

γ^0

LRV

=

+γ^0

2

5 ∑k=1

(1 −

γ^k k/6)

dˉ /

dˉ /

dˉ /

/τγ^0

(no HAC)

LRV

(  alone, no

σ^d

τ

)

LRV/τ

= DM

MDM (HLN),

t(110)

// AR(1) vs mean, h = 6, rolling window ·

d   =t

e

2 AR(1)

−

e

constant with Newey-West errors, 5 lags: -1.21

value

2 mean

in % points squared · DM checked against the  -statistic of an OLS of   on a

d  t

t

p (two-sided)

### testing forecasts  
*[L5 · slide 60]*

testing accuracy: small samples.

Harvey, Leybourne and Newbold (HLN, 1997) modify the DM statistic so that it is more reliable in small samples:

M DM ≡ DM ⋅

τ + 1 − 2h + h(h − 1)/τ τ

they compare it to the N (0, 1)

t(τ − 1)

distribution instead of the

the factor is below 1 and falls with  : in small samples understates the long-run variance, more so with more overlap

h

2 σ^d

h

//  : the forecast horizon ·  : the number of forecasts · HLN (1997), International Journal of Forecasting · homework 2 asks for the plain DM statistic against relative to   and shrinks as   grows

: MDM is the same statistic times this factor, with   critical values. the factor is close to 1 when   is small

N (0, 1)

h

h

τ

t

τ

### testing forecasts  
*[L5 · slide 61]*

testing accuracy: Apple, AR(1) against the rest.

d   =t

A 2 (e  ) −t

B 2 (e  ) , t

M DM =

DM ⋅

τ +1−2h+h(h−1)/τ τ

∼

t(τ − 1) under H  0

comparison

h = 1

h = 3

h = 6

h = 12

AR(1) vs mean

-1.93 (0.057)

0.36 (0.719)

-1.15 (0.252)

0.78 (0.438)

AR(1) vs RW

-1.41 (0.161)

-2.25 (0.026)

-3.07 (0.003)

-3.12 (0.002)

AR(1) vs AR(6) (nested)

-2.00 (0.048)

-1.19 (0.235)

-0.77 (0.443)

-0.04 (0.970)

// A is listed first; cells: MDM (p) · negative: AR(1) has the smaller MSFE ·   = 116, 114, 111, 105 at h = 1, 3, 6, 12

; rolling window; squared loss; MDM with Newey-West weights, h − 1 lags; two-sided p from

τ

d   =t

A L(e  ) −t

B L(e  )t

A is listed first: a positive MDM means A had the larger average loss. every row compares a small model with a larger c = 0 one (the mean is an AR(1) with ϕ = 1 the mean and no change are conservative, its win over the AR(6) is the one to doubt. hold that thought.

ϕ = 0 , ). DM leans toward the small model: the AR(1)’s wins over

, no change one with

t(τ − 1)

·

### testing forecasts  
*[L5 · slide 62]*

testing accuracy: every horizon.

reject H   at 5% when ∣M DM ∣ >

0

t

0.975

(τ −

1) ≈ 1.98

MDM (negative: AR(1) has the smaller MSFE)

AR(1) vs mean

AR(1) vs RW

AR(1) vs AR(6), nested

horizon h (months)

// horizons where MDM rejects at 5% (two-sided, 7, h = 8, h = 9, h = 11, h = 12 · AR(1) vs AR(6): h = 1 · dotted lines:

t(τ − 1)

), rolling window: AR(1) vs mean: none · AR(1) vs RW: h = 3, h = 4, h = 5, h = 6, h =

±t

0.975

(τ   − h

1)

, from 1.981 (h = 1) to 1.983 (h = 12)

### testing accuracy: not rejecting is not equal  
*[L5 · slide 63]*

failing to reject are equally good:

H  0

is not evidence that the two forecasts

with few forecasts,   is noisy and the test has little power

dˉ

“the DM test does not reject, so the LASSO and OLS forecasts are equivalent” is wrong: absence of evidence is not evidence of absence

dˉ

report   with its interval, not only the p-value ±dˉ

se dˉ ( )

1.96

and look at the plot of  : the test assumes   is covariance dˉ stationary, and one crisis can dominate  .

d  t

d  t

### testing forecasts  
*[L5 · slide 64]*

DM misuse: forecasts, not models.

remark. the DM test is widely misused. it is a test of forecasts, not of forecasting models:

it can tell you whether one model produced a forecast that is statistically better than the other model’s forecast

because it ignores estimation error, it cannot tell whether one model is a better forecaster than the other model

that’s not a problem if you’re testing, say, survey forecasts, but it is a problem if you’re trying to choose a forecasting model

Giacomini and White (2006) forecasting methods, which relies on rolling estimates to create the forecasts

have a related test for comparing

### testing forecasts  
*[L5 · slide 65]*

DM misuse: nested models.

warning: the test suffers important size distortion if you compare a model with a nested model!

nested: B is A plus extra terms, like AR(1) inside AR(6). homework 2’s AR(3) and AR(6) are nested too: HW2 asks for plain DM, so report it and note this caveat

if the extra coefficients are truly zero, the two forecasts coincide in population and   has no variance to standardize:

d  t

DM is not

N (0, 1)

in samples, the big model pays for estimating those zeros, so its MSFE is higher on average and DM leans toward the small model

the fix: Clark and West (2007) add back the noise term before testing, one-sided:

=f^t

A 2 (e  ) −t

B 2 [(e  ) −t

A −y^t (

B 2 y^t ) ]

// A: the small model · B: the large model that nests it · test

E(

) =f^t

0

against

E(

) >f^t

0

with the same HAC standard error · with our fixed

rolling window, DM still compares the two methods (A.13); Clark–West asks whether the extra lags help in population

### combining forecasts: the portfolio analogy  
*[L5 · slide 66]*

rather than trying to pick the “best” forecasting model, another approach is to combine the forecasts from various models:

c y^t+h∣t

=

M

∑ m=1

w

m m y^t+h∣t

,

M

∑ m=1

w   = m

1

think of portfolio theory: rather than just choosing the “best” risky asset, we should be able to do better with an optimal portfolio of risky assets

theory tells us that “optimal” weights covariance matrix of the forecast errors of the various models

depend on the

w  m

//  : the number of forecasts combined ·

M

w  m

: the weight on forecast

m

### combining forecasts: the average is hard to beat  
*[L5 · slide 67]*

as HMPY 7.4 note, optimal weights usually don’t work well in practice, perhaps because the covariances (like forecast performance generally) are unstable over time

forecast models often have similar forecast errors (the stock market drop in 2020Q1 and the recovery in 2020Q2). when errors are strongly positively correlated, the gains from optimal weights are small

Remark.  the average forecast across models, often hard to beat! the forecast combination puzzle: equal weights estimate nothing, the same logic as shrinkage in lecture 03.

, is

w   =m

1/M

### testing forecasts  
*[L5 · slide 68]*

combining forecasts: Apple.

c y^t+h∣t

=

mean

1 y^t+h∣t ( 3

+

AR(1) y^t+h∣t

+

AR(6) y^t+h∣t

)

h

mean

AR(1)

AR(6)

average of the three

// RMSFE in % points, rolling window · average = equal weights 1/3, no estimated weights · correlation of the AR(1) and AR(6) forecast errors at h = 1: 0.96

read the table: where does the average sit relative to its three parts, and why does correlation between the errors matter?

### encompassing: the definition  
*[L5 · slide 69]*

still another approach to selecting a forecasting model: test whether ex post there could have been gains from some weighted combination of forecasts.

Definition (forecast encompassing).  given two forecasts A and B, A forecast encompasses B if, ex post, no linear combination

λ =y^t

A +y^t (1 − λ)

B y^t λ

would have a lower MSE than A alone,

λ = 0

.

//  : the weight on B

λ

### testing forecasts  
*[L5 · slide 70]*

encompassing: the condition.

Fact.  we cannot improve on

MSE  A

if and only if

A E(e   (e   − t

A t

B e  )) =t

0

the MSE-minimizing weight on B is proportional to this expectation, so it is zero exactly when the condition holds

an efficiency condition on the forecast errors: forecast A already makes use of all the information in forecast B

this is similar to the test of conditional coverage for VaR and ES (lecture 02)

### encompassing: the HLN test  
*[L5 · slide 71]*

HLN show how to adapt their modified DM statistic to testing forecast encompassing (Harvey, Leybourne and Newbold, 1998). keep

, and substitute

and the

t(τ − 1)

M DM

d   ≡t

A (e   −t

B e  ) ⋅ t

A e  t

H  0

: A encompasses B,

E(d  ) =t

0

H  A E(d  ) >t : M DM

is above the 95% quantile of

t(τ − 1)

0

, B adds information to A. one-sided: reject when

E(d  ) <t 0 question we ask

would call for a negative weight on B: not the

// HLN (1998), Journal of Business and Economic Statistics · the does not say which side: the test is one-sided by construction; if you report a two-sided p, say so (when half of it)

h − 1

overlap and the long-run variance are handled as before · homework 2

M DM > 0

the one-sided p is

### testing forecasts  
*[L5 · slide 72]*

encompassing: Apple.

d   =t

A (e   −t

A B e  ) e  , t t

H   :

0 E(d  ) =t

0, H   :A E(d  ) >t

0

H

0

h = 1

h = 3

h = 6

h = 12

AR(1) encompasses AR(6)

AR(6) encompasses AR(1)

AR(1) encompasses mean

-1.16 (0.875)

-0.02 (0.507)

0.25 (0.401)

0.46 (0.324)

2.46 (0.008)

2.03 (0.022)

1.53 (0.064)

0.74 (0.229)

0.77 (0.222)

0.89 (0.189)

-1.01 (0.843)

0.94 (0.175)

// A is listed first; information) · cells: MDM (p) · ex post weight on AR(6) in the first row, 0.11, h = 12: 0.47

d   =t

A (e   −t

A B e  ) e t t

; rolling window; MDM with Newey-West weights, h − 1 lags; one-sided p from

t(τ − 1)

, H :

A E(d ) >t

0

(B adds

=λ^

∑ A A

e (e −

B ∑ A e )/

(e −

e )B 2

: h = 1: -0.38, h = 3: -0.01, h = 6:

read the table: which way does the information flow? with =f^t squared loss, Clark–West’s nested-model test (A.19), and so is homework 2’s “does AR(3) encompass AR(6)?”

, so the first row is the

2d  t

### testing forecasts  
*[L5 · slide 73]*

encompassing: two different questions.

with squared loss, the two tests look at different expectations:

equal accuracy: E((e  ) −t

A 2

B 2 (e  ) ) = t

0,

encompassing: E((e  ) −t

A 2

B A e  e  ) = t t

0

equal accuracy: are the two expected losses the same?

encompassing: does B add anything to A?

so a model can pass one test and fail the other. a forecast with a higher MSE can still carry information the better one lacks; then a combination beats both

### further reading: optional  
*[L5 · slide 74]*

Timmermann (2018), Forecasting Methods in Finance overview)

(great

Elliott and Timmermann (2016), Economic Forecasting, chapters 14 to 17 and 19

the Real-Time Economics Conference on

(or his whole

tortured data

· Campbell Harvey’s talk )

YouTube channel

Frank Diebold (2015, JBES) sample testing

, with a different view on out-of-

Barbara Rossi on forecasting under instability: Economic Forecasting (2013) Journal of Economic Literature (2021)

,

Handbook of

Zivot and Wang (2006), Modeling Financial Time Series with S- Plus: 6.6 on CUSUM tests, 9.4 and 9.5 on rolling estimation

not return to a mean, and why their forecast bands keep widening


## Appendix (technical details)

### A.1 companion form: a reminder  
*[L5 · A.1]*

an AR(2) in companion form (lecture 04):

y  t y t−1]

=

ϕ  0 0 ]

+

ϕ  1 1

[

[

[

ϕ  2 0 ] [

y y

t−1 t−2]

+

ε  t 0 ] [

two steps ahead, element is

E  (Y t

) =

t+2

(I + F ) a + F Y t

, whose first

2

y^t+2∣t

=

ϕ  (1 +0

ϕ  ) +1

2 (ϕ   +1

ϕ  ) y   + t

2

ϕ  ϕ   y 1 2

t−1

the same number as iterating: y^t+1∣t

ϕ  y   +1 t

ϕ   +0

2 t−1

ϕ  y

=

.

y^t+2∣t

=

ϕ   +0

ϕ

1y^t+1∣t

+

ϕ  y 2 t

with

//

F =2

2 1

ϕ   + ϕ 2 ϕ  1

[

ϕ  ϕ 1 2 ϕ  2 ]

· lecture 04, “companion form” slides

### A.2 direct projection: why the errors overlap  
*[L5 · A.2]*

for an AR(1) with known  , the  -step error collects the shocks still to come:

ϕ

h

y

−t+h

y^t+h∣t

=

ε

+t+h

ϕ ε

t+h−1 ⋯ + ϕ +

h−1

ε

t+1

the error made at   and the one made at ε of them

, … , ε

h − 1

:

t+h

t+2

t

t + 1

share the shocks

errors   or more periods apart share none

h

h

so the  -step errors are an MA( h − 1

, uncorrelated beyond

h − 1

): autocorrelated up to lag

OLS standard errors assume no autocorrelation. HAC standard errors with holds for the loss differential   of the DM test.

lags allow for exactly this overlap. the same

h − 1

d  t

### A.3 local projections: the name  
*[L5 · A.3]*

run the direct projection for

h = 0, 1, 2, …

on a variable  :

x  t

y

=t+h

α   +h

β   x   +h t

′ γ  W   +h t

u

t+h

the sequence an impulse response without a VAR (Jordà, 2005)

traces how   responds over time to  :

, …

,

x

y

β^0 β^1 β^2 ,

each horizon is its own “local” regression, hence local projection

Montiel Olea and Plagborg-Møller (2021): with lags of the variables among the controls robust standard errors work, even at long horizons

, ordinary heteroskedasticity-

W  t

//

W  t

: control variables, typically lags of   and

y

x

### A.4 OLS: the best linear predictor  
*[L5 · A.4]*

the population coefficients of the direct projection solve

β   =h

arg

min b

E((y

′ t+h X b) ) = t

−

2

′ −1 E(X  X  ) E(X   y t

t

t

t+h

)

′ X  β h t

is the best linear predictor of

y

t+h

given  , whatever

X  t

the true dynamics: no AR or VAR has to be right

OLS estimates   consistently under stationarity

β  h

“best linear unbiased” needs more: with lagged   among the regressors, OLS is biased in finite samples (lecture 04, A.11)

y

### A.5 Campbell–Thompson: the restrictions  
*[L5 · A.5]*

theory says a higher dividend yield means a higher expected return, expect a positive premium. so:

, and that investors hold stocks only if they

β > 0

CT r^t+1∣t

=

max {0,

r~ t+1∣t

},

r~ t+1∣t

=

β^t +

(d   − p  ) t

t

α^t rˉt

{

> 0

β^t if otherwise

sign restriction: a slope with the wrong sign is set to zero, which leaves the historical mean

floor: a negative forecast is set to zero

both cut the worst forecasts of an unrestricted regression; neither uses future data

in our expanding window the slope never turns negative, so only the floor can bind: the two forecast lines almost coincide

// Campbell and Thompson (2008) impose these on excess returns; we apply them to real returns · source design: their section 2

### A.6 Campbell–Thompson: is R²OS significant?  
*[L5 · A.6]*

0

2 R   >OS is the same as a lower MSFE than the mean. testing it is a DM question, with a twist: the regression nests the mean (

), so Clark–West is the right test.

β = 0

2 R   =OS

1 −

MSFE

DP

MSFE

mean

,

f^t

=

(e

mean 2 t

) −

[(e

DP 2 t

) −

(   −rˉt

r^t+1∣t

2 ) ]

forecast

DP

DP-CT

2 R  OS

-1.64%

-1.53%

MDM vs mean (p)

Clark-West (one-sided p)

0.44 (0.664)

0.41 (0.683)

0.68 (0.249)

0.70 (0.243)

// annual real log S&P return, forecasts of 1927 to 2025,   = 99 years, expanding window · MDM: positive = larger loss than the mean · Clark-West: the mean is nested in DP (slope 0), H : DP forecasts better · real returns, not excess returns

A

τ

### A.7 forecast bands: the Gaussian formula  
*[L5 · A.7]*

h

the  -step error of an AR is a weighted sum of future shocks, with the IRF as weights (lecture 04, A.10):

y

−T +h

y^T +h∣T

=

h−1

∑ j=0

ψ   ε

j T +h−j

,

Var =

2

σ

h−1

∑ j=0

2 ψ j

ε

if the   are i.i.d. ±1.645 band is

N (0, σ )2 standard deviations

, the error is normal, and the 90%

σ the formula treats   and   as known: estimation error is ignored

ψ  j

the simulation replaces the normal by the residuals, and the known   by draws

β∗

β

### A.8 simulation: drawing the coefficients  
*[L5 · A.8]*

in large samples the OLS estimates are approximately normal around the true coefficients:

β^ ∼

a N (β, Σ),

=Σ^

σ^2

′ (X X)

−1

for an AR

∗ N (  ,

β   ∼s

β^ Σ^

so draw estimated

)

: a coefficient vector we could have

once per path: a path is the future under one model. a new draw every period would describe a model whose coefficients change over time, which is not the uncertainty we mean

∗ β  s

check that   is stationary (every eigenvalue of the companion matrix   built from it inside the unit circle); if not, draw again

F

//  : the regressor matrix of the AR (a constant and   lags) ·  : the residual variance

X

p

σ^2

### A.9 bootstrap: when residuals are not i.i.d  
*[L5 · A.9]*

block bootstrap. draw a random start   and use a block of consecutive residuals: ε~ T +b

ε~ T +1

, … ,

, … ,

ε^k+1

ε^k+b

) =

)

(

(

k

b

it keeps the dependence within each block, such as calm and turbulent stretches.

filtered bootstrap. with a volatility model   (lecture 10), standardize, resample, then rescale by the forecast volatility:

σ^t

=z^t

ε^t σ^t

,

ε~ T +k

=

σ^T +k∣T z~

T +k

the shape comes from the data, the current level of volatility from the model.

//  : the block length ·  : a draw with replacement from the

b

z~

z^t

### A.10 Theil’s U: the relative-change form  
*[L5 · A.10]*

for a one-step forecast of a level, Theil’s   compares relative errors with those of the no-change forecast:

U  2

U   =2

∑t

∑t

y^t+1

(( ((y

− y

)/y  ) t t+1 2 − y  )/y  ) t t

t+1

2

the denominator is the no-change forecast’s relative error, so U   <2

beats the random walk

1

relative errors weight each date by the scale of the series at that date

without the division by  ,   becomes on the main slide

y  t U  2

RMSE

model

/RMSE RW

, the form

### A.11 k-fold CV: when it works for autoregressions  
*[L5 · A.11]*

write an AR( ) as a regression on its own lags:

p

y   =t

ϕ   +0

ϕ  y

1 t−1 ⋯ + ϕ  y

+

p t−p

+

ε  , t

E(ε  ε  ) = t s

0 for t = s

(y  ; y t

, … , y

t−1

each row uncorrelated, leaving rows out at random does not leak information through

is one observation. if the errors are

t−p

ε

)

Bergmeir, Hyndman and Koo (2018, Computational Statistics and Data Analysis) show that  -fold CV is then valid, and often better than a single holdout

k

it fails when the model leaves autocorrelation in the errors: too few lags, or a series that is not a pure AR. check the residual ACF first

### A.12 TimeSeriesSplit: windows in scikit-learn  
*[L5 · A.12]*

1 2 3 4 5 6 7 8

from sklearn.model_selection import TimeSeriesSplit

tscv = TimeSeriesSplit(n_splits=5)                      # expanding: each training set grows tscv = TimeSeriesSplit(n_splits=5, max_train_size=60)   # rolling: at most 60 observations tscv = TimeSeriesSplit(n_splits=5, gap=h - 1)           # skip h - 1 observations before each test block

for train, test in tscv.split(y): ...   # fit on y[train], forecast y[test]

the default is the expanding window; max_train_size makes it rolling

each test block comes after its training set: no leakage

the test blocks pool several horizons: for  -step evaluation, score each horizon separately

h

### A.13 Giacomini–White: comparing methods  
*[L5 · A.13]*

a forecasting method is the model and the way it is estimated, including the window length  . Giacomini and White (2006) test

R

H   :0 E(d

t+h G  ) =t

∣

0

: information at the forecast date, such as recent

G  t performance. the unconditional version is a DM test on the rolling forecasts

with a fixed rolling  , estimation error never vanishes, so it is part of what is compared: the question becomes “which method forecasts better?”

R

it also works for nested models, because the estimation noise keeps the two forecasts apart

// Giacomini and White (2006), Econometrica ·

d

t+h

: the loss differential for the target

t + h

### A.14 CUSUM: the idea  
*[L5 · A.14]*

estimate on an expanding window and record each standardized one-step forecast error, the recursive residual  . then add them up:

w  t

W   =t

1 σ^

t

w s

∑ s=k+1

w  t if the model is stable, the   have mean zero and around zero inside known bands

W  t

wanders

after a break the forecasts go wrong in one direction, and drifts out of the bands

W  t

CUSUMSQ sums the squared  : it detects a change in the error variance

w  t

// Brown, Durbin and Evans (1975) ·  : the number of coefficients, so the first window has   observations · Zivot and Wang, chapter 6.6

k

k

### A.15 break tests: a known date  
*[L5 · A.15]*

if we suspect a break at a known date, estimate before and after, and compare with one regression over the whole sample (Chow, 1960):

F =

(SSR

pooled

− SSR   − SSR  )/k

2 (SSR   + SSR  )/(T − 2k)

a large   says the coefficients differ across the two periods

F

with an unknown date, take the largest   over all candidate dates (Quandt, Andrews 1993); the critical values are then larger

F

several breaks: Bai and Perron (1998)

//

SSR

: sum of squared residuals · 1 and 2: the samples before and after the break ·  : the number of coefficients

k

### A.16 long-run variance: why autocovariances add up  
*[L5 · A.16]*

the variance of a mean of   correlated terms counts every pair:

τ

Var( ) =dˉ

1 τ 2

τ

τ

∑ s=1

∑ t=1

Cov(d  , d  ) ≈ s

t

1 τ

(

γ   + 0

2

γ  ) ∑ k k≥1

=

2 σ  d τ

with no autocorrelation only the diagonal survives: usual formula

γ  /τ0

, the

positive autocorrelation: neighbours move together, so the suggests mean is noisier than

γ  /τ0

h

for optimal  -step forecasts, stops there. with estimated or misspecified models, check the ACF:

is the minimum

, so the sum

beyond

h − 1

γ =k

0

h − 1

//

γ   =k Cov(d  , d

t

t−k

)

·  : the long-run variance

2 σ  d

### A.17 DM: a regression on a constant  
*[L5 · A.17]*

1 2 3 4 5 6

import numpy as np import statsmodels.api as sm

d = eA**2 - eB**2                                       # loss differential, squared loss res = sm.OLS(d, np.ones_like(d)).fit(cov_type="HAC", cov_kwds={"maxlags": h - 1}) dm = res.tvalues[0]                                     # the DM statistic

dˉ the constant’s estimate is  ; its HAC standard error is 1 − k/h with Newey–West weights

2 /τσ^d

with these settings statsmodels gives exactly our DM statistic

for encompassing, use d = (eA - eB) * eA and a one-sided p-value

### A.18 DM: two weightings of the autocovariances  
*[L5 · A.18]*

HLN (rectangular):    =σ^d

2

+γ^0

2

h−1

∑ k=1

γ^k

,

Newey–West:    =

2 σ^d

+γ^0

2

h−1

(

∑ k=1

1 −

k h

γ^k )

for

h = 1

both are

γ^0

the rectangular sum matches the MA( but in small samples it can turn negative

h − 1

) structure exactly,

the Newey–West weights shrink the far lags and keep the variance positive; this course uses them

HLN’s factor was derived for the rectangular sum; with Newey– West weights we use it as an approximation, together with the t(τ − 1)

reference

### A.19 Clark–West: the nested-model fix  
*[L5 · A.19]*

if B nests A and the extra coefficients are zero, B’s forecast is A’s plus noise, so West (2007) remove that noise, then test B e   −t

A B 2 −y^t E(( y^t ) ) ) >f^t E( 0 . as

, this is the encompassing test:

. Clark and B A =y^t −y^t

B 2 E((e  ) ) ≈ t

A 2 E((e  ) ) + t

A 2 (e  ) −t

B 2 [(e  ) −t

A −y^t (

B 2 y^t

) ] =

2 e  (e   −

A t

A t

B e  )t

A e  t =f^t

h

MDM

p (two-sided)

Clark-West

p (one-sided)

// nested pair AR(1)   AR(6) · A = AR(1), B = AR(6); rolling window; squared loss · MDM: B 2 −t

· Clark-West:

sided p from

t(τ − 1)

A 2 −t

f   =t

[e

e

⊂

, Newey-West weights, h − 1 lags, no HLN factor, one-sided p from N(0,1), H : AR(6)

A

d   =t

e

A 2 −t

e

B 2 t

, Newey-West weights, h − 1 lags, two-

forecasts better · with squared loss, Clark-West’s   is twice the encompassing   of ‘AR(1) encompasses AR(6)’: the same test (HLN 1998 ENC- T); the two columns differ only by the MDM factor and

vs N(0,1)

t(τ − 1)

d  t

B 2 A −y^t y^t ) ] ( f  t

### A.20 combining forecasts: optimal weights  
*[L5 · A.20]*

two forecasts with error variances  , the combined error is smallest at

(1 − λ)e +A

λeB

2 σ  A

2 σ  B

and covariance

σ  AB

.

, and its variance is

λ =∗

2 A

σ   − σ AB 2 σ   + σ   − 2σ AB B

2 A

the same algebra as the minimum-variance portfolio of two assets (Bates and Granger, 1969)

when the two errors are nearly the same, highly correlated and of similar size, the denominator is small and   is very noisy

Var(e −A

e )B

λ^∗

estimated weights add estimation error;

λ = 1/2

adds none

### A.21 encompassing: the proof  
*[L5 · A.21]*

the combined error is

λ e   =t

y   −t

λ =y^t

A e   −t

A λ(e   −t

B e  )t

, so

λ 2 E((e  ) ) = t

A 2 E((e  ) ) − t

A 2λ E(e  (e   − t

A t

B e  )) +t

minimized at

λ =∗

A t

B A E(e  (e   − e  )) t t B 2 E((e   − e  ) ) t

A t

2

λ E((e   −

A t

B 2 e  ) ) t

exactly when

0

λ =∗ beats A

A E(e  (e   − t

A t

B e  )) =t

0

: then no combination

otherwise a small weight of the same sign lowers the MSE, so A does not encompass B ■

### A.22 encompassing: the VaR analogy  
*[L5 · A.22]*

both tests ask whether what is left over can be predicted from information we had:

VaR, conditional coverage:

encompassing:

E(I − α ∣ Z  ) = 0 t B E(e   (e   − e  )) = 0 t

t,α A t

A t

a good VaR has hits   that occur with probability   and cannot be predicted from yesterday’s hit (lecture 02)

I  t

α

an encompassing forecast has errors that cannot be predicted from the other forecast’s information, e −t

B −y^t

B e   =t

A y^t

A

//

I

t,α

: 1 if the loss exceeds the VaR on day   ·  : any variable known at

t

Z  t

t − 1

, such as yesterday’s hit ·  : the tail probability, e.g. 5%

α

### A.23 Mincer–Zarnowitz: forecast efficiency  
*[L5 · A.23]*

regress the outcome on the forecast:

y

=t+h

α + β

y^t+h∣t

+

u

t+h

,

H   :

0 α = 0, β = 1

an efficient forecast is unbiased and cannot be improved by a β   =1 linear rescaling: lecture 03’s “perfect world”, 1

and

β   =0

0

β < 1

: the forecast moves too much, shrink it toward its mean

β = 1 the mean-error test is the special case constant. both need HAC standard errors with

: regress   on a h − 1

lags

e  t

forecast

AR(1)

AR(1)

mean

mean

h

α^

(% points)

β^

Wald p,

α = 0, β = 1

3.05 (0.94)

0.61 (0.13)

11.66 (4.07)

-0.51 (0.52)

9.50 (3.16)

-0.24 (0.40)

13.19 (4.23)

-0.72 (0.54)

//

rv

=t+h

α + β

rv^ t+h∣t

+

u

, rolling window, Newey-West standard errors (h − 1 lags) in parentheses, Wald

2 χ (2)

### A.24 fan charts: do the bands cover?  
*[L5 · A.24]*

a fan chart is a forecast too. simulate the band at each origin of the rolling window and count the outcomes inside:

coverageh

=

1 τ  h

1{q ∑ 0.05,t t

≤

y

≤t+h

q

0.95,t

} against 0.90

h

// share of realized 114, 111, 105

rv

t+h

50% band

90% band

inside the AR(1) residual-bootstrap band (one   draw per path, 1000 paths per origin), rolling window,   = 116,

τ

β∗

//

q

,

q

0.05,t

0.95,t should also not cluster

: the band made at origin   for the target

t

t + h

·

1{⋅}

: 1 if inside, 0 otherwise · as in a VaR backtest (lecture 02), the misses

---

# Part 6: Unit Roots and Cointegration

### references  
*[L6 · slide 2]*

1.

Hurn, Martin, Phillips and Yu (2020), Financial Econometric Modeling (HMPY)

section 4.1 for stationarity

sections 5.1 to 5.4 for unit roots

sections 6.1 to 6.5 for cointegration and VECMs

2.

Ruppert and Matteson (2015), Statistics and Data Analysis for Financial Engineering

section 12.10 for unit-root tests

chapter 15 for cointegration and VECMs

3.

Tsay (2010), Analysis of Financial Time Series

section 2.7 for unit roots

sections 8.5 and 8.6 for cointegrated VARs and VECMs


## non-stationarity

### non-stationarity  
*[L6 · slide 5]*

stationarity: a reminder.

Definition (strict stationarity).  lecture 04 defined it. the joint distribution of any stretch of the series does not depend on where it starts:

{x  }t

(x  , x t

t−1

, … , x

d ) t−H =

(x  , x s

s−1

, … , x

s−H

) for all t, s, H

Definition (covariance stationarity).  the mean, the variance and the autocovariances do not depend on  :t

E(x  ) =t

μ,

Var(x  ) =t

γ  , 0

Cov(x  , x

t

t−h

) =

γ   for all t h

the third condition matters: constant means and variances are not enough. so far, every time series model in this course has been for stationary series.

μ //  : same distribution ·  : how many lags the stretch covers ·  : the mean ·  : the variance ·  : the autocovariance at lag  , a

H

h

γ  h

γ  0

d =

function of   only · all are unconditional moments

h

### non-stationarity  
*[L6 · slide 6]*

stationarity: a picture, step 1 of 3.

step 1, the mean. take the values of all the paths at one date. their average is the same at every date:

E(x  ) =t

μ for all t

date 50

date 150

at each date: mean

how often

t

ε   ∼t N (0, 1) // a stationary AR(1), -0.02 at date 50, 0.02 at date 150 · in theory

+t−1

0.8 x

x   =t

,

ε  t

· 5,000 simulated paths, 40 drawn · navy: date 50, amber: date 150 · mean across the paths: μ = 0

at every date

### non-stationarity  
*[L6 · slide 7]*

stationarity: a picture, step 2 of 3.

step 2, the variance. the spread of the paths around that average is the same at every date too:

Var(x  ) =t

γ   for all t 0

date 50

date 150

at each date: mean ± 1 s.d.

how often

t

// a stationary AR(1), paths: 2.67 at date 50, 2.82 at date 150 · in theory

ε   ∼t N (0, 1)

+t−1

0.8 x

x   =t

,

ε  t

· 5,000 simulated paths, 40 drawn · navy: date 50, amber: date 150 · variance across the

γ   =0

2.78

at every date

### non-stationarity  
*[L6 · slide 8]*

stationarity: a picture, step 3 of 3.

step 3, the autocovariance. plot each path’s value against its value   periods earlier: the same tilt at every date.

h

Cov(x  , x

t

t−h

) =

γ   for all t h

date 50

date 150

x t

a g a i n s t    − 1

x t

t

5

0

x t − 1

+t−1 // a stationary AR(1), across the paths: 2.11 at date 50, 2.27 at date 150 · in theory

ε   ∼t N (0, 1)

0.8 x

x   =t

,

ε  t

· 5,000 simulated paths, 40 drawn · navy: date 50, amber: date 150 · autocovariance at lag 1

γ   =1

2.22

at every date

### stationarity: strict or covariance, step 1 of 2  
*[L6 · slide 9]*

step 1. slides 6 to 8: strictly stationary too. a second series: from date 100 its shocks turn lopsided, same mean and variance. all three conditions hold:

E(x  ) =t

μ,

Var(x  ) =t

γ  , 0

Cov(x  , x

t

t−h

) =

γ  h

date 50

new shocks

date 150

at each date: mean ± 1 s.d.

how often

t

// no persistence, 50, amber: date 150 · across the 5,000 paths, date 50 then date 150: mean 0.04 and 0.01 · variance 1.02 and 0.97 · autocovariance at lag 1

shocks up to date 100, then lopsided ones (exponential), recentred to mean 0 and variance 1 · navy: date

:

x   =t

ε  t N (0, 1)

-0.02 and -0.02

### stationarity: strict or covariance, step 2 of 2  
*[L6 · slide 10]*

step 2. now compare the whole histograms: one is symmetric, the other lopsided. the distribution depends on the date:

P (x   ≤50

c) = P (x   ≤150

c) for some c :

covariance stationary, not strictly

date 50

new shocks

date 150

at each date: the shape

how often

t

// no persistence, 50, amber: date 150 · skewness across the paths: -0.04 at date 50, 1.85 at date 150 · a strictly stationary series with a finite variance is

shocks up to date 100, then lopsided ones (exponential), recentred to mean 0 and variance 1 · navy: date

:

x   =t

ε  t N (0, 1)

always covariance stationary

### stationarity: the AR(p) condition  
*[L6 · slide 11]*

p

p an AR( ), ∑i=1 of the AR polynomial

ϕ   +0

y   =t

ϕ  y i

t−i

+

ε  t

, is stationary when every root

z

A(z) = 1 − ϕ  z −1

ϕ  z −2

2 ⋯ − ϕ  z =p

p

0

lies outside the unit circle, eigenvalue of the companion matrix of lecture 04 lies inside it.

. equivalently, every

∣z∣ > 1

AR(1): the root is

z = 1/ϕ  1

, so the condition is

∣ϕ  ∣ <1

1

p > 1 p AR( ), ϕ   <∑i 1 is necessary but not sufficient, and i neither necessary nor sufficient

: the sum of the coefficients is not the test. is

ϕ  ∣ <∑i i

1

∣

//  : the constant ·  : the AR coefficients ·  : white noise ·

ϕ  i

ε  t

ϕ  0

A(z)

: the AR polynomial

### stationarity: the echo of a shock, step 1 of 3  
*[L6 · slide 12]*

step 1, an AR(1). a shock at lies outside the unit circle, so the echo fades:

h = 0

h ϕ  1 echoes as  . its root

1/ϕ  1

ψ   =h

h ϕ   →1

0 when ∣z∣ = 1/∣ϕ  ∣ >1

1

r o o t s z

o f

A  z (  )

t h e   e c h o   o f   o n e   s h o c k ,   ψ h

unit circle

real part

h ,   p e r i o d s   a f t e r   t h e   s h o c k

// left: green, every root outside the unit circle; red, a root inside · right:  , the effect of one unit shock on     periods later, drawn up to

∣z∣ · sum of the coefficients 0.8 ·   = 1.25: outside the unit circle

· grey: the earlier steps ·

±4

0.8

ϕ   =1

y h

ψ  h

### stationarity: the echo of a shock, step 2 of 3  
*[L6 · slide 13]*

step 2, a sum that looks wrong. the coefficients sum to less than flips sign and still fades:

, yet both roots lie outside the circle. the echo

−1

ψ   =h

ϕ  ψ

1 h−1

+

ϕ  ψ

2 h−2

→

0

r o o t s z

o f

A  z (  )

t h e   e c h o   o f   o n e   s h o c k ,   ψ h

unit circle

real part

h ,   p e r i o d s   a f t e r   t h e   s h o c k

// left: green, every root outside the unit circle; red, a root inside · right:  , the effect of one unit shock on     periods later, drawn up to

· sum of the coefficients -1.2 ·   = 1.29: outside the unit circle

· grey: the earlier steps ·

ϕ   =1 −0.6, ϕ   =2 −0.6

±4

∣z∣

y h

ψ  h

### stationarity: the echo of a shock, step 3 of 3  
*[L6 · slide 14]*

step 3, a sum that looks safe. the coefficients sum to less than  , yet both roots lie inside the circle. the echo swings wider and wider:

1

∣z∣ < 1  ⇒  ∣ψ  ∣ →h ∞ :

not stationary

r o o t s z

o f

A  z (  )

t h e   e c h o   o f   o n e   s h o c k ,   ψ h

unit circle

real part

explodes

h ,   p e r i o d s   a f t e r   t h e   s h o c k

// left: green, every root outside the unit circle; red, a root inside · right:  , the effect of one unit shock on     periods later, drawn up to

· sum of the coefficients 0.3 ·   = 0.91: inside the unit circle

· grey: the earlier steps ·

1.5, ϕ   =2 −1.2

ϕ   =1

±4

∣z∣

y h

ψ  h

### non-stationarity: which series are stationary?  
*[L6 · slide 15]*

e u l a v

A

C

B

D

t

t

B and D are stationary. A wanders off and does not come back; C follows a straight line. both are non-stationary, but not of the same kind.

// A:

y   =t

0.05 + y

+t−1

ε  t

· B:

y   =t

ε  t

· C:

y   =t

0.05t + u  t

,

u   =t

0.7u

+t−1

ε  t

· D:

y   =t

0.9y

+t−1

ε  t

· the same shocks

ε   ∼t N (0, 1)

,

T = 200

, simulated

### non-stationarity  
*[L6 · slide 16]*

non-stationarity: the signs.

signs that a series is probably non-stationary:

1.

it grows explosively: infections in a pandemic, asset prices in a bubble, withdrawals in a bank run

2.

it trends up or down in the long run: GDP, stock market indices, the number of Stanley Cups won

3.

its behaviour changes permanently: productivity growth, interest rates?

sometimes it is hard to be sure, so we use statistical tests. but no test is 100% reliable with a finite amount of data: is it a trend, or part of a really long cycle?

### non-stationarity: three ways in an AR  
*[L6 · slide 17]*

there are three ways to make an AR process non-stationary:

add a non-stationary trend: monotonic function of   such as  ,   or

in the equation below, a t

et

t2

t

β(t)

A(z) make the dynamics explosive: some root of unit circle, an explosive root (for an AR(1),

lies inside the ∣ϕ∣ > 1

)

give shocks a permanent effect: a root of unit circle at

, a unit root

z = 1

A(z)

lies on the

y   =t

ϕ   +0

β(t) + ϕ y

+t−1

ε  t

// the equation is case 1 ·  : the constant ·

ϕ  0

β(t)

: a deterministic function of time ·

A(z)

: the AR polynomial of the AR(p) condition

### unit root: the definition  
*[L6 · slide 18]*

Definition (unit root).  an AR( ) has a unit root when solves

p

A(z) = 0 : p

p

z = 1

A(1) = 1 −

ϕ   = i

∑ i=1

0 ⟺   ϕ   =

i

∑ i=1

1

ϕ   =∑i i −1 root at

is not a unit root: for an AR(1), z = −1 , on the circle but not at one.

ϕ = −1

puts the

unit roots are the focus of this lecture.

### AR(1) revisited: φ = 1  
*[L6 · slide 19]*

in lecture 04, substituting the AR(1) ∣ϕ∣ < 1 itself   times gave t−n the constant adds up to

→ ϕ  /(1 −

for ϕ) .

n ϕ y

n

0

0

ϕ y

ϕ   +0

y   =t +t−1 : old shocks fade, and

into

ε  t

ϕ = 1

with substitute back   steps:

t

nothing fades. start from a fixed value   and

y  0

y   =t

y   +0

ϕ   t +0

t

ε s

∑ s=1

shocks have permanent effects: each   stays in   forever, with weight one

y  t

εs

a constant finite mean

ϕ   =0  0

adds up to a linear trend

ϕ  t0

instead of a

the infinite past no longer washes out, so we condition on a starting value y  0

//  : the constant ·  : the AR coefficient ·  : white-noise shocks ·  : how many steps we substitute back

n

ϕ

ε  t

ϕ  0

### AR(1) revisited: a picture  
*[L6 · slide 20]*

y t

φ = 0.5

φ = 0.9

φ = 1

t

ϕ y

y   =t

// before it comes back; at

+t−1

y   =0

,

ε  t

0

, the same shocks

ε   ∼t N (0, 1)

for every   ·

ϕ

T = 200

, simulated · the closer   is to one, the longer the series wanders

ϕ

ϕ = 1

it never has to

### AR(1) revisited: shocks  
*[L6 · slide 21]*

the effect of a shock today on the series   periods ahead is

h

∂y t+h ∂ε  t

=

ϕh

∣ϕ∣ < 1

: it dies out

ϕ

near one: it dies out slowly

ϕ = 1

: it never dies out

e f f e c t   o n y

t  h +

o f   a   u n i t   s h o c k   a t t

φ = 1

φ = 0.99

φ = 0.5

φ = 0.9

h o r i z o n   h

//  : the horizon · the impulse response of lecture 04, for an AR(1)

h

### AR(1) revisited: mean and variance  
*[L6 · slide 22]*

other AR(1) results break down at

ϕ = 1

. for

∣ϕ∣ < 1

,

E(y  ) =t

ϕ  0 1 − ϕ

,

Var(y  ) = t

2 σ  ε 1 − ϕ2

neither formula holds at y  0 ϕ   =0  0 mean when

). given  , a unit-root AR(1) has

ϕ = 1

, and both blow up as

ϕ → 1

(the

E(y   ∣t y  ) =0

y   +0

ϕ  t, 0

Var(y   ∣

t y  ) =0

2 t σ  ε

the variance grows with  , so the series cannot be stationary.

t

//  : the variance of the shocks

2 σ  ε

### Apple: the price  
*[L6 · slide 23]*

in lecture 00 we used Apple’s price to motivate financial econometrics. it is back, to show what non-stationarity does to a regression.

Apple daily close (adjusted), USD

//  : Apple’s daily closing price in USD · its log return is

P  t

r   =t

ln P   −t

ln P t−1

### Apple: the ACF  
*[L6 · slide 24]*

autocorrelation of the daily price

autocorrelation of the daily log return

lag (days)

lag (days)

//

=ρ^k

Corr

(x  , x t

t−k

)

with

x   =t

P  t

(left) or

x   =t

r  t

(right) · band

±1.96/

T

· the price barely forgets its past, the return almost does

### non-stationarity  
*[L6 · slide 25]*

Apple: price on its own lags.

x   =t

ϕ   +0

ϕ  x

1 t−1

+

ϕ  x

2 t−2

+

u  t

lag 1

lag 2

constant

daily price

daily log return

1.022 (0.016)

-0.035 (0.016)

-0.021 (0.016)

0.005 (0.016)

0.030 (0.055)

0.001 (0.000)

sum of lag coefficients

observations

R2

Apple, daily, 05 Jan 2012 to 15 Oct 2026 · OLS with a constant, standard errors in parentheses · price: adjusted close in USD

//  : the price   or the log return   ·  : the error · each lag’s standard error is still valid, but not a test of “the sum equals one”:

r  t

u  t

P  t

x  t

that needs the Dickey–Fuller tables (second part of today)

### spurious regression: what breaks  
*[L6 · slide 26]*

with unit-root data, the usual regression results fail:

spurious regression: regress one random walk on another, independent random walk, and you often find a large  - statistic and a high   (Granger and Newbold, 1974)

R2

t

non-standard inference:  -ratios do not follow a   (or normal) distribution, even in large samples

t

t

ϕ^2 Apple’s price regression is a different thing:   and near one show persistence. it regresses the price on its own past, and a persistent series predicts itself well.

+ϕ^1

R2

### spurious regression: two random walks  
*[L6 · slide 27]*

y   =t

a + βx   +t

u  , t

x   = t

x

+t−1

x ε  , t

y   = t

y

+t−1

y ε  t

y t

y t

x t

//  ,  : independent

x ε  t

0.02,   = 0.3,   = 0.00

R2

y ε  t t

t

N (0, 1)

shocks, so the true

β = 0

·

T = 200

x t

, one draw · levels:   = -0.71,   = -6.5,   = 0.18 · first differences:   =

t

R2

β^

β^

### spurious regression: how often  
*[L6 · slide 28]*

density

N(0,1)

simulated

t - s t a t i s t i c

β^ β^ t =  / se(  )

a + βx   +t // 0.16 · first differences:

in

y   =t

∣t∣ > 1.96

in 6%

u  t

· 1,000 pairs of independent random walks,

T = 200

· levels:

∣t∣ > 1.96

in 82% of the regressions, median   =

R2

bottom line: in levels we “find” a relation far more often than 5% of the time; in differences, about 5% of the time, as we should.


## integration and trends

### martingale: the definition  
*[L6 · slide 29]*

Definition (martingale).    is a martingale if

y  t

y   =t

y

+t−1

ε  , t

E(ε   ∣

t y

t−1

, y

t−2

, … ) =

0

the increments cannot be predicted from the past, so y

, … ) =

, y

y

.

t−1

t−2

t−1

E(y   ∣t

in the AR(1)

y   =t

ϕ   +0

ϕ y

+t−1

ε  t

, a martingale has

ϕ   =0

0

and

ϕ = 1

.

// increments with

E(ε   ∣t past) = 0

are called a martingale difference sequence

### random walk: the definition  
*[L6 · slide 30]*

Definition (random walk).  a martingale whose increments are i.i.d.

ε  t

every random walk is a martingale; not every martingale is a random walk

heteroscedasticity, for example GARCH increments, breaks i.i.d. but can keep the martingale property

t − y

y 0

+1.96√t

-1.96√t

// 40 paths of 200σ =2 200

y   =t

y

+t−1

ε  t

,

ε   ∼t N (0, 1)

· band

±1.96

t , since

Var(y   −t

y  ) =0

t

· across the 40 paths: sample variance of

y

−200

y  0

= 264.5, against

t

### orders of integration: I(d)  
*[L6 · slide 31]*

d

Definition (order of integration).  a series is integrated of order   if it must be differenced   times to become is stationary and stationary: I(d)

is not. we write

d d−1 Δ y t

for short.

d Δ y t

y   ∼t

stationary series are I(0)

d a series with   unit roots is I(d − 1)

I(d)

, and if

y   ∼t

I(d)

then

Δy   ∼t

a random walk is

I(1)

: its difference

Δy   =t

ε  t

is white noise

Δy   =t

// differencing it over-differences

, the first difference ·

t−1

y   −t

y

Δd

: difference   times · convention: a trend-stationary series counts as

d

I(0)

around a trend;

### orders of integration: an example  
*[L6 · slide 32]*

l o g   p r i c e   l n P t

d a i l y   l o g   r e t u r n   Δ l n P t

// top:

ln P  t in the next section

wanders, like an

I(1)

series · bottom:

r   =t Δ ln P  t

stays around a constant mean, like an

I(0)

series · Apple, daily · the tests come

### stochastic trend: the definition  
*[L6 · slide 33]*

Definition (stochastic trend).  every stochastic trend: the running sum of its shocks, random walk.

I(1)

series contains a

t ε∑s=1

in a

s

we can split an μt straight line   if the series drifts, and a stationary process

I(1)

series into a random walk, plus a

the random walk carries the same stochastic trend as the original series

this split is the Beveridge–Nelson decomposition (Beveridge and Nelson, 1981)

### Beveridge–Nelson: a picture  
*[L6 · slide 34]*

y   =t

τ   +t

c  , t

τ   = t

lim t h→∞

(E  (y

t+h

) −

hμ)

t r e n d   τ t y t

cycle

t

c   =t

y   −t

τ  t

: the stationary

τ  t cycle ·

//  : the trend, today’s best guess of the long-run level once the drift is taken out (a random walk with drift) ·

μ = E(Δy  )t

: the drift · growth here is positively autocorrelated, so the trend moves more than  : a shock today signals more to come

y  t

· simulated:

μ = 0.1

,

a = 0.5

,

T = 200

,

e   ∼t N (0, 1)

· standard deviation of the cycle

y   −t

τ  t

: 1.01

### trends: trend-stationary  
*[L6 · slide 35]*

y  t Definition (trend-stationary).  a non-stationary series   is trend-stationary if it is the sum of a deterministic time trend

and a stationary process  :

β(t)

u  t

y   =t

β(t) + u  , t

u   ∼ t

I(0)

take out the trend and what is left is stationary: deviations from the trend die out.

### integration and trends  
*[L6 · slide 36]*

trends: how they enter an AR.

time trends enter AR models in an awkward way.

in a stationary AR, the trend enters as

β(t)

:

y   =t

ϕ   +0

β(t) +

p

∑ i=1

ϕ  y i

t−i

+

ε  t

I(1)

in an up period after period (the recursion of the AR(1) slides):

AR, a constant alone makes a trend, because   adds

ϕ  0

y   =t

ϕ   +0

p

∑ i=1

ϕ  y i

t−i

+

ε  , t

p

∑ i=1

ϕ   = i

1

//  : the constant · in the random walk,

ϕ  0

y   =t

ϕ   +0

y

+t−1

ε  t

, the trend is

ϕ  t0

### integration and trends  
*[L6 · slide 37]*

trends: random walk with drift.

a random walk with drift, a fixed  :

y  0

y   =t

ϕ   +0

y

+t−1

ε  t

, has two trends, from

y   =t

y   +0

ϕ   t0

+

deterministic drift

t

ε s

∑ s=1

stochastic trend

the drift the drift rate

ϕ  t0

is a deterministic trend, a straight line;   is

ϕ  0

the stochastic trend is the accumulated shocks: it does not revert to anything

take out be differenced, not detrended

ϕ  t0

and what is left is still a random walk: it must

martingales and random walks have stock prices are a classic candidate for a random walk with drift.

E(Δy  ) =t

0

: no drift. log

### trends: a picture  
*[L6 · slide 38]*

trend-stationary

random walk with drift

0.1t

0.1t

t

t

// left: T = 200

, simulated

y   =t

0.1t + u  t

,

u   =t

0.7u

+t−1

ε  t

, trend-stationary · right:

y   =t

0.1 + y

+t−1

εt

, a random walk with drift · the same shocks  , dashed line

ε  t

0.1t

,

same drift, different trend: the left series comes back to the line; on the right the shocks accumulate, and it can stay far from the line for a long time.

### integration and trends  
*[L6 · slide 39]*

detrending: the cyclical component.

analysts often take out the trend to focus on the “cyclical” component (sometimes called the “gap”).

the right way to do it depends on whether the trend is deterministic or stochastic

trend-stationary: regress   on a time trend residuals are the cyclical component

y  t

β(t)

; the

: take out the stochastic trend instead, by differencing

I(1) or with a Beveridge–Nelson split

### spurious detrending: the problem  
*[L6 · slide 40]*

Problem (spurious detrending).  regressing an trend function

β(t)

.

I(1)

series on a

looks statistically significant, even when there is no

β(t) deterministic trend

the residuals do not converge to the true cyclical component: they still contain the stochastic trend

so we first need to know whether the series is trend- stationary or

: we need a test for unit roots

with

d > 0

I(d)

### spurious detrending: a simulation  
*[L6 · slide 41]*

prove it yourself: simulate a random walk ( it on  ,   and  , keep the  -statistics, and repeat 1000 times.

T = 200

t2

1

t

t

), regress

y   =t

b   +0

b  t +1

2 b  t +2

u  , t

y   = t

y

+t−1

ε  t

density

N(0,1)

simulated

t - s t a t i s t i c

t

// the  -statistic on   against T = 200

, each regressed on

1, t, t2

·

b  1

N (0, 1)

· there is no trend in  , so a 5% test should reject 5% of the time · 1,000 driftless random walks,

y  t

∣t∣ > 1.96

t2 for the   term in 86%, for the   term in 86% · median   = 0.67

R2

t


## unit-root tests

### unit-root tests: why test?  
*[L6 · slide 42]*

1.

spurious detrending: to avoid it

2.

hypothesis testing: the variance of an constant, it grows with  , so the usual central limit theorems and tests fail. we check for unit roots before we test hypotheses

series is not

I(d > 0)

t

3.

model building: next slide

### unit-root tests: model building  
*[L6 · slide 43]*

we want regressors that, together, account for the time trends and unit roots in the dependent variable.

any linear combination of stationary variables is stationary

so a non-stationary dependent variable needs at least one non- stationary regressor

we need to know which of our variables are I(1)

before we write the model

I(0)

and which are

### unit-root tests: three nulls  
*[L6 · slide 44]*

null hypothesis

tests

where

H   :0 y   ∼t

I(1)

H   :0 y   ∼t

I(0)

KPSS

H   :0

is a random walk

y  t

variance ratio

Dickey–Fuller, Phillips–Perron

today

today

all of them use non-standard distributions for their critical values. there are tables (Hamilton, 1994; HMPY table 5.2), we can simulate our own, but usually a package does it for us.

### unit-root tests  
*[L6 · slide 45]*

unit-root tests: low power.

these tests often lack power:

the probability of a Type II error, not rejecting a false can be high

H  0

,

power improves with the time span of the sample, not necessarily with the number of observations

no test with a finite amount of data is completely reliable

we come back to span with about 700 years of interest rates, after the tests.

### Dickey–Fuller: the regression  
*[L6 · slide 46]*

Definition (Dickey–Fuller test).  tests H   :A y   ∼t

with the OLS regression

I(0)

H   :0 y   ∼t

I(1)

against

Δy   =t

a + β y

+t−1

v  t

subtract β = ϕ − 1 ∣ϕ∣ < 1

. the unit root .

β < 0

, has

y

t−1

from both sides of is

ϕ = 1

a + ϕ y

y   =t H   :0 β = 0

+t−1

v  t

and you get

; a stationary AR(1),

//

Δy   =t

y   −t

y

t−1

a

·  : the constant ·  : the error · Dickey and Fuller wrote   where we write

v  t

ρ

ϕ

### augmented Dickey–Fuller: adding lags  
*[L6 · slide 47]*

the augmented Dickey–Fuller (ADF) test adds   lagged p + 1 differences, so that   is white noise for an AR(

v  t

p

):

Δy  t

= a + β y

t−1

+

p

∑ i=1

ϕ  Δy i

t−i

+ v t

(constant)

Δy  t

= a + c t + β y

t−1

+

p

∑ i=1

ϕ  Δy i

t−i

+ v t

(constant and trend)

Dickey–Fuller is the case interchangeable.

p = 0

: the two names are not

ϕ  i

//  : the coefficients on the lagged differences, not the AR coefficients ·  : the trend coefficient ·  : the number of lagged differences · homework 3 writes   for   and   for  ; we keep   and   for cointegration

α

α

a

γ

γ

c

p

c

### ADF: the test statistic  
*[L6 · slide 48]*

β^ the usual statistic is the  -ratio of  :

t

t   =β

β^ se(  )β^

the test is one-sided: reject value, in the lower tail

H  0

when   is below the critical

t  β

H  0 under in large samples

t  β

,   does not follow a   or normal distribution, even

t

its critical values depend on the deterministic terms: none, a constant, or a constant and a trend

### unit-root tests  
*[L6 · slide 49]*

ADF: the Dickey–Fuller distribution.

density

constant + trend

constant

N(0,1)

t β

MacKinnon 5%

constant

constant + trend

N (0, 1)

T = 200 · MacKinnon: statsmodels’ adfuller critical value for

simulated quantiles: 5,000 driftless random walks, p = 1 the same sample

,

//

t   =β

β^ β^ / se(  )

simulated under

H  0

:

y   =t

y

+t−1

ε  t

,

T = 200

,

p = 1

· dashed: the 5% quantiles

### ADF: the test, step 1 of 4  
*[L6 · slide 50]*

step 1. estimate the ADF regression and compute  . if true, a unit root, this is its distribution:

t  β

H  0

is

t   =β

β^ se(  )β^

,

density

H   :

0 β = 0

Dickey-Fuller: β   u n d e r    0 t H

t β

0

2

// density: 5,000 driftless random walks,

T = 200

,

p = 1

, ADF with a constant · the normal 5% point is -1.64

### ADF: the test, step 2 of 4  
*[L6 · slide 51]*

step 2. compare with the normal. the Dickey–Fuller distribution sits to its left:

under H   :0

t   ∼β  N (0, 1),  even in large samples

density

Dickey-Fuller: β   u n d e r    0 t H

normal 5%: -1.64

N(0,1)

t β

0

2

// density: 5,000 driftless random walks,

T = 200

,

p = 1

, ADF with a constant · the normal 5% point is -1.64

### ADF: the test, step 3 of 4  
*[L6 · slide 52]*

step 3. the rejection region is the lower tail of the Dickey– Fuller distribution, 5% of its area:

reject H   when t   < 0

β

c

5%

density

reject below -2.88

normal 5%: -1.64

Dickey-Fuller: β   u n d e r    0 t H

N(0,1)

t β

0

2

// density: 5,000 driftless random walks,

T = 200

,

p = 1

, ADF with a constant · the normal 5% point is -1.64

### ADF: the test, step 4 of 4  
*[L6 · slide 53]*

step 4. place the statistic of the data. Shiller’s log real price   and its change

Δp  t

p  t

:

t  (p  ) > t β

c

5% do not reject,

:

t  (Δp  ) < β

t

c

5% reject

:

density

reject below -2.88

normal 5%: -1.64

Dickey-Fuller: β   u n d e r    0 t H :   - 6 . 9 5

i t s   c h a n g e

Δ p t

p r i c e    :   0 . 1 9 p t

N(0,1)

t β

0

2

// density: 5,000 driftless random walks, T = 155, lags by AIC: 5% value -2.88 ·  : 0.19 (p 0.972) ·

,

p  t

T = 200

p = 1

, ADF with a constant · the normal 5% point is -1.64 · Shiller, annual 1871 to 2025,

Δp  t

: -6.95 (p < 0.001) · full table: after the break

### ADF: the normalized bias  
*[L6 · slide 54]*

Dickey and Fuller also proposed the normalized bias statistic:

δ ≡ T ⋅

β^

under the null   shrinks to zero as fast as the usual distribution and critical values

β^ rate, so

T  β^

1/

T

has its own non-standard

1/T

rather than

p > 0

lags, the tabulated version divides by

with we simulate the critical values of the version we compute, as in homework 3, statistic and critical values match

. if

1 −

∑i ϕ^i

if the regression has   on the left instead of coefficient is and

y  t 1 +  β^ , and the statistics read

T (   −ϕ^

=ϕ^

1)

Δy  t (   −ϕ^

, its

//  : the number of observations in the regression

T

1)/ se(  )ϕ^

### unit-root tests  
*[L6 · slide 55]*

ADF: choosing the deterministic terms.

with a constant: tests against “stationary around a constant”; with a trend: against “trend- stationary around a line”

no trend in the data: the constant-only test is more powerful

a trend in the data: the constant-only test loses almost all its power

rejection rate at 5%

truth: AR(φ) around a constant

truth: 0.05t + AR(φ)

constant

constant + trend

constant + trend

A R   c o e f f i c i e n t   ϕ

A R   c o e f f i c i e n t   ϕ

constant

// rejection rate of a 5% ADF test, 1,000 samples per point · truth around a constant: ADF (c) rejects 83%, ADF (ct) 57% · truth with a trend: ADF (c) 5%, ADF (ct) 57% constant only: under the null, a random walk without drift · constant and trend: a random walk with or without drift · a series that trends: read the trend test

, with   constant (left) or

(right) ·

· truth:

u   =t

ϕ u

+t−1

ε  t

y   =t

μ   +t

u  t

μ   =t

0.05t

ϕ = 0.90

T = 200

p = 1

μ  t

### ADF: choosing the lags  
*[L6 · slide 56]*

results can change with  .

p

p

choose   as for AR( ) models in lecture 04: an information criterion (AIC, BIC) or a test on the last lag

p

too few lags leave autocorrelation in   and distort the size; too many cost power

v  t

in Python, adfuller(y, regression="c") (or "ct" for the trend) chooses   by AIC by default

p

### unit-root tests  
*[L6 · slide 57]*

ADF: simulating critical values.

prove it yourself:

1.

generate a random walk of length

T = 200

2.

estimate the ADF regression with a constant and t  β

p = 1

, and save

3.

repeat 1000 times

4.

compare the distribution of   with plot or a PP plot

t  β

N (0, 1)

: a histogram, a QQ

y   =t

y

+t−1

ε  , t

5% critical value =

the 5% quantile of the simulated t  β

homework 3 does the same with increments bootstrapped from the data,

, instead of

draws.

N (0, 1)

Δs

### Phillips–Perron: the idea  
*[L6 · slide 58]*

Definition (Phillips–Perron test).  also tests against differences:

H   :A y   ∼t

I(0)

, from the regressions without lagged

H   :0 y   ∼t

I(1)

Δy   =t

a + β y

+t−1

v t

or

Δy   = t

a + c t + β y

+t−1

v  t

the same idea and the same critical values as Dickey–Fuller, and most of the same drawbacks

the difference: instead of adding statistic non-parametrically for autocorrelation and heteroscedasticity in   (HMPY equations 5.26 and 5.27)

, it corrects the

t−i

v  t

Δy

in Python: PhillipsPerron in the arch package

### KPSS: the null of stationarity  
*[L6 · slide 59]*

Definition (KPSS test).  Kwiatkowski, Phillips, Schmidt and Shin (1992) test regression

against

H   :A y   ∼t

H   :0 y   ∼t

, from the OLS

I(0)

I(1)

y   =t

a + v t

or

y   = t

a + c t + v  t

it asks whether the residuals   are stationary) or

I(1)

v^t

. the null is the opposite of the ADF null.

I(0)

(level- or trend-

### KPSS: the statistic  
*[L6 · slide 60]*

with the partial sums of the residuals,

S   =t

t ∑j=1

v^j

,

1 KP SS = T 2

T

∑ t=1

2 S  t ω^ 2

is a long-run variance estimator for   (Newey–West type,

ω^ 2 as in Phillips–Perron), not the short-run variance of the residuals

v  t

I(0)

under far. we reject for large values

the partial sums stay small; under

in Python: kpss in statsmodels.tsa.stattools

I(1)

they wander

### unit-root tests  
*[L6 · slide 61]*

ADF and KPSS: four outcomes.

we use KPSS alongside the ADF or PP test. two tests with opposite nulls, four outcomes:

ADF, PP: H   :0 y ∼t

I(1),

KPSS: H   :0 y   ∼t

I(0)

KPSS does not reject

KPSS rejects

ADF rejects

evidence consistent with

I(0)

conflict

ADF does not reject

uninformative

evidence consistent with

I(1)

### ADF and KPSS: reading the table  
*[L6 · slide 62]*

neither rejects: the data are not informative enough to tell I(0)

from

I(1)

ADF rejects, KPSS does not: the evidence is consistent with I(0)

ADF does not reject, KPSS rejects: the evidence is consistent with I(1)

both reject: the tests contradict each other. one may be a Type I error, and we cannot know which. look for a structural break, a root close to one, or long memory

“consistent with” is not proof: not rejecting a null does not make it true, and each test has its own size and power.

// long memory: autocorrelations that die out more slowly than in any stationary AR

### unit-root tests  
*[L6 · slide 63]*

Shiller data: unit-root tests.

ADF (c)

ADF (ct)

PP (c)

KPSS (c)

KPSS (ct)

p  t

d  t

p   −t

d  t

Δp  t

0.19 (0.972)

-1.74 (0.733)

0.41 (0.982)

1.57 (< 0.01)

0.28 (< 0.01)

-0.26 (0.930)

-3.41 (0.051)

-0.13 (0.946)

1.65 (< 0.01)

0.20 (0.015)

-1.07 (0.728)

-2.37 (0.396)

-1.85 (0.354)

1.26 (< 0.01)

0.26 (< 0.01)

-6.95 (< 0.001)

-10.57 (< 0.001)

-12.10 (< 0.001)

0.14 (> 0.10)

0.04 (> 0.10)

statistic (p-value) · ADF lags by AIC, at most 4 · KPSS 5% values 0.463 (c) and 0.146 (ct) · Shiller, annual 1871 to 2025, T = 155

d  t

,  : consistent with

p  t (ct) still rejects). looks

I(1)

.

Δp  t

I(1)

(ADF (ct) on   is borderline, KPSS d  t : the ratio itself

: the reverse.

d  t p   −t

// the US stock market, annual ·

p   =t

ln(P  /CP I  ) t

t

,

d   =t

ln(D  /CP I  ) t

t

· c: constant; ct: constant and trend


## long real rates

### long real rates: the question  
*[L6 · slide 64]*

Rogoff, Rossi and Schmelzing (2022): is there a downward trend in real interest rates?

rates were high in the 1980s and have fallen since; very low in the global financial crisis and Covid; recently below zero. r < g

?

if so, why? population ageing, lower productivity growth, financial deregulation and international capital flows, monetary policy

and how likely is the trend to continue?

g //  : the real interest rate ·  : the growth rate of the economy

r

### long real rates: the finding  
*[L6 · slide 65]*

their data start in 1311 (we do not reproduce their figure here).

ADF tests reject the global average, for several measures of real rates and for each of their 8 “countries”

in favour of trend-stationarity, for

H   :0

I(1)

why did earlier studies not reject? the authors simulate under trend-stationarity: power is about 100% with 711 years of data, 77% with 100 years and 37% with 50 years

tests for structural change find possible trend breaks in 1349 (the Black Death) and 1557 (a “triple default”: France, Spain and the States General)

the lesson for us: with 50 years of data, a 5% test misses a trend-stationary process as persistent as real rates most of the time.

// power: the probability of rejecting

H  0

when it is false · source: Rogoff, Rossi and Schmelzing (2022), NBER working paper 30475

### long real rates: power and span  
*[L6 · slide 66]*

power of ADF (constant + trend), 5%

monthly

annual

span of the sample (years)

// our simulated truth is more persistent than in Rogoff, Rossi and Schmelzing, so power is lower; the shape is the point · power of a 5% ADF test (constant and trend) when stationary truth, annual persistence 0.9, 500 samples per point · 50 years: annual 14%, monthly 10% · 100 years: annual 24%, monthly 24%

with annual persistence 0.9:

sampled yearly, or

monthly · trend-

c t + u  t

+t−1

0.9 u

u   =t

u   =t

y   =t

0.9

+

1/12

t−1

ε  t

ε  t

u

twelve times more observations buy little: what matters is how many years the sample covers.


## VECMs

### VARs with unit roots: the problem  
*[L6 · slide 67]*

suppose we have a VAR in  , some of whose variables may be I(1)

:

x  t

x   =t Φ   +0 Φ  x   +

t−1 ⋯ + Φ  x   +

t−p

p

1

e  t

OLS still estimates the   consistently, but the usual OLS standard errors may not be valid

Φ  i

the exception: we can still test the lag length (lags the usual way

p ≥ 2

) in

this is the warning of lecture 04 about VARs in the levels of prices and cash flows

so we rewrite VARs with

I(1)

variables as a VECM.

//  : an

x  t

N × 1

vector (lecture 04 called the VAR vector  ) ·  :

Φ  0 N × 1

y  t

constants ·  :

Φ  i N × N

coefficient matrices ·  : white-noise errors

e  t

### VECM: the definition  
*[L6 · slide 68]*

Definition (VECM).  a vector error-correction model with lagged differences takes the form

p − 1

Δx   =t Φ   +0 Π x   +t−1

p−1

∑ j=1

Φ  Δx   +

t−j

∗ j

e  t

//  : white noise with

e  t

E(e   ∣t x  , … , x  ) =

t−p

t−1

0

·  :

Π N × N

, multiplies the levels ·  :

∗ N × N

Φ  j

, multiply the differences

### VECM: from a VAR(p)  
*[L6 · slide 69]*

Theorem.  any VAR( ) whose variables are rewritten as a VECM with

I(0) lagged differences, where

p − 1

or

I(1)

p

can be

Π ≡

p

∑ i=1

Φ   − i

I  , N

∗ − Φ   ≡ j

p

Φ i

∑ i=j+1

nothing is lost: it is the same model with the same fit, written with different parameters. a VAR with 3 lags becomes a VECM with 2 lagged differences.

//  : the

I  N

N × N

identity matrix · the same step as Dickey–Fuller: subtract

x t−1

from both sides, so   is the matrix version of

Π

β = ϕ − 1

### VECM: what it separates  
*[L6 · slide 70]*

standard methods test hypotheses on the  : they multiply only I(0)

variables, the differences

Δx t−j

∗ Φ  j

tests on   need special methods: it multiplies the x t−1

Π

I(1)

levels

holds the long-run relations, the error-correction

Π x t−1 terms; the   hold the short-run dynamics

∗ Φ  j

when every series is cointegrating vectors, the long-run relations of the next section

, the rank of   is the number of

Π

I(1)

// cointegrating vector: weights that make a combination of

I(1)

series

I(0)

(next section)

### VECMs  
*[L6 · slide 71]*

VECM: the rank of Π.

rank of

Π

r = 0

, so

Π = 0

0 < r < N

r = N

what it means

the VECM is

no long-run relation; stochastic trends

N

r

cointegrating vectors; common stochastic trends

a VAR in differences

N − r

a VECM proper

x  t

is stationary

a VAR in levels, rewritten

// rank: the number of linearly independent rows of   · full rank:   is invertible, so connects it to principal components and the Johansen test

Π

Π

x t−1

is a combination of

I(0)

terms · lecture 07


## cointegration

### cointegration: why finance cares  
*[L6 · slide 72]*

in finance we often find groups of series that look move together:

I(1)

but

stock prices, dividends and earnings

spot and futures prices

asset prices and their cash flows

cointegration analysis helps us

identify sets of variables that move together in the long run

separate long-run from short-run dynamics

test hypotheses on relations between

I(1)

variables

model their joint dynamics and their Granger-causal relations

### cointegration: prices and dividends  
*[L6 · slide 73]*

HMPY look at US log equity prices  , dividends   and earnings e . here is the same idea with Shiller’s annual data:

d

p

log real value

p t

t +  (  − p d

d )

year

//

p   =t

ln(P  /CP I  ) t

t

,

d   =t

ln(D  /CP I  ) t

t

, December values · the dividend line is shifted up by the sample mean of

p   −t

d  t

so the two overlay · data:

Robert Shiller’s online data

### cointegration: the ratio  
*[L6 · slide 74]*

p t

−

d t

sample mean

year

//

p   −t

d   =t

ln(P  /D  ) t t

, the log price-dividend ratio · dashed: its sample mean

the ratio wanders far less than either level, but it is very persistent, and the unit-root tests said it looks that mean   and   are not cointegrated? the Engle–Granger example at the end answers.

. does

I(1)

d

p

### cointegration: the definition  
*[L6 · slide 75]*

Definition (cointegration).  if two or more I(0) a linear combination that is , they are cointegrated, and the weights of that combination form a cointegrating vector:

variables have

I(1)

x   ∼t

I(1),

α x   ∼′ t

I(0)

prices and dividends: with α x   =′ combination t I(0) is , the end.

(1, −1)′

p   −t

d  t

x   =t

(p  , d  ) t t

′

and

α = (1, −1)′

, the

is the log price-dividend ratio. if it

is a cointegrating vector: we test that at

every variable must be be cointegrated.

I(1)

: an

I(1)

and an

I(0)

series cannot

//  : an

x  t

N × 1

vector of

I(1)

series ·  : an

α

N × 1

vector of weights

### Granger representation: Π = γα′  
*[L6 · slide 76]*

Theorem (Granger representation).  if the r VAR representation and   cointegrating vectors, it has a VECM representation with

N × 1

vector   has a , then

x  t 0 < r < N

′ Π = γ α , γ

′

α x   ∼ t

I(0)

where   and   are both

α

N × r

with rank  .

r

r the columns of   are the   cointegrating vectors: measures how far   is from its long-run relations

x

α

′

α x t−1

γ

holds the adjustment speeds: how much each element of

Δx  t

reacts to that gap. a non-zero element means a Granger-causal relation

// Engle and Granger (1987) · many texts write

Π = αβ′

, with the letters swapped

### error correction: a picture  
*[L6 · slide 77]*

Δx  t Δy  t

x = ε  t = −0.2 (y

t−1

− x

t−1

u x ) + ε   + ε t t

x t

y t

y t −

x t

t

x   −t

y  t

and

γ = (0, 0.2)′

·

x  t

//  : a random walk · −0.2 = 0.8 − 1

0.8 u · only   adjusts: when it is above  , it falls back ·

·  ,  : independent x

+t−1

u   =t

x   +t

y   =t

,

u  t

y

x ε  t

u ε  t

u ε  t

T = 200

N (0, 1)

shocks · with

x   =t

(x  , y  ) t t

′ α = (1, −1)′ α x   =′ :

,

t

, simulated

### present values: the formula  
*[L6 · slide 78]*

many financial variables reflect present-value relations:

P   =t E  (

t

∞

∑ i=0

κ

t,t+i

CF  )

t+i

//  : the value of the asset ·

P  t

CF t+i

: the cash flow it produces at

t + i

discount factor

·  : the expectation at   ·

E  t

t

0 < κ

t,t+i

<

1

: a time-varying

### present values: why they imply cointegration  
*[L6 · slide 79]*

with a constant discount rate, if and cointegrated with

in levels.

CF  t

CF  t

is

I(1)

, then   is

P  t

I(1)

when discount rates move, that fails in levels but holds in logs, with the Campbell–Shiller identity of lecture 04:

p   −t

d   =t

k 1 − ρ

+

∞

∑ j=0

j

ρ E  (Δd t

t+1+j

−

r

t+1+j

)

if dividend growth p   −t I(0) side is (1, −1)′ vector

, so .

Δd d  t

and returns   are p is

, the right-hand :   and   are cointegrated with

I(0)

d

I(0)

r

//  ,  : log price and log dividend ·

p  t

d  t

r

t+1

: the log return ·  : a constant just below one ·  : a linearization constant

k

ρ


## cointegration tests

### Engle–Granger: the two steps  
*[L6 · slide 80]*

the simplest test (Engle and Granger, 1987). is the series   cointegrated with the

series in

I(1)

X  t

y  t

?

I(1)

1.

estimate by OLS

2.

test the residuals   for a unit root, with ADF or PP

ε^t

y   =t

′ a + b X   +

t

ε t

or

y   = t

′ a + b X   +

t

c t + ε  t

is no cointegration: a unit root in  . rejecting it means

H  0 cointegration, with estimated cointegrating vector

(1, − )b^′

′

.

ε  t

a

//  : the constant ·  : the slopes on the I(1) series in adjustment speeds

b

X  t

c

·  : the trend coefficient · we keep   for cointegrating vectors and   for

α

γ

### Engle–Granger: the critical values  
*[L6 · slide 81]*

the critical values are not the ADF ones. OLS picks the   that makes the residuals look as stationary as possible, which pushes the statistic to the left.

b^

they depend on the number of series in

and on the trend

X  t

in Python: coint in statsmodels.tsa.stattools, not adfuller on the residuals

density

Engle-Granger residuals

Dickey-Fuller, constant

t - s t a t i s t i c

t  β //  : the ADF statistic on the step-1 residuals v  t step 1 , step 2 statsmodels coint 5% critical value (one regressor): -3.37

1 ε^t−1 ϕ  Δ   +

a + b x   +t

+ε^t−1

Δ   =ε^t

y   =t

ε  t

β

−a^

y   −t

=ε^t · simulated 5% quantile: residual ADF -3.34, Dickey-Fuller with a constant -2.89 ·

· 5,000 pairs of independent random walks,

, with one lag term

1 ε^t−1 ϕ  Δ

T = 200

b^ t x

·

### Engle–Granger: a checklist  
*[L6 · slide 82]*

pre-test: every series must be tests. an

I(1) series cannot be cointegrated with an

, with today’s unit-root

I(1)

one

I(0)

normalization: any multiple of a cointegrating vector is one too, so we set its first element to 1; the result can depend on which variable we put on the left

super-consistency:   converges at rate  , faster than even endogeneity does not make it inconsistent

T

b^

T

, so

b^ inference: the distribution of   is non-standard, so the OLS -statistics of step 1 are not valid

t

### Engle–Granger: an example  
*[L6 · slide 83]*

Engle-Granger,   on

p  t

d  t

step 1:   in

b^

p   =t

a + b d   +t

ε  t

its OLS   (not valid: both I(1))

t

step 2: ADF   on   (2 lags, AIC)

t  β

ε^t

coint p-value

coint 5% critical value

vector imposed,

(1, −1)

: ADF (c) on

p   −t

d  t

-1.07 (p 0.728, 5% value -2.88)

adjustment speed   on

γ^

ε^t−1 Δp  t ,

equation

adjustment speed   on

γ^

ε^t−1 Δd  t ,

equation

t -0.054 (  -1.02)

t 0.118 (  4.26)

Shiller, annual 1871 to 2025, T = 155 · step 2: 1 ε^t−1 ϕ  Δ   + constant,

· error correction: each of and

Δ   =ε^t β Δp  t Δd  t , (OLS, T = 153)

2 ε^t−2 ϕ  Δ   + ε^t−1

and 1 lag of

Δd

Δp

v  t

+ε^t−1 on a

//  ,  : Shiller’s annual log real price and dividend ·  : the step-1 error ·  : adjustment speeds · vector-imposed row: ADF

ε  t

γ^

p  t

d  t critical values

### cointegration tests  
*[L6 · slide 84]*

Engle–Granger: the test, step 1 of 4.

step 1. if we know the vector, we test the combination with ADF, and the Dickey–Fuller values apply:

z   =t

y   −t

b x   with b known :

t

reject a unit root when t   <β

c

DF 5%

density

Dickey-Fuller: vector known

t β

// densities: 5,000 simulated samples under the null,

T = 200

· dashed: the 5% values of the two tests on Shiller (

T = 155

)

### cointegration tests  
*[L6 · slide 85]*

Engle–Granger: the test, step 2 of 4.

step 2. if we estimate the vector, OLS makes the residuals look as stationary as it can, so the null distribution moves left:

=ε^t

y   −t

−a^

b^ t x   :

c

EG <5%

c

DF 5%

density

Engle-Granger: vector estimated

Dickey-Fuller: vector known

t β

// densities: 5,000 simulated samples under the null,

T = 200

· dashed: the 5% values of the two tests on Shiller (

T = 155

)

### cointegration tests  
*[L6 · slide 86]*

Engle–Granger: the test, step 3 of 4.

step 3. Shiller, with the estimated vector statistic is in the rejection region.

(1, − )b^ ′

: the

t  (p   −β t

−a^

b^ t d  ) <

c

EG 5%

:

reject "no cointegration"

density

-3.38

-2.88

Engle-Granger: vector estimated

estimated vector: -3.67

Dickey-Fuller: vector known

t β

// densities: 5,000 simulated samples under the null,

T = 200

· dashed: the 5% values of the two tests on Shiller (

T = 155

)

### cointegration tests  
*[L6 · slide 87]*

Engle–Granger: the test, step 4 of 4.

step 4. Shiller, with the present-value vector the statistic is far from the Dickey–Fuller value.

(1, −1)′

imposed:

t  (p   −β t

d  ) >t

c

DF 5%

:

do not reject a unit root in the ratio

density

-3.38

-2.88

Engle-Granger: vector estimated

estimated vector: -3.67

Dickey-Fuller: vector known

(1, −1) imposed: -1.07

t β

// densities: 5,000 simulated samples under the null, vector:   = -3.67, 5% value -3.38, coint p 0.02 · vector

t  β

T = 200

· dashed: the 5% values of the two tests on Shiller (

T = 155

) · estimated

(1, −1)′

imposed:   = -1.07, 5% value -2.88, p 0.728

t  β

### Engle–Granger: reading the example  
*[L6 · slide 88]*

p   −t

d   ∼b^ t

I(0) ?

p   −t

d   ∼t

I(0) ?

Engle–Granger rejects “no cointegration” at 5%, with   well above one

b^

with the present-value vector reject a unit root and KPSS rejects stationarity (slide 63): the ratio

imposed, ADF does not

looks

I(1)

p   −t

d  t

(1, −1)′

p

so   and   look cointegrated with the estimated vector not with

d (1, −1)′

(1, − )b^ ′

,

a possible reading: firms now pay out more through buybacks, so dividends grow more slowly than the cash flows that prices discount

//  : the step-1 slope of the previous slide · the Johansen test finds one vector too, not close to

b^

(1, −1)′

(not formally tested)

### Engle–Granger: back to lecture 04  
*[L6 · slide 89]*

d   −t

p  t

lecture 04 put dividend growth, and used it for the Campbell–Shiller decomposition. today we tested that assumption.

in a stationary VAR with returns and

over the full sample, ADF cannot reject a unit root in and KPSS rejects stationarity

p   −t

d  t

,

p

and   look cointegrated, but not with

d

(1, −1)′

: the estimated

vector is

(1, − )b^ ′

with   well above one

b^

the error-correction rows of the Engle–Granger table: the adjustment speed is significant in the dividend equation, not in the price equation. the dividend moves back toward the relation; Shiller’s monthly dividends are interpolated from annual figures, so the December values are smooth: read this with care

// numbers: the Shiller unit-root and Engle–Granger tables ·  : the Engle–Granger step-1 slope

b^

### Engle–Granger: what it means for lecture 04  
*[L6 · slide 90]*

is at best very persistent. its persistence in lecture

d − p 04’s VAR is close to one, so   times it is too, and the long- horizon sums of the Campbell–Shiller decomposition, and their standard errors, rest on near-unit-root inference:

ρ

E t

∞

∑ j=0

jz~

ρ

t+1+j A (I − ρA)

=

−1 z~

t

explodes as ρ λ

(A) →

1

max

z~ //  : the VAR variables of lecture 04 minus their means ·  : the slope matrix of its VAR(1) · t when

is very persistent ·  : the Campbell–Shiller constant, just below one

d − p

A

ρ

so lecture 04’s split of expected dividend growth is a useful description, but its d − p precision is overstated if

into expected returns and

is close to a unit root.

d − p

λ

max

(A)

: its largest eigenvalue, close to one

### cointegration tests  
*[L6 · slide 91]*

Engle–Granger: limits.

simple, but not the most powerful test, and its power falls as more variables enter the regression

it fails to detect cointegration when   is not part of any cointegrating vector

y  t

it finds at most one cointegrating vector, even when there are several

### cointegration tests  
*[L6 · slide 92]*

Johansen: what it tests.

usually more powerful than Engle–Granger, and among the most versatile and complicated tests to use: a likelihood-ratio test in the VECM, also called Johansen–Juselius or reduced- rank regression. it tests

whether there is cointegration

the number of cointegrating vectors, the rank   of

r

Π

restrictions on the cointegrating vectors, such as for prices and dividends

α = (1, −1)′

weak exogeneity: variable   does not adjust to the gap, a zero i row   of

γ

i

its intuition comes from principal components: lecture 07, where we come back to the Johansen test.

### further reading: optional  
*[L6 · slide 93]*

estimating and testing cointegration:

HMPY sections 6.3 to 6.5, in detail

Enders (2015), Applied Econometric Time Series, chapters 4 and 6: details, applied examples and sample programs

Zivot and Wang (2006), Modeling Financial Time Series with S- PLUS, chapters 4 and 12

Tsay (2010), chapters 2 and 8, and Hamilton (1994), Time Series Analysis, chapters 16 to 20: a more technical treatment with asymptotic theory and lag operators

the Johansen tests: Zivot and Wang sections 12.4 and 12.5; Enders sections 6.8 and 6.9


## Appendix (technical details)

### A.1 AR(p) stationarity: the sum is not enough  
*[L6 · A.1]*

the sum for an AR(2), the companion eigenvalues solve

only tells us whether

ϕ  ∑i i

z = 1

is a root,

A(1) = 0

.

λ −2

ϕ  λ −1

ϕ   =2

0,

∣λ∣ =2 −ϕ   when the two roots are complex

2

2.5 ϕ   =2 −1.6

ϕ   =1 , complex with

: the sum is

0.9 < 1

, but the eigenvalues are

∣λ∣ =

>1.6

1

. the series oscillates and explodes

ϕ   =1 with

ϕ   =2 −0.6 ∣λ∣ =

: the sum is <0.6

1

. the series is stationary

−1.2

, yet the eigenvalues are complex

what is true: stationarity needs necessary, not sufficient

ϕ   <∑i i

1

, because

A(1) > 0

.

//  : an eigenvalue of the companion matrix,

λ

λ = 1/z

for a root   of

z

A(z)

### A.2 AR(p) stationarity: the companion form  
*[L6 · A.2]*

stack the AR(2) into a VAR(1) in

(y  , y t

t−1

′

)

:

y  t yt−1)

(

=

ϕ  1 1

(

ϕ  2 0 ) (

y y

t−1 t−2)

+

ε  t 0 ) (

F

a shock moves the system through when every eigenvalue of   has

F

F h ∣λ∣ < 1

, which dies out exactly

the eigenvalues are the inverses of the roots of “eigenvalues inside the circle” is “roots outside”

A(z)

,

λ = 1/z

:

a unit root is an eigenvalue eigenvalue with

∣λ∣ > 1

λ = 1

; an explosive root is an

//  : the companion matrix · lecture 04 covers the general AR( )

F

p

### A.3 explosive roots: bubbles  
*[L6 · A.3]*

an AR(1) with

ϕ > 1

, from  :

y  0

y   =t

ϕ y   +t 0

t

∑ s=1

t−s ϕ ε s

a shock is multiplied by   every period: the series explodes

ϕ

asset prices in a bubble can behave like this for a while. HMPY section 5.5 discusses tests for explosive roots (Phillips, Shi and Yu, 2015)

an explosive root shows up in the data quickly; the hard case for testing is a root close to one

### A.4 AR(1) at φ = 1: step by step  
*[L6 · A.4]*

y  1 y  2

y  t

0

= y   + ϕ   + ε 1 = y   + ϕ   + ε   = y   + 2ϕ + ε   + ε 2

⋮

= y   + ϕ   t +

0

0

t

ε s

∑ s=1

with at

∣ϕ∣ < 1

, the weight of   in   is

ε  s it is one for every

y  t

s

ϕ = 1

ϕt−s

, which goes to zero;

pushing the start back to the infinite past would add infinitely many shocks and an infinite trend, so we fix y  0

### A.5 spurious regression: why the t-statistic grows  
*[L6 · A.5]*

regress one random walk on an independent one, y −t the true

is itself a random walk.

, so

β = 0

u   =t

a

y   =t

a + βx   +t

u  t

.

, not white noise. the OLS standard error

I(1)

the errors are assumes they are, and is far too small β^ grows like

T

does not converge to zero but to a random variable, and

t  β

(Phillips, 1986): more data makes it worse

the symptom: residuals that are strongly autocorrelated. Granger and Newbold’s rule of thumb: an   above the Durbin– Watson statistic is suspicious

R2

the remedies: difference the data, or test for cointegration

// Durbin–Watson:

DW =

−∑t u^t (

u^t−1

2 2 ∑t u^t ) /

, close to 0 when the residuals are very persistent

### A.6 random walk: forecasts and variance  
*[L6 · A.6]*

for a martingale, at every horizon  ,

h

E(y

t+h y  , y ∣

t

t−1

, … ) =

y  , t

E(y

t+h

−

y   ∣t y  , y

t

t−1

, … ) =

0

for a random walk with

Var(ε  ) =t

σ2

,

y

−t+h

y   =t

h ∑i=1

ε

t+i

, so

Var(y

−t+h

y  ) =t

h σ2

the best forecast is today’s value, at every horizon: the random-walk benchmark of lecture 05

the forecast-error variance grows linearly with  : there is no long-run mean to fall back on

h

the first difference of a martingale is a martingale difference sequence; with a constant variance, it is white noise

### A.7 martingale or random walk: GARCH  
*[L6 · A.7]*

let the increments of

y   =t

y

+t−1

ε  t

follow a GARCH(1,1):

ε   =t

σ  z  , t t

2 σ   = t

ω + θ ε

2 +t−1

ψ σ

2 t−1

,

z   ∼ t

i.i.d. N (0, 1)

E(ε   ∣t past) = 0

, so   is a martingale

y  t

but the increments are not independent: so   is not a random walk

y  t

ε

2 t−1

2 ε  t helps predict  .

daily log prices look like this: unpredictable returns with predictable volatility (lectures 02 and 10)

//  : the conditional variance ·  : the constant,

ω

2 σ  t

ω > 0

θ

·  : the ARCH coefficient ·  : the GARCH coefficient,

ψ

θ, ψ ≥ 0

### A.8 Beveridge–Nelson: the trend formula  
*[L6 · A.8]*

Δy   −t

μ = a(Δy

take above the drift is future periods gives the trend:

with −

E (Δy t

μ) + ε  t

−t−1

t+h

∣a∣ < 1 h μ) = a (Δy   −

. expected future growth . summing it over all

μ)

t

τ   =t

y   +t

∞

∑ h=1

h

a (Δy   −

t

μ) = y   +t

a 1 − a

(Δy   − t

μ)

the trend is a random walk with drift: τ   =t

τ

+t−1

μ +

1 1−a

ε t

the cycle is stationary: c   =t

y   −t

a τ   =t −  (Δy   − 1−a

t

μ)

a > 0

with come: the trend jumps by

, growth above the drift today means more growth to

1 1−a

ε t

, more than   does, so it is

y  t

more volatile than the series. that is the theory, not a flaw of the picture

//  : the drift ·  : the persistence of growth · this is the model of the Beveridge–Nelson picture

μ

a

### A.9 variance ratio: testing for a random walk  
*[L6 · A.9]*

for a random walk, period change is   times that of a one-period change:

, so the variance of an  -

=t−h

t−i

h

y   −t

ε

h

y

h−1 ∑i=0

V R(h) =

Var(y   − y t−h t h ⋅ Var(y   − y

t

)

)

t−1

:

V R(h) = 1

H  0 . positive autocorrelation in negative autocorrelation (mean reversion)

gives

Δy  t V R(h) < 1

V R(h) > 1

,

h

T when   is large relative to   there are few independent  - period changes: 50 years of data are only 10 five-year returns. the test then has size distortions and can show false “mean reversion” in long-run returns

h

Lo and MacKinlay (1988); more in lecture 08

### A.10 tests: size and power  
*[L6 · A.10]*

H  0

true

H  0

false

reject

H  0

Type I error:

Pr = size

correct:

Pr = power

do not reject

H  0

correct

Type II error:

Pr = 1 − power

we choose the size, for example 5%. power depends on how false H  0

is and on the data

for a unit-root test, “how false” is how far the root is from one over the span of the sample: a year

a month is

ϕ = 0.9912

ϕ = 0.99

we avoid writing power as

1 − β

: here   is the ADF coefficient

β

### A.11 ADF: why the lags  
*[L6 · A.11]*

y  t

if   is an AR( VECM proof rewrites it exactly as an ADF regression:

) with coefficients  , the trick of the

p + 1

φ  i

Δy   =t

a +

p+1

(

∑ i=1

φ   − 1 i

)

y

t−1

+

p

∑ i=1

β

ϕ  Δy i

t−i

+

ε  , t

ϕ   =

i −

p+1

∑ j=i+1

φ j

β = 0

so the definition

exactly when

φ   =∑i i

1

: a unit root, the same null as

leave the lags out and their effect moves into  , which is then autocorrelated:   no longer has the Dickey–Fuller distribution

t  β

v  t

//  : the AR coefficients in levels ·  : the coefficients on the lagged differences in the ADF regression

φ  i

ϕ  i

### A.12 Dickey–Fuller: why not normal  
*[L6 · A.12]*

y

H  0

t−1

, the regressor

is a random walk: its sample

under T variance keeps growing with   instead of settling down, so the usual law of large numbers and central limit theorem do not apply β^ functionals of a Brownian motion, skewed to the left

T converges at rate  , and the limit of

is a ratio of

T  β^

in finite samples, statistic leans to the left even when

is biased downward, so the H  0

is true

=ϕ^

1 +  β^

T   →β^

2 (W (1) − 1) W (r) dr

1 2 1 ∫0

2

W (r)

: a standard Brownian motion, the limit of a random walk scaled by

// constant or a trend changes the limit, which is why the critical values change

T

· the formula is for the regression with no constant; a

### A.13 normalized bias: the version with lags  
*[L6 · A.13]*

p

with   lagged differences, the tabulated normalized-bias statistic is

δ =∗

T  β^

1 −

p ϕ^i

∑i=1

with

p = 0

,

δ =∗

δ = T  β^

the textbook critical values for the normalized bias are for δ∗

alone does not have that distribution

; with lags,

T  β^

homework 3 asks for and simulates its critical values with the same  : statistic and critical values come from the same recipe, so the comparison is valid

p

δ = T  β^

//  : the estimated coefficients on the lagged differences

ϕ^i

### A.14 unit-root tests in Python  
*[L6 · A.14]*

adfuller(y, maxlag=p, regression="c", autolag=None) in statsmodels.tsa.stattools: ADF with exactly   lags and a constant; regression="ct" adds the trend; the default autolag="AIC" chooses   for you. it returns the statistic, its T p-value, the lags used,   and the critical values

p

p

kpss(y, regression="c", nlags="auto") in the same module: KPSS. its p-values are interpolated from a table and capped at 0.01 and 0.10

PhillipsPerron(y, trend="c") in arch.unitroot: Phillips–Perron; arch.unitroot also has ADF and KPSS

coint(y, x, trend="c") in statsmodels.tsa.stattools: Engle–Granger, with the right critical values

### A.15 simulated critical values: drift in the walks  
*[L6 · A.15]*

random walks built by bootstrapping increments from the data have a drift unless we demean the increments:

y   =t

y

+t−1 Δs

,

j(t)

E(Δs

j(t)

) =

Δs

the null distribution of the ADF statistics depends on the deterministic terms in the regression and in the data

so a drift in the simulated walks can matter for some of the four statistics and not for others (West, 1988)

//

Δs

j(t)

: an increment drawn at random, with replacement, from the observed changes

Δs

·

Δs

: their mean

### A.16 rolling ADF: the most negative window  
*[L6 · A.16]*

running ADF on many windows and keeping the most negative statistic is a different test:

(k) t min β k

≤

t

(1) β

the minimum over many windows is far more negative than a single Dickey–Fuller draw, even when

holds in every window

H  0

so single-window critical values reject too often for the minimum

tests for bubbles do this the right way, with the supremum of ADF statistics against an explosive alternative (SADF, GSADF; Phillips, Shi and Yu, 2015)

//

t

(k) β

: the ADF statistic in window

k

### A.17 Phillips–Perron: the correction  
*[L6 · A.17]*

run the Dickey–Fuller regression without lags, then fix the statistic instead of the regression:

Z   =t

σ^ ω^

t   − β

β^ σ^2 ω^ 2 ( − ) T se(  ) 2 ω^ σ^

: the usual variance of the residuals;  : their long-run

ω^ 2

σ^2 variance (A.18)

with no autocorrelation, Fuller

=ω^ 2

σ^2

and

Z   =t

t  β

: plain Dickey–

has the Dickey–Fuller distribution, so the same critical

Z  t values apply

### A.18 long-run variance: what ω² is  
*[L6 · A.18]*

the long-run variance is the variance of a sum, scaled:

ω =2

lim T →∞

Var

(

1 T

T

v  )

t

∑ t=1

=

γ   +0

2

∞

∑ h=1

γ h

with positive autocorrelation, sums vary more than   alone suggests

γ  0

the Newey–West estimator weights the first   sample autocovariances down linearly:

=ω^ 2

+γ^0

(1 −

2

L L ∑h=1

h L+1

γ^h )

the same object is behind HAC standard errors

//  : the autocovariance of   at lag   ·  : the bandwidth, the number of lags used

h

L

γ  h

v  t

### A.19 KPSS: why partial sums  
*[L6 · A.19]*

KPSS is the test of no random-walk component in

y   =t

a + r   +t

v  , t

r   = t

r

+t−1

u  , t

H   :

0 Var(u  ) =t

0

H  0 under walk of size distribution

v^t

I(0) ,   is t , and

: its partial sums   behave like a random settles to a fixed

S  t

2 ω^ 2 S  / t

1 ∑t T 2

H  A

under far, and the statistic is large

v^t

,   contains a random walk: its partial sums drift

so KPSS rejects in the upper tail, unlike ADF

//  : a random walk ·  : its increments ·  : a stationary error

u  t

v  t

r  t

### A.20 structural breaks: a trap for ADF  
*[L6 · A.20]*

a stationary series whose mean shifts once:

y   =t

μ   +1

(μ   −2

μ  ) 1(t >

1

T  ) +B

u  , t

u   ∼ t

I(0)

the one-time shift looks like a shock that never dies out, so ADF tends not to reject

(Perron, 1989)

I(1)

H   :0

KPSS on the same series tends to reject I(1)

” can be a break

I(0)

: “consistent with

there are unit-root tests that allow for breaks (Perron; Zivot and Andrews), and break tests, as in Rogoff, Rossi and Schmelzing

//

T  B

: the break date ·

1(⋅)

: one when the condition holds, zero otherwise

### A.21 VARs with unit roots: testing lag 2  
*[L6 · A.21]*

with

p = 2

, to test

H   :0 Φ   =2

0

, rewrite the VAR as

0

x  t = Φ   + Φ  x   + Φ  x   + e t t−1

2 = Φ   + (Φ   + Φ  ) x   − Φ   Δx   + e t

t−2

1

t−1

t−1

now   multiplies Φ   =2

Φ  2 0

are valid (Sims, Stock and Watson, 1990)

Δx t−1

, which is

I(0)

, so the usual tests of

the same works for any lag of 2 or more, but not for restrictions on lag 1, such as Granger causality in a VAR(1) in levels

### A.22 VECM: the proof  
*[L6 · A.22]*

p = 2

: subtract

x t−1

, then add and subtract

Φ  x t−1

2

:

Δx  t = Φ   + (Φ   + Φ   − I) x   − Φ  (x   − x  ) + e t

t−1

t−2

2

0

2 = Φ   + Π x   + Φ  Δx   + e t

t−1

t−1

t−1

0

1

∗ 1

p

any  : fold the last level into the one before it, leaving a difference, and repeat:

Δx  t = Φ   + (Φ   − I) x   + ⋯ + Φ  x

p−1

t−1

0

1

t−p+1

= Φ   + (Φ   − I) x   + ⋯ + (Φ   + Φ  ) x

p

p−1

t−1

0

1

p

+ Φ  x   + e t−p t − Φ  Δx p

t−p+1

t−p+1

+ e t

⋮ = Φ   + Π x   + Φ  Δx   + ⋯ + Φ  Δx

t−1

t−1

0

∗ p−1

∗ 1

//

Π =

p ∑i=1

Φ   − i

I

and

∗ −

Φ   =j

p ∑i=j+1

Φ i

, as in the theorem; for

p = 2 Φ   =1 ,

∗ −Φ  2

t−p+1

+ e t

### A.23 Granger representation: two variables  
*[L6 · A.23]*

′

(x  , y  ) t t

x   =t adjustment speeds

γ = (γ  , γ  ) y x

′

:

with one cointegrating vector

α = (1, −1)′

and

Π x   =t−1

γ  x γ  y)

(

(1 −1)

(

x y

t−1 t−1)

=

(

γ   (x x γ   (x y

t−1

t−1

− y − y

) t−1 ) t−1 )

Π = γα′

has proportional rows, so its rank is 1

for the gap to close when γ   >y must rise (

)

0

x

>t−1

y

t−1

,   must fall (

x

γ   <x

0

) or

y

in the error-correction picture, adjusts, and   is weakly exogenous

x

γ   =x

0

and

γ   =y

0.2

: only

y

### A.24 Campbell–Shiller: p − d as a present value  
*[L6 · A.24]*

lecture 04 log-linearized the return

r

=t+1

ln(P   +t+1 D  ) −

t+1

ln P  t

:

r

≈t+1

k + ρ p

+t+1

(1 − ρ) d

−t+1

p  t

rearrange to forward, with

p   −t j ρ (p

−

d

t+j

) →t+j

−t+1 0 :

d   =t

k + ρ (p

d

t+1 Δd ) +

−t+1

r

t+1

and solve

p   −t

d   =t

k 1 − ρ

+

∞

∑ j=0

j

ρ (Δd

t+1+j

−

r

t+1+j

)

an identity: it holds after the fact, so it also holds in expectation

can wander only if expected dividend growth or expected

p − d returns have a stochastic trend

//

ρ = 1/(1 + e

d−p

)

, just below one ·  : a constant from the linearization

k

### A.25 Engle–Granger: super-consistency  
*[L6 · A.25]*

−b^

b = O  (T ) (cointegrated I(1)),

p

−1

b^

−

b = O  (T

p

−1/2

) (stationary)

the variation of an the bias from endogeneity or measurement error:   stays consistent

regressor grows like  , which swamps

b^

I(1)

T 2

but in small samples   is biased and its distribution is non- t standard, so the step-1  -statistics are invalid

b^

estimators with valid standard errors, given cointegration: fully modified OLS (Phillips and Hansen, 1990; HMPY 6.3.1), which corrects OLS non-parametrically, and dynamic OLS (Stock and Watson, 1993; Zivot and Wang 12.4.2), which adds leads and lags of ΔX  t

//  : the Engle–Granger step-1 slope ·

b

−1 O  (T )

p

: shrinks like

1/T

·

O  (T p

−1/2

)

: shrinks like

1/

T

### A.26 cointegration: principal components  
*[L6 · A.26]*

summarize the   series in   by their   principal components (lecture 07):

x  t

N

N

some components are

I(1)

, some

I(0)

I(0)

series do not load on the

the series loads on at least one

I(1)

component

I(1)

components; each

I(1)

I(1)

components than

fewer series share common stochastic trends, and some combinations of them are

series means cointegration: the

I(0)

I(1)

r

with   cointegrating vectors there are stochastic trends

N − r

common

### A.27 Johansen: trace and max-eigenvalue  
*[L6 · A.27]*

order the estimated eigenvalues reduced-rank regression:

>λ^1

>λ^2 ⋯ >  λ^N

of the

LR

trace

(r  ) = 0

−T

N

∑ i=r  +10

ln(1 −

λ^i

),

LR  (r  ) =

max

0

−T ln(1 −

λ^r  +10

)

trace: against

H   :0 r ≤ r  0

against 1

H   :A r = r   +0

H   :A r > r  0

; max-eigenvalue:

H   :0 r = r  0

test from estimates

r   =0 r

0

upward; the first   that is not rejected

r  0

λ^i

a   near zero means its combination looks cointegration in that direction, and adds little to the statistics

, no

I(1)

//  : squared canonical correlations between

λ^i

Δx  t

and

them through principal components

x t−1

, both cleaned of the lagged differences ·  : the rank under

r  0

H  0

· lecture 07 reads

### A.28 Johansen: prices and dividends  
*[L6 · A.28]*

Δx   =t Φ   +0

′

γ α x   +

∗ t−1 Φ  Δx   + 1

t−1

e  , t

x   = t

(p  , d  ) t t

′

H  0

trace

5% value

max eigenvalue

5% value

r = 0

21.02

r ≤ 1

first eigenvector normalized: constant, 1 lagged difference · Shiller, annual 1871 to 2025, T = 155

· Johansen on

(1, −1.73)

(p  , d  ) t t

,

is rejected and

r = 0 Engle–Granger found

r ≤ 1

is not: one cointegrating vector, as

the estimated vector is again not close to , the present-value vector, though not formally tested here

(1, −1)

//  ,  : Shiller’s annual log real price and dividend · statistics as in A.27

p  t

d  t

### A.29 cointegration: normalization  
*[L6 · A.29]*

Corollary 1.  if   is a cointegrating vector, so is k = 0

.

v

k v

for any

so we normalize cointegrating vectors: their first element is set to 1.

Corollary 2.  if   and   are cointegrating vectors, so is any non-zero combination

w k  v +1

k  w2

.

v

so with more than one cointegrating vector, the data pin down the space the vectors span, not each vector on its own.

//  ,  ,  : any real numbers

k

k  1

k  2

### A.30 present values: other assets  
*[L6 · A.30]*

for many asset classes, the cash flows

CF  t

look

I(1)

.

so cointegration between prices and cash flows, like the one between stock prices and dividends, should hold for many kinds of assets

housing (prices and rents), mines and oil wells, patents

if a price-to-cash-flow ratio is not discount rates or in expected cash-flow growth has a stochastic trend

I(0)

, something in the

### A.31 Johansen: the complications  
*[L6 · A.31]*

all its statistics have non-standard distributions: multivariate versions of the Dickey–Fuller distribution

as for Dickey–Fuller, they depend on the deterministic terms: whether the system has trends, and whether the cointegrating vectors must also remove them

they converge slowly in small samples: use the MacKinnon, Haug and Michelis (1999) p-values, and be wary when   or is large

N

p

in Python: coint_johansen in statsmodels.tsa.vector_ar.vecm

//  : the number of series ·  : the VAR lag order

N

p

---

# Part 7: Factors and Principal Components

### references  
*[L7 · slide 2]*

1.

2.

Hurn, Martin, Phillips and Yu (2020), Financial Econometric Modeling (HMPY): sections 12.1 to 12.3 and 12.5

Ruppert and Matteson (2015), Statistics and Data Analysis for Financial Engineering: sections 18.1 and 18.2

3.

Tsay (2010), Analysis of Financial Time Series: section 9.4

4.

Diebold and Li (2006), “Forecasting the term structure of government bond yields”

Journal of Econometrics 130(2), 337–364

Stock and Watson (2002), “Forecasting Using Principal Components from a Large Number of Predictors”, JASA 97(460), 1167–1179

Bai and Ng (2002), “Determining the Number of Factors in Approximate Factor Models”, Econometrica 70(1), 191–221

Connor and Korajczyk (1986), “Performance Measurement with the Arbitrage Pricing Theory: A New Framework for Analysis”, JFE 15(3), 373–394


## factor models

### factor models: supervised and unsupervised learning  
*[L7 · slide 5]*

lecture 03 was supervised learning: a target variable  , and features that predict it

y

unsupervised learning has no target. it looks for structure in a set of series: which ones move together, and how many forces drive them

the usual use is to reduce the dimension of a problem: replace   series by

summaries

K ≪ N

N

example, interest rates: they vary by maturity, borrower and terms. which are the most influential? how many do we need in a model, and which ones?

### factor models: the yield curve  
*[L7 · slide 6]*

yield, percent per year

10y

3m 2y

y  it

//  : the yield of maturity   in month  , for move apart US Treasury constant-maturity yields, FRED (H.15), last business day of each month, 1982-01 to 2025-12; maturities 3m, 6m, 1y, 2y, 3y, 5y, 7y, 10y; percent per year.

· the lines move together, and the short and the long yield sometimes

monthly changes (percentage points),

months of levels and

T = 528

T = 527

N = 8

and

.

i = 1, … , N

t = 1, … , T

t

i

### factor models: a few forces, many series  
*[L7 · slide 7]*

a factor model describes the movements of many related series with a small number   of key variables, the factors.

K

it reduces the dimension of the problem: easier to understand, to compute and to forecast

the factors are what we model, and what we put in later models

you may know one already: the Fama–French model explains stock returns with a market factor, a size factor and a value factor

//  : the number of factors, much smaller than the number of series   · lecture 08 uses factor models for asset pricing

K

N

### factor models: the definition  
*[L7 · slide 8]*

Definition (factor model).  a panel model in which the explanatory variables are the same for every unit  :

i

K

y   =it

α   +i

β  f   +

i1 1t ⋯ + β  f   +

iK Kt

ε   =it

α   +i

′

β  f   +i t

ε  it

the factors carry the variation across series

f  kt

carry the variation over time; the loadings

β  ik

it

0

k, i, t

for all

Cov(f  , ε  ) = kt factors. this is one assumption of the factor representation; OLS inference needs additional assumptions, and orthogonality is not causality

: the errors are orthogonal to the

y  it

t //  : series   at date   ·  : its intercept · ·  : the error

α  i

i

ε  it

f   =t

(f  , … , f  ) Kt

1t

′

: the   factors at date   ·

K

t

β   =i

(β  , … , β  ) iK

i1

′

: the loadings of series  , unit first

i

### factor models: one panel, three ways, step 1 of 3  
*[L7 · slide 9]*

step 1, one cell. one yield: maturity   in month  . the scalar form of the model:

t

i

y   =it

α   +i

′

β  f   +i t

ε  it

N = 8 maturities

3m

6m

1y

2y

3y

5y

7y

10y

5y yield, percent per year

2007-06, 5y: 4.92%

T = 528 months

one cell: one date, one maturity

1985 1990 1995 2000 2005 2010 2015 2020 2025

// left: the

T × N

panel, rows are months, columns are maturities (a schematic, not data) · right: the series of the highlighted maturity

### factor models: one panel, three ways, step 2 of 3  
*[L7 · slide 10]*

step 2, one row. one date: all   yields at once, the cross- section. stack them in  :

Y  t

N

Y   =t

α + Bf   +t

ε  t

N = 8 maturities

3m

6m

1y

2y

3y

5y

7y

10y

yield on 2007-06, percent per year

T = 528 months

3m 1y

2y

3y

5y

7y

10y

one row: one date, the cross-section Y_t

maturity

//

Y   =t

(y  , … , y  ) N t

1t

′ N × 1 :

·

α = (α  , … , α  ) N 1

′

·  :

B N × K

with entries

β  ik

·  :

ε  t N × 1

· right: one date is one yield curve

### factor models: one panel, three ways, step 3 of 3  
*[L7 · slide 11]*

step 3, one column. one maturity: all   months, the time series. stack them in  :

Y  i

T

Y   =i

1  α   +T i F β   +i

ε  i

N = 8 maturities

3m

6m

1y

2y

3y

5y

7y

10y

5y yield, percent per year

T = 528 months

one column: the 5y yield, the time series Y_i

1985 1990 1995 2000 2005 2010 2015 2020 2025

//

Y   =i

(y  , … , y  )

iT

i1

′

:

T × 1

1  T ·  : a

T × 1

vector of ones ·  :

F

T × K

, row   is   ·  :

ε  i

t

′ f  t

T × 1

· right: one maturity is one time series

### factor models  
*[L7 · slide 12]*

factor models: time versus cross-section.

the three forms are the same model, cut three ways.   and share a letter, so we say which one we mean:

Y  t

Y  i

Y  t B

, one date: the cross-section, an tie its entries together

N × 1

vector. the loadings

, one series: the time series, a

Y  i tie its entries together

T × 1

vector. the factors

F

y   =it

α   +i

′

β  f   +i t

ε   ⟺it

Y   =t

α + Bf   +t

ε   ⟺t

Y   =i

1  α   +T i F β   +i

ε  i

### factor models: observed factors  
*[L7 · slide 13]*

when the factors are series we can see, each unit has its own time-series regression, and the loadings are its coefficients.

Example (CAPM).  a one-factor model for excess returns, not for price levels:

r   −it

r   =f t

α   +i

β  (r

i mt

−

r  ) +f t

ε  it

the regression allows an intercept  ; the CAPM adds the pricing restriction

α   =i

0

α  i

Fama–French add a size and a value factor to the same regression. lecture 08 treats the details

//  : return of asset   ·  : the risk-free rate ·

: the market return ·  : the market loading

i

r  f t

r

mt

r  it

β  i

### factor models: latent factors  
*[L7 · slide 14]*

but factor models are also used when we do not observe the factors: a latent factor model. we cannot see  . what can we see?

f  t

the covariance of the series. if

Cov(f  , ε  ) = t

t

0

,

Σ = B Σ   B +

′ Σ  ε

f

the common part N

series move together

BΣ  Bf

′

K has rank at most  : a few forces make

so the covariance matrix   is where a latent factor model shows up

Σ

//

Σ = Var(Y  )t

:

N × N

·

Σ   =f Var(f  )t K × K

:

·

Σ   =ε Var(ε  )t

:

N × N

### factor models: principal components  
*[L7 · slide 15]*

there are several ways to estimate a latent factor model. the most widely used is principal components (PCA).

it needs no factor series: the factors are built from the eigenvectors of the covariance matrix

the answer is not unique: other factors and loadings fit equally well. we fix a convention and say so (A.5)

next: what PCA computes, one component at a time


## principal components

### PCA: the data matrix  
*[L7 · slide 16]*

T we have   series observed at   dates. PCA starts by centering each series, then stacks the dates in rows:

N

′ x  1

X =

⋮ ′ x  T

X

is

T × N

,

x   = t

Y   −t

Yˉ

,

S =

X X′ T − 1

: row   is the centered cross-section  , the same

t

′ x  t

object as in the factor model

S

is the sample covariance matrix, our estimate of  .

Σ

everything below is computed from

S

//  : the

Y  t

N × 1

cross-section at date   ·

t

=Yˉ

1 ∑t T

Y t

: the vector of sample means · means are added back whenever we rebuild the raw data

### PCA: the problem, the weighted sum with the most variance  
*[L7 · slide 17]*

summarize the   series by one weighted sum w

?

N

′ w x t

. which weights

Problem.  choose   to maximize the variance of the sum, with the weights scaled to length one:

w

′ Var(w x  ) =

t

′ w S w

subject to

′

w w =

1

max w

the solution is with   the largest eigenvalue

w = v  1

λ  1

, the first eigenvector of  :

S

Sv   =1

λ v 1 1

,

the first principal component is the series of scores P C   =1t ′ v  x t 1

w

//  : a candidate weight vector ·  : the solution ·  : its eigenvalue, which equals 1

it grows without bound

· without

w w =′

1

λ  1

v  1

Var(P C  )1t

·

Var

is the sample variance, denominator

T −

### PCA: turning the line, step 1 of 4  
*[L7 · slide 18]*

step 1, a trial line. the monthly changes of two yields. any direction   gives scores perpendiculars. their variance is a number:

, the feet of the dropped

′ w x t

w

′ Var(w x  ) =

t

w S w′

10y change, percentage points

−1.5 −1.0 −0.5 0.0

trial line 15°: variance 0.143

months (count)

2y change, percentage points

score w'x, percentage points

// changes in percentage points, centered ·  : the pair of centered changes at date   Monthly changes of the 2y and 10y yields in percentage points, centered, not standardized: variances 0.102 and 0.093, covariance 0.083. Trial line at is 0.181

0.196 = tr(S) = 0.196

: variance of

(−0.69, 0.73)′

(0.73, 0.69)′

0.015

′ w x t

with

with

15∘

;

;

λ   =2

λ =2

λ +1

v   =1

v   =2

.

x  t

t

0.143

.

λ   =1

### PCA: turning the line, step 2 of 4  
*[L7 · slide 19]*

step 2, the best line. turn it until the score variance is largest:  . the drops are shortest:

v  1

max ′ w w=1

′

w S w =

λ   ⟺1

min w w=1 ′

∑ t w w x  ∥′

∥x   −

t

2

t

10y change, percentage points

variance 0.181 = λ1

v1

months (count)

−1.5 −1.0 −0.5 0.0

2y change, percentage points

score v1'x, percentage points

∥x   −t ww x  ∥′ t

// means shorter drops

: the length of the drop from   to the line · each point has a fixed length,

x  t

2 ∥x  ∥ =t

′

(w x  ) + t

2

2 drop

, so a larger spread of scores

Monthly changes of the 2y and 10y yields in percentage points, centered, not standardized: variances 0.102 and

0.093, covariance 0.083. Trial line at (−0.69, 0.73)′

0.196 = tr(S) = 0.196

λ   =2

λ   +1

;

.

15∘

: variance of

′ w x t

is

0.143

.

λ   =1

0.181

with

v   =1

(0.73, 0.69)′

;

λ   =2

0.015

with

v   =2

### PCA: turning the line, step 3 of 4  
*[L7 · slide 20]*

step 3, what is left. remove the first component from every lie along the perpendicular: point. the residuals

v  P C 1t 1

x   −t

e   =t

x   −t

v   P C  , 1t 1

P C   = 1t

′ v  x t 1

10y change, percentage points

variance of the residuals 0.015

months (count)

−1.5 −1.0 −0.5 0.0

2y change, percentage points

residual score v2'x, percentage points

e  t

//  : the part of   the first component does not explain · this is “regress the series on the 2y and 10y yields in percentage points, centered, not standardized: variances 0.102 and 0.093, covariance 0.083. Trial line at

and keep the residual” Monthly changes of

P C  1

x  t

variance of

′ w x t

is

0.143

.

λ   =1

0.181

with

v   =1

(0.73, 0.69)′

;

λ   =2

0.015

with

v   =2

(−0.69, 0.73)′

;

λ   +1

λ   =2

0.196 = tr(S) = 0.196

.

15∘

:

### PCA: turning the line, step 4 of 4  
*[L7 · slide 21]*

step 4, the second line. the best line through the residuals is  , at a right angle to  . the two variances add up to the total:

v  1

v  2

′ v  v   =1 2

0,

λ   +1

λ   =2

tr(S)

10y change, percentage points

0.181 + 0.015 = 0.196 = tr(S)

v2

v1

months (count)

−1.5 −1.0 −0.5 0.0

2y change, percentage points

scores v1'x (navy), v2'x (red)

v  2

//  : the second eigenvector, with   its eigenvalue · percentage points, centered, not standardized: variances 0.102 and 0.093, covariance 0.083. Trial line at 0.181

: the sum of the two variances Monthly changes of the 2y and 10y yields in 0.143

0.196 = tr(S) = 0.196

: variance of

(−0.69, 0.73)′

(0.73, 0.69)′

is

0.015

′ w x t

with

with

15∘

;

;

λ   =2

λ =2

λ +1

v   =1

v   =2

.

tr(S)

λ  2

.

λ   =1

### PCA: the second component  
*[L7 · slide 22]*

what if one component is not enough? take the residuals from P C  1

and find the best weighted sum of those.

Problem.  the same maximization, with one more constraint:

′ w S w

max w

subject to

′

w w =

1, w v   =′

1

0

the solution is  , the second eigenvector of  , and

S

v  2

P C   =2t

′ v  x t 2

equivalent: regress each series on covariance

′ S − λ  v  v 1 1 1

, and its leading direction is

v  2

P C  1

. the residuals have

//

w v   =′ 1

0

: the new weights are orthogonal to the first ones ·

′ v  v1 1

: an

N × N

matrix of rank one

### PCA: the  -th component  
*[L7 · slide 23]*

j

repeat the trick. each new component is the best weighted sum that is orthogonal to the earlier weights.

Definition (principal components).  for

j = 1, … , N

,

v   =j

arg

max w

′

w S w s.t. w w =

′

1,  w v   =′

i

0 for i < j,

P C   =jt

′ v  x t j

S is the  -th eigenvector of  , with eigenvalue  , ordered

λ  j

v  j λ   ≥1

j λ   ≥2 ⋯ ≥ λ ≥N

0

we can build up to   components. the score series whole series over  , not an average

t

N

P C  jt

is the

### PCA: three properties  
*[L7 · slide 24]*

1.

the variance of the  -th score series is the  -th eigenvalue, so the components come in order of variance

j

j

2.

different components are uncorrelated in the sample

3.

the series are weighted sums of the   components: nothing is lost if we keep all of them

N

Var(P C  ) =jt

λ  , j

Cov(P C  , P C  ) = it

jt

0  (i = j),

x   =t

N

∑ j=1

v   P C jt

j

// all three hold in the sample, for the centered data · uncorrelated is not independent, and says nothing about correlation across time · x   =t

because   is orthogonal

′ V V x t

V

### PCA: the matrix form  
*[L7 · slide 25]*

Definition (the matrix form).  stack the eigenvectors in (v    …  v  ) N

V = and the eigenvalues in  . the homework’s notation:

Λ

1

′ S = V ΛV ,

F =

XV  , K

X ≈

′ F V  K

F

is

T × K

: column   is the score series

j

P Cjt

. it is the

matrix of estimated factors

is

N × K

V  K weights and the loadings

K

: the first   columns of  . it holds both the

V

K = N

with the sample covariance is

the centered data are reconstructed exactly, and ′ λ  v  v j j j

S =

∑j

Λ = diag(λ  , … , λ  ) N 1

// covariance PCA

·

V V =′

I

·

′

F F /(T −

1) = Λ  K

, the first   eigenvalues · raw data:

K

=Y^

+T yˉ′ F V  DK 1

′

, with

D = diag(s  )i

, or

D = I

for

### PCA: weights and loadings, one table read two ways  
*[L7 · slide 26]*

maturity

v  1

v  2

v  3

weight in the eigenvector

3m

6m

1y

2y

3y

5y

7y

10y

read a column: the weights the yields

level, 83.1%

slope, 13.4%

curvature, 2.1%

3m

1y

2y

3y

5y

7y

10y

[v  ] j i

that build component   from

j

read a row: the loadings each component

β   =ij

[v  ] j i

, how maturity   moves with

i

// weights:

P C   =jt

∑i

[v  ]   x it j i

· loadings:

x   ≈it

∑j≤K j i

[v  ]   P C jt

· monthly changes, rows are maturities

### PCA: the loadings read level, slope, curvature  
*[L7 · slide 27]*

weight in the eigenvector

level, 83.1%

slope, 13.4%

curvature, 2.1%

3m

1y

2y

3y

5y

7y

10y

has the same sign everywhere: all yields move together, a

v  1 level shift

changes sign: short and long yields move in opposite

v  2 directions, a slope

v  3

separates the middle from the two ends: curvature

//

P C   =jt

′ v  x t j

· the names describe the shapes of the loadings, after a sign convention. PCA does not discover causes

### PCA: the sign is a convention  
*[L7 · slide 28]*

v  j flip   to matters changes:

−v  j

. the scores flip with it, and nothing that

(−F  )(−v  ) =

j

j

′

′ F   v  , j j

Var(−F  ) =

j

λ  j

the fitted data and the variance shares are the same. the sign is a convention

so fix a convention before talking about the sign of a loading: here   sums to a positive number,   is positive at the 3 month and   is positive at the 2 year

v  2

v  1

v  3

apply the flip to the vectors and the scores together

F  j

//  : column   of   · a sign flip is the simplest case of the rotation in A.5 · in software, eigh returns each eigenvector with an arbitrary sign

j

F

### PCA: the variance decomposition  
*[L7 · slide 29]*

N the total variance of the   series is the sum of the eigenvalues, so each component has a share:

N

∑ i=1

Var(x  ) =

it

tr(S) =

N

∑ j=1

λ  , j

share   =

j

λ  j N ∑i=1

λ i

K

the first   components account for the fraction λ λ  / ∑j≤K j ∑i≤N i tr(V ΛV ) =′

tr(ΛV V ) =′

because

V V =′

I

λ  ∑j j

//

tr(S)

: the sum of the diagonal, the variances ·   is a variance, so it is in the units of the data squared; the share is unit-free

λ  j

### scree plots: the definition  
*[L7 · slide 30]*

a scree plot graphs the eigenvalue  , or its share, against the component number. we read how many components are “enough”.

λ  j

cumulative share   =K

K ∑j=1 N ∑i=1

λ j

λ i

look for an elbow: after it, each extra component adds little. scree is the rubble at the foot of a cliff

how much is “enough” is a judgement. Ruppert and Matteson do it for 11 Treasury maturities; we do it for our eight

### scree plots: Treasury yield changes  
*[L7 · slide 31]*

share of variance, percent

component

//

share   =j

λ  /

j ∑i

λ i

, bars · cumulative share, line · eigenvalues of   for monthly changes in percentage points

S

share of variance, percent

PC1

PC2

PC3

first three

changes, covariance

changes, correlation

levels, covariance

### principal components  
*[L7 · slide 32]*

PCA: rebuilding one month, step 1 of 3.

step 1, one component. the eight changes in one month, as dots. the first component alone gives a smooth line through them:

(1)

Δyt

=

+Δy

v   P C 1t 1

change in the yield, 1982-07, points

K = 1

RMSE 80.1 bp

3m

1y

2y

3y

5y

7y

10y

Δy

: the vector of mean monthly changes · the plotted fit adds the means back to the centered PCA reconstruction

// the observed monthly changes · the month is chosen by a rule in code Month shown: 1982-07 (the largest absolute PC2 score among the

∑j≤K j

v  P C jt

; the dots are

changes). Root mean squared error of the fit across the 8 maturities, basis points:

K = 1

: 80.1,

K = 2

: 14.6,

K = 3

: 9.6.

### principal components  
*[L7 · slide 33]*

PCA: rebuilding one month, step 2 of 3.

step 2, two components. add the second component. the line can now tilt, and gets closer to the dots:

(2)

Δyt

=

+Δy

v   P C   + 1

1t

v   P C 2t 2

change in the yield, 1982-07, points

K = 2

RMSE 14.6 bp

3m

1y

2y

3y

5y

7y

10y

//

(K)

Δyt

: the fit with   components, the means added back to the centered reconstruction · the dots are the observed monthly changes Month

K

shown: 1982-07 (the largest absolute PC2 score among the changes). Root mean squared error of the fit across the 8 maturities, basis points: K = 1

K = 3

K = 2

: 80.1,

: 14.6,

: 9.6.

### principal components  
*[L7 · slide 34]*

PCA: rebuilding one month, step 3 of 3.

step 3, three components. add the third. the line bends, and closes on the dots. the remaining five components add the rest:

(3)

Δyt

=

+Δy

v   P C   + 1

1t

v   P C   + 2

2t

v   P C 3t 3

change in the yield, 1982-07, points

K = 3

RMSE 9.6 bp

3m

1y

2y

3y

5y

7y

10y

// with all Month shown: 1982-07 (the largest absolute PC2 score among the changes). Root mean squared error of the fit across the 8

components the fit is exact · this is in-sample reconstruction, not a forecast

N = 8

maturities, basis points:

K = 1

: 80.1,

K = 2

: 14.6,

K = 3

: 9.6.

### PCA: levels and changes ask different questions  
*[L7 · slide 35]*

share of variance, percent

monthly changes

yield levels

component

component

levels PCA describes variation in yield levels. persistent common movement can dominate it

changes PCA describes monthly movements. a large first level share does not identify the number of stochastic trends

// levels   and changes

y  it

Δy   =it

y   −it

y

i,t−1

·

share   =j

λ  /

j ∑i

λ i

in each panel

### numerical example: five people  
*[L7 · slide 36]*

raw data,

N = 2

and

T = 5

standardized,

z   =it

(y −it

yˉi

)/s i

person

height (in)

weight (lb)

person

z

height

z

weight

Means 68.2 in and 165.0 lb; standard deviations (n − 1) 3.56 in and 11.18 lb.

// height in inches, weight in pounds ·  : the mean of variable   ·  : its sample standard deviation, denominator

i

s  i

yˉi

because the two variables have different units

T − 1

· we standardize

### numerical example: the cloud, step 1 of 4  
*[L7 · slide 37]*

step 1, the cloud.   is how strongly the two rise together:

ρ

ρ = corr(z

height

, z

weight

)

weight, standardized

height, standardized

correlation ρ = 0.97

//

R =

1 ρ

(

ρ 1)

: the correlation matrix, the covariance of the standardized data ·   is on the figure

ρ

### numerical example: the two axes, step 2 of 4  
*[L7 · slide 38]*

step 2, the axes. the eigenvectors of   are the new axes, with eigenvalues

1 ± ρ

:

R

λ   =1

1 + ρ,

λ   =2

1 − ρ,

share   =j

λ  /2j

weight, standardized

share of variance, percent

PC1 98.6%

PC2 1.4%

height, standardized

λ  , λ 2 1

// 98.6% and 1.4%.

: the variances along the new axes, summing to

v   =1

(0.71, 0.71)′

,

v   =2

(−0.71, 0.71)′

.

tr(R) = 2

Correlation

ρ = 0.973

. Eigenvalues 1.973 and 0.027 (that is,

1 ± ρ

), shares

### numerical example: the scores, step 3 of 4  
*[L7 · slide 39]*

step 3, the scores. a person’s scores are the coordinates on the new axes. person 1:

P C   =1t

′ v  z  , t 1

t =

1

weight, standardized

share of variance, percent

PC1 98.6%

PC2 1.4%

height, standardized

person 1: PC1 score -1.98, PC2 score +

z  t

//  : the standardized pair of person  , a column vector whose transpose is row   of the scores is on the next slide

t

t

5 × 2

matrix   ·

Z

V = (v   v  ) 2

1

· the table of all five

### numerical example: the scores of the five people  
*[L7 · slide 40]*

F = ZV ,

F   =t,j

′ v  z t j

person

P C  1

P C  2

Person 1 by hand, from unrounded values: 1.341641)/

P C   =1 (1.459155 − 1.341641)/

≈2 −1.98046

and

P C   =2

(−1.459155 − 0.08310

≈2

.

//

F t,j

: the score of person   on component   ·  : the standardized pair of person  , a column vector · each score is a dot product of the

t

t

j

z  t

pair with an eigenvector

### numerical example: one component, step 4 of 4  
*[L7 · slide 41]*

step 4, one component. each point drops onto the first axis:

=Z^

′ F   v 1 1

(K =

1)

weight, standardized

height, standardized

share of variance, percent

PC1 98.6%

PC2 1.4%

//  : the first column of  , a iz^it s

F  1 · what the second component held is the distance each point moves

5 × 1

F

Z^

vector ·  : the rank-one reconstruction of the standardized data · back in inches and pounds:

=y^it

+yˉi

### numerical example: what the weights mean  
*[L7 · slide 42]*

for two standardized variables with eigenvector directions are fixed. only the correlation depends on the data:

, the ordered

ρ > 0

ρ

R =

1 ρ

(

ρ 1)

,

v   = 1

1 2

1 1)

,

(

v   = 2

1 2

−1 1 )

,

(

λ   = 1,2

1 ± ρ

P C   =1

z   + z w h 2

,

P C   = 2

z   − z h w 2

Rv   =1

check: contrast; at basis is valid

(1 + ρ) v  1 ρ = 0

. for

ρ < 0

the leading direction is the

the eigenvalues tie and any orthonormal

equal weights are a feature of a law of PCA. the turning-line slides used the covariance of 2 two yield changes, so their weights are not fixed at

with standardization, not

(1, 1)/

N = 2

//  ,  : standardized height and weight ·

z  h

z  w

depend on the data

v  , v 2 1

: the eigenvectors, with the sign convention of this deck · next slide: the weights do

### numerical example: inches and pounds  
*[L7 · slide 43]*

weight minus its mean, pounds

PC1 99.5%

height minus its mean, inches

s  , s hh ww

// direction would turn

: the raw variances of height and weight,

without standardizing, PCA of the raw covariance matrix follows the variable with the largest variance.

S =

s  hh s hw

(

s hw s ww)

,

Sv   = 1

λ  v 1 1

Raw covariance matrix (inches and pounds): variance of height 12.70, of weight 125.00, covariance 38.75. PC1 (0.297, 0.955)′

, share 99.5%.

=

s

hw

their covariance · the pull of weight is units, not importance: in kilograms the

### numerical example: naming a component is a hypothesis  
*[L7 · slide 44]*

P C  2 contrasts standardized weight with standardized height. these observations contain no information identifying muscle or fat

a name from the signs of the weights rests on five people and a small share of the variance: a hypothesis, not a finding

level, slope and curvature earn their names differently: the loading shapes repeat across many samples of the yield curve

signs describe a contrast, not its cause. testing a muscle- versus-fat interpretation requires independent measurements of body composition; flipping a component’s sign changes no evidence.

//

P C  2

: the second component · the share of the second component is in the table of the step 2 slide

### principal components  
*[L7 · slide 45]*

PCA: demean or standardize?

S PCA of the covariance matrix  , or of the correlation matrix R

? the second is PCA of the standardized series.

−1 −1 R = D S D ,

D =

diag(s  , … , s  ) N

1

same units and a meaningful scale: use the covariance. different units or very different variances: use the correlation

the shares barely differ in both examples. for the five people the direction of the first component does: see the PC1 weights column

PC1

share, covariance (%)

share, correlation (%)

weights, covariance

weights, correlation

Treasury changes

five people

0.27 to 0.39

(0.30, 0.95)

0.28 to 0.38

(0.71, 0.71)

//  : the sample standard deviations   on the diagonal · Stock and Watson (2002) standardize their predictors · when forecasting, estimate

D

s  i

all transformations inside each training sample

### from PCs to a factor model: keep the first    
*[L7 · slide 46]*

K

keep the first rest in the error:

K < N

components as the factors, and put the

y   =it

+yˉi

K

∑ j=1

β   P C   +

jt

ij

ε  , it

β   = ij

[v  ]  , j i

ε   = it

N

∑ j=K+1

β   P C jt

ij

in matrix form residuals

ε  it

X = F V +K

′

E

, with

′ E = X − F V  K

the matrix of

this is the factor model of the first part, with the factors f  t

estimated by the scores

P C  jt

yˉi

//  : the mean of series   (the intercept  ) · of centered, unstandardized data; with standardized scores the raw-unit loading is

s  [v  ] j i i

α  i

β  ij

: the loading of series   on component  , unit first ·  :

E T × N

j

i

i

· this is covariance PCA

### from PCs to a factor model: the residual is not automatically idiosyncratic  
*[L7 · slide 47]*

the dropped components form the residual. its covariance is

Var(ε  ) =t

N

∑ j=K+1

′ λ   v  v j j

j

it is orthogonal to the retained scores in the sample, but it is generally not diagonal: the residuals of different series can still move together

“idiosyncratic risk” needs extra assumptions (an approximate factor model). dropped components can hold common, predictable, even priced structure

//  : the

ε  t

N × 1

residual at date   ·

t

′ v  v j j

: an

N × N

matrix of rank one

### principal components  
*[L7 · slide 48]*

choosing K: the scree plot and a criterion.

how many components   to keep?

K

ad hoc: read the scree plot and decide how much is “enough”

K Bai and Ng (2002): choose   to minimize an information criterion, a trade-off between fit and the number of factors

=V^K

T − 1 N T

N

∑ j=K+1

λ   falls as K grows

j

//

V^K

: the mean squared residual of the  -factor fit ·  : eigenvalues of   · more factors always fit better, so we need a penalty

K

S

λ  j

### choosing K: Bai–Ng, fit plus penalty  
*[L7 · slide 49]*

IC  (K) =

p1

log

+V^K K

N + T N T

log

N T ( N + T

,

)

V^K

=

1 N T

N

T

∑ i=1

∑ t=1

2 u^it

the first term is the fit, the second the penalty that grows 0, 1, … , K  max with  . choose   among

to minimize

IC  p1

K

K

are the residuals of the  -factor model, not variances.

K

is fixed in advance, below the rank, so that

log

V^K

u^it K  max is defined

the criterion is built for large   and large   in an approximate factor model: Bai and Ng (2002), Econometrica 70(1), 191–221

N

T

//  : the residual of series   at date   ·

t

i

u^it

IC  p1

: the first of several criteria in the paper

### choosing K: Bai–Ng in two panels  
*[L7 · slide 50]*

IC_p1(K)

simulated, N = 50, T = 200

yields, N = 8, T = 527

number of factors K

number of factors K

=K^

arg

min 0≤K≤K  max

IC  (K) p1

// left: one simulated panel in the intended large- , large-  setting. right: our eight yields, which are outside that setting · one

N

T

simulated draw illustrates the method, it does not validate it Simulated panel (design): one draw, seed 60231: F (T x K) and B (N x K) iid N(0, 1), noise e (T x N) iid N(0, 1), X = F B’ + e; N = 50, T = 200, K = 3; draws in the order F, B, e; candidate K = 3 (simulated), 0.262 (yields).

, the largest candidate. Per-factor penalty: 0.092

in this draw. Treasury changes:

(below the rank,

); IC  selects

; IC  selects

K = 0, … , 7

K = 0, … , 8

K = 7

N = 8

p1

p1

### pricing: variance explained is not pricing  
*[L7 · slide 51]*

PCA ranks components by how much they move. pricing asks what they earn.

e E(r  ) =it

′ β  θ i

versus

share   =

j

λ  /

j ∑i

λ i

a low-variance component can be priced, and a high-variance component can have no risk premium

a share of variance alone neither proves nor disproves that a factor model is adequate for pricing

PCA never looks at average returns. lecture 08 builds the pricing tests

//  : the excess return of asset   ·  : the vector of risk premia, one per factor ·  : the loadings on the factors

i

θ

β  i

e r  it

### principal components  
*[L7 · slide 52]*

factors: observed and latent answer different questions.

observed factors

latent factors (PCA)

named, and sometimes traded

flexible: no factor series is needed

but possibly omitted, mismeasured or inadequate

but sensitive to units, sample, normalization and rotation. no automatic label, traded return or risk premium

// a component is a candidate factor, not a factor return · what to do with candidate factors in a pricing model is lecture 08

### flashback: the Johansen test  
*[L7 · unnumbered]*

>_ section

1.

Johansen

2.

Johansen and PCA

### Johansen: back to the VECM of lecture 06  
*[L7 · slide 53]*

flashback: the Johansen test

, as a vector lecture 06 wrote a system of   series, each error-correction model (VECM). we keep its notation, in bold, and suppress deterministic terms in this displayed equation; the empirical test includes a constant:

I(1)

N

Δx   =t Π x   +t−1

p−1

∑ i=1

Φ  Δx   +

t−i

∗ i

e  , t

Π =

γ α′

the columns of   are the cointegrating vectors;   holds the speeds of adjustment

α

γ

α α  i

here is the cointegrating matrix, not the factor intercept of the first part

//  :

x  t N × 1

, bold to keep it apart from the centered   of PCA ·  :

Π N × N

·  :

α N × r

·  :

γ N × r

x  t

·  : short-run coefficients ·  : the VAR lag

p

∗ Φ  i

order · this part is not in homework 4

### flashback: the Johansen test  
*[L7 · slide 54]*

Johansen: the rank of   counts the long-run relations.

Π

r = rank(Π)

the rank counts the cointegrating vectors. the other directions are common stochastic trends.

N − r

: no cointegration. the VAR in differences is the

r = 0 right model

0 < r < N r series share

:   long-run relations, and

N − r

trends that the

: every series is stationary on its own. no common trend

r = N is left

r //   (factors) and   (cointegrating vectors) count different things:   counts relations that remove a trend,   the forces behind the series

K

K

r

### Johansen: three yields, levels and spreads  
*[L7 · slide 55]*

flashback: the Johansen test

yield, percent per year

spread, percentage points

10y 3m 2y

10y - 3m

2y - 3m

s

10y,3m t

2y,3m // t it here by eye, and test it in the next slides

2y y   −t

10y −t

and

3m t

3m t

=

=

y

y

y

s

· dashed: the sample mean of each spread · the levels wander, the spreads stay near their means: we see

### Johansen: what to expect, one common trend  
*[L7 · slide 56]*

flashback: the Johansen test

predict before testing. if the short rate is premia are stationary, the expectations hypothesis says that the spreads are stationary:

and term

I(1)

α =

x   = t

3m y t 2y y t 10y y t

,

r =

2, N − r = 1

the two columns of   are the spreads given by the benchmark. they are not estimated

2y − 3m

α

and

10y − 3m

,

so we expect trend, the level

r = 2

: two stationary spreads, and one common

N = 3

// prediction could fail

r

yields ·  : the number of cointegrating vectors ·

′ α x t

stacks the two spreads · if term premia had a stochastic trend, the

### Johansen: the two statistics  
*[L7 · slide 57]*

order the estimated eigenvalues observations left after the lags:

2 >ρ^1

2 2 ⋯ > ρ^N >ρ^2

. with

T eff

flashback: the Johansen test

LR

trace

(r  ) = 0

−T eff

N

∑ i=r  +10

ln(1 −

2 ρ^i

),

LR  (r  ) =

max

0

−T   ln(1 −

eff

2 ρ^r  +10

)

trace:

H   :0 r ≤ r  0

against

H   :A r > r  0

max-eigenvalue:

H   :0 r = r  0

against

H   :A r = r   +0

1

test from the critical values are non-standard

r   =0

0

upward and stop at the first   not rejected.

r  0

: the sample size after the lag losses ·  : squared canonical correlations (lecture 06, A.27, wrote  ) Yields

2 ρ^i

T = 528

months. Lag order by AIC from VAR(y).select_order() at its default maximum (18 lags):

p = 2

λ^i , so

r  0

H  0

//  : the rank under 3m, 2y, 10y, 1982-01 to 2025-12, k_ar_diff statsmodels.

·

= 1

T eff

lagged difference; det_order

= 0

(a constant);

T   =eff

526

. Critical values: MacKinnon, Haug and Michelis (1996), as tabulated in

### Johansen: the sequential test on three yields  
*[L7 · slide 58]*

flashback: the Johansen test

r   =0

0  →  1  →  2 :

reject H   if LR(r  ) >

0

0

5% critical value

r  0

trace

5% value

max eigenvalue

5% value

2 ρ^i

Sequential rule (stop at the first nonrejection at 5%): trace selects (r   +0 trace

, max eigenvalue selects .

equals max

r = 3 1)

. Trace

minus

r = 1

(r  )0

(r  )0

// trace and max-eigenvalue statistics with their 5% critical values, and   · rows appear one at a time ·  : the rank under

r  0

2 ρ^i

H  0

### Johansen: the two tests disagree  
*[L7 · slide 59]*

both tests reject

r = 0

: the three yields are cointegrated

flashback: the Johansen test

the trace test also rejects relations. its last step rejects

r ≤ 1

, so there are at least two

r ≤ 2

and gives

r = 3

the max-eigenvalue test does not reject row, and gives

r = 1

r = 1

in the second

would mean that each yield is stationary on its own.

r = 3 = N we can check that directly, with the unit-root tests of lecture 06.

// the rank chosen also depends on the lags, the deterministic terms and the sample: report the grid (A.12), and never pick the specification that gives the rank you expected

### Johansen: unit-root tests, yields and spreads  
*[L7 · slide 60]*

flashback: the Johansen test

two direct checks with the ADF test of lecture 06: does each yield, and each spread, have a unit root?

Δs   =t

a + b s

+t−1

p−1

∑ i=1

c   Δs i

t−i

+

e  , t

H   : 0

b = 0 (unit root)

ADF on

statistic

p-value

lags (AIC)

10y - 3m (constant)

-3.83

0.003

10y - 2y (constant)

-3.84

0.003

2y - 3m (constant)

-4.58

< 0.001

3m (constant and trend)

-2.97

0.141

2y (constant and trend)

-2.14

0.525

10y (constant and trend)

//  : a spread or a yield ·  : the coefficient on the lagged level · spreads with a constant, yields with a constant and a trend

b

s  t

### flashback: the Johansen test  
*[L7 · slide 61]*

Johansen: the verdict, two relations.

each yield: a unit root is not rejected at 5 percent. the yields do not look stationary on their own, which argues against r = 3

each spread: a unit root is rejected. two independent spreads are stationary, so r ≥ 2

r = 2 together: level of the yield curve

, as predicted. one common trend is left, the

the Johansen tests alone did not settle the rank here. with the unit-root tests, the evidence points to

r = 2

.

// the max-eigenvalue test’s r = 2 evidence, so

is the reading that fits all the tests, not a proof · the third spread,

r = 1

: its second-row statistic falls short of the 5% value · caveat: not rejecting a unit root is weak

10y − 2y

, is the difference of the other two

### Johansen and PCA: same toolkit, different objective  
*[L7 · slide 62]*

PCA

Johansen

flashback: the Johansen test

matrix: the covariance   of the data

S

objective: variance

eigenvalues  : variances of the components

λ  j

sorts combinations of the series by variance

matrices: moments of , after removing the lagged differences and the specified deterministic terms

and

x t−1

Δx  t

objective: correlation

eigenvalues  : squared canonical correlations

2 ρ^i

sorts combinations of the levels by how strongly the lagged level predicts the change

both solve an eigenvalue problem. but the Johansen eigenvalues are not those of  , and the Johansen combinations are not principal components.

Π^

//  : lecture 06, A.27, wrote  ; we change the letter so that it is not mistaken for a PCA variance

λ^i

2 ρ^i

λ  j

### Johansen and PCA: first and last level components  
*[L7 · slide 63]*

first PC of the levels of 3m, 2y, 10y, 97.0% of the variance, lag-one autocorrelation 0.996

flashback: the Johansen test

last PC, 0.21% of the variance, lag-one autocorrelation 0.865

first level component: P C   =1t

′ v  x  , t 1

last level component: P C   =

N t

′ v  x  N t

// Lag-one autocorrelations of the scores of the levels PCA of 3m, 2y, 10y: PC1 0.996, PC2 0.967, PC3 0.865; 10y − 3m spread 0.966. The last

PC has the smallest autocorrelation and is the one plotted.   here: the three centered yield levels, roughly separate trends from stationary combinations; they are not the Johansen combinations

x  t

N = 3

· sample PCs of levels only

### flashback: the Johansen test  
*[L7 · slide 64]*

Johansen: back to principal components.

the one common trend is a level movement shared by all three yields. it need not equal the first sample principal component.

N − r = 1 ⟺ one common stochastic trend, shared by all three yields

the first component of the yield levels takes most of their variance: what one common trend would produce

Johansen and the unit-root tests count the trends; the scree plot only describes sample variance

//  : the number of cointegrating vectors ·

r

N − r

: the number of common trends · levels PCA is in the scree slides, the caveats are in A.8


## Diebold and Li

### Diebold–Li: the term structure  
*[L7 · slide 65]*

the term structure is how yields vary with maturity at one date. Diebold and Li (2006) forecast it with a latent factor model.

y  (τ ) : t

the yield at date t of a bond that matures in τ  months

the paper uses 17 maturities, from 3 to 120 months, of interpolated zero-coupon yields, for 1985 to 2000

we use our eight constant-maturity yields as an illustration, not a replication

//  : the maturity in months ·  : the month

τ

t

### Diebold–Li: the model  
*[L7 · slide 66]*

y  (τ ) = t

β   +1t

β 2t

1 − e−λτ λτ

+

1 − e−λτ

β 3t ( λτ

−λτ

− e

)

+

ε  (τ ), t

λ =

0.0609

β  , β  , β 3t 2t

1t

are the three factors, one value per month

the weights on them are known functions of the maturity  . in L matrix form,

with   an

matrix

N × 3

L β   +t

Y   =t

ε  t

τ

λ

is a decay rate per month, fixed at 0.0609. it is not an

eigenvalue

β =t

(β  , β  , β  ) // 3t 2t time-varying coefficients

L

1t

′

·  : the loadings, evaluated at the   maturities ·

N

ε  (τ ) t

: the fitting error · the model is the Nelson–Siegel curve with

### Diebold–Li: who is who  
*[L7 · slide 67]*

the letters change meaning between the two models:

Y   =t

α + B f   +t

ε   ⟷t

Y   =t

L β   +t

ε  t

factor model

Diebold–Li

what it is

known or estimated

f  t

B

α

λ  j

(PCA)

βt

L

the factors

estimated each month

the loadings

known functions of  , λ

fixed

τ

none

the intercept

λ

there a variance, here a decay rate

the first column of   is a column of ones

L

fixed at 0.0609

// in the first part

β  ik

were loadings; here

β  jt

are factors ·

j = 1, 2, 3

indexes the factors

### Diebold–Li: the loadings  
*[L7 · slide 68]*

loading

peak at 29 months

level

slope curvature

the three weights are fixed curves of maturity:

1,

1 − e−λτ λτ

,

1 − e−λτ λτ

−

e−λτ

level: the same weight at every maturity

slope: heavy at short maturities, fading with τ

curvature: tends to zero as τ → ∞ dashed line marks its peak

, positive in between. the

τ → 0

and

maturity, months

//  : the maturity in months · the three curves are the columns of

τ

L

### Diebold–Li: level, slope and curvature, the limits  
*[L7 · slide 69]*

y~ t

(τ ) =

3

∑ j=1

ℓ  (τ ) β jt

j

lim y~ t τ →∞

(τ ) =

β  , 1t

lim y~ t τ →0

(τ ) =

β   +1t

β  , 2t

so

y~ t

(∞) −

y~ t

(0) =

−β  2t

β  1t

is the level: the long end of the curve

is the slope, with a minus sign: long minus short tends to and a long-minus-short

β  2t −β  2t . a negative correlation between spread is expected, not a sign error

β^2t

is the curvature: its loading tends to zero as

β  3t τ → ∞

τ → 0

and as

//

y~ t

(τ )

: the fitted curve, without the error

ε  (τ ) t

·

ℓ  (τ ) j

: the  -th loading · different values of

j

(β  , β  , β  ) 3t 2t

1t

give curves that slope up or down

and have humps

### Diebold–Li: one curve from three pieces, step 1 of 3  
*[L7 · slide 70]*

step 1, the level. the eight observed yields on one date, as dots. the level factor alone is a flat line:

y^t

(τ ) =

β^1t

yield on 1982-09, percent per year

level

RMSE 151.3 bp

3m

1y

2y

3y

5y

7y

10y

β^1t

: the estimated level at this date · the date is chosen by a rule in code

// Date shown: 1982-09 (the month with the largest absolute

β^3t

).

=β^1

11.11

,

=β^2 −4.09

,

=β^3

7.59

.

### Diebold–Li: one curve from three pieces, step 2 of 3  
*[L7 · slide 71]*

step 2, plus the slope. the slope piece tilts the line. short maturities move most, long ones hardly:

y^t

(τ ) =

+β^1t

β^2t

1 − e−λτ λτ

yield on 1982-09, percent per year

+ slope

RMSE 162.6 bp

3m

1y

2y

3y

5y

7y

10y

β^2t

: the estimated slope factor Date shown: 1982-09 (the month with the largest absolute

// at this step: the three loadings are not orthogonal, so unlike principal components the pieces do not improve the fit one at a time.

).

. the RMSE rises

β^3t

=β^1

=β^2 −4.09

=β^3

### Diebold–Li: one curve from three pieces, step 3 of 3  
*[L7 · slide 72]*

step 3, plus the curvature. the curvature piece adds a hump in the middle, and the curve closes on the dots:

y^t

(τ ) =

+β^1t

β^2t

1 − e−λτ λτ

+

1 − e−λτ

β^3t ( λτ

−λτ

− e

)

yield on 1982-09, percent per year

+ curv.

RMSE 15.7 bp

3m

1y

2y

3y

5y

7y

10y

: the estimated curvature factor · same chart as the PCA rebuild: there the loadings come from the data, here from a formula Date

β^3t

// shown: 1982-09 (the month with the largest absolute

β^3t

).

=β^1

11.11

,

=β^2 −4.09

,

=β^3

7.59

.

### Diebold and Li  
*[L7 · slide 73]*

Diebold–Li: four dates, four shapes.

2010-12 (upward), RMSE 6.3 bp

2023-05 (inverted), RMSE 10.0 bp

5

4

3m 1y

2y

3y

5y

7y

10y

3m 1y

2y

3y

5y

7y

10y

1982-09 (humped), RMSE 15.7 bp

1989-11 (flat), RMSE 2.2 bp

3m 1y

2y

3y

5y

7y

10y

3m 1y

2y

3y

5y

7y

10y

//

RMSE   =t

1 ∑i N

y^t (y  (τ  ) − i

t

(τ  )) i

2

, printed in each panel in basis points · dates chosen by a rule in code, for teaching, not a random sample

maturity

3m

6m

1y

2y

3y

5y

7y

10y

RMSE, bp

Range 4.0 to 8.3 bp. Curvature loading peaks at 29.45 months (

λ = 0.0609

per month).

### Diebold–Li: estimation, one regression per month  
*[L7 · slide 74]*

λ

with   fixed, the loadings are known numbers at each maturity. so each month is a cross-section regression of the yields on L

:

=β^t

′

−1 (L L) L Y t

′

for each t =

1, … , T

no extra intercept: the first column of   already is a column of ones

L

λ

is not estimated by these regressions. the paper has

N = 17

maturities per month, we have

N = 8

this is not PCA: no eigenvector is computed, the loadings are given

//  : the

Y  t

N × 1

vector of yields in month   ·  :

L N × 3

t

·   regressions in all · numerically, least squares, not an explicit inverse

T

### Diebold–Li: the factors and simple proxies  
*[L7 · slide 75]*

β1 (navy) and the 10y yield (amber dashed), percent per year; correlation 0.988

−β2 (navy) and 10y − 3m (amber dashed), percent per year; correlation 0.991

β3 (navy) and 2.74 × (2·2y − 3m − 10y) (amber dashed), a rescaled proxy; correlation 0.998

level   =t

y

10y t

,

slope   =

t

y

10y −t

y

3m t

,

curvature   =

t

2y 2y   −t

y

3m −t

y

10y t

// the proxies are simple yield combinations · a good correlation does not make the values interchangeable: the curvature proxy is rescaled,

as the panel label says · the correlations with the proxies are in the first table of the next slide, “proxies, persistence and cross- correlation”

### Diebold–Li: proxies, persistence and cross- correlation  
*[L7 · slide 76]*

corr(

β^jt β^j,t−1 ,

) high,

corr(

β^jt β^kt ,

) moderate for j =

 k

correlation with the proxy

value

β^1

and 10y

β^2 −

and 10y − 3m

β^3

and 2·2y − 3m − 10y

lag-one correlation

β^1

β^2

β^3

one month apart

cross-correlation

same month

β^1 β^2 ,

-0.25

β^1 β^3 ,

0.47

β^2 β^3 ,

0.38

Lag-one correlation: Pearson correlation of

β^jt

with

β^j,t−1

.

// persistent factors suit simple autoregressions, as in the paper (A.14)

### Diebold–Li: the factors and the principal components  
*[L7 · slide 77]*

Diebold and Li compare their factors with the first three principal components of the yields. in their words (section 3): “our estimated factors are close to the first three principal components.”

β1 (navy) and PC1 of the yield levels (red), both standardized; PC signs set to match

β2 (navy) and PC2 of the yield levels (red), both standardized; PC signs set to match

β3 (navy) and PC3 of the yield levels (red), both standardized; PC signs set to match

//

β^jt corr(

, P C  ) jt

for

j = 1, 2, 3

, with the components from PCA of the yield levels · both series standardized · dashed line: January 2008

### Diebold–Li: the match weakens from 2008 on  
*[L7 · slide 78]*

β^jt corr(

, P C  )  , jt

full sample, 1982 to 2007, 2008 to 2025

absolute correlation of P C  j with

β^j

full sample

before 2008

2008 on

j = 1

j = 2

PCA of the yield levels is re-estimated in each sample.

the diagonal match weakens for level and slope and strengthens for curvature, while off-diagonal matches grow: consistent with rotation as well as weaker correspondence. no structural break or zero-lower-bound effect is identified

j = 3

//

P C  jt

j

: the  -th level component, re-estimated in each period · A.15 has the full matrices

### factors: three ways to get them  
*[L7 · slide 79]*

back to the decides how we get the factors:

T × N

panel of the first part. what is known

factors observed, loadings unknown: one time-series regression . CAPM and Fama–French, lecture 08 per column,

1  α   +T i F β   +i

Y   =i

ε  i

loadings known, factors unknown: one cross-section regression per row,

. Diebold–Li

−1 (L L) L Y t

=β^t

′

′

neither known: both from the eigenvectors of  , B = V  K

. principal components

S F = XVK

and

// the same panel, cut by column, by row, or by its eigenvectors · observed vs latent factors answer different questions

### further reading: optional  
*[L7 · slide 80]*

N

against  . PCA needs the

matrix  , which has rank at

S

T min(N , T − 1)

N × N N

most . for large   it is imprecise or singular. Connor and Korajczyk (1986), Journal of Financial Economics 15(3), 373–394, propose asymptotic principal components for N large   (A.18)

preserve

B =∗ BH −′ H

rotations. transform factors and loadings together: and general   need not preserve uncorrelated scores or ordered PCA shares. see Tsay section 9.5.2 and Ruppert and Matteson section 18.6

; rotating scores alone does not. a

F B′

F =∗

F H

Nelson–Siegel against principal components. nothing requires the Nelson–Siegel factors to look like principal components. in our sample the match weakens from 2008 on

[ → A.18 large  ]N


## Appendix (technical details)

### A.1 eigenvalues and eigenvectors  
*[L7 · A.1]*

v

is an eigenvector of a square matrix   with eigenvalue   if

A

λ

Av = λv,

v = 0 ⟺ (A − λI) v = 0

for a symmetric matrix such as   we can choose an orthonormal eigenbasis, even with repeated or zero eigenvalues: SV = V Λ

S = V ΛV ′

V V =′

and

,

I

S

the covariance of two series is a weighted sum over components: S   =iℓ

λ  V  V ℓj ij

j

∑j

covariance eigenvalues are nonnegative, so no absolute values are needed. full rank is not needed either

//

V  ij

i

: entry   of eigenvector   (a row of   indexes series, a column indexes components) ·   has rank at most

v  j

S

V

min(N , T − 1)

after centering

### A.2 PCA: why the first eigenvector  
*[L7 · A.2]*

maximize multiplier  , and its first-order condition:

subject to

w Sw′ μ

w w =′

1

. the Lagrangian with

L(w, μ) = w Sw −

′

μ(w w −′

1),

∂L ∂w

=

2Sw − 2μw = 0  ⇒  Sw = μw

so every candidate is an eigenvector, and then w Sw =

′

μ w w =′

μ

the variance equals the eigenvalue, so the maximum is the largest eigenvalue  , reached at

w = v  1

λ  1

//  : the Lagrange multiplier, which turns out to be an eigenvalue

μ

### A.3 PCA: the regression equivalence  
*[L7 · A.3]*

regress each centered column of   on (T − 1)λ  v 1 1

(T − 1)λ  1

and

′ f  f   =1 1

,

X

f   =1 Xv  1

. since

′

X Xv   =

1

′ X f 1 ′ f  f 1 1

=

v  , 1

E   =

1 X − f  v   =1 1

′ X(I − v  v  ),

′ 1 1

′ E  E 1 1 T − 1

=

′ S − λ  v  v 1 1 1

the residual covariance has eigenvectors old eigenvalues, and   with eigenvalue zero. its leading direction is

v  , … , v N 2

v  1

with their

v  2

do not restandardize the residual columns between steps. with uncentered data, include an intercept

with repeated eigenvalues the direction is not unique

E  1 //  :

T × N

residuals after the first component ·

′ (I − v  v  ) S (I − 1 1

′ v  v  ) = 1 1

′ S − λ  v  v 1 1 1

because

Sv   =1

λ  v 1 1

### A.4 PCA by the SVD  
*[L7 · A.4]*

the singular value decomposition of the centered data matrix gives the same objects without forming  . the rank   of   is at most

, and the decomposition reads

min(N , T − 1)

X

S

q

′ X = U  D  V  , q q

q

λ   = j

2 d  j T − 1

(j ≤

q),

F = XV   =K

U  D    (K ≤

K K

q)

is

V  q T × q U  q and   is is the diagonal

q × q

N × q matrix of singular values

, both with orthonormal columns;

D  q

q

, the other the   nonzero eigenvalues are zero. the columns of   are the eigenvectors   of

V  q

v  j

1)

2 d  /(T − j

N − q S

are

it works when are nonzero

N ≥ T

too: at most

min(N , T − 1)

scores

//

D   =q

diag(d  , … , d  ) q 1

: the singular values, in decreasing order ·

UK D  K ,

: the first   columns and values

K

### A.5 rotation: factors are not unique  
*[L7 · A.5]*

for any invertible loadings

B =∗ BH −′

give the same fit:

K × K

matrix  , the factors

H

F =∗

F H

and

∗

∗′ F B =

−1 F H H B =

′

F B′

a sign flip is the case H = diag(±1)

a general   keeps the fit but gives up uncorrelated factors, ordered variances and the PCA shares

H

rotating all   directions and then truncating arbitrarily K does not keep the best rank-  approximation

N

//

H =−′

(H )−1 ′

· see Tsay section 9.5.2 and Ruppert and Matteson section 18.6

### A.6 the factor covariance and its assumptions  
*[L7 · A.6]*

take the variance of terms vanish:

Y   =t

α + Bf   +t

ε  t

. if

Cov(f  , ε  ) = t

t

0

, the cross

Σ = B Σ   B +

′ Σ  ε

f

a strict factor model also has a diagonal  . an approximate one allows weak dependence

Σ  ε

ε zero covariance between   and   does not establish causality, or every condition for regression inference

f

for PCA, the retained scores are orthogonal to the residual in the sample, but the residuals of different series need not be uncorrelated

//

Σ   =f Var(f  )t

·

Σ   =ε Var(ε  )t

### A.7 scores, loadings and correlations  
*[L7 · A.7]*

three objects are called “loadings”. with differ in the scaling of the scores:

F = XV  K

, they

Var(F ) = Λ    with loadings V K

K

Var(F Λ

−1/2 K

) =

1/2 I  with loadings V  Λ K K

corr(x  , F  ) = i

j

V λ  j ij S  ii

the first is this deck’s convention: the loadings the weights

V  K

are also

the third is the correlation of series   with score  , between −1

and  . always say which one you mean

1

j

i

//  : the variance of series   ·

S  ii

i

1/2 Λ  K

: diagonal of

λ  j

·  : column   of

F  j

j

F

### A.8 PCA on I(1) levels  
*[L7 · A.8]*

lecture 06, A.26, described the components of an as

. in a finite sample this needs care:

or

I(0)

I(1)

I(1)

system

sample PCA of levels need not recover an exact stationary subspace. the covariance matrix   of converge to a constant matrix

data does not

I(1)

S

a large first share is compatible with persistent common movement. it does not establish one stochastic trend

as description it is useful. as a test of the number of trends, use Johansen

// Johansen counts

N − r

trends with the correct critical values · the canonical-correlation explanation of lecture 06, A.27, still holds

### A.9 Bai–Ng: the second criterion and the simulation  
*[L7 · A.9]*

the second criterion replaces the logarithm in the penalty:

IC  (K) =

p2

log

+V^K K

N + T N T

log min(N , T )

is not tiny for small  : eight yields are the penalty of T outside the setting because the criterion needs large   and

N

IC  p1

N

K

keep   below the rank: at log

V^K

is undefined. no small-constant repair

K = N

the residuals are zero and

Simulated panel (design): one draw, seed 60231: F (T x K) and B (N x K) iid N(0, 1), noise e (T x N) iid N(0, 1), X = F B’ + e; N = 50, T = 200, K = 3; draws in the order F, B, e; in this draw. Treasury candidate ; IC  selects K = 7 changes: , the largest candidate. Per-factor penalty: 0.092 (simulated), 0.262 (yields).

(below the rank,

); IC  selects

K = 0, … , 8

K = 0, … , 7

K = 3

N = 8

p1

p1

// one simulated panel, seed 60231 · an illustration, not a performance study

### A.10 Johansen: canonical correlations  
*[L7 · A.10]*

R  1

R  0

let   and   be the residuals of regressing the lagged differences and the deterministic terms. with R  R  /T b eff

, the eigenvalue problem is:

and

x t−1

Δx  t

′ a

on S   =ab

S   S   S   a =

ρ S a 11

the eigenvalues   are squared canonical correlations between R  0 and  . the first   eigenvectors   estimate the columns of α

R  1

a

r

2 ρ^i

they are not the eigenvalues of  , and not the PCA variances λ  j

Π^

“ranks combinations by mean reversion” is an intuition, not an ordering of adjustment speeds

// lecture 06, A.27, wrote   for   ·

λ^i

2 ρ^i

T eff

: the sample after lag losses

### A.11 Johansen: deterministic terms  
*[L7 · A.11]*

in coint_johansen(y, det_order, k_ar_diff), det_order is deterministic term,   for a constant and   for a linear trend. the critical values follow the choice.

for no

k_ar_diff is the number of lagged differences, p − 1

these three options do not expose every VECM case. for model fitting, VECM(//., deterministic=//.) also separates a constant inside the cointegrating relation ("ci") from one outside it ("co")

never call different constant specifications interchangeable: the choice changes the critical values and the rank

// Yields 3m, 2y, 10y, 1982-01 to 2025-12, so k_ar_diff lagged difference; det_order statsmodels.

= 1

T = 528 = 0

(a constant);

months. Lag order by AIC from VAR(y).select_order() at its default maximum (18 lags):

p = 2

,

T   =eff

526

. Critical values: MacKinnon, Haug and Michelis (1996), as tabulated in

### A.12 Johansen: the sensitivity grid  
*[L7 · A.12]*

the rank chosen by trace and by max-eigenvalue, over start dates, deterministic terms and lags:

start 1982-01 1982-01 1982-01 1982-01 1982-01 1982-01 1990-01 1990-01 1990-01 1990-01 1990-01 1990-01 2008-01 2008-01 2008-01 2008-01 2008-01 2008-01

det_order -1 -1 0 0 1 1 -1 -1 0 0 1 1 -1 -1 0 0 1 1

k_ar_diff 1 2 1 2 1 2 1 2 1 2 1 2 1 2 1 2 1 2

T eff 526 525 526 525 526 525 430 429 430 429 430 429 214 213 214 213 214 213

rank by trace 3 3 3 3 3 3 2 2 3 3 3 1 1 1 1 1 1 1

rank by max 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1

//

=r^

r^ (start, det_order, k_ar_diff)

· we report the grid, not a preferred cell

### A.13 Johansen: trace minus max  
*[L7 · A.13]*

the trace statistic at   is the max statistic at   plus the trace statistic at

r   +0

r  0 1 :

r  0

LR

trace

(r  ) − 0

LR

trace

(r   + 0

1) = −T   ln(1 − eff

2 ρ^r  +10

) =

LR  (r  ) max 0

r  0

trace

5% value

max eigenvalue

5% value

2 ρ^i

Sequential rule (stop at the first nonrejection at 5%): trace selects (r   +0 trace

, max eigenvalue selects .

equals max

r = 3 1)

. Trace

minus

r = 1

(r  )0

(r  )0

// at

r   =0 N − 1

the sum has one term, so the trace and max statistics coincide · check it on the table

### A.14 Diebold–Li: forecasting  
*[L7 · A.14]*

Diebold and Li forecast each factor with its own autoregression, then multiply by the fixed loadings:

β^j,t+h∣t

=

+c^j,h

ϕ^j,h β^jt

,

y^t+h∣t

(τ ) =

3

∑ j=1

ℓ  (τ ) j

β^j,t+h∣t

the regressions are direct:

β^j,t+h

on

β^jt

, one for each horizon

h

fitting curves in the sample is not forecast evaluation. a real test freezes the preprocessing at each forecast origin and compares with a random walk

we run no out-of-sample experiment here

ϕ^j,h

c^j,h

,

// at maturity   ·  : the horizon in months

h

τ

: the constant and slope of the direct regression for factor  , estimated separately for each horizon   ·

h

j

ℓ  (τ ) j

: the  -th loading

j

### A.15 Nelson–Siegel factors and components  
*[L7 · A.15]*

1982 to 2007: correlation of β^ 1 β^2 β^3

P C  3 P C  2 P C  1 0.92 -0.36 -0.14 0.06 0.99 0.10 0.66 0.21 0.72

2008 to 2025: correlation of β^1 β^2 β^ 3

P C  3 P C  2 P C  1 0.45 -0.82 -0.34 0.03 0.68 0.73 0.77 0.43 0.47

PCA of the yield levels is re-estimated in each subsample; signs follow the rule (  sums to a positive number, v  3 positive at 3m,   positive at 2y).

v  2

v  1

the absolute values of the diagonal are reported on the main slide. off-diagonal entries show whether a factor now matches another component

separately fitted components can rotate, so these numbers describe the correspondence and do not prove a break

//

C   =jk

β^jt corr(

, P C  ) kt

for

j, k = 1, 2, 3

·

P C  kt

: the  -th component of the yield levels, re-estimated in each period

k

### A.16 Nelson–Siegel: units and limits  
*[L7 · A.16]*

λ = 0.0609 maturity in years, the same curve has

is per month, with the maturity in months. with the

λ

=year

12 × 0.0609

:

λ

=year

12 λ,

ℓ  (τ ) = 3

1 − e−λτ λτ

−

e

−λτ

,

τ

peak

solves ℓ  (τ ) =

′ 3

0

τ = 0 the fraction with -np.expm1(-x) / x and define the value at zero

has the limit   at

)/(λτ )

(1 − e

1

−λτ

. code it

the curvature peak is where   is largest, in months

ℓ  3

//

λyear

: the decay rate per year ·  : the curvature loading

ℓ  3

maturity

3m

6m

1y

2y

3y

5y

7y

10y

RMSE, bp

Range 4.0 to 8.3 bp. Curvature loading peaks at 29.45 months (

λ = 0.0609

per month).

### A.17 PCA in Python  
*[L7 · A.17]*

1 2 3 4 5 6 7 8

S = np.cov(X, rowvar=False)                 # N x N, denominator T - 1, X already centered lam, V = np.linalg.eigh(S)                  # eigenvalues in ascending order lam, V = lam[/:-1], V[:, /:-1]              # reverse the eigenvalues and the vectors together if V[:, 0].sum() < 0: V[:, 0] *= -1        # v_1 sums to a positive number if V[i_3m, 1] < 0: V[:, 1] *= -1           # v_2 positive at the 3 month if V[i_2y, 2] < 0: V[:, 2] *= -1           # v_3 positive at the 2 year F = X @ V[:, :K]                            # scores, T x K X_hat = F @ V[:, :K].T                      # rank-K reconstruction; add the means back

// eigh is for symmetric matrices and returns real eigenvalues · i_3m and i_2y are the column positions of those maturities · a zero anchor

needs another nonzero entry if a strict positive-sign convention is required ·

′ X ≈ F V  K

### A.18 large  : singular covariance  
*[L7 · A.18]*

N

N ≥ T T − 1

when most are nonzero.

the matrix   is singular, because its rank is at

S

. PCA still works, but at most

T − 1

of the scores

′ XX  (T ×

T ) and X X (N ×

′

N ) share the same nonzero eigenvalues

Connor and Korajczyk (1986) use this for large  : eigen- decompose the loadings from the scores

matrix, which is small, and recover the

T × T

N

this is the asymptotic principal components method of the

//

XX ′

:

T × T

· Connor and Korajczyk (1986), Journal of Financial Economics 15(3), 373–394

---

# Part 8: Pricing Financial Assets

### references  
*[L8 · slide 2]*

Hurn, Martin, Phillips and Yu (2020), Financial Econometric Modeling (HMPY): sections 3.1 to 3.4

Ruppert and Matteson (2015), Statistics and Data Analysis for Financial Engineering: sections 18.3 to 18.5

Tsay (2010), Analysis of Financial Time Series: sections 9.1 to 9.3

Cochrane (2005), Asset Pricing, revised edition, Princeton University Press

Fama and French (1993), “Common risk factors in the returns on stocks and bonds”, JFE 33(1), 3–56

Gibbons, Ross and Shanken (1989), “A Test of the Efficiency of a Given Portfolio”, Econometrica 57(5), 1121–1152

Harvey, Liu and Zhu (2016), “… and the Cross-Section of Expected Returns”, RFS 29(1), 5–68

### factor models and asset prices  
*[L8 · unnumbered]*

>_ section

1.

factor models

2.

asset pricing

### factor models: three ways to get factors, case 1  
*[L8 · slide 4]*

the last slide of lecture 07. today is the first case:

factor models and asset prices

1.

factors observed, loadings unknown: one time-series regression per column,

. CAPM and Fama–French

1  α   +T i F β   +i

Y   =i

ε  i

2.

loadings known, factors unknown: one cross-section regression per row. Diebold–Li, and BARRA later today

3.

neither known: both from the eigenvectors of  . principal components

S

Y  i

//  : the returns, and the factors are given

series of unit   ·  : the

T × 1

F

i

T × K

matrix of factors, row   is   ·  : the

t

β  i

′ f  t

K × 1

loadings · in lecture 08 the units are asset

### factor models and asset prices  
*[L8 · slide 5]*

asset pricing: it means expected returns.

in finance, asset pricing usually refers to the rate of return of an asset, not its market price.

the question: why does one asset earn a higher average return than another?

a factor model answers with exposure: assets that load on risk the market pays for earn more on average

so the special case of lecture 07:   is the excess return  , the return minus the risk-free rate

y  it

r  it

r   =it R   −it R  f t

// this lecture is an excess return

, with

R  it

the return of asset   in month   and

t

i

R  f t

r~ the risk-free rate · Anthony writes  ; we drop the tilde, every return in it

### asset pricing: the equation  
*[L8 · slide 6]*

factor models and asset prices

i

Definition (beta-pricing model).  the expected excess return of asset   is its exposures times the premia, plus a pricing error: ′ β  λ +i

E(r  ) =it

a  i

λ

, the premia: what the market pays per unit of exposure, in

percent per month per unit of beta

a model that prices every asset has

a   =i

0

for all

i

L07 used   for eigenvalues and   for premia. here   is a premium

λ

λ

θ

//

β   =i

(β  , … , β  ) iK

i1

′

: the exposures of asset  , from the time-series regression

i

r   =it

α   +i

′

β  f   +i t

ε  it

·  :

λ K × 1

·  : the pricing error of asset

a  i

i

### asset pricing: a worked line with two portfolios  
*[L8 · slide 7]*

factor models and asset prices

one factor, the market excess return  , and

f  t

a   =i

0

:

E(r  ) =it

β   λ i

with

λ =

E(f  )t

Mean of Mkt-RF:

=fˉM

0.60

percent per month.

portfolio

S1B5 (small value)

S1B1 (small growth)

β^i

1.06

1.42

×β^i

fˉM

0.64

0.85

rˉi

1.11

0.32

β^i

//  : the estimated market exposure of portfolio   · portfolio   · all in percent per month · why

λ = E(f  )t

i

i

fˉM

for a traded factor comes later

: the sample mean of the market excess return ·  : the sample mean excess return of

rˉi

### asset pricing: four objects, first fill  
*[L8 · slide 8]*

factor models and asset prices

symbol

β  i

λ

α  i

a  i

name

exposure

plain meaning

how much the return of asset covaries with the factors, given the other factors

i

premium

the average extra return the market pays per unit of exposure

intercept

pricing error

the constant in the time-series regression of asset   on the factors

i

the average return the pricing model leaves unexplained for i asset

r   =it

α   +i

′

β  f   +i t

ε it

and

E(r  ) = it

′ β  λ +i

a  i

// the table fills in twice more, after the tests and at the end · covaries with returns, given the other factors is not a causal statement

· the next slides keep   and   apart

α  i

a  i

### asset pricing: why characteristics get priced  
*[L8 · slide 9]*

factor models and asset prices

Anthony’s argument, in four steps:

investors value characteristics of assets (size, value, exposure to bad times)

they buy them as cheaply as possible, which tends to equalize the price of a characteristic across assets

assets differ in how much of each characteristic they have: that is their loading

under the arbitrage argument (next part) a characteristic’s price is a premium λ

a characteristic may proxy an exposure, or help build a portfolio that carries it. whether it is priced is an empirical question: investor preference alone does not prove it.

// Ross (1976) · the argument is a story about why premia exist; the tests in part 3 ask whether a given factor earns one


## CAPM and APT

### the test assets: 25 portfolios  
*[L8 · slide 10]*

=rˉi

1 T

T

∑ t=1

r  , it

i =

1, … , 25

mean excess return, % per month

S1

S2

S3

S4

S5

B1

B2

B3

B4

B5

columns: book-to-market, B1 low to B5 high rows: size, S1 small to S5 large

// rows: size quintile, S1 smallest · columns: book-to-market quintile, B1 lowest (growth), B5 highest (value) · value-weighted, percent per

month · sorted every June on two characteristics; the construction is in part 4 Source: Kenneth R. French Data Library, monthly value- weighted F-F_Research_Data_Factors (Mkt-RF, SMB, HML, RF) and 25_Portfolios_5x5, retrieved 2026-11-16. Sample 1963-07 to 2026-09 (the latest

month in both files at retrieval):

T = 759

months,

N = 25

portfolios,

K = 1

(CAPM) or

K = 3

(FF3). Excess returns: the 25 portfolios minus RF;

Mkt-RF is already excess; SMB and HML are long-short. All returns in percent per month.

### data: subtract RF once, and only where it belongs  
*[L8 · slide 11]*

series

what the file holds

the 25 portfolios

raw returns

Mkt-RF

SMB, HML

already an excess return

long minus short portfolios

what we do

subtract RF

nothing

nothing: RF cancels between the legs

r   =it R   −it R f t

for the 25 portfolios only

R  f t

: the one-month risk-free rate (RF in the file) · one unit throughout: percent per month · Mkt-RF is a market excess return, SMB and

// HML are zero-investment spreads: both are traded, but they are not the same construction

### CAPM: a regression and a restriction  
*[L8 · slide 12]*

the regression we can always run, with the market excess return   as the factor:

f  t

r   =it

α   +i

β  f   +i t

ε  it

the CAPM adds a restriction on expected returns, a   =i

:

0

λ = E(f  )t

and

E(r  ) =it

β   E(f  ) ⟺

t

i

α   =i

0  for all i

f  t

//  : Mkt-RF, the market return minus the risk-free rate ·  : the market exposure ·  : the intercept · the CAPM is the restriction, not the regression: writing it without   imposes its null

α  i

α  i

β  i

### CAPM: beta against mean return, step 1 of 2  
*[L8 · slide 13]*

step 1, the line the CAPM predicts. through the origin, with slope the market’s mean excess return:

E(r  ) =i

i fˉM β

mean excess return, percent per month

CAPM line: slope = mean Mkt-RF

the market, β = 1

market loading from pass 1 (time-series slope on Mkt-RF)

β  i //  : estimated market exposure, on the horizontal axis · β = 1

· percent per month

fˉM

: sample mean of Mkt-RF, the slope · the market portfolio sits on the line at

### CAPM: beta against mean return, step 2 of 2  
*[L8 · slide 14]*

step 2, the 25 portfolios. each point: estimated   and the sample mean  :

rˉi

β^i

=β^i

Cov it Var

(r  , f  ) t (f  ) t

,

rˉi

=

1 T

T

∑ t=1

r it

mean excess return, percent per month

CAPM line: slope = mean Mkt-RF

small value (S1B5)

small growth (S1B1)

market loading from pass 1 (time-series slope on Mkt-RF)

// small value (S1B5) in green, small growth (S1B1) in red · a cloud around the line is not a test by itself: the alphas and a joint test come next

### CAPM and APT  
*[L8 · slide 15]*

CAPM: what the cloud says.

the CAPM-implied line has slope what the data show.

fˉM

. the cloud of points is

small growth (S1B1) has the larger estimated beta of the two highlighted portfolios and the smaller mean return; small value (S1B5) has the smaller beta and the larger mean. the line would put S1B1 above S1B5

the points do not line up along the line: higher estimated beta does not go with higher mean return for these two

the vertical distance from a point to the line is the CAPM’s miss for that portfolio: next, its   α^i

// the line is predicted by the CAPM; only a fitted line can be steep or flat Mean excess returns, percent per month: smallest 0.32 (S1B1), largest 1.11 (S1B5); small growth (S1B1) 0.32, small value (S1B5) 1.11; mean of the 25: 0.76.

### CAPM and APT  
*[L8 · slide 16]*

APT: what the arbitrage argument says.

Arbitrage Pricing Theory (Ross 1976).  if returns have a factor structure, residual risk is diversifiable in large portfolios, and there is no arbitrage, then expected returns are approximately linear in the exposures:

E(r  ) ≈it

′ β  λi

three ingredients: a factor structure, many assets so that residual risk diversifies, no arbitrage

the conclusion is approximate pricing across many assets, not an exact equation for every finite set of assets

the theory does not name the factors. they come from outside: macro series, constructed portfolios, or statistics

//   factors,   the exposures,   the premia · the CAPM is one equilibrium model with one factor and

β  i

K

λ

λ = E(f  )t

### APT: what OLS gives when the factors are observed  
*[L8 · slide 17]*

when we can see the factors, pass 1 is one OLS regression per asset:

r   =it

α   +i

′

β  f   +i t

ε  , it

Cov(f  , ε  ) = t

it

0

OLS gives consistent estimates of   under this orthogonality, a full-rank   and sensible sampling. it is not necessarily efficient

F

β  i

the error   is uncorrelated with the factors by construction of the regression; across assets, the errors may be correlated

ε  it

exposure is not causality, and exposure is not compensation: that is the next part

//  :

f  t K × 1

observed factors ·  : the OLS exposures ·  : the error

ε  it

β^i


## asset pricing tests

### asset pricing tests: an intercept is not always a pricing error  
*[L8 · slide 18]*

two different objects, two different equations:

r   =it

α   +i

′

β  f   +i t

ε it

E(r  ) = it

′ β  λ +i

a  i

take expectations of the first and subtract the second:

α   =i

a   +i

′

β  (λ −i

μ  ), f

μ   =

f E(f  )t

for a traded factor, an excess return, the model prices the a  i factor itself:

λ = μ  f

, so

α   =i

for a non-traded factor, α  i

is not the pricing error

λ = μ  f

in general, and the intercept

//  : the

μ  f

K × 1

mean of the factors ·  : intercept ·  : pricing error · we call   a pricing error only where

α  i

α  i

a  i

λ = μ  f

is in force

### asset pricing tests: three questions  
*[L8 · slide 19]*

question

null hypothesis

asset   is exposed to factor

i

j

factor   is priced

j

β   =ij

0

λ   =j

0

the model prices all assets

a   =i

0

for all

i

object

exposure

premium, under the maintained model

pricing errors

priced.  a factor is priced when its premium

λ   =j  0

, not

. a factor can covary strongly with returns, given

β = when the others, and earn no premium.

β   =ij  0

: exposure of asset   to factor   ·  : premium of factor   ·  : pricing error · a significant

j

a  i

β  ij

// significant   is not a model that prices everything

λ^j

λ  j

j

i

β^ij

is not a priced factor, and a

### asset pricing tests: exposure without a premium  
*[L8 · slide 20]*

a symbolic counterexample, one factor   with mean   and the pricing equation

E(r  ) =it

β  λ i g

:

μ  g

g  t

β   =i  0  for every asset i

and

λ   =g

0  ⇒  E(r  ) =it

0  for every asset i

every asset covaries with  , so every pass-1   statistic on can be large

g  t

t

β  i

yet no asset earns a premium for that exposure: the factor is exposure without compensation

t

so the   statistic on a loading answers the first row of the table, never the second

//  : a made-up factor for this slide, no data ·  : its premium ·  : the exposure of asset

λ  g

β  i

g  t

i

### pass 1, small value: step 1 of 3  
*[L8 · slide 21]*

step 1, the exposure. one portfolio, small value (S1B5), one regression on the market:

r   =it

α   +i

β  f   +i t

ε  it

S1B5 excess return, percent per month

slope β = 1.06

Mkt-RF, percent per month

// each dot is a month · the slope of the line is  , the exposure

β^i

### pass 1, small value: step 2 of 3  
*[L8 · slide 22]*

step 2, the intercept. the same line, zoomed on the origin. the intercept   with its 95% interval:

α^i

±α^i

1.96

se α^i (

)

S1B5 excess return, percent per month

intercept α = 0.47, 95% interval ±0.29

Mkt-RF, percent per month (zoom near zero)

//

se α^i (

)

: the heteroskedasticity-robust standard error · the intercept is tiny against the scatter, so we zoom · percent per month

### asset pricing tests  
*[L8 · slide 23]*

pass 1, small value: step 3 of 3.

step 3, what is left after hedging the market. the running sum of the intercept plus the error:

(

α^i

+

ε^is

) drifts at rate

α^i

∑ s≤t

cumulative return left after hedging the market, percent

cumulative sum of intercept + residual t × intercept (the line without the noise)

// navy: the cumulative sum of unexplained, in this sample

+α^i

ε^it

· amber dashed: the straight line

t

α^i

· an estimated alpha is the average return this model leaves

### asset pricing tests  
*[L8 · slide 24]*

pass 1: two portfolios in numbers.

t(

) =α^i

α^i se α^i (

,

)

R

2 T S, i

=

1 −

2 ∑t ε^it (r   −  ) rˉi it

2

∑t

portfolio

α^i

(% per month)

S1B5 (small value)

S1B1 (small growth)

0.47

−0.53

t(

)α^i

3.16

−3.06

β^i

1.06

1.42

)β^i t(

25.44

35.17

time-series

R2

0.58

0.63

CAPM time-series regressions, (robust) standard errors.

T = 759

;   statistics with White

t

//

R

2 T S, i

: the time-series   of portfolio  , a different object from the cross-sectional   later · a large

i

R2

R2

)β^i t(

is exposure, not a premium

### asset pricing tests: the alpha grid  
*[L8 · slide 25]*

=α^i

−rˉi

β^ifˉM

for each of the 25 portfolios

CAPM intercept, % per month

S1

S2

S3

S4

S5

B1

B2

B3

B4

B5

columns: book-to-market, B1 low to B5 high rows: size, S1 small to S5 large

//  : CAPM intercept, percent per month, same grid as the means · the CAPM leaves the largest miss at small growth (S1B1) and a positive

α^i

miss at small value (S1B5) · no significance stars: the joint test comes next

### asset pricing tests: what an estimated alpha is  
*[L8 · slide 26]*

is the average return left over after the model’s exposure

α^i is removed, in this sample

it is not proof of mispricing: it can be noise, a missing factor, or a miss in the test assets

it is not an implementable profit: it ignores costs, capacity and the fact that it was estimated

25 estimated alphas are 25 numbers with sampling error. the model’s claim is about all of them at once.

//  : the CAPM intercept of portfolio   · Anthony’s “investors look for high  ” is replaced by this reading

α^i

α

i

### asset pricing tests  
*[L8 · slide 27]*

joint tests: why not 25  -tests.

t

t   =i

α^i se α^i (

,

)

i =

1, … , 25

at the 5% level, 25 true nulls give about by chance, if the tests were independent

25 × 0.05

rejections

the 25 residual series are correlated, so the 25 tests are not independent, and counting stars has no known size

a joint rejection need not show up in any single alpha, and one star does not reject the joint hypothesis

//  : the   statistic of   · the same logic returns in part 5, with factors in place of assets

t  i

t

α^i

### joint tests: GRS, term by term  
*[L8 · slide 28]*

one asset:  t   =i

2

α^i

2 se α^i / (

)

2

25 independent assets:

2 t  ∑i i correlated residuals:  α^′Σ^ −1α^

estimated betas: divide by  1 +

fˉ′Ω^ −1fˉ

GRS =

T − N − K N

⋅

α^′Σ^ −1α^

1 +

fˉ′Ω^ −1fˉ

∼

F

N , T −N −K

α^ N × 1

intercepts ·

fˉ ′ with   the demeaned factors ·  : factor means · exact   under //  : c constant coefficients and iid Gaussian errors with a common covariance, independent of the factors; cross-asset correlation is allowed · needs

E with   the

residuals ·

=Σ^ E E/T ′

T > N + K

F  F  /T c

T × N

=Ω^

F  c

F

### joint tests: the Sharpe-ratio reading  
*[L8 · slide 29]*

α^′Σ^ −1α^

=

2

SRfactors + assets

−

2 SRfactors

the numerator measures how much the 25 test assets raise the best squared Sharpe ratio above the factors’ own

dividing by ratio plus one

1 +

fˉ′Ω^ −1fˉ

scales it by the factors’ squared Sharpe

these are squared sample Sharpe ratios in this sample: a measure of fit, not a trading promise

2

//

SR

: the maximal squared sample Sharpe ratio of the portfolios named · see A.4 for the geometry

### asset pricing tests  
*[L8 · slide 30]*

joint tests: the CAPM verdict.

GRS ∼ F

N , T −N −K

under

H   :

0 α   =i

0  for all i

model

GRS

distribution under the null

p

-value

CAPM

4.17

F (25, 733)

< 0.001

model

CAPM

CAPM

estimator

traded:

λ =  fˉ

cross-sectional, no intercept

J

distribution

107.68

105.72

2 χ  25

2 χ  24

p

-value

< 0.001

< 0.001

// the CAPM rows: GRS is far in the tail of its   distribution, so the 25 alphas are jointly different from zero in this sample · GRS: classical,

, normal errors ·  : linearmodels, cov_type="robust", asymptotic   with df   (traded) or

(cross-sectional)

=Σ^ E E/T ′

N − K

χ2

N

J

F

### asset pricing tests  
*[L8 · slide 31]*

joint tests: what a rejection says.

a joint rejection says: these factors do not span the mean- variance frontier of these test assets, in this sample

it does not say which factor is priced, and it does not say which portfolio is mispriced

a non-rejection does not prove the model: it can be low power, or the wrong test assets

covariance fit and expected-return restrictions answer different questions.

//

H  0

:

a   =i

0

for all   · the verdict for the CAPM is the previous slide; the verdict for the three-factor model comes in part 4

i

### break  
*[L8 · unnumbered]*

### asset pricing tests: why a traded factor has  
*[L8 · slide 32]*

λ = E(f)

.

traded and non-traded factors

a traded factor is itself an excess return. apply the pricing equation to the factor itself:

f   =kt

0 + 1 ⋅ f   +kt

0 ⋅ f   ⇒ℓt

β   =f  k

e   ⇒k

E(f  ) =kt

λ  k

the exposure of   to itself is one and to the other factors zero, so the model implies

λ   =k E(f  )kt

f  k

so for traded factors we estimate the premia by the factor means:  =λ^

fˉ

and the pricing errors are the pass-1 intercepts:    =α^i

−rˉi

′fˉ β^ i

e  k //  : the  -th unit vector (one in position  , zero elsewhere) ·  : the in A.5

k

k

β^i

K × 1

pass-1 exposures ·  : the

fˉ

K × 1

factor means · the algebra is

### asset pricing tests: the limiting case  
*[L8 · slide 33]*

N = K

.

with as many assets as factors, a free premium vector fits perfectly:

traded and non-traded factors

=rˉ

B^λ^CS

has a solution when N =

K and   is invertible, so  =

a^

B^

0

nothing is left to test:

N − K = 0

restrictions

each free premium uses up one degree of freedom of the pricing restriction

a traded factor spends none: its premium is fixed by its own mean

B^

//  : the pricing errors

N × K

matrix of estimated exposures ·

λ^CS

: premia estimated in a cross-sectional regression (next slides) ·  : the resulting

a^

### traded and non-traded factors: beta against mean return, step 3 of 5  
*[L8 · slide 34]*

traded and non-traded factors

step 3, the gaps to the CAPM line are the intercepts. the line is fixed by the factor’s own mean:

=α^i

−rˉi

β^ifˉM

mean excess return, percent per month

CAPM line: slope = mean Mkt-RF

small value (S1B5): α = +0.47

small growth (S1B1): α = −0.53

market loading from pass 1 (time-series slope on Mkt-RF)

// each thin vertical segment is one   · here the traded restriction

α^i

fˉM λ =

is in force, so   is the pricing error · percent per month

α^i

### traded and non-traded factors: beta against mean return, step 4 of 5  
*[L8 · slide 35]*

traded and non-traded factors

step 4, a second line with a free slope. fit   on   with no intercept:

rˉi

β^i

=λ^CS

∑i β^irˉi ∑i β^

2 i

mean excess return, percent per month

CAPM line: slope = mean Mkt-RF fitted line: slope = λ

small value (S1B5)

small growth (S1B1)

market loading from pass 1 (time-series slope on Mkt-RF)

// amber: the cross-sectional fit, slope

λ^CS

· it spends one estimated number to get closer to the points, and its slope is steeper than the

CAPM line

### traded and non-traded factors: beta against mean return, step 5 of 5  
*[L8 · slide 36]*

step 5, the gaps to the amber line are the pricing errors.

=a^i

−rˉi

β^iλ^CS

traded and non-traded factors

mean excess return, percent per month

CAPM line: slope = mean Mkt-RF fitted line: slope = λ

small value (S1B5): a = +0.38

small growth (S1B1): a = −0.64

market loading from pass 1 (time-series slope on Mkt-RF)

// two lines, two kinds of error:   is measured against the line fixed by

α^i

premia estimated the   degrees of freedom go here

K

fˉM

a^i

,   against the line that uses one estimated slope · with

K

### cross-sectional fit: adding a common intercept  
*[L8 · slide 37]*

traded and non-traded factors

=rˉi

λ   +0

λ +β^i

a  i

mean excess return, percent per month

intercept

CAPM line: slope = mean Mkt-RF fitted with a constant

market loading from pass 1 (time-series slope on Mkt-RF)

λ  0

· with a //  : a common intercept, the fitted mean return of a zero-beta asset · read as: the model misprices a zero-beta asset when constant, the fitted intercept is positive and the fitted slope on the market beta is negative, below the sample mean of Mkt-RF: the cross- sectional fit does not reproduce the CAPM line · the fit has intercept; it does not subtract an observed RF series

degrees of freedom · in linearmodels, risk_free=True estimates this

N − K − 1

=λ^0  0

### cross-sectional fit: the constant in numbers  
*[L8 · slide 38]*

traded and non-traded factors

=rˉi

λ   +0

λ +β^ ′ i

a  , i

df =

N − K − 1

model

parameter

estimate (% per month)

SE naive

CAPM

intercept

CAPM

Mkt-RF

FF3

FF3

FF3

FF3

intercept

Mkt-RF

SMB

HML

N − K − 1

= 23 (CAPM) and 21 (FF3).

Cross-sectional OLS with a common intercept: degrees of freedom LinearFactorModel(risk_free=True)  : CAPM 72.96 (df 23,   < 0.001), FF3 61.88 (df 21,   < 0.001). The intercept is the mean return the model assigns to a zero-beta asset; it does not subtract the observed RF.

J

p

p

### two passes: one regression per column, one per row  
*[L8 · slide 39]*

traded and non-traded factors

pass 1: one regression per asset. the columns of the

panel:

T × N

pass 2: one regression across assets. the rˉ means  :

r   =it

α   +i

′

β  f   +i t

ε  it

=rˉi

λ +β^ ′ i

a  i

B^ gives  , an α^i intercepts  .

N × K

matrix, and the

gives

λ^CS

and the pricing errors  .

a^i

Fama–MacBeth runs the second regression once per row, each month, and averages. homework 4 applies this workflow.

//  : the

B^

N × K

exposures ·  : the

rˉ

N × 1

means ·

=λ^CS

(

)B^ ′B^ −1B^ ′rˉ

and

=a^

−rˉ

B^λ^CS

: no common intercept

### two passes: the two estimators are different  
*[L8 · slide 40]*

cross-sectional (baseline)

traded factors

premia

pricing errors

the model’s claim

=λ^CS

)B^ ′B^ −1B^ ′rˉ

(

=a^

−rˉ B^λ^CS

pricing equation,   free

λ

=λ^

fˉ

=α^

−rˉ B^fˉ

λ = μ  f

imposed

traded and non-traded factors

the two estimators are different in finite samples: fixing λ =  fˉ is a restriction the cross-sectional fit does not use

fitting the cross-sectional estimator to traded factors relaxes self-pricing. it is a relaxation of one model, not a second valid model

//  : factor means ·  : asset means ·  : exposures

rˉ

B^

fˉ

### traded and non-traded factors  
*[L8 · slide 41]*

two passes: the   test, traded against cross- sectional.

J

J =

a^′ Var a^ + a^ ∼ ( )

a χ 2 df

(use   for the traded estimator)

α^

estimator

traded:

=λ^

fˉ

cross-sectional, no intercept

cross-sectional, common intercept

tests

α   =i

0

for all

i

a   =i

0

for all

i

a   =i

0

for all

i

df

N

N − K

N − K − 1

Var a^ + ( )

// baseline · the cross-sectional errors obey

: the generalized inverse of the estimated covariance of the pricing errors ·   is large-sample, with a robust covariance in our

J

=B^ ′a^

0

, so only

N − K

directions remain · rank in A.8

J

### traded and non-traded factors  
*[L8 · slide 42]*

two passes: Fama–MacBeth.

run the cross-sectional regression every month, then average the monthly premia:

=λ^t

B^ ′B^ −1B^ ′ )

(

r  , t

λ^F M

=

1 T

T

∑ t=1

λ^t

it equals the means-based pass 2 only for the same fixed full-sample  , OLS, the same assets and constant weights: point estimates only

B^

the standard error uses the time series of the monthly  , not heteroskedasticity-robust errors from one cross-section

λ^t

rolling betas, changing assets or time-varying weights break the equality

//  : the

r  t

N × 1

excess returns of month   ·  : the premia estimated in month   · step by step in A.6 · Fama and MacBeth (1973)

t

t

λ^t

### traded and non-traded factors  
*[L8 · slide 43]*

two passes: Shanken, the betas are estimated.

pass 2 uses   as if they were data, but they are estimated. Shanken (1992) adds a term for that, under assumptions.

β^i

t   =λ

λ^CS se λ^CS (

,

)

c =

λ^′Ω^ −1λ^

model, factor

CAPM, Mkt-RF

FF3, Mkt-RF

FF3, SMB

FF3, HML

c = λ^′Ω^ −1λ^

SE without the

(1 + c)

term

SE Shanken

SE FM

, and it is small when   is small: here it changes nothing // percent per month · the correction multiplies one term of the variance by at three decimals · the large gap on the premia slide is a different issue: naive (iid errors across portfolios) against Fama–MacBeth (the

1 + c

c

variation of the monthly estimates) ·  : factor covariance · formula and assumptions in A.7

Ω^

### test assets: why portfolios, not stocks  
*[L8 · slide 44]*

traded and non-traded factors

individual stocks carry large idiosyncratic risk: noisy   and a low time-series

R2

β^i

a portfolio averages that noise away, which helps precision

but diversification can also compress the spread of betas, and it can hide pricing errors

sorted portfolios are chosen test assets: the sorts make them differ on the characteristic we study. they are not a neutral sample of all stocks

Lewellen, Nagel and Shanken (2010) make the second point: test assets sorted on the same characteristics as the factors make a model look good.

// large   does not force   to zero: individual stocks can have substantial systematic variation · the issue is noise against the spread of betas

N

R2

### traded and non-traded factors  
*[L8 · slide 45]*

fit: two  , two questions.

R2

R

2 =T S, i

1 −

2 ∑t ε^it (r   −  ) rˉi it

2

∑t

2 R   = CS

1 −

2 ∑i a^i rˉ⋅ (   −  )

∑i rˉi

2

R2 time-series  : how much of the variation over time of one asset the factors explain

cross-sectional  : how much of the variation of average returns across assets the pricing equation explains. centered, and it can be negative

R2

a high value of either does not validate the pricing restrictions

rˉ⋅

//  : the average of the   means · the cross-sectional value here is computed by us from the pricing errors; the package’s rsquared reports time-series fit

N

### asset pricing tests: four objects, second fill  
*[L8 · slide 46]*

symbol

name

how estimated

which test

traded and non-traded factors

β  i

λ

α  i

a  i

exposure

pass 1, OLS slopes

premium

fˉ if traded, else pass 2

t

test of

β   =ij

0

t

test of

λ   =j

0

intercept

pass 1, OLS constant

J GRS, or   (df  )

N

pricing error

pass 2 residual,

−rˉ B^λ^CS

J

with df

N − K

α   =i

a   +i

′

β  (λ −i

μ  )f

// the bridge, once more:

α   =i

a  i

exactly when

λ = μ  f

· GRS: exact   under normal errors ·  : large-sample

F

J


## latent factor models

### factor models: how obtained, and whether traded  
*[L8 · slide 47]*

two questions about any factor, not a three-way list. whichever way it is obtained, the model is the same:

r   =it

α   +i

′

β  f   +i t

ε  it

how is the factor obtained?

observed directly

constructed from characteristics

traded?

sometimes

usually

example

Mkt-RF; a macro series (not traded)

SMB and HML, then used as observed series

extracted statistically

no automatic return

principal component scores

// Anthony’s header “latent” is loose here: constructed factors are observed once supplied · observed against latent and traded against non- traded are different classifications · BARRA estimates date-specific factor realizations from supplied exposures

### macroeconomic factor models: news, not levels  
*[L8 · slide 48]*

prices react to news, which is hard to measure directly

a forecast error of a 1-period forecast is news about the period in which the forecast ends

a revision of an  -period forecast is news about the same target date that arrives when it is revised

h

the forecasts can come from a survey, or from an AR or VAR as in lecture 04

whether a macro factor is priced depends on the proxy, the timing and the test assets. it is not a settled “no”.

// a macro factor is generally not traded: its premium   is estimated, and

λ

α   =i  a  i

· a high contemporaneous   is not predictability

R2

### fundamental factor models: cross-sectional, BARRA  
*[L8 · slide 49]*

known loadings, unknown factors: one cross-section regression per date, then loop over  .

t

r   =it

f   +0t

f

T ech,t

T ech D   + i

f

Oil,t

Oil D   + i

ε  it

T ech D   = i zero otherwise: the loadings, known

if firm   is in technology,

1

i

Oil D   =i

1

if in oil, and

the omitted sector is the reference:   is the return of the reference sector, the other coefficients are contrasts

f  0t

dummies for all sectors plus an intercept are collinear: the dummy trap

// Ruppert and Matteson, example 18.8 · the coefficients are factor returns market factor

f  , f 0t

, f T ech,t Oil,t

, never   ·   is not automatically the

f  0t

β

### fundamental factor models: the same loop, three uses  
*[L8 · slide 50]*

r   =t Bf   +t

ε t

at each date t, one regression

Diebold–Li

BARRA

Fama–MacBeth

known loadings

output at each date

what we do with it

Nelson–Siegel shapes

characteristics, sector dummies

β^t

, curve factors

f^t

, factor returns

forecast them

use them as factors

pass-1

β^i

λ^t

, premia

average and test the mean

// the same regression, one per date, with three different jobs · BARRA extracts factors from supplied exposures; beta pricing regresses mean returns on estimated betas to estimate a constant

λ

### Fama–French: the 2 × 3 sort, step 1 of 4  
*[L8 · slide 51]*

step 1, six cells. every June, split stocks twice, independently, using NYSE breakpoints:

size ≤ NYSE median,

p   <30

book-to-market ≤ p70

small

big

high book-to-market

NYSE 70th percentile

middle

NYSE 30th percentile

low book-to-market

size: split at the NYSE median

// a schematic, no returns in the cells · eligible NYSE, AMEX and NASDAQ stocks · the 25 test portfolios use a separate five by five sort · Fama and French (1993)

### Fama–French: the 2 × 3 sort, step 2 of 4  
*[L8 · slide 52]*

step 2, the six portfolios. small or big, growth, neutral or value:

2 × 3 = 6 cells: SG,  SN ,  SV BG,  BN ,  BV

small

big

high book-to-market

middle

low book-to-market

SV

SN

SG

BV

BN

BG

size: split at the NYSE median

// S small, B big · G growth (low book-to-market), N neutral, V value (high) · each cell is a value-weighted portfolio, formed in June and held from July to June

### Fama–French: the 2 × 3 sort, step 3 of 4  
*[L8 · slide 53]*

step 3, SMB, small minus big. three small cells minus three big cells:

1 SM B =  (SG + 3

SN + SV ) −  (BG +

1 3

BN + BV )

small

big

high book-to-market

SV +1/3

BV −1/3

middle

SN +1/3

BN −1/3

low book-to-market

SG +1/3

BG −1/3

cumulative sum of monthly returns, %

SMB

size: split at the NYSE median

1970 1980 1990 2000 2010 2020 2030

// equal weights across cells are not equal weights across stocks: each cell is value-weighted · right: cumulative SMB from the factor file

### Fama–French: the 2 × 3 sort, step 4 of 4  
*[L8 · slide 54]*

step 4, HML, high minus low. two value cells minus two growth cells:

HM L =  (SV +

1 2

1 BV ) −  (SG + 2

BG)

small

big

high book-to-market

SV +1/2

BV +1/2

middle

SN 0

BN 0

low book-to-market

SG −1/2

BG −1/2

cumulative sum of monthly returns, %

HML

SMB

size: split at the NYSE median

1970 1980 1990 2000 2010 2020 2030

// the neutral cells get weight zero · right: cumulative SMB and HML from the factor file · the six cell returns are not in the files we use, so none is shown

### Fama–French: the three-factor regression  
*[L8 · slide 55]*

r   =it

α   +i

β

f i,M M ,t

+

β   SM B   +

i,S

t

β   HM L   +

i,H

t

ε  it

all three factors are traded: excess returns or zero- under the model investment spreads, so

λ =  fˉ

and

α   =i

a  i

the null of the joint test is

α   =i

0

for all 25 portfolios

we apply FF3 to current data, with the CAPM as the benchmark

: Mkt-RF ·

f

//

M ,t in A.2

SM B  , HM L t t

: the spreads of the last four slides ·

β  i,⋅

: the exposures of portfolio   · RMW, CMA and momentum are defined

i

### latent factor models  
*[L8 · slide 56]*

FF3: the alpha grids, CAPM and three factors.

CAP M

α^i

=

−rˉi

β^ifˉM

against

F F 3

α^i

=

−rˉi

′fˉ β^ i

CAPM intercept, % per month

FF3 intercept, % per month

S1

S2

S3

S4

S5

B1

B2

B3

B4

B5

columns: book-to-market, B1 low to B5 high rows: size, S1 small to S5 large

S1

S2

S3

S4

S5

B1

B2

B3

B4

B5

columns: book-to-market, B1 low to B5 high rows: size, S1 small to S5 large

// left CAPM, right FF3 · one colour scale for both, percent per month · the root mean square of the alphas falls from the CAPM value to about half of it for FF3, and the largest one is still at S1B1, so the grid does not go to zero

### FF3: predicted against realized mean returns  
*[L8 · slide 57]*

=r^i

′λ^CS β^ i

,

a^i

=

−rˉi

r^i

y: realized mean excess return, % per month; x: mean predicted with cross-sectional premia

CAPM: cross-sectional R² = −0.60

FF3: cross-sectional R² = 0.47

predicted mean, % per month

predicted mean, % per month

// equal axes in both panels · the predicted mean uses the cross-sectional premia S1B1 and S1B5 coloured

λ^CS

· points on the 45-degree line are priced exactly ·

### latent factor models  
*[L8 · slide 58]*

FF3: the numbers behind the fit.

2 R   =CS

1 −

2 ∑i e^i rˉ⋅ (   −  )

∑i rˉi

,

2

RMS =

1 N

2 e^i

∑ i

model

CAPM

CAPM

FF3

FF3

estimator and residual

cross-sectional   (centered)

R2

RMS (% per month)

max   (portfolio)

∣⋅∣

traded (

λ =  fˉ

):

α^i

cross-sectional, no intercept:

a^i

traded (

λ =  fˉ

):

α^i

cross-sectional, no intercept:

a^i

0.53 (S1B1)

0.64 (S1B1)

0.47 (S1B1)

0.40 (S1B1)

e^i

//  : the pricing error of portfolio   under the estimator in the row · rsquared is time-series fit · the predicted means in the figure use · a better fit is not a validated model

λ^CS

i

2 R  CS

is centered, computed here, and can be negative; the package’s · the CAPM cross-sectional   is negative, the FF3 ones are positive

R2

### latent factor models  
*[L8 · slide 59]*

FF3: the joint tests.

GRS ∼ F

N , T −N −K

,

J

a χ   (traded) or χ ∼

2 N

2 N −K

(cross-sectional)

model

GRS

distribution under the null

p

-value

FF3

3.63

F (25, 731)

< 0.001

model

FF3

FF3

estimator

traded:

λ = fˉ

cross-sectional, no intercept

J

96.41

92.66

distribution

2 χ  25

2 χ  22

p

-value

< 0.001

< 0.001

// FF3 also rejects: GRS and both   statistics are far in the tail · GRS: classical, normal errors ·  : linearmodels, cov_type="robust" · a rejection does not say which factor is priced · HAC sensitivity in A.10

J

J

### latent factor models  
*[L8 · slide 60]*

FF3: the premia.

t =

λ^CS se λ^CS (

,

)

λ^tr

=

fˉ

factor

CAPM, Mkt-RF

FF3, Mkt-RF

FF3, SMB

FF3, HML

fˉ

λ^CS

SE naive

SE FM

SE Sh.

t

naive

t

FM

t

Sh.

λ^CS

// percent per month · portfolios, exposures taken as known · FM: time-series standard error of the monthly estimates, same full-sample exposures · Shanken: under his assumptions (A.7) · the three

is close to   for SMB and differs somewhat for Mkt-RF and HML; the Fama–MacBeth   for SMB is the smallest of

: cross-sectional OLS of the 25 means on the estimated exposures, no intercept · naive: iid errors across

λ^CS

fˉ

t

### latent factor models  
*[L8 · slide 61]*

FF3: the same sorts, a caveat.

SMB and HML are built from sorts on size and book-to-market, and the 25 test portfolios are sorted on the same two characteristics

a model whose factors share the test assets’ sorts can look good for that reason, not because it prices unrelated assets

so a good fit here is weaker evidence than a good fit on test assets sorted on something else

// Lewellen, Nagel and Shanken (2010), “A skeptical appraisal of asset pricing tests”, Journal of Financial Economics 96(2), 175–194 · this qualifies “prefer a high  ” and leads into part 5

R2

### linearmodels: what each class reports  
*[L8 · slide 62]*

call

reported premia

reported alphas

TradedFactorModel(r, f)

factor sample means

LinearFactorModel(r, f,

cross-sectional OLS

risk_free=False)

time-series intercepts

cross-sectional a^

residuals

LinearFactorModel(r, f,

risk_free=True)

common intercept and slopes together

residuals after intercept and slopes

J

df

N

N − K

N − K − 1

// r: the returns and False as the baseline · cov_type="robust" handles heteroskedasticity, "kernel" supplies HAC · rsquared is time-series fit

factors · risk_free=True estimates a common intercept: it does not subtract RF · use excess

excess returns · f: the

T × K

T × N

### linearmodels: what each   tests  
*[L8 · slide 63]*

J

1 2

TradedFactorModel(r, f).fit(cov_type="robust") LinearFactorModel(r, f, risk_free=False).fit(cov_type="robust")

call (FF3, 25 portfolios)

intercept

λ^

Mkt-RF

SMB

HML

RMS alphas

TradedFactorModel(r, f)

LinearFactorModel(r, f,

risk_free=False)

none

none

J

96.41

92.66

LinearFactorModel(r, f,

risk_free=True)

df

p

< 0.001

< 0.001

< 0.001

// percent per month, cov_type="robust", linearmodels 7.1 · alphas: time-series intercepts in the first row, cross-sectional residuals in the others · the first call tests second call to traded factors leaves self-pricing unused

N for all   with df  ; the second tests

· read the df from the result · applying the

with df

N − K

α   =i

a   =i

0

0

i

### latent factor models  
*[L8 · slide 64]*

principal components: candidate factors.

a PCA score from lecture 07 is a candidate factor series, not a return

to price it we need expected returns and the same three questions: exposure, premium, pricing error

centered scores have mean zero by construction, so their means are not premia

estimated components add normalization, rotation and estimation uncertainty, especially when they come from the test assets themselves

// covariance fit and expected-return restrictions answer different questions · in lecture 08   is a premium; in lecture 07 it was an eigenvalue

λ


## data mining

### data mining: the definition  
*[L8 · slide 65]*

Definition (data mining).  the tendency to produce exaggerated results due to repeated testing or optimization. a.k.a. data snooping, overfitting,  -hacking.

p

researchers have looked at the same returns for decades, for “significant” alphas and betas

the more specifications we try, the more likely one looks significant by chance

// the term is pejorative in finance · in other fields data mining means looking at data, which is desirable

### data mining: how much should we believe  
*[L8 · slide 66]*

The question.  if hundreds of factors have been tested on the same data, what does one published   statistic of 2 tell us?

t

a single test with

∣t∣ > 1.96

has a 5% chance under the null

search over many candidates, and report the best: the chance that something clears 1.96 is much larger

this is the logic of “why not 25  -tests”, with factors in place of assets

t

//  : a   statistic · the simulation below makes the point with numbers we generate

t

t

### data mining: what the papers report  
*[L8 · slide 67]*

paper

Harvey, Liu and Zhu (2016)

new factors should clear

t > 3

what they report

in their multiple- testing argument

Hou, Xue and Zhang (2020)

Feng, Giglio and Xiu (2020)

in their study, 65% of 452 anomalies fail at 1.96, and 82% at 2.78

most new factors are redundant given the existing ones

Harvey and Liu (2020)

both false and missed discoveries matter

// the numbers are results of those studies, not universal failure rates · setting, not a universal correction · Goyal and Welch (2008): the same problem for time-series predictability, lectures 05 and 06

is a proposed hurdle for a newly claimed factor in HLZ’s

t > 3

### data mining: 200 null strategies, step 1 of 3  
*[L8 · slide 68]*

step 1, all the   statistics. 200 independent strategies, each with zero expected return:

t

t   =m

xˉm

s  / m

T

,

m =

1, … , 200

t statistic of each mean, 200 zero-mean strategies

histogram and the t distribution

strategy number m

//

xˉm m , s

: sample mean and standard deviation of strategy   over   months · every strategy is iid normal with mean zero · seed 60231

m

T

### data mining: 200 null strategies, step 2 of 3  
*[L8 · slide 69]*

step 2, the 1.96 lines. a two-sided 5% test on each strategy:

reject if ∣t  ∣ >m

1.96

t statistic of each mean, 200 zero-mean strategies

8 of 200 beyond ±1.96 expected 10.1

histogram and the t distribution

strategy number m

// red: strategies beyond the lines · about 1, and it is random, not guaranteed

200 × 0.05

are expected under the null; the realized count in this draw is in the snippet of step

### data mining: 200 null strategies, step 3 of 3  
*[L8 · slide 70]*

step 3, the 3 line, on the same draws. a higher bar:

reject if ∣t  ∣ >m

3

t statistic of each mean, 200 zero-mean strategies

0 of 200 beyond ±3 expected 0.6

largest |t| = 2.76

histogram and the t distribution

strategy number m

// amber: the higher bar, on the same draws · the largest   is labelled: it clears 1.96 and not 3, so it is among those reported at the first bar and not at the second · 3 is an illustrative higher bar, not universal familywise control · this independent design is not a

∣t∣

calibration of the factor zoo, whose factors are correlated

### data mining: what the counts say  
*[L8 · slide 71]*

E[count] = 200 × P (∣t

∣ >758

c),

P (at least one) = 1 − (1 − P (∣t

∣ >758

c))

200

T = 759

Design: 200 independent strategies with zero expected return, each months, normal returns, seed 60231 (one generator, one draw, never rerolled);   statistic of each mean, null distribution

.

t

t

758

threshold:

∣t∣ >

strategies beyond

expected beyond

P

(at least one)

Largest  : 2.76 (strategy 26).

∣t∣

//  : the threshold in the first column ·

c

t

758

: the null distribution of each   · the realized count is one draw, never rerolled · the

t  m

largest   clears 1.96 and falls short of 2.78 and 3 in this draw · beat 3 changes the seed and the number of strategies

∣t∣

### data mining: HML before and after 1993  
*[L8 · slide 72]*

cumulative sum of monthly HML returns, %; means in % per month

before 1993-01: mean 0.42, t = 3.12, 354 months

from 1993-01: mean 0.18, t = 1.08, 405 months

t =

HM L se HM L

(

)

in each of the two periods

// fixed split at the publication year of Fama and French (1993) · the mean of HML is smaller after the split and so is its   statistic: two periods, one date, no claim about why

t

period

months

mean HML (% per month)

t

1963-07 to 1992-12

1993-01 to 2026-09

Split at 1993-01 (publication of Fama and French 1993), fixed in advance.  : mean over its White (robust) standard error.

t

### data mining: what to do instead  
*[L8 · slide 73]*

higher hurdles for new claims, and a hurdle that depends on how many things were tried

an honest account of the search: what else was tried

out-of-sample or independent evidence, not the sample that suggested the idea

economic magnitude and an economic rationale, not significance alone

a high   alone is not a remedy.

R2

// multiple-testing corrections (Bonferroni, Holm, Benjamini–Yekutieli) are on one slide in A.14

### the four objects: final fill  
*[L8 · slide 74]*

symbol

β  i

λ

α  i

,

a  i

joint test

model

CAPM

CAPM

FF3

FF3

name

exposure

premium

where the numbers are

pass 1: one regression per portfolio

the premia table:

λ^CS

against

fˉ

intercept, pricing error

the fit table: RMS and largest, CAPM and FF3

GRS and

J

the tests table: CAPM and FF3 rows

estimator and residual

cross-sectional   (centered)

R2

RMS (% per month)

max   (portfolio)

∣⋅∣

traded (

λ =  fˉ

):

α^i

cross-sectional, no intercept:

a^i

traded (

λ =  fˉ

):

α^i

cross-sectional, no intercept:

a^i

0.53 (S1B1)

0.64 (S1B1)

0.47 (S1B1)

0.40 (S1B1)

// exposure: does it covary · premium: is it paid · pricing errors: does the model price everything · frozen sample throughout

2 R  CS

centered, computed here · same

### further reading: optional  
*[L8 · slide 75]*

Cochrane (2005), Asset Pricing, revised edition, chapter 12; chapter 13 for GMM, the one-step alternative to two passes

Goyal (2012), “Empirical cross-sectional asset pricing: a survey”, Financial Markets and Portfolio Management 26(1), 3–

38, DOI 10.1007/s11408-011-0177-7

Campbell (2017), Financial Decisions and Markets: A Course in Asset Pricing, chapter 3

Harvey (2017), presidential address on data mining and false discovery, Journal of Finance 72(4), 1399–1440

Ken French’s Data Library: the source of every return series in this lecture


## Appendix (technical details)

### A.1 the 2 × 3 construction  
*[L8 · A.1]*

independent sorts every June, on eligible NYSE, AMEX and NASDAQ stocks, with NYSE breakpoints

size: June market equity, split at the NYSE median. book-to- market: prior fiscal-year book equity over December market equity, split at the NYSE 30th and 70th percentiles

each of the six cells is value-weighted, held from July to the next June

1 SM B =  (SG + 3

SN + SV ) −  (BG +

1 3

BN + BV )

HM L =  (SV +

1 2

1 BV ) −  (SG + 2

BG)

// S, B: small, big · G, N, V: growth, neutral, value · French’s Data Library definitions · the 25 test portfolios use a separate five by five sort · Anthony’s quintile construction is replaced by this one

### A.2 other factors: RMW, CMA and momentum  
*[L8 · A.2]*

definitions only. none of them is used in this lecture.

RMW: robust minus weak operating profitability

CMA: conservative minus aggressive investment

momentum: winners minus losers over the previous months

// each is a long-short portfolio return, like SMB and HML · they extend the factor list; the pricing questions of part 3 apply to them

unchanged

### A.3 GRS: the derivation  
*[L8 · A.3]*

N

stack the   regressions: likelihood-ratio test of unrestricted residual covariances:

R = 1α +′ F B +′ E α = 0

. the Gaussian

compares the restricted and

∣

∣Σ^ 0 ∣Σ^ ∣

=

1 +

α^′Σ^ −1α^

1 +

fˉ′Ω^ −1fˉ

under the null this ratio gives, after the finite-sample scale, an exact   distribution

F

code guard: with

statistic is

′ S   =e E E/(T − −1α^ α^′ S e T fˉ′ T −1

−1fˉ S f

1+

T (T −N −K) N (T −K−1)

K − 1)

and

S   =f

F  F  /(T − c

′ c

1)

the same

use linear solves, not explicit inverses

//  : the residual covariance with

Σ^ 0

α = 0

imposed ·

∣ ⋅ ∣

: determinant ·  : the

R

T × N

excess returns · Gibbons, Ross and Shanken (1989)

### A.4 GRS: Sharpe-ratio geometry  
*[L8 · A.4]*

α^′Σ^ −1α^

=

2

SRfactors + assets

−

2 SRfactors

mean excess return, percent per month

SR², factors: 0.035

SR², factors + 25: 0.164

standard deviation, percent per month

// the slope of each tangency line is a sample Sharpe ratio · sample moments, in this sample · the gap between the squared slopes is what the test assets add

### A.5 why traded factors pin  
*[L8 · A.5]*

λ = E(f)

.

the pricing equation return, including a traded factor  :

holds for every excess f  k

E(r  ) =i

a  i

′ β  λ +i

E(f  ) =k

′

β  λ +f  k

a  , f  k

β   = f  k

e  k

if the model prices its own factors,

a   =f  k

0

, so

E(f  ) =k

λ  k

the regression of   on all factors has coefficient one on  , zero on the others, and zero error

f  k

f  k

so under the model

λ = μ  f

, and the bridge gives

α   =i

a  i

//  : the  -th unit vector ·

e  k

k

a  f  k

: the pricing error of the factor as an asset · this is the restriction imposed by TradedFactorModel

### A.6 Fama–MacBeth step by step  
*[L8 · A.6]*

1.

pass 1 on the full sample:

B^

2.

for each month  : regress   on  , get

r  t

B^

λ^t

3.

average:

λ^F M

=

t 1 ∑t λ^t

T

4.

standard error from the spread of the  :

λ^t

se λ^F M (

) =

1 ∑t λ^t

(

T (T −1)

−

λ^F M

2

)

1 T

∑ t

B^ ′B^ −1B^ ′ )

(

r   = t

)B^ ′B^ −1B^ ′rˉ

(

// the identity needs the same fixed  , OLS, the same assets and constant weights · it concerns point estimates only ·  : month

t

B^

λ^t K × 1

premia of

### A.7 Shanken: formula and assumptions  
*[L8 · A.7]*

for a correctly specified iid homoskedastic no-intercept model with fixed full-sample betas, let

′ A = (B B) B

c = λ Ω λ

and

′ −1

−1

:

′

Avar(

λ^CS

) =

1 T

{

(1 +

c) AΣA +′ Ω

}

the factor-covariance term   is separate: do not multiply a whole covariance by

1 + c

Ω

it does not remove finite-sample errors-in-variables bias or fix weak identification

it does not replace robust or HAC inference in general. we report the package’s covariance next to it

//  :

B N × K

exposures ·  : residual covariance ·  : factor covariance · estimate each quantity for implementation · Shanken (1992)

Σ

Ω

### A.8 the   statistic and its rank  
*[L8 · A.8]*

J

J =

a^′ Var a^ + a^

( )

,

B^ ′a^

=

0  for OLS pass 2

the cross-sectional residuals lie in an subspace, so the covariance has rank at most generalized inverse and df

N − K

(N − K)

-dimensional

N − K

: hence the

the package uses joint moments to account for estimated betas, so we do not rebuild it as an inverse residual-return covariance

a numerically full rank is not the theoretical rank

//  : the Moore–Penrose generalized inverse · GLS pass 2 replaces

+

=B^ ′a^

0

by a weighted condition · the traded estimator uses   and df

α^

N

### A.9 Anthony’s four cases, rewritten  
*[L8 · A.9]*

returns on the left

factors on the right

what to do

excess returns

excess returns

raw returns

traded excess returns

TradedFactorModel:

α   =i

0

, df

N

non-traded

LinearFactorModel, risk_free=False: N − K

, df

a   =i

0

any

subtract RF first, or estimate a common intercept: risk_free=True, N − K − 1

df

// Anthony’s list distinguished raw and excess returns on either side · risk_free=True estimates an intercept, it does not subtract an observed RF · non-traded factors do not automatically need that intercept · we use known excess returns and False as the baseline

### A.10 HAC sensitivity  
*[L8 · A.10]*

the baseline covariance is cov_type="robust", which handles heteroskedasticity but not serial dependence. one prespecified sensitivity:

V^HAC

=

+Γ^0

L

∑ j=1

w  (

j Γ^j

+

)Γ^ ′ j

w  j //  : the sample autocovariance of the moment conditions at lag   ·  : kernel weights · cov_type="kernel", kernel and bandwidth   stated in

L

j

Γ^j

tests.md · we never choose the covariance estimator by significance

### A.11 errors in variables  
*[L8 · A.11]*

=β^i

β   +i

u  , i

rˉi

=

′ β  λ +i

a  i

pass 2 regresses on  , which contain the pass-1 error

β^i

u  i

with a scalar measurement error, slopes are attenuated toward zero

with several estimated betas the error is multivariate: not every coefficient shrinks

sorting into portfolios reduces  , and Shanken’s correction accounts for what remains under its assumptions

u  i

//  : the sampling error of the estimated exposures of asset   · attenuation is a statement about one noisy regressor

u  i

i

### A.12 the stochastic discount factor view  
*[L8 · A.12]*

all linear beta-pricing models say that some random variable m  t

prices every excess return:

E(m   r  ) = t

it

0  for all i,

m   =t

1 − b (f   −′

t

μ  )f

//

m  t

: the stochastic discount factor ·  : its loadings on the factors · expanding gives

b

E(r  ) =it

′ β  λi

with   determined by   and the factor

λ

b

covariance · Cochrane (2005)

### A.13 BARRA with characteristics  
*[L8 · A.13]*

with continuous characteristics   in place of dummies:

z  ik

r   =it

f   +0t

K

∑ k=1

z   f   + ik kt

ε  it

each date gets its own cross-sectional regression: estimated return of characteristic   at date

k

t

f^kt

is the

the characteristics need a scale and a reference: standardize them each date, or the intercept changes meaning

f^kt the series separate step

are then candidate factors: pricing them is a

z  ik

//  : the characteristic   of firm  , known at the start of the month ·  : the intercept return · extraction of factors and estimation of premia are different regressions

k

i

f  0t

### A.14 multiple-testing corrections  
*[L8 · A.14]*

α with   tests at level   and ordered   values

M

p

p   ≤(1) ⋯ ≤ p

(M )

:

rule

controls

method

Bonferroni

Holm

Benjamini–Yekutieli

reject if

p   ≤m

α/M

familywise error

reject while

p   ≤(k)

α/(M − k + 1)

familywise, less conservative

reject up to the largest

with

p   ≤(k)

k kα/(M c  )M

false discovery rate

M

//  : the number of tests tried · known · they complement, and do not replace, economic rationale and held-out evidence

: the  -th smallest   value ·

∑j≤M

c   =M

p (k)

1/j

k

p

· corrections need the count of the search, which is rarely

### A.15 units of a non-traded factor  
*[L8 · A.15]*

rescale a non-traded factor by a constant  :

c

~ =β ik

β  /c, ik

~ λ

=

k

cλ  , k

~ ~ ikλ β

=

k

β  λ ik k

~ =f t

cf  t

.

the exposure and the premium change in opposite directions, and the fitted mean return does not change

reversing the sign ( fitted means

c = −1

) flips both, with the same

so the size of a   alone says nothing: compare

λ^k

β^ikλ^k

J //  : any nonzero constant ·   statistics,   and GRS do not change under this rescaling

c

t

### A.16 the four objects, summary  
*[L8 · A.16]*

symbol

name

equation

estimated by

tested by

β  i

λ

α  i

a  i

exposure

premium

r   =it

α   +i

′

β  f +i t

ε  it

E(r  ) =it

′ β  λ +i

a  i

pass 1 OLS

t

test,

β   =ij

0

fˉ (traded) or pass 2

t

test,

λ   =j

0

intercept

pricing error

same as

β  i

same as

λ

pass 1 OLS

GRS, or  , df

J

N

−rˉ

B^λ^CS

J

, df

N − K

α   =i

a   +i

′

β  (λ −i

μ  )f

// the standalone version of the table filled in on the slides ·

α   =i

a  i

exactly when

λ = μ  f

---

# Part 9: Maximum Likelihood

### references  
*[L9 · slide 2]*

where to read more on today’s topic, maximum likelihood:

Hurn, Martin, Phillips and Yu (2020), Financial Econometric Modeling (HMPY): chapter 10

Magnus (2017), Introduction to the Theory of Econometrics: chapter 4

Ruppert and Matteson (2015), Statistics and Data Analysis for Financial Engineering: sections 5.9 to 5.16

Fisher (1922), “On the mathematical foundations of theoretical statistics”, Phil. Trans. Roy. Soc. A 222, 309–368

5.

White (1982), “Maximum likelihood estimation of misspecified

models”, Econometrica 50(1), 1–25

6.

Buse (1982), “The likelihood ratio, Wald, and Lagrange multiplier tests: an expository note”, The American Statistician 36(3a), 153–157

### notation: ML is not machine learning  
*[L9 · slide 3]*

one point of notation first. ML often stands for both machine learning and maximum likelihood. here:

ML is machine learning (lecture 03)

MLE is maximum likelihood estimation (the method) or the maximum likelihood estimator (the rule that turns data into a parameter value): today

the data are  , returns are  , the parameters are the vector

θ

y  t

r  t

K × 1

//  : the observation at time  ,

y  t

t

t = 1, … , T

r  t

·  : a return, in percent ·  : the parameters of the assumed density

θ

### introduction  
*[L9 · slide 5]*

data: two series, frozen.

to make the ideas concrete we need data. both series are returns: 100 times the log change of the price, in percent. we treat them as iid (independent and identically distributed: each day a fresh draw from one density) until part 6 shows where that fails.

r   =t

100 × ln

P  t P t−1

,

t =

1, … , T

series

USD/CAD

bitcoin

source

FRED DEXCAUS (CAD per USD, daily)

FRED CBBTCUSD (USD, daily)

first

1971-01-05

2015-02

last

2026-11-13

2026-10

T

14014

141

unit

percent per day

percent per month

Retrieved 2026-11-19. A return is 100 × the log price change; a positive USD/CAD return means a stronger US dollar.

//  : the quote or month-end price ·  : the return · FRED: the Federal Reserve Bank of St. Louis database

P  t

r  t


## estimation: two examples

### estimation: two examples  
*[L9 · slide 6]*

estimation: why a likelihood?

many models give no formula for the unknown parameters. the likelihood gives a recipe that always works:

1.

guess a value for the unknown parameter

2.

ask how plausible the data would be if that guess were true

3.

try every value and keep the most plausible one

first three numbers by hand, then bitcoin and USD/CAD.

// plausible: the data fall where the assumed density is high · parameter: a number in the model we do not know, such as a mean

μ

### how likely are 4, 5 and 8 if  
*[L9 · slide 7]*

μ = 5

?

step 2 of the recipe, on the smallest example: data y   =t model plausible?

4, 5, 8 , , do the errors look

,   iid

N (0, 1)

. at

μ + e  t

μ = 5

e  t

each height: how plausible one point is if μ = 5

independent points:  , the likelihood, is the product

L

products of small numbers are awkward: L = ln L , the log-likelihood, is the sum of the logs

L =

3

∏ t=1

ϕ(y   − t

μ),

L =

3

∑ t=1

ln ϕ(y   −

t

μ)

density, height of the bell

value

Heights of the bell if μ = 5: 0.242 at 4, 0.399 at 5, 0.004 at 8. Product: 0.000428. Its log: −7.757 = ℒ(5). Largest height: 0.399.

//  : the standard normal density, the bell height at

ϕ

y   −t

μ

· heights below 0.4 make   small and   negative

L

L

### estimation: two examples  
*[L9 · slide 8]*

three points: step 1 of 4.

step 1, a candidate mean. at height and add the three:

μ = 5

, take the log of each bell

L(μ) =

3

∑ t=1

ln ϕ(y   −

t

3 μ) = −   ln(2π) − 2

1 2

3

∑ t=1

(y   − t

μ)2

observed value

log-likelihood of the sample, σ = 1

μ = 5

ℒ(5) = −7.757

observation number

candidate mean μ

μ = 5: sum of squared residuals 10.00

//  : the standard normal density ·

ϕ

L = ln L

: the log-likelihood, a sum of three logs ·

σ = 1

, fixed ·

y   −t

μ

: the residual

### three points: step 2 of 4  
*[L9 · slide 9]*

step 2, another candidate. same recipe at L shrink, so   is higher:

μ = 6

: the residuals

3 L(μ) = −   ln(2π) − 2

1 2

3

∑ t=1

(y   − t

μ)2

observed value

log-likelihood of the sample, σ = 1

μ = 6

ℒ(6) = −7.257

observation number

candidate mean μ

μ = 6: sum of squared residuals 9.00

// same data, same

σ = 1

, same axes · only the sum of squared residuals changes with

μ

ℒ(5) =−7.757

### three points: step 3 of 4  
*[L9 · slide 10]*

step 3, a third candidate. same recipe at grow again, so   falls:

L

μ = 7

: the residuals

3 L(μ) = −   ln(2π) − 2

1 2

3

∑ t=1

(y   − t

μ)2

observed value

log-likelihood of the sample, σ = 1

μ = 7

ℒ(7) = −9.757

observation number

candidate mean μ

μ = 7: sum of squared residuals 14.00

// among the three guesses 5, 6 and 7 the best is 6 · the best over all values comes next

ℒ(5) =−7.757ℒ(6) =−7.257

### three points: step 4 of 4  
*[L9 · slide 11]*

step 4, the whole curve. try every   at once: the peak sits at the sample mean

, above the value at 6:

17/3

μ

=μ^

arg

max μ

L(μ) =

=yˉ

4 + 5 + 8 3

=

17 3

observed value

log-likelihood of the sample, σ = 1

μ̂ = 17/3

ℒ(5) = −7.757

ℒ(μ̂) = −7.090

ℒ(6) = −7.257

ℒ(7) = −9.757

6: best of three

observation number

candidate mean μ

//  : the sample mean ·

yˉ

arg max

squared errors

: the   that gives the highest   · green: the estimate   · with   fixed, maximising the likelihood minimises

μ^

σ

μ

L

### one curve: four readings, first fill  
*[L9 · slide 12]*

the last slides drew one object, and the lecture reads it four ways:

against the parameter  , the data fixed

L(θ) = ln f  (y)

θ

θ

question

where is the peak?

answer

our estimate

how sharp is the peak?

how precise the estimate is

how far below the peak is a value we want to test?

what if the density is wrong?

whether to reject it

the peak can still be right, its sharpness can mislead

part

1 and 2

// the table fills in three more times · amber restriction, red problem case

f  (y) θ

: the assumed joint density, so

L = f  (y)

θ

and

L = ln L

· colours: navy curve, green estimate,

### estimation: two examples  
*[L9 · slide 13]*

three points: against thirty, a sharper peak.

the peak of three points is wide. what happens with more data? with the standard deviation   known, the log-likelihood of a Gaussian mean is exactly a parabola:

σ

L(μ) − L(  ) =μ^

−

T 2σ2

(μ −

)yˉ 2

left side: how far below the peak the curve sits at μ

right side: zero at as   moves away

μ

μ =  yˉ

, falling

T /σ2 the factor more data, a narrower peak

sets how fast:

log-likelihood minus its maximum, σ = 1

30 points

3 points

candidate mean μ

//  ,  ,  : number of observations, their mean, the known standard deviation ·

T

yˉ σ

=μ^

yˉ : the peak · thirty points: seed 60231, same mean

### Bernoulli: positive months, step 1 of 2  
*[L9 · slide 14]*

step 1, bitcoin: a yes or no each month. positive,   otherwise, with the same probability   each month (Bernoulli, iid). each positive month contributes  , each other month

, and independent months multiply:

if month   is

1 − p

p

p

0

y   =t

1

t

L(p) = p (1 −n

p)

T −n

,

L(p) =

n ln p + (T − n) ln(1 − p)

log-likelihood minus its maximum

p = 0.4

p, the probability of a positive month

//

n =

y  ∑t t

: positive months out of   ·  : the product ·

T

L

L = ln L

: the sum of logs · figure:

L(p)

minus its maximum

### Bernoulli: positive months, step 2 of 2  
*[L9 · slide 15]*

step 2, find the peak. the curve tops out where its slope is zero (the first order condition, FOC), so differentiate and set to zero:

dL dp

=

n p

−

T − n 1 − p

=

0 ⟹   =p^

n T

log-likelihood minus its maximum

p̂ = n/T = 80/141 = 0.567

p = 0.4

p, the probability of a positive month

n (positive months)

T (months)

p̂ = n/T

standard error of p̂

from

2015-02

to

2026-10

//  : the share of positive months, which is the MLE · standard error: how much   moves between samples · with

p^

p^

the edge (A.2)

n = 0

or

n = T

the peak is on

### Gaussian on USD/CAD: mean, step 1 of 2  
*[L9 · slide 16]*

step 1, the curve over  . USD/CAD changes are continuous: assume each   is iid σ2

(a bell with mean   and variance ). heights multiply, logs add, with   held at its estimate:

μ N (μ, σ )2

r  t

μ

σ

L(μ) = −T ln(σ

) −2π

1 2σ2

T

∑ t=1

(r   − t

μ)2

log-likelihood minus its maximum, σ fixed at its estimate

r  t //  :

μ = 0.0

μ, percent per day

100×

candidate   ·  : the log-likelihood

the log change between valid quotes, in percent per day; up is a stronger US dollar ·  : held at its estimate here · red line: a μ

L

σ

### estimation: two examples  
*[L9 · slide 17]*

Gaussian on USD/CAD: mean, step 2 of 2.

step 2, find the peak. a smooth curve tops out where its slope is zero (the first order condition, FOC), so differentiate and set to zero:

∂L ∂μ

=

1 σ2

T

∑ t=1

(r   − t

μ) = 0 ⟹   =μ^

=rˉ

1 T

T

r t

∑ t=1

log-likelihood minus its maximum, σ fixed at its estimate

μ = 0.0

sample mean = 0.0025

μ, percent per day

// green: the sample mean, where the sum is zero and the curve peaks · red: the candidate

μ = 0

, no drift: the dollar neither gains nor

loses on average ·  : the mean, in percent per day ·  : the MLE of   under the assumed Gaussian density

μ^

μ

rˉ

### Gaussian on USD/CAD: two parameters  
*[L9 · slide 18]*

the last two slides held   fixed. let   and   both move: the peak of sits at the sample mean and at the root of the average squared deviation:

L(μ, σ)

μ

σ

σ

=μ^

rˉ ,

σ^

=

SSR T

,

SSR =

T

∑ t=1

(r   − t

)rˉ 2

σ, percent per day

−6.9

● peak: x̄, √(SSR/T)

−0.010 −0.005

μ, percent per day

// contour: a level of

L(μ, σ)

, lower further out ·

SSR

: sum of squared residuals · the variance MLE divides by  , biased down (A.1)

T

### Gaussian on USD/CAD: the bell misses the tails  
*[L9 · slide 19]*

(r)f^

does the best-fitting bell look like the data? the fitted σ^ density compare it with the histogram of the same changes, on a log vertical axis:

is the bell height at return  , using   and  .

μ^

r

1 σ^ 2π

exp

−

(

(r −  )μ^ 2 2σ^2

)

fitted Gaussian

f^ (r) =

density (log scale)

1 0 0

1 0 − 1

1 0 − 2

1 0 − 3

daily change in CAD per USD, percent

share of days beyond 3 standard deviations

observed

0.0156 (219 of 14014 days)

Gaussian-implied, 2Φ(−3)

0.0027 (37.8 days)

USD/CAD daily changes; mean and standard deviation from the Gaussian fit.

//  : the fitted Gaussian density · log vertical axis: one tick is a factor of ten · the table: days beyond three standard deviations are

f^

far more common than the bell says, so the tails need a fatter density


## likelihood and the MLE

### likelihood: the data are fixed, the parameters vary  
*[L9 · slide 20]*

we read heights off one bell for three numbers. now we need the same idea for any model and any sample:

Definition (likelihood).  for data θ joint density  , with   the unknown parameters:

y = (y  , … , y  ) 1

f  θ

T

and an assumed

L(θ) = f  (y),

θ

L(θ) =

ln L(θ)

L

, the likelihood: the density of the whole sample, a product

of heights.

L = ln L

, the log-likelihood: a sum of logs

the data   are fixed,   varies:   is a function of

L

y

θ

θ

for discrete data   is a probability; for continuous data it is a density

f  θ

is not a probability distribution over  : without a prior

θ

L(θ) there is no posterior

//

f  (y) θ

: the density of the sample if the parameter were   · Fisher (1922) introduced the likelihood ·   as in lecture 02

θ

L

### likelihood and the MLE  
*[L9 · slide 21]*

likelihood: condition, then multiply.

the product of heights needs one density per observation. when observations depend on the past, we use the density of each one given that past:

L(θ) =

T

∑ t=1

ℓ  (θ),

t

ℓ  (θ) = t

ln f  (y   ∣ θ

t F  ) t−1

the chain rule always works, with or without independence: density of the sample = product of conditional densities

ln f  (y  ) independent observations: t θ marginals. this is a special case

ℓ   =t

, the product of

a conditional likelihood conditions on the first observation: it is not a claim that the observations are independent

//

F t−1

: everything known at

t − 1

·  : the log density of observation   given

ℓ  t

t

F t−1

·  : sum of the

L

ℓ  t

### likelihood: an AR regression, step by step  
*[L9 · slide 22]*

model, density of one observation, product, log. here an autoregressive (AR) model with a regressor   and independent, identically distributed (iid) errors:

x

1.

2.

model. given yesterday and today’s  , only the error is random:

t N (α + βx   +t

, x   ∼

x 2 ,  σ )

y   ∣t y

ρ y

t−1

t−1

density of one observation. the bell at today’s error; keeps the area at one and gives

− ln σ

:

1/σ

f (y   ∣t past) =   ϕ

1 σ

ε  t (  ) σ

,

ε   = t

y   −t α − βx   −t

ρ y

t−1

3.

multiply, then log. the product becomes a sum, from first observation has no yesterday):

t = 2

(the

L(θ) =

T

[

∑ t=2

ln ϕ

ε  t (  ) σ

−

ln σ

]

//

θ = (α, β, ρ, σ)

·  : standard normal density ·  : today’s error

ε  t

ϕ

### likelihood: CAPM, Gaussian MLE is OLS for the slopes  
*[L9 · slide 23]*

the same chain on a known regression. the capital asset pricing model (CAPM) regresses an asset’s excess return on the market’s, as in lecture 08:

1.

model. around

r   =t α + βf  t

α + βf   +t

u  t

, with   iid

u  t

N (0, σ )2

r  t : given  ,   is a bell

f  t

2.

density of one observation. 2 2 βf  ) /(2σ )

t

3.

sum of logs.

ln f (r   ∣t f  ) =t

− ln(σ

) −2π

(r   −t α −

L(α, β, σ) = −T ln(σ

) −2π

1 2σ2

T

∑ t=1

(r   −

t α − βf  )t

2

4.

σ

for any  , maximising over residuals =σ^2 SSR/T

; OLS divides by

SSR

T − 2

minimises the sum of squared : the ordinary least squares (OLS) slopes. then

(α, β)

f  t

r  t //  ,  : excess returns of the asset and the market (lecture 08) · holds for full-rank regressions with homoskedastic Gaussian errors · proof A.1

### likelihood: a regression simulation, step 1 of 2  
*[L9 · slide 24]*

OLS already gives a slope. why use the likelihood? if the errors have fat tails, which slope estimate is more precise? one repeated, seeded experiment, one design:

y   =t

α + βx   +t

σε  , t

ε   iid, Student-t   scaled to unit variance t

ν

estimator

OLS slope

t-likelihood slope

mean

sd

simulation error of the mean

0.0030

0.0023

y = 0 + 0.5 x + e, e Student t with 3 degrees of freedom, T = 100, 1000 replications, seed 60231; 14 t fits did not converge and are kept.

//  : the true slope · estimator 1: OLS; estimator 2: slope that maximises the Student-  likelihood · seed 60231, one design

β

t

### likelihood: a regression simulation, step 2 of 2  
*[L9 · slide 25]*

the table gave means and spreads. the picture shows the whole distribution of each slope over the replications. the two estimators:

β^OLS

=

∑t ∑t

t

xˉ (x   − ) y t xˉ 2 (x   − )

t

,

β^t

=

arg

max β

ℓ  (α, β, σ, ν)

∑ t t

density of the estimates

OLS slope: mean 0.501, sd 0.095

true slope 0.5

t-likelihood slope: mean 0.501, sd 0.072

estimated slope

//  : mean of   ·  : Student-  log density of observation   · both centre on the true slope; the  -likelihood slope has the smaller spread

xˉ

x  t

ℓt

t

t

t

### likelihood: a density with fat tails, the Student-t  
*[L9 · slide 26]*

the bell misses the tails of USD/CAD, and with fat-tailed errors the  -likelihood slope was more precise in the simulation. we need a density with fat tails: the tails decay as a power of  , not as

e−z /22

.

z

t

f (r) =

Γ((ν + 1)/2) π(ν − 2)

Γ(ν/2)

(

1 +

z2 ν − 2

)

σ

−(ν+1)/2

: the standard deviation of the return,

; the gamma ratio only

σ z = (r − μ)/σ makes the area one

ν > 2

,

ν

controls the tails: small  , heavy tails

ν

density (log scale)

1 0 0

1 0 − 2

1 0 − 4

1 0 − 6

1 0 − 8

t, ν = 3

t, ν = 8

Gaussian

the Gaussian is the limit variance exists only for

ν > 2

ν → ∞

; the

standardised value

//  : gamma function ·  : degrees of freedom, the tail parameter · same mean and standard deviation, log vertical axis · other scale

Γ

ν

conventions: A.3

### likelihood and the MLE  
*[L9 · slide 27]*

MLE: the peak of the curve.

the likelihood is a curve over  . we pick its highest point, and that choice has a name, the MLE: Maximum (we take the peak) Likelihood (how likely the observed data are under each θ ) Estimator (a rule that turns data into a parameter value).

θ

Definition (MLE).  the value of   at the peak of the log- likelihood:

θ

=θ^

arg

L(θ)

max θ

the log is increasing, so   and   peak at the same

L

L

θ

when a formula exists, set the slope to zero: and check that the curve bends down there

dL/dθ = 0

θ^ at  ,

the peak depends on the assumed density: Bernoulli in one example, Gaussian in the other

//

arg max

: the argument at which   is largest ·  : likelihood (product) ·

L

L

L = ln L

: log-likelihood (sum) · lecture 02: first step to probit

### MLE: score and gradient, the slope of the curve  
*[L9 · slide 28]*

the peak is where the slope is zero. the slope is built one observation at a time. on the Bernoulli curve, with one parameter  , the scores are:

p

s  (p) = t

∂ℓ  t ∂p

=

y  t p

−

1 − y  t 1 − p

,

G(p) =

T

∑ t=1

s  (p) =

t

n p

−

T − n 1 − p

p

p̃ = 0.5

slope G(p) = n/p − (T − n)/(1 − p)

38.00

p̂ = 0.5674

0.0e+00 (zero by construction)

G is the slope of ℒ(p), n = 80 positive months out of T = 141.

s  t

is the score: the slope of one observation’s log density

the gradient   is the sum of the scores: the slope of

G

L

at the peak

G(  ) =p^

0

by construction: that is not a diagnostic

//

ℓ  (p) t

: log density of observation   ·

t

y   ∈t

{0, 1}

·  : positive months,  : months · slope at

n

T

p = 1/2

p^ and at  , bitcoin

### MLE: how sharp the peak is, step 1 of 3  
*[L9 · slide 29]*

step 1, the second derivative. is zero at the peak; how sharp is it?   is how fast the slope changes: very negative, sharp; near zero, flat.

H

G

H(p) =

d L2 dp2

=

n −   − p2

T − n (1 − p)2

log-likelihood minus its maximum

curvature H

p, the probability of a positive month

//  : the Hessian, the second derivative of   · the parabola has the curvature   at   ·   positive months,   months

H

p^

n

H

T

L

### MLE: how sharp the peak is, step 2 of 3  
*[L9 · slide 30]*

H

T

step 2, per observation.   grows with   (grey: a tenth of the data, a tenth of the curvature), T so divide by  . the expected I  T total is the information  .

H A = −  , T

I   = T −E[H] =

T p(1 − p)

log-likelihood minus its maximum

curvature H

flatter peak: less information

p, the probability of a positive month

//  : curvature per observation (positive at a peak) ·  : total information, minus the expected Hessian (A.2) · same axes

A

I  T

### MLE: how sharp the peak is, step 3 of 3  
*[L9 · slide 31]*

step 3, the standard error. a sharp peak means the data pin down: a small standard error ( ).

p se

se(  ) =p^

1 T A(  )p^

=

p^ p^ (1 −  ) T

log-likelihood minus its maximum

± 1 se = 0.0417

curvature H

p, the probability of a positive month

//  : standard error, the typical size of the estimation noise · sharper peak, smaller

se

se

### likelihood and the MLE  
*[L9 · slide 32]*

MLE: the four objects as vectors.

the curve over one parameter became a surface over parameters, so each object becomes a vector or a matrix. the same four objects:

K

s   =t

∂ℓ  t ∂θ

,

G =

T

∑ t=1

s  , t

H =

∂ L2 ∂θ ∂θ′

,

I   = T −E[H]

object

what it is

size

s  t

G

H

I  T

the score of observation

t

K × 1

the gradient: the sum of the scores

K × 1

the Hessian: curvature of

L K × K

the total information

K × K

//  : the

S

T × K

matrix with rows  , so the gradient is the sum of its rows ·  :

θ K × 1

′ s  t

,

∂ℓ  /∂θ t

a column

### MLE: when there is no formula  
*[L9 · slide 33]*

with the four objects in hand, we set Student-  tail parameter   this has no closed-form solution, so a computer finds the peak:

. for the

G(θ) = 0

ν

t

=θ^

arg

( −

L(θ))

min θ

1.

write a function that takes   and returns

θ

−L(θ)

2.

hand it to a minimiser with a starting value

3.

the minimiser steps until it cannot improve, and returns

θ^

// minimisers minimise, hence the minus sign · with a formula, the minimiser must give the same answer · warnings on starts and tolerances: part 6


## properties

### properties  
*[L9 · slide 34]*

properties: why we care about them.

we found the peak of the curve and measured its sharpness. an estimate is one number from one sample, so we ask three plain questions about it:

if we had more data, would   get closer to the truth? (consistency)

θ^

θ^

how is   spread around the truth from sample to sample? (normality, which gives the standard error)

could another method be more precise? (efficiency)

θ^ : the MLE (maximum likelihood estimator), the peak of  .

L

we check the answers first in a simulation where the truth is known, then state them as four properties.

//  : the true parameter ·  : its estimate from one sample ·

θ

θ^

L = ln L

: the log-likelihood, the sum of the log densities

### properties: one simulation, step 1 of 3  
*[L9 · slide 35]*

step 1, centred on the truth. to see how   behaves across samples, draw   Bernoulli observations (1 or 0) with a fixed =p^ true  , compute histogram of   for

(  = number of ones), repeat. the

n n/T T = 20, 200, 2000

p^

T

:

p

p^

=p^

n T

,

the histograms centre on p

T = 20

T = 200

T = 2000

p̂ = n/T

p̂ = n/T

p̂ = n/T

p //  : the true probability, fixed by the design ·  : sample size · seed 60231 ·   is unbiased here; an MLE can be biased, as SSR

: sum of squared residuals)

p^

T

=σ^2

SSR/T

is (

### properties: one simulation, step 2 of 3  
*[L9 · slide 36]*

step 2, the bell appears. the centre is right; what shape do the histograms take? the same histograms with a normal curve overlaid, centred on  . in words: the scaled error looks like a bell with variance

p(1 − p)

(   −T p^

p)

:

p

(   −T p^

p)

d

N (0, p(1 − p))

T = 20

T = 200

T = 2000

p̂ = n/T

p̂ = n/T

p̂ = n/T

d

//

: converges in distribution (the histogram approaches the curve) ·

N (0, v)

: a normal with mean 0 and variance   · the normal curve fits

v

better as   grows

T

### properties: one simulation, step 3 of 3  
*[L9 · slide 37]*

step 3, the width comes from the curvature. how wide is the bell? the spread of   is the inverse square root of the total information

L ( : curvature of   per observation):

T A A

p^

sd(  ) =p^

p(1 − p) T

=

1 , T A

A =

1 p(1 − p)

T = 20

± 0.102

T = 200

± 0.032

T = 2000

± 0.010

p̂ = n/T

p̂ = n/T

p̂ = n/T

// sd: standard deviation · a sharper peak gives a narrower histogram · marked widths: simulated · formula values: A.2

### properties: consistency, close to the truth  
*[L9 · slide 38]*

the histograms tightened around   as   grew; that is the first property, stated in general.

p

T

Property (consistency).  the estimate   converges to the true θ as   grows, if the model is identified, correctly specified

T

θ^

and regular.

identified: different parameters give different densities

correctly specified: the true density is in the family

regular: the average log-likelihood settles near its population version and is smooth enough for the usual expansions

consistent does not mean unbiased, and “large  ” does not say how large

T

// the conditions are on the slide because the property fails without them · part 5 relaxes the second condition

### properties: normality, a bell around the truth  
*[L9 · slide 39]*

θ^ consistency says where   lands; the bell in step 2 says how it scatters, which is what a standard error needs.

Property (asymptotic normality).  under the same conditions, and if the truth is not on the edge of the parameter space:

θ^ ∼

a N (θ,  I  )T

−1

the covariance is the inverse of the information: a sharper peak, a smaller variance

tests (part 4) use   (chi-square) distributions; the  -ratios in software come from this normal

t

χ2

on the edge (a true probability of 0 or 1, a true variance of 0) the bell is not the answer

//  : approximately, in large samples ·  : the total information, the expected curvature of   · interior condition: A.2 (probability at 0

L

a ∼

I  T t or 1), A.7 (Gaussian edge of the Student- )

### properties: efficiency, the smallest variance  
*[L9 · slide 40]*

the bell has a width; could a cleverer estimator have a narrower one? under a correct model, no.

Property (efficiency).  under a correct, regular model, no regular estimator has a smaller asymptotic variance than the MLE. it attains the Cramér–Rao bound, the lowest variance any regular estimator can have: −1 I  T

~ θ Var( )  ⪰

the bound is for estimators in a stated class, under regularity

the price of efficiency: a precisely specified density

if the density is wrong, the MLE need not be efficient, as part 5 shows ~ θ

⪰

//  : any regular (asymptotically unbiased) estimator ·  : the difference is positive semidefinite · named for Cramér and Rao

### properties: invariance, estimate whichever is easier  
*[L9 · slide 41]*

the first three properties are about quality; this one is about convenience: we may reparametrise the problem and convert the estimate afterwards.

θ^ . for the standard deviation, with

g( )θ^ Property (invariance).  if   is the MLE of  , then σ = eς MLE of : e  ς^

g(θ)

=σ^

θ

is the

ς = ln σ estimate positivity is automatic

over the whole real line, convert after:

the same for a covariance matrix through its Cholesky factor

standard errors do not convert so simply: delta method (A.5)

//  : the log of   · the logarithm of the likelihood keeps the peak in place; transforming the parameter transforms the estimate

σ

ς

### properties: information, two measures of one curve  
*[L9 · slide 42]*

the standard error used the curvature  . a second reading of s  t the same peak uses the scores  , the slope of each observation’s log density, one parameter:

A

H A = −  , T

B =

1 T

T

∑ t=1

2 s t

A

: the curvature at the peak ( : second derivative of  )

H

L

B

: the variance of the score; with several parameters, outer

products formed before summing: the OPG (outer product of gradients)

when the density is right, they are equal in expectation: E[A] = E[B]

(for bitcoin, equal at  : A.2)

p^

standard error:

A /T−1

or

B /T−1

### one curve: four readings, second fill  
*[L9 · slide 43]*

everything so far reads one curve,

L(θ) = ln f  (y)

θ

, data fixed:

question

where is the peak?

answer

our estimate

how sharp is the peak?

how precise the estimate is:

how far below the peak is a value we want to test?

what if the density is wrong?

se( ) =θ^

1/ T A( )θ^

(one

parameter)

whether to reject it

the peak can still be right, its sharpness can mislead

bitcoin rose in more than half the months: is the share of up months   different from one half? row 3 answers it.

p

//

A( )θ^

: curvature per observation at the peak ·  : sample size

T

part

1 and 2

### break  
*[L9 · unnumbered]*


## hypothesis testing

### hypothesis testing  
*[L9 · slide 44]*

tests: why test at all?

parts 1 to 3 gave an estimate and its standard error. a test asks a different question: is a value we care about still plausible?

an estimate is one number from one sample: bitcoin gives 0.5674 , another sample another number. the noise is the standard error,

0.0417

=p^

a test asks whether the gap between the estimate and the value we care about is larger than that noise

p = ), are USD/CAD tails Gaussian (later), is a capital asset

finance questions are such gaps: is bitcoin a coin flip ( 1/2 pricing model (CAPM) alpha zero (lecture 08)

one likelihood curve answers all of them

n (positive months)

T (months)

p̂ = n/T

standard error of p̂

from

2015-02

to

2026-10

//

=p^

n/T

: the share of up months · standard error: from the sharpness of the peak (part 3)

### tests: the plain question  
*[L9 · slide 45]*

the standard error told us how noisy   is. now the question itself: bitcoin rose in 80 of 141 months. is that more than a coin flip, or luck?

p^

1 H   :0 p = 2

against

H   :

1 A p =  2

p

is the probability that a month is up.

hypothesis, is the value we test: a fair coin. alternative

H  0

, the null H  A

is the

a test does two things: it measures how far the data sit from H  0

, then compares that distance with a cutoff

a distance above the cutoff is too large to blame on luck: we reject

. a distance below it leaves

standing

H  0

H  0

// the cutoff is set so that a true

H  0

is rejected only 5% of the time · “does not reject” is not “proves

H  0

”

### tests: three ways to measure the distance  
*[L9 · slide 46]*

the likelihood gives one curve in  , with its peak at  . there are three natural distances from that curve to build them in this order:

, and we

H  0

p^

p

LR, likelihood ratio: compare the best fit with and without the restriction. on the curve, how far it drops from the peak down to

(vertical)

p = 1/2

Wald (after Abraham Wald): how far   lies from standard errors (horizontal)

p^

1/2

, counted in

LM, Lagrange multiplier, also called the score test: how steep the curve still is at slope is zero, so a steep slope at the peak

(slope). at the peak the 1/2 is far from

means

p = 1/2

1/2

H  0

is true, all three are small. each is squared or

if doubled so that large values mean evidence against all three use the same cutoff

H  0

, and

// one curve, three readings: height, distance, slope · the cutoff comes from the   distribution, after the bitcoin numbers

χ2

### tests: LR, Wald and LM on one curve, step 1 of 4  
*[L9 · slide 47]*

the curve is what we have; first mark the two points that every test compares.

step 1, the curve and the two points. likelihood of bitcoin months. g(p) = p −   =2 equation =p~

(the value H   imposes),

H  0

p^

:

L(p) = ln L(p)

, the log-

writes the restriction as an

=

n/T  (the peak)

log-likelihood minus its maximum

p̃ = 0.5

p̂ = 0.567

p, the probability of a positive month

// amber:  , the restricted value · green:  , the unrestricted peak · with more parameters the others are re-estimated at

p^

p~

~ θ

### tests: LR, Wald and LM on one curve, step 2 of 4  
*[L9 · slide 48]*

first distance: if 1/2 well at

as at the peak.

H  0

were true, the data should fit about as

step 2, LR: the drop. twice the vertical distance between the two points. a big drop means the restriction costs a lot of fit, so

looks wrong:

H  0

LR = 2[L(  ) −p^

L(  )]p~

log-likelihood minus its maximum

LR = 2 × drop

p̃ = 0.5

p̂ = 0.567

p, the probability of a positive month

// red: the drop

L(  ) −p^

L(  )p~

· LR needs both fits: the peak and the restricted value

### tests: LR, Wald and LM on one curve, step 3 of 4  
*[L9 · slide 49]*

second distance: skip the heights and measure along the horizontal axis.

step 3, Wald: the horizontal distance. the gap p^ over the variance of   (a sharp peak: small variance, so the same gap counts more):

−p^

p~ , squared,

W =

p~ 2 p^ (   −  ) Var p^ (  )

,

Var p^

(  ) =

1 T A(  )p^

log-likelihood minus its maximum

distance to p̂, in SE units

p̃ = 0.5

p̂ = 0.567

p, the probability of a positive month

// amber: the distance

∣

−p^

∣p~

A

·  : curvature of   per observation (part 3) · needs only the peak

L

### tests: LR, Wald and LM on one curve, step 4 of 4  
*[L9 · slide 50]*

third distance: stand at instead of the height.

1/2

and look at the slope there

, the slope of step 4, LM: the slope at the restriction. the curve at  , squared and divided by the total information I  T

, the typical size of that slope:

p~

G(  )p~

LM =

G(  )p~ 2 T p~ I  (  )

log-likelihood minus its maximum

restricted score

p̃ = 0.5

p̂ = 0.567

p, the probability of a positive month

// green: the tangent at  , slope

p~

G(  )p~

, the restricted score · LM needs only the restricted fit

### tests: LR, unrestricted minus restricted  
*[L9 · slide 51]*

the drop from step 2, as a statistic: why the 2?

the drop is what the restriction costs in log-likelihood: zero if

costs nothing, large if the data disagree with it

H  0

near the peak the curve is a parabola, so the drop is half a squared distance in standard errors. doubling gives the squared distance, the scale of χ2

Definition (likelihood ratio statistic). ~ L( )] θ

LR = 2[L( ) −θ^

χ (m) under H 0

d

2

θ^ : the peak with no restriction.  : the peak among values that satisfy

.  : the number of restrictions (bitcoin: 1)

H  0 m

~ θ

d

//

: converges in distribution ·

2

χ (m)

: the law of a sum of   squared standard normals

m

### hypothesis testing  
*[L9 · slide 52]*

tests: LR, what must hold.

the statistic is only meaningful if the two fits are comparable.

the models are nested: the restricted one is a special case of the unrestricted one

both are fitted on the same observations with the same constants in the density

LR ≥ 0

then optimiser, different samples or different constants

. a negative value means the wrong order, a failed

Johansen’s test (lecture 07) is an LR test; GRS (lecture 08) is a monotone transformation of one

//

LR

: the likelihood ratio statistic · Buse (1982): a short exposition, A.13

### tests: Wald, the distance from the restriction  
*[L9 · slide 53]*

LR needed both fits; Wald needs only the peak and counts how many standard errors it sits from

.

H  0

the gap is (bitcoin:

g( )θ^ −p^

1/2

, the restriction evaluated at the estimate

). squared, so gaps above and below both count

divided by the variance of the gap, so a noisy estimate needs a bigger gap to impress. large: many standard errors from H  0

Definition (Wald statistic).

θ^ W = g( ) (D V D ) g( ),

θ^ ′

′ −1

D =

∂g ∂θ′

θ^

V = A /T−1 : the covariance of  .   turns it into covariance of the gap. inverting is the division

θ^ D

DV D′

, the

one parameter:

D = 1

and

DV D =′

Var p^ (  )

, the formula of step 3

//  : the

V

K × K

covariance of   · with a robust   it is a robust Wald test · nonlinear  : A.5

V

g

θ^

### tests: LM, the slope at the restricted fit  
*[L9 · slide 54]*

Wald used the peak; LM uses only the restricted point and asks whether the curve still climbs there.

H  0

is true,   is near the peak, where the slope is about

if zero. a steep slope says the peak is far away

~ θ

squared, so climbing and falling both count, and divided by I  T the information  , the typical size of the slope. large: too steep to be chance

Definition (Lagrange multiplier statistic).

~ LM = G( ) I  ( ) G( ) θ

~ −1

~ ′ θ

T θ

G G( ) =θ^

: the gradient (vector of slopes) of the full model at  .

0

at the peak;

need not be zero

~ G( )θ

~ θ

only the restricted model is estimated: popular for diagnostics

~ G( )θ

//

: the

K × 1

gradient at   ·

~ θ

−1 I  T

: inverse total information, handles nuisance parameters · A.6

### tests: bitcoin, three numbers for one restriction  
*[L9 · slide 55]*

now the three statistics on the bitcoin question, each compared with the cutoff.

statistic

closed form

value

p-value, χ²(1)

LR

Wald

LM

2{L(p̂) − L(p̃)}

2.568

(p̂ − p̃)² / (p̂(1 − p̂)/T)

2.608

G(p̃)² / I_T(p̃)

H₀: p = 0.5 (bitcoin, one restriction). The 95% critical value is 3.841, so none rejects. Here LM ≤ LR ≤ W, which is not a general rule.

: if the cutoff is 3.841, the 95% point of a statistic would exceed it only 5% of the time

2 χ (1)

H  0

were true,

all three are below 3.841 and close to each other: this sample does not reject . 80 up months of 141 is compatible with a fair coin

p = 1/2

asymptotically equivalent under here a general rule

LM ≤ LR ≤ W

: not equal in this sample. , as in the linear Gaussian model: it is not

H  0

//

2 χ (1)

: one restriction · p-value: the chance of a statistic this large if

H  0

is true · window: the whole history

### tests: the same three for   restrictions  
*[L9 · slide 56]*

m

bitcoin had one restriction on one parameter. in general we test   restrictions at once, linear or not:

m

H   :0 g(θ) = 0

against

H   :A g(θ) = 0

θ^ : the unrestricted MLE (maximum likelihood estimator, the peak).  : the MLE that satisfies

g(θ) = 0

~ θ

LR, Wald and LM keep their meaning: height, distance, slope

all three have the same asymptotic distribution under χ (m)

, when the density is right: the cutoff now depends on

2

H  0

,

m

//  : an

g

m × 1

vector of functions of   · bitcoin:

θ

g(p) = p − 1/2 m = 1

,

· more general than the linear restrictions of the   test

F

### hypothesis testing  
*[L9 · slide 57]*

tests: degrees of freedom count independent restrictions.

the cutoff depends on  , so count carefully: independent restrictions, not equations.

m

m = rank(D),

D =

∂g ∂θ′

a made-up checkpoint,

θ = (θ  , θ  , θ  ) 3 1

2

′

:

g(θ) =

θ   − θ 2 1 2θ   − 2θ 2 θ  3

1

the second row repeats the first, so it adds no restriction

three equations, m = 2

neither the number of regressors nor the number of printed coefficients is m

//  : the

D

m × K

matrix of derivatives of   · rank: the number of rows that are not copies or combinations of others · no data on this slide

g

### tests: LR, a worked example with nested models  
*[L9 · slide 58]*

m

with   counted, here is an LR test with a cutoff that depends on  .

m

model R imposes likelihoods,

m = 2 L   =R −100

restrictions on model U. made-up log- and

L   =U −80

:

LR = 2 (L   −U L  ) =R

2 ( − 80 − (−100)) = 40

the data are not 40 times

LR/2

e

=

e20

times more likely under U than under R,

compare 40 with the 95% point of is far above it. reject

2 χ (2)

, in the table below: 40

quantity

χ²(1, 0.95)

χ²(2, 0.95)

value

3.841

5.991

½ χ²(1, 0.95)

1.921

//

L  U L  R ,

: maximised log-likelihoods of the unrestricted and restricted models ·

eLR/2

: the ratio of the two maximised likelihoods

### Student-t on FX: the fit, two densities, one sample  
*[L9 · slide 59]*

the same idea tests a density: is the Gaussian enough for daily foreign exchange (FX) changes, USD/CAD? the Student- adds  , the degrees of freedom (small  : fat tails):

ν

ν

t

=θ^N

μ^ σ^ (  , ) (Gaussian),

θ^t

=

μ^ σ^ ν^ (  ,

, ) (Student-t)

fit

μ

σ

Gaussian

0.0025

0.4085

ν

∞

Student-t

total log-likelihood

−7337.6

−5605.0

K

2

3

USD/CAD, T = 14014 daily changes in percent per day; σ is the standard deviation. K counts free parameters. Standard errors of the t fit (μ, σ, ν): 0.0025, 0.0161, 0.077.

is only a little above 2, so the tails are very fat: the

ν^ fitted variance exists, the fourth moment does not (A.3)

σ

both   are standard deviations, and they differ: the two likelihoods weight the observations differently

the Student-  total log-likelihood is far higher, for one more parameter

t

//  ,  : Gaussian and Student-  MLEs, same observations ·   fit found numerically

t

t

θ^N

θ^t

### Student-t on FX: the gain in fit over the Gaussian  
*[L9 · slide 60]*

same recipe as bitcoin: the Gaussian is the restricted model, the Student-  the unrestricted one, and LR is twice the gain in log-likelihood from the extra parameter:

t

LR = 2[L  (  ) −

t θ^t

L  (

N θ^N

)]

L(Student-t, unrestricted)

−5604.97

L(Gaussian, restricted: 1/ν = 0)

−7337.64

LR = 2{L(t) − L(Gaussian)}

3465.3

value

Same 14014 observations. The Gaussian is the edge case 1/ν = 0, so the usual χ²(1) table does not apply and no p-value is given.

//  ,

L  t L  N

: maximised log-likelihoods of the   and Gaussian fits, same observations · Gaussian:  ,  ; Student- :  ,  ,

t μ σ

μ σ

t

ν

### Student-t on FX: the null sits at the boundary  
*[L9 · slide 61]*

to read LR we need its reference law, and here the usual fails. write the Gaussian is its edge:

. the Student-  family has

0 < a < 1/2

a = 1/ν

t

and

2 χ (1)

H   :0 a = 0

against

H   :A a > 0

is not a point of the parameter space, and

ν = ∞ model: the null is on the edge

a < 0

is not a

so the interior argument behind the exact reference

2 χ (1)

does not apply: it is not

under an iid Gaussian null, with the other parameters interior, the limit is half a point mass at zero plus half a 2 χ (1)

(A.7)

FX changes are not iid, independent and identically distributed (part 6): we do not report a p-value as the answer

//  : the inverse of the degrees of freedom, so the Gaussian is

a

a = 0

· Self and Liang (1987) · the mixture and its conditions: A.7

### profile: re-maximise the other parameters at each    
*[L9 · slide 62]*

ν

LR compared two fits. to see how the fit changes across all  , fix  , re-fit the other parameters, and record the height:

ν

ν

L  (ν) =

p

max μ, σ

L(μ, σ, ν)

σ, percent per day

ridge: σ̂(ν)

peak

ν, degrees of freedom (log scale)

//

L  (ν) p

: the profile log-likelihood · the ridge:

(ν)σ^

, the best   at each   (  is re-maximised too) · log axis in

ν

μ

σ

ν

### profile: the height along the ridge, step 1 of 3  
*[L9 · slide 63]*

the ridge gave the best   at each  : read its height.

σ

ν

step 1, the profile curve. the height of the ridge at each  , relative to its top:

ν

L  (ν) −

p

L  ( ) ≤ p ν^

0

profile log-likelihood minus its maximum

Gaussian, ν → ∞: −1733, off the scale

ν, degrees of freedom (log scale)

//   and   are re-estimated at every   · log axis in   · the curve is the profile log-likelihood of

μ

σ

ν

ν

ν

### profile: the height along the ridge, step 2 of 3  
*[L9 · slide 64]*

with the curve drawn, find its top.

step 2, the peak. the top of the profile is the full MLE of  :

ν

=ν^

arg

max p

L  (ν)

ν

profile log-likelihood minus its maximum

ν̂ = 2.70

Gaussian, ν → ∞: −1733, off the scale

ν, degrees of freedom (log scale)

// green:  , the same value as in the joint fit · the profile peak is the joint maximum

ν^

### profile: the height along the ridge, step 3 of 3  
*[L9 · slide 65]*

how far below the top is still plausible? use the LR cutoff.

step 3, the interval. keep every ν

whose profile is within the 3.841

is

=

line of the peak. the 95% point of

χ 2 χ (1)

2 1, 0.95 :

2[L( ) −θ^

L  (ν)] ≤

p

χ

2 1, 0.95

profile log-likelihood minus its maximum

ν̂ = 2.70

2.55

2.85

− ½ χ²(1, 0.95)

Gaussian, ν → ∞: −1733, off the scale

ν, degrees of freedom (log scale)

ν̂

2.696

95% profile interval for ν

cutoff ½χ²(1, 0.95)

Gaussian is below the peak by

[2.552, 2.852]

1.921

1732.7

At each fixed ν, μ and σ are re-maximised. The interval keeps the ν values within the cutoff of the peak; it is approximate.

// amber: the line at

1 −  χ 2

2 1,0.95

· green: the   above it, an approximate 95% interval · the Gaussian is far below, off the scale

ν

### model choice: AIC and BIC penalise fit differently  
*[L9 · slide 66]*

to rank models and charge for extra parameters: AIC (Akaike information criterion) and BIC (Bayesian information criterion), a fit term plus a penalty per parameter:

AIC = −2 L( ) +θ^

2K,

BIC = −2 L( ) +θ^ K ln T

model

Gaussian

Student-t

K

2

3

total log-likelihood

AIC = −2L + 2K

BIC = −2L + K ln T

K is the number of free parameters. Smaller is better; neither criterion gives a p-value.

lower is preferred, within one comparison. BIC charges more per parameter than AIC when   is large: both criteria prefer the Student-  fit on these data, by a wide margin

T

t

K

counts every free parameter, scale and tail shape included

they need the same observations, units and conditioning, and they are not tests: no p-value

//

L( )θ^

: total maximised log-likelihood ·  ,  : free parameters, observations · Akaike (1974), Schwarz (1978), A.11

K T

### one curve: four readings, third fill  
*[L9 · slide 67]*

L(θ) = ln f  (y)

θ

against  , the data fixed: the curve we just drew

θ

question

where is the peak?

how sharp is the peak?

answer

our estimate

how precise the estimate is: the standard error

how far below the peak is a value we want to test?

whether to reject it: LR, Wald and LM

what if the density is wrong?

the peak can still be right, its sharpness can mislead

part

1 and 2

LR, likelihood ratio: a height. Wald: a scaled distance. LM, Lagrange multiplier: a scaled slope. all three

2 → χ (m)

// the same curve, three readings of a restricted value ·  : the number of independent restrictions · the limit needs a correct density and

m

an interior null

### quasi-MLE and robust inference  
*[L9 · unnumbered]*

>_ section

1.

quasi-MLE

5.

sandwich, step 3

2.

QMLE

6.

sandwich

3.

sandwich, step 1

7.

standard errors

4.

sandwich, step 2

8.

one curve

### quasi-MLE and robust inference  
*[L9 · slide 68]*

quasi-MLE: what if the density is a guess?

part 4 tested hypotheses with a curve built from a density we assumed. that density is a guess.

USD/CAD is not Gaussian (part 1: fat tails) and its changes are not independent (part 6: the variance moves slowly)

so what still works when the guess is wrong? the peak of the curve can still land on the mean and the variance

what breaks is the sharpness of the curve: it can report the wrong standard error

the fix is a different standard error, the sandwich, built from two pieces: the curvature   and the variance of the score

B

A

// this part: what the peak still estimates (QMLE), the sandwich standard error, four standard errors on USD/CAD, a check with a known truth

### QMLE: a working density can still target the right parameter  
*[L9 · slide 69]*

quasi-MLE and robust inference

we maximise the log-likelihood   of a working density   that θ^ may be wrong: the quasi-maximum likelihood estimator, QMLE. lands on the value that is best on average, called the pseudo- true value, defined by:

f  θ

L

θ^ →

θ =∗

arg

max θ

E[ℓ  (θ)] t

: log density of observation  ;   averages it under the

ℓ  (θ) t true distribution;   is the peak of that average

t E

θ∗

is the parameter we want only if the working score (the

θ∗ slope of  ) has mean zero at the true value

ℓ  t

θ∗ consistency and a bell around   need a unique peak, a law of large numbers and a central limit theorem for the score

//

E[ℓ  (θ)] t

: expected log density under the true distribution ·

θ =∗

θ

if the density is right · White (1982)

### QMLE: the Gaussian score for a mean and a variance  
*[L9 · slide 70]*

quasi-MLE and robust inference

the Gaussian is the working density for returns  . its slope with respect to   and to  , the scores:

σ2

μ

r  t

μ s   =t

r   − μ t σ2

,

σ2 s   = t

2

t

(r   − μ) − σ 2σ4

2

the first is the residual over the variance; the second is the squared residual minus the variance, over 2σ4

μ

rˉ

if   is the true mean and   the true variance, both have mean zero: they use only the first two moments, so the shape of the density does not matter

σ2

so   and   still target the mean and variance of iid returns (independent and identically distributed), tails aside

σ^2

this is narrow: nothing about the tails, nothing about a dynamic mean or variance equation

μ s  t //  ,

σ2 s t

σ2 : derivatives of the Gaussian   with respect to   and   ·  : the sample mean ·  : the average squared residual

σ^2

μ

rˉ

ℓ  t

### sandwich, step 1: the bread is the curvature  
*[L9 · slide 71]*

the peak is right, so the next question is the standard error. start from what we had in part 3: how sharp the peak is.

the curve bends down at the peak; how fast it bends is the second derivative   (the Hessian)

H

quasi-MLE and robust inference

per observation, and the smaller the standard error

A = −H/T

: the bigger  , the sharper the peak

A

if the density is right, the inverse of the sharpness

Var( ) =θ^

A /T−1

: the standard error is

H A = −  , T

Var θ^

( ) =

1 T

−1

A

(density right)

θ^ //  : the second derivative of   at   ·  : the number of observations ·

H

L

T

A−1

is the bread of the sandwich

### sandwich, step 2: the meat is the noise in the slope  
*[L9 · slide 72]*

quasi-MLE and robust inference

the sharpness   assumes the density is right. a second piece measures how much the slope really fluctuates.

A

at the peak the average slope is zero, but each observation pushes the slope up or down: its score s  t

B

is the average of the squared scores, the variance of the

score: large  , a noisy slope, a less precise estimate

B

if the density is right, equals the sharpness. if it is wrong, they can differ

in expectation: the noise

B = A

1 B = T

T

∑ t=1

′ s  s t t

//  : the score of observation  , the slope of   at   ·  : its transpose, so

ℓ  t

s  t

t

θ^

′ s  t

′ s  s t t

is a matrix ·   is the meat

B

### sandwich, step 3: bread, meat, bread  
*[L9 · slide 73]*

quasi-MLE and robust inference

A−1

bread again: the robust standard error.

B

(sharpness), meat   (noise in the slope), bread

Var θ^

( ) =

1 T

−1 A B A

−1

right density: sandwich collapses to

B = A

A /T−1

in expectation, so

−1

A BA =

−1 A−1

and the

the estimate   is unchanged: only the standard errors change (robust inference, not robust estimates)

θ^

they can be larger or smaller than the information-matrix ones

they do not repair endogeneity, omitted dynamics, a wrong mean or variance equation, or a failed optimiser

a gap between   and   is a warning, not proof of misspecification

B

A

// valid for iid or martingale-difference scores (no correlation over time) · information matrix: the curvature-based variance

A /T−1

### sandwich: White’s regression case  
*[L9 · slide 74]*

the sandwich in a case you know: a regression. OLS (ordinary least squares) with errors of unequal variance is the Gaussian QMLE of a regression, and the sandwich becomes White’s estimator:

quasi-MLE and robust inference

Var β^

(  ) =

′ (X X)

−1

T

2 u^t

(

∑ t=1

′ t

x  x  )

t

′ (X X)

−1

′ (X X)

−1

is the bread: inverse curvature of the regression

′ x  x t t

is the meat: squared residual times the regressors,

2 ∑t u^t the outer products of the scores up to a scale; big residuals count more

the estimator your software labels HC0 (heteroskedasticity- consistent) or robust

//  : the

X

T × K

matrix of regressors, row   is   ·  : the OLS residual of observation   · White (1980), White (1982)

t

t

′ x  t

u^t

### sandwich: HAC when scores are correlated  
*[L9 · slide 75]*

B

the meat   assumed one score does not move the next. if scores are correlated over time, add the cross terms: HAC, heteroskedasticity and autocorrelation consistent.

quasi-MLE and robust inference

Γ^0

: the variance of the score (the old  )

B

+Γ^h

Γ^ ′ h

add weighted down for far lags so the estimate stays positive

: how the score moves with the score   days earlier,

h

B^HAC

=

+Γ^0

b

1 −

(

∑ h=1

h b + 1

)

Γ^h

(

+

Γ^

′ h

),

Γ^h

=

1 T

T

∑ t=h+1

s  s t

′ t−h

b Bartlett weights, bandwidth   chosen by a stated rule and reported; clustering of volatility can correlate the scores

//  : the sample autocovariance of the scores at lag   ·  : the bandwidth, the number of lags used · kernels and the bandwidth rule: A.8

h

b

Γ^h

### standard errors: for the mean the information and sandwich agree  
*[L9 · slide 76]*

quasi-MLE and robust inference

the sandwich is a general recipe. for the simplest model, a Gaussian fit to iid data, it reduces to three short formulas:

Var μ^

(  ) =

σ^2 T

,

Varinf o σ^2

(

) =

2σ^4 T

,

Varsand σ^2

(

) =

σ^4

−m^ 4 T

: information and sandwich give the same number, by algebra,

μ^ whatever the tails

σ^2 : the information formula assumes the fourth moment is (true for a Gaussian); the sandwich uses the sample value

3σ^4

m^ 4

fat tails make Gaussian guess is bad

m^ 4

large, so the two disagree exactly when the

the OPG (outer product of gradients) variance equals them too, when the third moment is zero

B /T−1

for

μ^

//

=m^ 4

T

−1 ∑t

(r   − t

)rˉ 4

: the fourth central sample moment · Gaussian:

m   =4

3σ4

, so the two variance formulas coincide · A.14

### standard errors: FX, four estimators, step 1 of 2  
*[L9 · slide 77]*

quasi-MLE and robust inference

the four should agree for   and differ for   if tails are fat. all four on USD/CAD (foreign exchange, CAD per USD):

μ

σ2

information A /T ,

−1

OPG B /T ,

−1

sandwich A BA /T ,

−1

−1

HAC A

−1B^HAC

−1 A /T

μ: standard error, percent per day

σ²: standard error, squared percent per day

information

OPG

sandwich

HAC

// one Gaussian fit ·   in percent per day,   in percent² per day² · marker: one standard error

μ

σ2

### quasi-MLE and robust inference  
*[L9 · slide 78]*

standard errors: FX, four estimators, step 2 of 2.

the same figure as numbers: the standard error of   and of from each of the four covariance estimators.

μ^

σ^2

parameter (Gaussian fit)

estimate

information

μ, percent per day

σ², (percent per day)²

OPG

0.00345

0.00084

sandwich

0.00345

0.00474

HAC

0.00343

0.00847

Standard errors of one Gaussian fit on 14014 USD/CAD changes; formulas on the slide, HAC uses 11 lags. The fitted t has ν̂ = 2.70, so the fourth moment does not exist and the σ² columns have no theory behind them here.

μ

the   row: information, OPG and sandwich agree to the digits shown, HAC is a little different

σ2

the   row: largest about ten times the smallest; if the Gaussian were right, information, OPG and sandwich would agree

2.70

(table note): no fourth moment, so the sandwich and

=ν^ HAC numbers for   are not reliable standard errors

σ2

// HAC: 11 lags · a gap between estimators warns about the density or the dependence

### standard errors: coverage for the variance  
*[L9 · slide 79]*

quasi-MLE and robust inference

which estimator is right? a check with a known truth: iid unit-variance Student-  draws (fat tails, fourth moment exists), seed 60231, a design and not a claim about FX. how often does a 95% interval for   contain 1?

σ2

t  8

=c

1 R

R

∑ j=1

2 1{σ ∈

I^j

},

mcse

=

c

c (1 − )/R

coverage of the nominal 95% interval for σ²

sandwich

information

sample size T (log scale)

//  : share of intervals containing the truth, target 0.95 ·  : replications ·  : estimate

R

c

I^j

±1.96

se · A.16

### quasi-MLE and robust inference  
*[L9 · slide 80]*

QMLE: what survives a wrong density.

the sandwich fixed the interval. what else of the likelihood toolkit still works when the density is wrong?

survives

does not survive

the Gaussian estimates of the mean and the variance of iid returns

information-matrix standard errors, and OPG ones

Wald tests with sandwich errors

the plain LR (likelihood ratio) test, whose reference needs B = A

any statement about the tails

→θ^

∗ θ ,

Var θ^

( ) =

1 −1 A BA T

−1

//  : the pseudo-true value · the left column treats the mean and variance as the object of interest

θ∗

### one curve: four readings, fourth fill  
*[L9 · slide 81]*

quasi-MLE and robust inference

part 5 answered the last question. back to the one curve: L(θ) = ln f  (y)

against  , the data fixed.

θ

θ

question

where is the peak?

how sharp is the peak?

answer

our estimate

how precise the estimate is: the standard error

how far below the peak is a value we want to test?

whether to reject it: LR, Wald and LM

what if the density is wrong?

the peak can still be right, its sharpness can mislead: sandwich standard errors

A−1 T

when the density is right,

−1

A BA−1 T

when it is not

//  ,  : curvature and variance of the score · LM: Lagrange multiplier · next: how do we check the density, and the optimiser?

A B

part

1 and 2


## diagnostics and maximising

### diagnostics and maximising  
*[L9 · slide 82]*

diagnostics and maximising: why check.

we have an estimate and standard errors. both rest on two things we have not yet checked.

1.

is the density we assumed wrong? a wrong density gives wrong standard errors. we compare the data with the fitted density (QQ plot) and look for patterns the density says cannot exist (scores over time)

2.

did the computer really find the peak? a wrong peak gives wrong estimates. we check that the slope is zero there and that other starting points end at the same place

// QQ: quantile-quantile, the sorted data against what the fitted density predicts · score: the slope of one observation’s log-likelihood, defined on the next slide

### diagnostics: check the density, then the scores  
*[L9 · slide 83]*

first question: is the assumed density wrong? two checks, each looks at a different thing.

1.

2.

shape. subtract the fitted mean and divide by the fitted standard deviation. if the density is right, these standardised residuals   look like it: histogram, QQ plot (quantile-quantile: sorted data against the fitted density’s quantiles, a straight 45 degree line means a good fit), or a formal test

z^t

s  t

order. the score   is the slope of observation  ’s log- likelihood in one parameter. if the density is right, today’s score cannot be predicted from yesterday’s, so the scores have no serial correlation

t

=z^t

μ^ r   − t , σ^

Corr (s  , s

t

t−h

) =

0  for h ≥ 1

//  : the standardised residual ·  : the change on day   ·  : the score of observation   for one parameter ·  : the lag in days · the

h

t

t

s  t

z^t

r  t

scores sum to zero at the optimum by construction, so their average is not a check

### diagnostics: QQ plots under each fit  
*[L9 · slide 84]*

check 1, shape. each dot is one day: its sorted change against what the fitted density predicts for that rank. dots on the grey line mean a good fit; dots leaving it at the ends mean wrong tails.

change

largest

smallest

observed change, percent per day

Gaussian fit

Student-t fit

Gaussian quantile, percent per day

Student-t quantile, percent per day

percent per day

z, Gaussian fit

tail probability, Gaussian

z, t fit

tail probability, t

6.1e-21

9.9e-36

7.96

−10.61

5.0e-04

2.3e-04

z is the change in fitted standard deviations from the fitted mean. Tail probability is the chance of a change this extreme under the fit; one day in the sample is 1/T = 7.1e-05.

// horizontal axis: Gaussian

−1 Φ (p)

, Student-

t

ν^ ( − 2)/

−1 ν^ ν^ t

(p)

, quantile functions at rank level   · zoom: A.19

p

### diagnostics: the scores over time  
*[L9 · slide 85]*

t

check 2, order. the QQ plot looks at each day alone; does the ρ^h Student-  fit leave a pattern across days? the correlation of the variance score with itself   days earlier should sit inside the grey band that noise alone produces. here every lag is far outside it and the values barely decay: the variance moves slowly. numbers: A.18

h

=ρ^h

Corr

(s  , s t

t−h

),

h =

1, … , 20

autocorrelation of the variance score

grey band: ± 1.96/√T

lag, trading days

//  : the lag in days · grey band:

h

±1.96/

T

, the range of noise alone

### numerical MLE: convergence is not correctness  
*[L9 · slide 86]*

check 3. did the computer find the peak? maximum likelihood estimation (MLE) searches from a starting value, and a search can stop in the wrong place.

at the end the slope ) and the curvature a tolerance every direction (negative definite)

g tol

G( )θ^

should be almost zero (length below

H( )θ^

should bend down in

zero slope alone is not enough: a minimum or a saddle (up one way, down another) has it too. a success flag from software is no proof

several starting values that agree are evidence, not proof

search over  , to keep the delta method (rescale by the slope)

σ > 0

σ = eς

ς

; standard errors then need

cost grows with the number of parameters   (A.10)

K

//

−L

is minimised ·  : gradient, slopes of

G

−L

·  : Hessian, curvatures ·

H

∥⋅∥

: length · BFGS: A.9

### numerical MLE: two starts, step 1 of 2  
*[L9 · slide 87]*

we test this on a picture: one surface, two starting values.

step 1, the surface and two starts. contours join equal log- likelihood; the peak is the centre. the Student-  log- ,   fixed: likelihood over

(μ, ln σ)

ν

t

L(μ, ln σ ∣ ν) =

T

∑ t=1

ℓ  (μ, ln σ, ν)

t

scale: (ln σ − ln σ̂) in standard errors

location: (μ − μ̂) in standard errors

ν fixed at 2.70

//  : log density of observation   ·

ℓ  t

t

ln σ

ν : any real value allowed ·   fixed for the picture only

### diagnostics and maximising  
*[L9 · slide 88]*

numerical MLE: two starts, step 2 of 2.

now the optimiser climbs from each start.

step 2, what the optimiser did. BFGS (Broyden, Fletcher, Goldfarb, Shanno) steps uphill along the slope, bent by an approximate inverse curvature. the recorded iterates:

θ

=k+1

θ   −k

η   W   G(θ  ) k k k

scale: (ln σ − ln σ̂) in standard errors

location: (μ − μ̂) in standard errors

ν fixed at 2.70

start 1 converged, 4 iter. |grad| 9.1e−09

start 2 converged, 5 iter. |grad| 2.5e−10

//  ,  : iterate, step length ·  : slope of

θ  k

η  k

G

−L W  k ·

: approximate inverse curvature · same objective from every start (A.17)

### one curve: the day’s numbers  
*[L9 · slide 89]*

we checked the density and the optimiser. one curve, ln f  (y) θ

, answers every question of the lecture:

L(θ) =

question

where is the peak?

how sharp is it?

how far is a tested value?

LR

answer

the estimates  ,  ,  ,

μ^

p^

σ^

ν^

the standard error

the drop,   the distance, the slope

LM

W

what if the density is wrong?

four standard errors

is it wrong, is it the peak?

QQ, scores, several starts

statistic

closed form

value

p-value, χ²(1)

LR

Wald

LM

2{L(p̂) − L(p̃)}

2.568

(p̂ − p̃)² / (p̂(1 − p̂)/T)

2.608

G(p̃)² / I_T(p̃)

part

1, 2

H₀: p = 0.5 (bitcoin, one restriction). The 95% critical value is 3.841, so none rejects. Here LM ≤ LR ≤ W, which is not a general rule.

//

LR

likelihood ratio ·   Wald ·

W

LM

Lagrange multiplier · the four: information, OPG (outer product of gradients), sandwich, HAC

(heteroskedasticity and autocorrelation consistent)

### further reading  
*[L9 · slide 90]*

further reading: optional.

SciPy Lectures: mathematical optimization

Buse (1982), “The likelihood ratio, Wald, and Lagrange multiplier tests: an expository note”, The American Statistician 36(3a), 153–157, DOI

10.1080/00031305.1982.10482817

Hamilton (1994), Time Series Analysis, chapter 5 and section 14.4, hard going

Hurn, Martin, Phillips and Yu (HMPY) chapter 10, Magnus chapter 4, Ruppert and Matteson sections 5.9 to 5.16

White (1980) for robust regression standard errors; White (1982) for misspecified likelihoods; Bollerslev and Wooldridge (1992) for the dynamic case, which is lecture 10

full references with DOIs: the A.15 button below

and robust inference to GARCH.


## Appendix (technical details)

### A.1 Gaussian MLE for   and    
*[L9 · A.1]*

μ

σ2

for iid (independent and identically distributed) v = σ2 data, densities:

L . the log-likelihood   is the sum of the log

N (μ, σ )2

T L(μ, v) = −   ln(2πv) − 2

1 2v

T

∑ t=1

(r   − t

μ)2

∂L ∂μ

=

1 v

(r   −

∑ t t

μ) = 0  ⇒

=μ^

rˉ ,

∂L ∂v

=

T −   + 2v

1 2v2

(r   −

∑ t t

μ) =2

0  ⇒  =v^

SSR T

v = σ2 // −T /(2 )v^2

rˉ

·  : the sample mean · SSR: the sum of squared residuals , cross term zero, a maximum

(r   −∑t t

)rˉ 2

· the mean first, then   at

v

μ = rˉ

· second derivatives:

−T /v^

and

### A.2 Bernoulli: information and the edge  
*[L9 · A.2]*

A(  ) =p^

1 p^ p^ (1 −  )

,

p^ se(  ) =

p^ p^ (1 −  ) T

T

mean of p̂

sd of p̂ (simulated)

√(p(1 − p)/T)

True p = 0.3, 20000 replications per T, seed 60231.

p^ B = T

at  , case the two measures agree exactly at the peak

1/(1 −  )p^

1/   +p^

A

−1 ∑t

2 s   = t

equals  : in the Bernoulli

n = 0

n = T 0 if the slope is not zero there

, then

or

=p^

or  : the peak is on the edge and

1

there the bell approximation and the formula for use an exact interval

se(  )p^

fail:

//  : the score of observation  ,

s  t

t

y   ∈t

{0, 1}

B

·  : the average squared score ·  : number of successes ·  : curvature per observation · table:

A

n

simulated standard deviation of   beside standard error of the estimate

p^

p(1 − p)/T

·

s   =t

y  /p −t

(1 − y  )/(1 − t

p)

·

B = A

: the score has mean 0, variance

1/(p(1 − p))

· se: the

### A.3 Student-t moments  
*[L9 · A.3]*

for the variance-standardised density, τ

an ordinary   variable:

t  ν

r = μ + σ

(ν − 2)/ν

τ

with

moment

exists for

value

mean

variance

skewness

kurtosis

ν > 1

ν > 2

ν > 3

μ

σ2

0

ν > 4

3 + 6/(ν − 4)

τ

//  : an ordinary Student-  variable, variance Gaussian values as

ν → ∞

t  ν

ν/(ν − 2)

· kurtosis: the fourth standardised moment, 3 for the Gaussian · all tend to the

### A.4 the information matrix equality  
*[L9 · A.4]*

A

is the curvature and   the variance of the score. when the density is correct and regular, the score has mean zero and:

B

′ E[s  s  ] =t t

−E

2 ∂ ℓ t ∂θ ∂θ′

[

]

differentiate

∫ θ

f   dy =

1

once: the mean of the score is zero

differentiate again: the variance of the score is minus the mean second derivative

so

E[B] = E[A]

in the population, and

−1

A BA =

−1 A−1

the equality is a population statement: in a sample,   and differ by noise

A

B

ℓ  t

//  : log density of observation   · regularity lets derivative and integral swap under the model density · under a wrong density fail, so part 5 needs both

t

B = A

can

### A.5 Wald with nonlinear    
*[L9 · A.5]*

g

Wald (the test using the distance of   from the restriction, . the in standard errors) with a nonlinear restriction θ^ at  : delta method gives the covariance of

g(θ) = 0 D = ∂g/∂θ′

, with

g( )θ^

θ^

Var

θ^ (g( )) =

′ D V D ,

W =

θ^ g( ) (DV D ) g( )

θ^ ′

′ −1

for a scalar example, coordinate

g = σ −2

1

with

σ = eς D = 2e2  ς^ :

in the

ς

the same delta method converts standard errors back from a transformed parameter

the Wald statistic   changes with how the restriction is written; the likelihood ratio (LR) does not

W

V

//  : the covariance of   ·  : the number of restrictions ·  : the restriction function ·   has full row rank   · the Wald statistic changes with the parametrisation, the LR statistic does not

m

D

g

θ^ m

### A.6 LM in general  
*[L9 · A.6]*

LM (Lagrange multiplier, also called the score test) asks how steep the full log-likelihood still is at the fit   that obeys the restriction. there, the restricted problem has zero gradient along its free directions. the full-model gradient need not:

~ θ

~ LM = G( ) I  ( ) G( ) θ

~ −1

~ ′ θ

T θ

with a Lagrange multiplier test asks whether the multiplier is zero

on

λ  m

g(θ) = 0 G( ) =θ :

′ D λ m

, so the

~

the inverse of the full information matrix accounts for estimating the nuisance parameters

a robust score test adjusts the score for the nuisance parameters fitted under the null and scales it by the inverse of its own estimated covariance

//  : the slope of   ·  : the information, the curvature of

G

L

I  T

no auxiliary regression is needed

−L

·  : the derivative of   at   ·

D

g

~ θ

λ  m

: the Lagrange multiplier vector,

m × 1

·

### A.7 the boundary mixture  
*[L9 · A.7]*

the likelihood ratio (LR) for one one-sided parameter the edge, interior nuisance parameters, correct iid Gaussian null hypothesis:

a ≥ 0

at

d

LR

1 δ   +2 0

1 2

2 χ (1)

the efficient tail score points into the allowed region about half the time; the other half the maximum stays at LR = 0

a = 0

and

a positive statistic: half the usual one degree of freedom tail probability; a zero statistic: p-value one

check for this family: the derivative of the variance- standardised log density in   at z = (r − μ)/σ uncorrelated with the location and scale scores

a = 0 , with . under normality it has positive variance and is

6z +2

(z −4

is

3)/4

a

//  : a point mass at zero · Self and Liang (1987) · conditions: iid data, Gaussian null, interior  ,  ; FX changes are dependent, so only

μ σ

δ  0

an iid Gaussian null is calibrated

### A.8 HAC kernels and bandwidth  
*[L9 · A.8]*

HAC (heteroskedasticity and autocorrelation consistent) variance of the score: the Bartlett weights choice in a family:

1 − h/(b + 1)

are one

B^HAC

=

+Γ^0

b

∑ h=1

w  (

h Γ^h

+

)Γ^ ′ h

Bartlett: linear decline to zero, keeps semidefinite

B^HAC

positive

a larger   lowers bias and raises variance: a rule of thumb grows   slowly with

T

b

b

state the rule and report the   used. we do not pick the kernel by significance

b

//  : the sample covariance of the scores   days apart ·

: the HAC estimate of the variance of the score ·  : kernel weights ·  : the

w  h

h

b

B^HAC

Γ^h

bandwidth, the number of lags

### A.9 Newton and BFGS  
*[L9 · A.9]*

Newton and BFGS (Broyden, Fletcher, Goldfarb, Shanno) are two ways to choose the matrix iterate  :

in each uphill step. at the

W  k

θ  k

θ

=k+1

θ   −k

η   W   G(θ  ) k k k

method

W  k

cost per iteration

plain gradient step

identity

gradient only

Newton

BFGS

built up from gradient differences

gradient only

H(θ  )k

−1

gradient and Hessian

η  k

//  : the step length from a line search ·  : the slope of  ,  : its curvature · we minimise Nelder–Mead needs no gradient; Hurn et al. appendix D: three gradient methods

G

L H

−L

, so the update subtracts its gradient ·

### A.10 the curse of dimensionality  
*[L9 · A.10]*

the difficulty of estimation and optimisation rises with  , the number of parameters; each evaluation also sums over the T

observations:

K

per iteration: 1  evaluation of L, K  for G, K(K + 1)/2  for H

//  : the dimension of   · the count is a benchmark for finite differences · most algorithms avoid forming

K

θ

H

### A.11 AIC and BIC  
*[L9 · A.11]*

AIC (Akaike information criterion) and BIC (Bayesian information criterion) trade fit against the number of parameters; smaller is better:

AIC = −2 L( ) +θ^

2K,

BIC = −2 L( ) +θ^ K ln T

AIC adds   per parameter, BIC adds penalises more

2

ln T

: for

T ≥ 8

BIC

both can compare non-nested models; the LR test cannot

both use the total maximised log-likelihood, constants included, on identical observations and units

neither is a test, and neither gives the probability that a model is true

//  : free parameters ·  : observations ·

K

T

L( )θ^

: the maximised log-likelihood · Akaike (1974), Schwarz (1978) ·

ln 8 ≈ 2.08 > 2

### A.12 probit and logit  
*[L9 · A.12]*

probit and logit (models for a yes or no outcome  ) are estimated by maximum likelihood. the log-likelihood adds the log probability of the outcome that occurred:

y  t

L(β) =

T

∑ t=1

[

y   ln F (x  β) + t

′ t

(1 − y  ) ln (1 − t

′ F (x  β)) t

]

//  : the standard normal distribution function (probit) or the logistic (logit) ·

F

p   =t

′ F (x  β)t

,  : regressors · no closed form: numerical

x  t

### A.13 Johansen and GRS: likelihood ratios  
*[L9 · A.13]*

Johansen and GRS (Gibbons, Ross and Shanken) both rest on a likelihood ratio (LR) of nested Gaussian models, one inside the other:

LR = 2[L( ) −θ^

~ L( )]θ

Johansen cointegration test: the restricted model has cointegration rank at most  ; the null distribution is not and has its own critical values

r

χ2

GRS test of an asset pricing model: the restricted model sets all alphas (pricing errors) to zero; under Gaussian errors the exact calibration is an   distribution, and the   statistic is a monotone function of the LR

F

F

θ^

~ θ

//  ,  : unrestricted and restricted fits · same recipe for the statistic, different reference distribution

### A.14 the algebra of the standard errors  
*[L9 · A.14]*

iid Gaussian fit, score. at the maximum likelihood estimate (MLE) the Hessian is diagonal and

B ;  : curvature,  : variance of the

A = diag (1/ ,  1/(2 ))

. the scores:

v = σ2 A

v^2

v^

μ s   =t

r   − μ t v

,

v s   = t

2

t

(r   − μ) − v 2v2

B =

1/v^ v^3 /(2 )

m^ 3

(

(

v^3 m^ 3 /(2 ) v^2 − )/(4 )

v^4 )

m^ 4

the sandwich diagonal is off-diagonal part of   does not enter, because   is diagonal

v^ )/T for  : the A

μ^ for   and

−m^ 4

/Tv^

B

(

v^2

the information formula gives sandwich only if

=m^ 4

3v^2

2 /Tv^2

for  : equal to the

v^

the OPG entry for   equals

μ^

/Tv^

only if

=m^ 3

0

//

m^ 3

,

m^ 4

: the third and fourth central sample moments ·

=v^

σ^2

·  ,  : scores for   and   · OPG: outer product of gradients

μ

v

μ s  t

v s  t

### A.15 references  
*[L9 · A.15]*

Akaike (1974), IEEE Trans. Automatic Control 19(6), 716–723, DOI 10.1109/TAC.1974.1100705

Bollerslev and Wooldridge (1992), Econometric Reviews 11(2), 143–172, DOI 10.1080/07474939208800229

Buse (1982), The American Statistician 36(3a), 153–157, DOI 10.1080/00031305.1982.10482817

Cramér (1946), Mathematical Methods of Statistics, Princeton University Press; Rao (1945), Bulletin of the Calcutta Mathematical Society 37, 81–91

Fisher (1922), Phil. Trans. Roy. Soc. A 222, 309–368, DOI 10.1098/rsta.1922.0009

Schwarz (1978), Annals of Statistics 6(2), 461–464, DOI 10.1214/aos/1176344136

Self and Liang (1987), JASA 82(398), 605–610, DOI 10.1080/01621459.1987.10478472

White (1980), Econometrica 48(4), 817–838, DOI 10.2307/1912934

White (1982), Econometrica 50(1), 1–25, DOI 10.2307/1912526

### A.16 coverage numbers  
*[L9 · A.16]*

coverage: how often a nominal 95% interval contains the true value, over   simulated samples.

R

=c

1 R

R

∑ j=1

2 1{σ ∈

}I^j

T

interval

information

sandwich

information

sandwich

information

sandwich

information

sandwich

coverage

simulation error

mean estimated SE

sd of σ̂²

Student t data with 8 degrees of freedom, true σ² = 1, 2000 replications per T, seed 60231. Coverage is the share of 95% intervals that contain σ².

//  : replications ·  : the interval from replication   ·  : the estimated coverage of the nominal 95% interval · the table behind the

j

c

R

I^j

coverage figure · design, replications and seed: in the note

### A.17 optimiser runs  
*[L9 · A.17]*

every run of the optimiser (BFGS) stopped with the slope close to zero:

∥G( )∥ ≤θ^

g tol

in every run

run

status

iterations

objective (mean −L, scaled data)

gradient norm

total L

robust (median, MAD, nu0)

converged

sample mean and sd, nu = 30

converged

poor start: 5 sd, nu = 50

converged

robust start, tighter gtol

converged

fixed ν, start 1 (-5, 4) SE

converged

fixed ν, start 2 (4, -3) SE

converged

1.5e−08

−5604.9726

4.6e−08

−5604.9726

1.2e−09

−5604.9726

3.6e−11

−5604.9726

9.1e−09

2.5e−10

ν

BFGS on the mean negative log-likelihood in (μ, ln σ, ln(ν − 2)), data centred and scaled; gradient tolerance 1e-07, 1e-10 for the tighter run. Agreement across starts is evidence of a global maximum, not a proof. The ‘fixed ν’ rows are the two paths in the starts figure, with starts measured in standard errors.

G

//  : the gradient of the mean negative log-likelihood, in scaled coordinates · starts is evidence for a global maximum

g tol

: the gradient tolerance, in the note · agreement across

### A.18 score autocorrelations  
*[L9 · A.18]*

the autocorrelation of the score at every lag, with the references for comparison:

=ρ^h

Corr

(s  , s t

t−h

)

lag

ρ̂ of the variance score

lag

ρ̂ of the variance score

series

variance score under the t fit

squared standardised changes

the changes themselves

lag 1

lag 5

lag 10

lag 20

lags outside the band

20 of 20

20 of 20

5 of 20

ρ̂ is the autocorrelation in time order. Band half-width 1.96/√T = 0.0166, T = 14014; 20 of 20 score lags fall outside.

s  t

//  : the variance-parameter score in the Student-  fit ·  : its autocorrelation at lag   · band: standardised changes and the changes

ρ^h

h

t

±1.96/

T

· references: squared

### A.19 QQ plots zoomed  
*[L9 · A.19]*

QQ (quantile-quantile) plots as on the main slide, with the axes cut to the observed range:

Gaussian: Φ (p),

−1

Student-t:

−2ν^ ν^

t

−1 ν^

(p)

observed change, percent per day

Gaussian fit

zoom, 0 points off the axis

Student-t fit

zoom, 6 points off the axis

Gaussian quantile, percent per day

Student-t quantile, percent per day

change

largest

smallest

percent per day

z, Gaussian fit

tail probability, Gaussian

z, t fit

tail probability, t

6.1e-21

9.9e-36

7.96

−10.61

5.0e-04

2.3e-04

z is the change in fitted standard deviations from the fitted mean. Tail probability is the chance of a change this extreme under the fit;

one day in the sample is 1/T = 7.1e-05.

//  : probability level ·

p

Φ−1

,

t

−1 ν^

: the Gaussian and Student-  quantile functions · same fits and sample as the main slide, axes limited to

t

the observed range · points off the axes are counted in the figure

---

# Part 10: GARCH

### risk: one fixed line fails in turbulent months  
*[L10 · slide 2]*

for this position, the fixed return cutoff is minus value at risk (VaR). we expect returns below it on 2.5% of days.

the amber cutoff stays fixed

return (percent per day)

red hits cluster in turbulent months

can a moving cutoff track risk better?

22 hits in 500 days (expected 12.5)

flat 2.5% line −1.10

2008 trading day of the window, 2006-12-29 to 2008-12-19

// amber: the line  , 2.5% quantile of 2000 to 2022 · red: a hit,

c

I   =t

1{r   <t

c}

· USD/CAD, percent per day

### data: two series, frozen  
*[L10 · slide 4]*

the three questions use two daily return series, ln(P  /P  ) t−1 t US dollar) is foreign exchange (FX); a positive return means a stronger US dollar. the NASDAQ Composite is a US stock index.

, in percent per day. USD/CAD (Canadian dollars per

100 ×

r   =t

series

USD/CAD

source

first change

last change

T

unit

FRED DEXCAUS

1971-01-05

2026-11-13

14014

percent per day

NASDAQ Composite

FRED NASDAQCOM

1971-02-08

2026-11-19

14066

percent per day

use

clustering picture (all days)

clustering picture (all days)

estimation sample, tests, fits

holdout (backtest)

asymmetry and the GJR fit on NASDAQ

500-day zoom window

series

USD/CAD

NASDAQ

USD/CAD

USD/CAD

NASDAQ

USD/CAD

from

1971-01-05

1971-02-08

2000-01-03

2023-01-03

2000-01-03

2006-12-29

to

2026-11-13

2026-11-19

2022-12-30

2026-11-13

2026-11-19

2008-12-19

T

//  : the quote or index level on day   ·  : the return · FRED: the Federal Reserve Bank of St. Louis database · T: number of returns

t

r  t

P  t

### references  
*[L10 · slide 5]*

where to read more on GARCH models, the volatility models we fit to these two series:

Hurn, Martin, Phillips and Yu (2020), Financial Econometric Modeling (HMPY): chapter 13 (one asset) and chapter 14 (several assets)

Ruppert and Matteson (2015), Statistics and Data Analysis for Financial Engineering: chapter 14

Tsay (2010), Analysis of Financial Time Series, 3rd ed.: chapter 3 (one asset) and chapter 10 (several assets), the hardest of the three

Engle (1982), “Autoregressive conditional heteroscedasticity with estimates of the variance of United Kingdom inflation”, Econometrica 50(4), 987–1007

5.

Bollerslev (1986), “Generalized autoregressive conditional heteroskedasticity”, Journal of Econometrics 31(3), 307–327

### volatility clusters and testing  
*[L10 · unnumbered]*

>_ section

1.

clusters

2.

testing

3.

testing, step 1 of 2

4.

testing, step 2 of 2

### volatility clusters and testing  
*[L10 · slide 6]*

clusters: why look at the size of changes?

first question, is risk predictable? large daily changes come in runs, so we study their size.

volatility: the typical size of daily changes, in percent per day

volatility cluster: large moves tend to follow large moves, and small moves tend to follow small moves

recent moves help forecast the typical size of tomorrow’s move

only returns are observed, so volatility needs a model

### clusters: calm stretches and turbulent stretches  
*[L10 · slide 7]*

volatility clusters and testing

if large moves follow large moves, a plot of daily returns should show calm and turbulent stretches.

USD/CAD, percent per day

estimation sample, 2000 to 2022

NASDAQ Composite, percent per day

year

2010

2020

// top: USD/CAD, bottom: NASDAQ Composite, back later for asymmetry ·

r   =t

100 ln(P  /P  ) t−1 t

, percent per day · shaded: the estimation sample, 2000

to 2022

### clusters: the sign and the size  
*[L10 · slide 8]*

if big moves come in runs, today’s big move predicts later big moves; squaring a return measures its size.

volatility clusters and testing

the autocorrelation function k (ACF) at lag   is Corr(x  , x ) , the correlation x  t of a series   with its own value   days earlier.

ρ   =k

t−k

k

t

sign: no memory

size: strong memory

g r e y   b a n d :   ±

1 . 9 6 / √ T

=   ±   0 . 0 2 6 lags 1, 5, 10: −0.003, −0.036, −0.023

g r e y   b a n d :   ±

1 . 9 6 / √ T

=   ±   0 . 0 2 6 lags 1, 5, 10: 0.131, 0.142, 0.148

lag, trading days

lag, trading days

// left, sign: ACF of   · right, size: ACF of  , how large the change is · grey band: bars within noise · USD/CAD estimation sample, 2000

r  t

2 r  t

to 2022 · a small ACF of   is a weak linear link between days

r  t

### volatility clusters and testing  
*[L10 · slide 9]*

clusters: fat tails without clusters.

could fat tails alone, with no memory, produce this picture? a coin-flip example says no.

every day, flip a fair coin: heads, draw the return from a calm normal; tails, from a wild normal

the mixture has more mass far out than one normal with the same variance: fat tails

but each day is a fresh coin flip, so a wild day says nothing about tomorrow: no clusters

clusters need the variance itself to persist from day to day

1 0 0

1 0 − 1

1 0 − 2

1 0 − 3

1 0 − 4

1 0 − 5

1 0 − 6

density (log scale)

one normal,

same variance 1.25

wild, sd 1.5

mixture

calm,

sd 0.5

return (percent per day)

// calm: standard deviation 0.5 · wild: standard deviation 1.5 · the single normal has the mixture’s variance,

1 0.5 +2 ⋅2

1 1.5 =2 ⋅2

1.25

· log

vertical axis, so the gap in the tails is visible

### clusters: unconditional against conditional variance  
*[L10 · slide 10]*

volatility clusters and testing

the mixture’s variance is the same every day; clusters need a variance that depends on yesterday.

unconditional variance: the variance of the return   without conditioning on yesterday’s information

r  t

conditional variance  : today’s variance given yesterday’s closing information

h  t

r   −t surprise conditional heteroskedasticity

u   =t

μ

μ

, with   the mean. a changing   is

h  t

h =t Var(u t

F  ), t−1

h  t  conditional volatility

:

//

F t−1

: information at the close of day

t − 1

·  : percent squared ·

h  t

h  t

: percent per day

### testing: is the clustering more than luck?  
*[L10 · slide 11]*

volatility clusters and testing

is never observed, so test its footprint: if   moves,

h  t squared surprises depend on their past.

h  t

the question: do squared surprises   depend on their own past?

2 u  t

H  0

(the null): the first   autocorrelations of   are zero

m

2 u  t

two tests: McLeod and Li on the ACF bars, then Engle as a regression

//  : squared surprise, a noisy stand-in for   ·  : lags tested · ACF: autocorrelation function

h  t

m

2 u  t

### volatility clusters and testing  
*[L10 · slide 12]*

testing, step 1 of 2: McLeod and Li.

m first test: are the first   bars of the ACF of squares jointly zero?

step 1, McLeod and Li. the Ljung-Box test (a joint test that autocorrelations are zero) on the squares. it adds the squared bars, so large means some bar is far from zero:

Q = n(n + 2)

m

∑ k=1

2 ρ^k n − k

autocorrelation of squared returns

first 10 lags used jointly: Q = 1757.4

95% cutoff χ²(10) = 18.31

lag, trading days

ρ^k

//  : autocorrelation of the squares at lag   ·  : returns ·  : lags · under point · on the chart   is far above it: reject

Q

k

n

m

H  0

(no dependence)   follows

Q

2

χ (m)

, the cutoff is its 95%

### testing, step 2 of 2: Engle  
*[L10 · slide 13]*

step 1 rejected; Engle asks the same question with a regression of the squares on their own   lags.

m

volatility clusters and testing

2 u^t

step 2, Engle. regress   on a constant and its   lags, with rˉ =u^t . test : all slopes zero, with the Lagrange multiplier statistic

LM = nR2

r   −t

H  0

m

:

2 = δ   + δ u^t 0

2 1u^t−1 + ⋯ + δ

2 mu^t−m

+ e t

û² (percent squared)

R² = 0.136, n = 5758

LM = n R² = 785.9

95% cutoff χ²(10) = 18.31

fit

fitted value of û² from the regression on its own lags

mean

//  : sample mean ·  : error ·  : usable rows ·  : share explained · under

n

rˉ

e  t

R2

H  0 LM ,

is approximately

2

χ (m)

in large samples

### testing: what the rejection says  
*[L10 · slide 14]*

both steps done:   (step 1) and 95% cutoff   of so both reject.

Q 2 χ (m)

c

. both sit far above it,

LM

(step 2) each face the Q > c

and

LM > c

volatility clusters and testing

,

the squares of USD/CAD returns depend on their own past: the variance is not constant over time

the same test on the returns themselves has a statistic below the cutoff, so no clear linear dependence at the 5% level

a rejection says that variance moves. it does not say which model describes the move, and it says nothing about the direction of returns. next: an equation for the move

test

McLeod-Li (Ljung-Box on squares)

Engle LM = n R²

statistic

1757.4

785.9

lags m

degrees of freedom

95% cutoff

// on the returns themselves, Ljung-Box with 10 lags: Q = 17.4, against the cutoff 18.31 (p-value 0.066)

p-value

< 0.001

< 0.001

decision

reject: squares are dependent

reject: ARCH effect present


## ARCH and GARCH(1,1)

### models: from “variance moves” to an equation  
*[L10 · slide 15]*

part 1 found that squared surprises depend on their own past. if the size of tomorrow’s change is predictable from the size of recent ones, we can write that predictability as an equation, and every later part of the lecture uses it.

1.

split each return into an average and a surprise

2.

make the size of the surprise depend on the recent past: first with a few lags (ARCH), then with one lag of the variance itself (GARCH)

3.

run the equation by hand on three days, then read what its three numbers mean

// ARCH: autoregressive conditional heteroskedasticity · GARCH: generalised ARCH, adds a lag of the variance

### models: a mean equation and a variance equation  
*[L10 · slide 16]*

step 1 of the plan: each return is an average plus a surprise, whose variance   moves.

h  t

mean equation: the return is an average   plus a surprise

μ

u  t

size of the surprise: normal draw each day

u   =t

h  t

z t

, with   a fresh standard

z  t

variance equation: how   is built from the past, on the next slides

h  t

r   =t

μ + u , t

u   = t

h  t

z  , t

t Var(u   ∣t F  ) h   = t−1

//  : return, percent per day ·  : conditional variance, percent squared ·

h  t

r  t

F t−1

: information at the close of day

t − 1

### ARCH: today’s variance from recent surprises  
*[L10 · slide 17]*

the mean equation is set. now the variance equation: a big surprise yesterday should mean a larger variance today.

start from a base level  : the variance on a day that follows calm days

ω

add a weight   times each of the last   squared surprises: a recent big shock lifts today’s variance

α  i

p

the base is positive and the weights are at least zero, so the variance is positive

Definition (ARCH( )).  the variance equation of order  :

p

p

h =t

ω + α  u

2 1 t−1

+

α  u

2 ⋯ + α  u

+

2 p t−p

2 t−2

,

ω >

0,  α   ≥i

0

//  : number of lags of the squared surprise ·  : base level, percent squared ·  : weight on the surprise   days ago · Engle (1982)

αi

ω

p

i

### ARCH and GARCH(1,1)  
*[L10 · slide 18]*

ARCH: when is the variance known?

the variance equation uses only past surprises, so we can say exactly when   becomes known.

h  t

h(t) is computed before day t opens, never measured

known at the close of day t−1

new on day t

u ( t − 1 )   =   r ( t − 1 )   −   μ

z(t) arrives, mean 0, variance 1

h e n c e   h ( t )   =

ω

α +

u ( t − 1 ) ²

u ( t )   =

√  ( ) h t

·   z ( t )

close of day t−1

open of day t

close of day t

at the close of day variance equation gives   before day   opens. only   is new

we hold the past surprises, so the h  t

z  t

t

t − 1

h  t is computed from the model and the past. it is never measured: change the numbers  ,   and the line changes

ω α  i

// a return is observed, a variance is computed:

h   =t

ω +

p ∑i=1

stochastic volatility, is in A.6

2 α  u i t−i

uses only days before   · a model where   has its own new shock each day,

h  t

t

### ARCH: slow fading needs many lags  
*[L10 · slide 19]*

ARCH uses the last   squared surprises and nothing older, so how long the memory is decides  .

p

p

the ACF of squared returns (size panel) stays outside the grey band over all the lags shown: the memory of volatility is long

p

an ARCH( ) needs a large   to match it, and so many weights to estimate, each kept at or above zero

p

idea of the fix: let yesterday’s variance carry the older history. it already contains the surprises before yesterday

// the ACF of squares is on the slide “clusters: the sign and the size”

α  i

### GARCH(1,1): add yesterday’s variance  
*[L10 · slide 20]*

the fix as an equation: generalised ARCH (GARCH) adds yesterday’s variance to yesterday’s squared surprise.

Definition (GARCH(1,1)).  the variance equation:

h =t

ω + α u

2 +t−1

β h

,

t−1

ω >

0,  α ≥ 0,  β ≥ 0

ω

: the base level, percent squared

α u

2 t−1

β h

t−1

: the reaction to yesterday’s squared surprise

: the memory of yesterday’s variance

iterating (

β < 1

):

h   =t

ω 1 − β

+

α

∑j≥1

β

j−1

u

2 t−j

//  : reaction ·  : memory ·  : conditional variance · iterating gives an ARCH with fading weights

h  t

α

β

### GARCH( ,  ): the general form and its conditions  
*[L10 · slide 21]*

p

q

GARCH(1,1) is the case with one lag of each kind. the general form and the conditions on the numbers:

Definition (GARCH( ,  )).    lags of the squared surprise and lags of the variance:

p

q

p

q

h =t

ω +

p

∑ i=1

2 α  u   + t−i

i

q

∑ j=1

β  h j

t−j

GARCH(1,1) is

p = q = 1

. ARCH( ) is the case

p

q = 0

positive variance:

ω > 0

and all

α  , β   ≥ j

i

0

keep

h   >t

0

finite long-run variance:

α   +∑i i

β   <∑j j

1

. the meaning of this

sum comes on the next slides

//   counts shock lags and   counts variance lags, as in the Python package arch · conditions in detail: A.5

p

q

### example: three days by hand, day 1  
*[L10 · slide 22]*

take the simplest case, GARCH(1,1), and run the recursion by β = 0.85 hand. made-up numbers, not estimates: starting at

ω = 0.05 α = 0.1 ,

and

h   =0

2 u   =0

,

step 1, day 1. each bar is one day’s variance: grey the base, red the reaction, navy the memory:

h  1 = ω + αu   + βh 0 = 0.05 + 0.1 × 0.2 + 0.85 × 0.1

2 0

= 0.05 + 0.02 + 0.085 = 0.155

conditional variance h(t) (percent squared)

h(1) = 0.155

β   h ( t − 1 )   = 0 . 8 5   ×   0 . 1   =   0 . 0 8 5

α   u ( t − 1 ) ²   =   0 . 1   ×   0 . 2   =   0 . 0 2 ω   =   0 . 0 5

day t

//  : variance, percent squared · grey   · red

ω

h  t

αu

2 t−1

· navy

βh

t−1

·  : the squared surprise before day 1

2 u  0

### example: three days by hand, day 2  
*[L10 · slide 23]*

0.155 day 1 gave squared surprise as the reaction.

h   =1

. day 2 uses it as the memory and a new

step 2, day 2. with larger surprise than before, so the red part grows:

, a

0.3

2 u   =1

h  2 = 0.05 + 0.1 × 0.3 + 0.85 × 0.155

= 0.05 + 0.03 + 0.13175

= 0.21175

conditional variance h(t) (percent squared)

h(2) = 0.21175

β   h ( t − 1 )   = 0 . 8 5   ×   0 . 1 5 5   =   0 . 1 3 1 7 5

α   u ( t − 1 ) ²   =   0 . 1   ×   0 . 3   =   0 . 0 3 ω   =   0 . 0 5

day t

// same axes, one bar added ·

2 u   =1

0.3

: the squared surprise of day 1 · the memory term is 85% of yesterday’s bar

h(1) = 0.155

### example: three days by hand, day 3  
*[L10 · slide 24]*

day 3 repeats the step, and this time the surprise is small.

,

0.15

h   =2

2 u   =2 : a calmer day

step 3, day 3. with 0.21175 below than the model expected. it pulls   down relative to what it would have been, although is still above  :

h  3

h  2

h  3

h  3 = 0.05 + 0.1 × 0.15 + 0.85 × 0.21175

= 0.05 + 0.015 + 0.1799875 = 0.2449875

conditional variance h(t) (percent squared)

h(3) = 0.2449875

β   h ( t − 1 )   = 0 . 8 5   ×   0 . 2 1 1 7 5   =   0 . 1 7 9 9 8 7 5

α   u ( t − 1 ) ²   =   0 . 1   ×   0 . 1 5   =   0 . 0 1 5 ω   =   0 . 0 5

day t

//

2 u   =2

0.15 < h  2

: calmer than expected ·

h   >3

h  2

because the starting level was low: the next slide shows why

h(1) = 0.155h(2) = 0.21175

### example: where does the variance settle?  
*[L10 · slide 25]*

why did   exceed  ? run the same recursion to day 60 and watch where it settles.

h  3

h  2

h   =0

0.1 step 4, days 4 to 60. sits far below the level the variance settles at, 1 on day 20 lifts it, then it falls back:

, so it climbs. a big surprise

0.05/0.05 =

long-run level

half-life

= ω/(1 − α − β) = ln 0.5/ ln(α + β) = 13.5 days

conditional variance h(t) (percent squared)

u² = 10 on day 20

long-run 1.00

half-life 13.5 days: the gap to the long-run level halves

day t

// green dashed: long-run level · half-life: days for the gap to halve · the day 20 shock is a design choice

### ARCH and GARCH(1,1)  
*[L10 · slide 26]*

GARCH: the impact of one surprise.

the day 20 shock lifted the bars; how much does one variance surprise move tomorrow’s variance?

the surprise zero on average

2 u   −t

h  t

: today’s squared shock minus its forecast,

rearranging the variance equation separates the expected part and the surprise:

h

=t+1

ω + (α + β) h   +t α (u   −t

2

h  )t

impact: a surprise of size 1 raises tomorrow’s variance by α

the first two terms: tomorrow’s expected variance before the surprise

//

2 u   −t

h  t

: variance surprise ·  : impact ·

α

α + β

: persistence

### GARCH: persistence and the long-run level  
*[L10 · slide 27]*

α

impact   sets the first move; persistence first two terms, sets how long it lasts.

α + β

, from the

persistence variance shrinks by the factor

α + β

α + β

each day

: after a surprise, the expected extra

long-run variance returns to. it is a finite number only if

ω/(1 − α − β)

=σˉ2

α + β < 1

: the level the variance

half-life to halve. persistence 0.95 gives 13.5 days

ln 0.5/ ln(α + β)

: days for the gap to the long-run level

gap after k days = (α + β) ×k−1

gap tomorrow,

=σˉ2

ω 1 − α − β

// persistence close to 1: slow return to the level · persistence at or above 1: no finite long-run variance · values in the example: β = 0.1 + 0.85 = 0.95

, design numbers

and

=σˉ2

1

α +

### GARCH: impact against persistence  
*[L10 · slide 28]*

to see the two numbers apart, hold persistence at 0.95 and change only the split between   and  .

α

β

c o n d i t i o n a l   v o l a t i l i t y

√  ( ) h t

( p e r c e n t   p e r   d a y )

α s a m e

β +

=   0 . 9 5 ,   s a m e   s h o c k s ;   d a s h e d :   l o n g - r u n   v o l a t i l i t y   1 . 0 0

α α

=   0 . 3 0 , β =   0 . 0 5 , β

=   0 . 6 5 =   0 . 9 0

day t

// same shocks, same

α + β = 0.95

, same long-run volatility 1 · jagged:

α = 0.30

,

β = 0.65

· smooth:

α = 0.05

,

β = 0.90

· design numbers · volatility

in percent per day

### the volatility line: two guesses, one recursion  
*[L10 · slide 29]*

now on real data: one object returns through the lecture, the volatility line

on 500 USD/CAD days.

h  t

the recursion runs over the ω α β returns with  ,  ,   typed in by hand: two guesses, A and B. the lines nearly coincide in the calm months and part in the turbulent months at the end. nothing in the recursion says which is better

v o l a t i l i t y

√  ( ) h t

a n d   a b s o l u t e   r e t u r n   ( p e r c e n t   p e r   d a y )

α A :

β 0 . 0 5 ,

0 . 9 0

α B :

β 0 . 1 5 ,

0 . 8 0

two guesses, two lines: who picks the numbers? the likelihood, after the break. first, what GARCH(1,1) cannot do.

0 2007

2008

trading day of the window, 2006-12-29 to 2008-12-19

//

h  t

: volatility, percent per day · grey stems: absolute return

∣r  ∣t

· amber: guesses, not estimates, values on the chart · window: the 500

days of the 2000 to 2022 sample with the widest calm-to-turbulent swing


## variations

### variations: what GARCH(1,1) cannot do  
*[L10 · slide 30]*

before estimating, what GARCH(1,1) cannot do: it has four habits, assumptions the data can contradict:

one level: with

α + β < 1

, every forecast returns to

σˉ2

constant mean:

r =t

μ + u  t

has no place for

h  t

symmetry: only

u

2 t−1

enters, never the sign of

u

t−1

thin conditional tails: given the past, today’s shock is Gaussian with variance h  t

each habit has a standard fix: change one line of the model.

//

u

t−1

: yesterday’s shock ·  : conditional variance ·  : long-run variance

h  t

σˉ2

### variations: IGARCH, shocks that never fade  
*[L10 · slide 31]*

the first habit, one level: integrated GARCH (IGARCH) sets α + β = 1

, so a variance shock never fades.

h =t

ω + α u

2 +t−1

β h

t−1

,

α +

β = 1

with a positive intercept, no finite long-run variance

ω/(1 − α − β)

has a zero denominator:

from today’s close, each extra day of forecast horizon adds to forecast variance

ω

EWMA (exponentially weighted moving average): a flat forecast

ω = 0 α = 1 − β

,

,

### variations: persistent is not integrated  
*[L10 · slide 32]*

IGARCH is the single value one look like?

α + β = 1

. what do values just below

forecast volatility (percent per day)

same wild start, three values of α + β

: 0.90, 0.99, 1

0.90 and 0.99 bend back to their level: fast, then slowly

at exactly 1 it never comes back

persistent but stationary is not integrated: a shock at 0.99 lasts long, and is still forgotten

α + β = 1.00

never fades

α + β = 0.99

α + β = 0.90

: persistence · half-life of the gap to the long-run level:

ln 0.5/ ln(α + β)

days · volatility in percent per day · design values,

//

α + β

no fit

days ahead

### variations: GARCH-M, risk inside the mean  
*[L10 · slide 33]*

the second habit, constant mean: GARCH-M (GARCH in mean) puts today’s variance into the mean equation:

r   =t

μ + λ g(h  ) +t

u  , t

u   = t

h  t

z t

common choices for

g(h  )t

:

h  t

,   or

h  t

ln h  t

h  t

t is known before day   opens: only   is new

z  t

λ = 0

: the expected return moves with the volatility line

the variance equation for   stays unchanged

h  t

//  : the coefficient on risk ·  : a function of   chosen by the modeller ·  : iid, mean 0, variance 1

λ

g

h  t

z  t

### variations: do falls and rises differ?  
*[L10 · slide 34]*

symmetry, the third habit to relax. sort days into ten groups 2 r  t ; each bar is the mean of today’s  : by yesterday’s return

t−1

r

NASDAQ: mean of r(t)² (percent²)

USD/CAD: mean of r(t)² (percent²)

decile of r(t−1), 1 = biggest fall

decile of r(t−1), 1 = biggest fall

NASDAQ: both ends are high, the fall end (decile 1) is higher

USD/CAD: both ends are high, the rise end (decile 10) is higher

// bar: USD/CAD is a stronger US dollar, so neither direction is bad news by itself

over the   days in a decile of

t−1

n

r

1 ∑ t 2 r n

, percent squared · red: after a fall, navy: after a rise · no model is fitted · a rise of

### variations  
*[L10 · slide 35]*

variations: GJR, a fall adds a term.

the deciles show falls and rises can differ, so GJR adds a term for falls to GARCH(1,1):

h =t

ω + α u

2 +t−1

γ u

2 t−1

1{u

t−1

<

0} + β h

t−1

after a rise ( 2 α u adds t−1

u

≥t−1

0

), the indicator is 0: the shock

after a fall (

u

<t−1

0

), the indicator is 1: it adds

(α + γ) u

2 t−1

γ > 0

: falls add extra variance.

γ = 0

is plain GARCH(1,1)

γ < 0

is allowed: rises then raise volatility more than falls

//

1{A}

: 1 if   holds, else 0 · GJR adds

A

α + γ ≥ 0

to the usual GARCH positivity conditions

### variations: the news impact curve  
*[L10 · slide 36]*

γ > 0

with today’s variance against yesterday’s shock, all else fixed:

the GJR term adds weight to falls. to see it, plot

GARCH (navy): a symmetric bowl

GJR (red): the same for rises, steeper for falls

for a fall and a rise of the same size

, the GJR gap is

x > 0

γx2

today's variance h(t) (percent squared)

bad news

good news

γ G J R ,

=   0 . 1 0

GARCH

yesterday's surprise u(t−1) (percent)

//   as a function of

h  t

u

t−1

, with

h

t−1

held at the long-run level · design values, not a fit · formulas: A.8

### variations: EGARCH, the log of the variance  
*[L10 · slide 37]*

a second fix for symmetry: exponential GARCH (EGARCH) models ln h  t

with the standardised shock

=t−1

t−1

t−1

:

h

u

/

z

ln h   =t

ω + α ∣z

∣ +t−1

g z

+t−1

β ln h

t−1

h   =t

exp(⋅)

stays positive for any signs of  ,  ,  ,

ω α g

β

for equal-sized shocks, falls;

to rises

g > 0

g < 0

favours larger responses to

g = 0

is symmetric: past shocks multiply on the variance scale

//

z

t−1

: standardised shock, mean 0 and variance 1 ·  : asymmetry in the log form · centring of  : A.9

∣z∣

g

### variations: Gaussian or Student-  shocks  
*[L10 · slide 38]*

t

the fourth habit, thin tails, is about the shock  . with   Gaussian; lecture 9’s Student-  goes in the same place:

z  t

t

u   =t

h  t

z t

z  t

z   ∼t N (0, 1) or z   ∼t

t   scaled to variance 1 ν

for a finite variance: small

ν > 2 is fat tails, large is Gaussian

variance 1, so   stays the conditional variance

h  t

on the log axis the Gaussian falls far faster than either t

density (log scale)

Gaussian t , ν ν t ,

=   5   ( d e s i g n ) =   9 . 0 5   ( f i t t e d )

1 0 2

1 0 0

1 0 − 2

1 0 − 4

1 0 − 6

1 0 − 8

//  : degrees of freedom ·

ν

ν = 5

is a design value, the other   uses the USD/CAD estimate · the likelihood changes, the recursion does not

t

return in standard deviations

### variations  
*[L10 · slide 39]*

variations: one change per habit.

all four habits are now relaxed; each fix changes one line of the GARCH(1,1) model:

the habit

the fix

what changes

shocks always fade

IGARCH, EWMA

risk is not in the mean

GARCH-M

α + β = 1

a term

λ g(h  )t

falls count like rises

GJR, EGARCH

the sign of the shock

thin tails

t Student-  shocks

the density of

z

the break question: two guessed parameter sets gave two volatility lines. who picks the numbers?

// GJR: Glosten, Jagannathan and Runkle · EGARCH: exponential GARCH · GARCH-M: GARCH in mean · EWMA: exponentially weighted moving average

### break  
*[L10 · unnumbered]*

two guesses, two lines: who picks the numbers?


## estimating

### estimating: who picks the numbers?  
*[L10 · slide 40]*

the data pick the numbers: maximum likelihood keeps the volatility line that best explains the observed returns.

1.

choose parameters

θ = (μ, ω, α, β)

and compute each day’s variance

2.

a large return is unlikely on a day where the line is low

3.

keep the parameters that maximise the log-likelihood

L(θ)

each day has its own variance  , so each day has its own bell curve.

h  t

### estimating  
*[L10 · slide 41]*

estimating: one return, two bells.

to see point 2, take a calm day (narrow bell) and a wild day (wide bell) with the same return.

bell height at the return: how plausible it is that day

wide bell: low everywhere, charged by ln h  t

narrow bell: misses a large return, charged by u  /h t

2 t

here the return is small, so the narrow bell is higher

density

calm: h = 0.11 height 0.883

wild: h = 3.50 height 0.211

return (percent per day)

//  : return minus its mean, percent per day ·  : that day’s variance, percent squared · heights are labelled on the figure

h  t

u  t

### likelihood, step 1 of 3: the shocks  
*[L10 · slide 42]*

the same two bells, now as three steps: shocks, one bell per day, sum of logs. first, the shocks.

step 1, shocks. given  , each day’s shock is the return minus the mean:

μ

density

u   =t

r   −t

μ

θ

with   fixed,   is a number for every day

u  t

the next step puts a bell on each of them

calm: h = 0.11 height 0.883

wild: h = 3.50 height 0.211

return (percent per day)

//  : return in percent per day ·  : the constant mean, one of the four numbers in   ·  : the shock, also in percent per day

θ

u  t

r  t

μ

### likelihood, step 2 of 3: one bell per day  
*[L10 · slide 43]*

the shocks are known. step 2 builds the bell of each day; its width comes from the recursion of part 2.

step 2, the bell. the recursion gives h  t ; given the past, today’s shock is a bell with variance  :

h  t

h  t

f (r   ∣ past)

t

= ω + α u 1 h  t

2 t−1 ϕ(u / t

=

+ β h

t−1

h  t )

is the standard bell, read at

ϕ z   =t

u  / t

h  t

the factor comes from

1/

h  t

is where

−   ln h t

1 2

density

calm: h = 0.11 height 0.883

wild: h = 3.50 height 0.211

return (percent per day)

//

f (r   ∣t past)

t : density of day   given days up to

t − 1

·  : standard normal density · the first day’s start value comes two slides later

ϕ

### likelihood, step 3 of 3: multiply, then logs  
*[L10 · slide 44]*

every day now has its bell; step 3 adds the logs of the bell heights at the returns.

step 3, the sum. multiply the heights, take logs so products become sums. with Gaussian shocks:

= −  ( ln 2π + ln h   + u /h  ) t

t

2 t

ℓ  t L(θ)

=

1 2 T ℓ  ∑t=1 t

charges a wide bell,

ln h  t narrow bell that misses the return

2 u  /h t t

a

is one number per candidate  :

θ

L(θ) the curve to climb

density

calm: h = 0.11 height 0.883

wild: h = 3.50 height 0.211

return (percent per day)

//  : log density of day   given the past ·  : the number of days with an   · for other densities

ℓ  t

h  t

T

t

ℓ =t

ln f  (z  ) −

z

t

1 2

ln h t

### estimating: the first day and the constraints  
*[L10 · slide 45]*

to climb parameters that keep every   positive.

the recursion needs a first variance and

h  t

L(θ)

first day: start   at a weighted average of early squared shocks (the backcast)

h  0

positive variance: variance:

α + β < 1

ω > 0 α ≥ 0 ,

,

β ≥ 0

. finite long-run

from an initial guess, the optimiser searches for higher log- likelihood within the constraints

### estimating: Student-  shocks change only    
*[L10 · slide 46]*

ℓ  t

t

the three likelihood steps (shocks, one bell per day, sum of u  t logs) with a Student-  bell in step 2. nothing else moves: and   come from the same recursion.

h  t

t

ℓ   =t

ln f  (z  ) −

ν

t

ln h  , t

1 2

z   = t

u  t , h  t

θ =

(μ, ω, α, β, ν)

is the Student-  density scaled to variance 1:   joins the

f  ν parameters and is estimated together with the rest

ν

t

ν

ℓ  t large  : nearly the Gaussian  . small  : a big   costs less, so the fit stops treating every large day as an emergency

z  t

ν

a big return can now be read as a fat tail instead of a high h  t

//  : scaled Student-  density,

t

fν

ν > 2

·

ln f  ν

written out and the scaling used by arch: A.11

t

### estimating: QMLE, Gaussian likelihood with non- Gaussian shocks  
*[L10 · slide 47]*

if the shock density is unknown, quasi-maximum likelihood estimation (QMLE) keeps the Gaussian likelihood anyway.

maximise the Gaussian log-likelihood L(θ)

right mean and variance equations: consistent estimates of μ, ω, α, β

curvature alone gives misleading standard errors

use robust sandwich standard errors for inference

### estimating: robust standard errors on GARCH  
*[L10 · slide 48]*

the sandwich replaces the curvature standard error

A /T−1

by

−1

A BA /T

−1

, parameter by parameter:

Gaussian GARCH(1,1), USD/CAD estimation sample

ω

α

β

classic 0.0004

robust 0.0005

classic 0.0040

robust 0.0050

classic 0.0045

robust 0.0055

standard error relative to the classic one (classic = 1)

the robust error is larger than the classic one for each of α

and  : the curvature understates the uncertainty here

β

ω,

// Gaussian GARCH(1,1), USD/CAD, 2000 to 2022 · the estimates are identical under both, only the standard errors change

### estimating: likelihood ratio, Gaussian or    
*[L10 · slide 49]*

t

standard errors done; next, the shock density. the   adds one parameter, so its   is at least as high. is the likelihood ratio (LR) large?

L

t

LR = 2 [L  (  ) −

t θ^t

L  (

N θ^N

)]

ℒ(Student-t),   free

ν

value

−4034.21

ℒ(Gaussian), the boundary 1/  = 0

ν

−4101.25

LR = 2 (ℒ(t) − ℒ(Gaussian))

fitted

ν

134.1

9.05

θ^N

θ^t

//  ,  : the Gaussian and Student-  estimates · the family, so no

cutoff · A.12

2 χ (1)

t

L  N L  t

,  : maximised log-likelihoods, same days ·

η = 1/ν

: zero for the Gaussian, the edge of

### one line: the numbers chosen by the likelihood  
*[L10 · slide 50]*

the likelihood’s numbers, back on the 500-day window: the fitted line, with the two guesses of part 2 faint behind:

the three lines move together and differ most in the burst at the end of the window

v o l a t i l i t y

√  ( ) h t

a n d   a b s o l u t e   r e t u r n   ( p e r c e n t   p e r   d a y )

fitted α   0 . 0 4 2 β   0 . 9 5 2

0 2007

2008

trading day of the window, 2006-12-29 to 2008-12-19

h^t

// volatility itself · amber: the guesses

: fitted volatility, Gaussian GARCH(1,1) on USD/CAD, percent per day · grey stems:

∣r  ∣t

, a noisy measure of volatility, never the


## forecasting

### forecasting  
*[L10 · slide 51]*

forecasting: why look ahead.

the fitted line stops at the last observed day; from that close, the model forecasts variance at several horizons.

what is tomorrow’s forecast variance?

T

: last observed day.

carry the variance forecast forward using only information available today

h T +k∣T T + k

: forecast variance for day T , made at day   close.

where does the forecast settle as the horizon grows?

: tomorrow.

k = 1 trading month.

k = 20

: about a

//

h

T +k∣T

=

E[ u

2 T +k

∣

F   ]T

, in percent squared ·  : return surprise ·

u

F  T

: information at day   close

T

### forecasting  
*[L10 · slide 52]*

forecasting: tomorrow, no guessing.

the first question, tomorrow: the recursion of part 2 run one more day, with nothing left to guess.

One day ahead.

h

T +1∣T

=

ω + α u   +T

2

β h  T

u  T

is today’s shock, known at the close:

u   =T

r   −T

μ^

h  T

is today’s variance, already computed by the recursion

so tomorrow’s variance is a number we compute, exactly as the volatility line computed every earlier day

the unknown is the return itself: tomorrow’s close

z

T +1

is not known until

//  ,  ,  : the GARCH(1,1) parameters, here the estimates ·  : the estimated mean ·

ω α β

μ^

variance 1

z

T +1

: tomorrow’s standardised shock, mean 0 and

### forecasting: k days ahead  
*[L10 · slide 53]*

one day ahead is done; for day so we use its expected size.

T + 2

the shock

u

T +1

is unknown,

1. u

=T +1

h

z T +1 T +1

and   has variance 1, so

u

2 T +1

is expected to

equal the forecast

T +1∣T

z h

2.

put that in the recursion:

h

T +2∣T

=

ω + (α + β) h

T +1∣T

3.

repeat for every further day: each day multiplies the distance to the long-run level by

α + β

k

days ahead.

h

T +k∣T

=

+σˉ2

(α + β)

k−1

(h

T +1∣T

−

σˉ2

),

σˉ2

=

ω 1 − α − β

### forecasting: what the formula says  
*[L10 · slide 54]*

the formula has one moving part, the factor cases show what it does.

(α + β)k−1

. three

α + β < 1 . the gap between tomorrow’s forecast and the long- run variance   shrinks every extra day, so every forecast σˉ2 ends at  , from above or from below. the closer the slower

α + β

σˉ2

is to 1,

α + β = 1 no finite  . the forecast adds   every day: (k − 1) ω

(IGARCH, the integrated GARCH of part 3): there is ω +

T +k∣T

T +1∣T

σˉ2

=

h

h

α + β = 1 flat at tomorrow’s value

and

ω = 0

(the EWMA of part 3): the forecast stays

//

=σˉ2

ω/(1 − α − β)

·

h

T +k∣T

: forecast of the variance   days ahead ·  : the GARCH intercept

ω

k

### forecasting: from a calm day, step 1 of 3  
*[L10 · slide 55]*

f o r e c a s t   v o l a t i l i t y

h T  k T √  (  +  |  )

( p e r c e n t   p e r   d a y )

T +1∣T

α + β

below 1,

step 1, a calm start. the formula, with h as its one starting needs number. start from the calmest day of the 500-day window and run the formula for 250 days. the start is below the long-run level, so the forecast climbs towards it:

calm start

2007-02-01

h

σˉ2 T +k∣T = + (α + β) × (h

T +1∣T

σˉ2 − )

k−1

days ahead

start (close of)

date

1-day-ahead volatility

20-day-ahead volatility

60-day-ahead volatility

250-day-ahead volatility

calm

wild

2007-02-01

2008-11-25

// vertical axis: forecast volatility

h

T +k∣T

, percent per day · horizontal axis:  , days ahead · the formula gives the variance, the chart

k

shows its square root · no uncertainty bands are drawn: this is one forecast of the conditional variance, not a range of outcomes · table: the volatility forecast at 1, 20, 60 and 250 days

### forecasting: from a wild day, step 2 of 3  
*[L10 · slide 56]*

f o r e c a s t   v o l a t i l i t y

h T  k T √  (  +  |  )

( p e r c e n t   p e r   d a y )

step 2, a wild start. the same formula from the wildest day of the window. only the starting α + β gap changes; the factor the level   are the same. this start is above the level, so the forecast falls, and after 250 days it is still above it:

σˉ2

and

gap after k − 1 extra days = (α + β)k−1

× (h

T +1∣T

σˉ2 − )

days ahead

wild start 2008-11-25

calm start

2007-02-01

// vertical axis: forecast volatility

h

T +k∣T

, percent per day · horizontal axis:  , days ahead · a start above   gives a gap above it that

k

σˉ2

shrinks; a start below gives the reverse · the paths approach the level slowly because

α + β

is close to 1

### forecasting: the long-run level, step 3 of 3  
*[L10 · slide 57]*

σˉ2

step 3, where it ends and how fast. the green line is the long-run volatility half-life is the number of days for the gap to fall to half of its starting size; it is long here, which is why the wild path is slow to come down:

. the

half-life =

ln 0.5 ln(α + β)

days

f o r e c a s t   v o l a t i l i t y

h T  k T √  (  +  |  )

( p e r c e n t   p e r   d a y )

long-run volatility 0.55

half-life 120 days

wild start 2008-11-25

calm start

2007-02-01

days ahead

start (close of)

date

1-day-ahead volatility

20-day-ahead volatility

60-day-ahead volatility

250-day-ahead volatility

calm

wild

// green:

2007-02-01

2008-11-25

σˉ2

, the long-run volatility · bracket: the half-life ·  : natural logarithm · Gaussian GARCH(1,1) fit on USD/CAD, 2000 to 2022

ln

### forecasting: from one day to a horizon  
*[L10 · slide 58]*

the paths give a variance for each day ahead; risk questions often concern a month or a year.

k

a  -day return is   plus the sum of   daily shocks. the shocks are uncorrelated, so the variance of the sum is the sum of the daily variances:

kμ

k

Var (r

+T +1 ⋯ + r

T +k F  ) =T

∣

k

∑ j=1

h

T +j∣T

k its square root is the  -day volatility. it is one-day one only if   stays the same every day

h

k

times the

252 h

is a day’s volatility quoted at an annual rate: 252 h

trading days a year, the same   every day

the next 20-day return variance, percent squared: 2.42 from the calm start, 63.61 from the wild start · long-run volatility 0.546 percent per day, 8.7 percent annualised

//

F  T

: information at the close of day   ·

T

r

T +j

: the return on day

T + j

, percent · 252: the usual count of trading days in a year

### the volatility line (3): carried past the last day  
*[L10 · slide 59]*

the volatility line again, now with the daily forecasts that feed the horizon sum drawn past its last day:

solid: the fitted window. dashed: the forecasts

over the

h^t

hT +k∣T

after its last day

the window ends in a wild stretch, so the dashed line starts above the long-run level and bends down slowly towards the green line. it would flatten at

because

α + β < 1

σˉ2

next: how do we know the line is any good?

v o l a t i l i t y

√  ( ) h t

a n d   a b s o l u t e   r e t u r n   ( p e r c e n t   p e r   d a y )

forecast

long-run volatility 0.55

0 2007

trading day of the window, 2006-12-29 to 2008-12-19

2008

// grey stems: absolute returns window’s last day · green:

σˉ2

∣r  ∣t

, percent per day · navy: the fitted conditional volatility

h^t

· dashed: the forecast beyond the

### diagnostics and VaR backtests  
*[L10 · unnumbered]*

>_ section

1.

diagnostics

2.

backtest

3.

Kupiec

4.

Christoffersen

5.

the volatility line (4)

### diagnostics: how do we check a volatility model?  
*[L10 · slide 60]*

diagnostics and VaR backtests

is the line any good? volatility is never observed, so we check three observable implications of the model.

1.

standardised shocks  . divide demeaned returns by forecast volatility. check squared shocks for clustering (ACF) and standardised shocks for tail fit (QQ)

z  t

2.

variance forecasts. compare each forecast with the squared demeaned return, a noisy measure of that day’s variance

3.

the risk line. count VaR threshold crossings and check whether they cluster

//  : the shock, mean 0, variance 1 · ACF: autocorrelation function · QQ: quantile-quantile · VaR: value at risk

z  t

### diagnostics and VaR backtests  
*[L10 · slide 61]*

diagnostics: standardised residuals.

check 1 starts here: remove the volatility from each return and look at what is left.

Standardised residual. μ^ r   − t h^t

=z^t

numerator: the shock estimated mean

=u^t

r   −t

μ^

, the return minus its

denominator: the forecast volatility for that day, computed before the return was read

the model says iid (independent and identically distributed), mean 0, variance 1

, so   is the model’s estimate of  :

u   =t

h  t

z t

z^t

z  t

two questions: is the clustering gone (squares of  )? is the shape of the assumed density right (tails of  )?

z^t

z^t

//  ,  : estimated mean and conditional variance · same estimation sample as the fit

μ^

h^t

### diagnostics and VaR backtests  
*[L10 · slide 62]*

diagnostics: did the clustering go?

question 1, the squares. part 1 found that the squared returns are correlated across days. if the model captured that, the squared standardised residuals should not be.

before: every bar is far outside the grey band. after: the navy bars sit in and around the band

2 z^t

Ljung-Box (the McLeod-Li test of part 1) on  : the statistic is below the cutoff for both fits, so the test does not reject. it finds no dependence left in the squares

autocorrelation of r², before

autocorrelation of z², after

g r e y   b a n d :   ±

1 . 9 6 / √ T

=   ±   0 . 0 2 6

g r e y   b a n d :   ±

1 . 9 6 / √ T

=   ±   0 . 0 2 6

lag, trading days

lag, trading days

series

squared returns û²

squared standardised residuals, Gaussian fit

squared standardised residuals, Student-t fit

// grey bars: ACF of   (before) · navy bars: ACF of   (after) · band:

2 z^t

2 r  t

Ljung-Box Q, 10 lags (95% cutoff 18.31)

p-value

1757.4

< 0.001

±1.96/

T

, the range noise alone gives

### diagnostics: are the tails right?  
*[L10 · slide 63]*

question 2, the shape. the QQ plot sorts   and compares each with the quantile the assumed density predicts for that rank.

z^t

diagnostics and VaR backtests

dots on the grey 45 degree line: the density fits that part of the distribution

dots leaving the line at the ends: wrong tails

the Gaussian panel: the dots peel away from the line at both ends, so the residuals have heavier tails than the bell

t

the   panel: the dots stay much closer to the line

standardised residual quantile

standardised residual quantile

Gaussian quantile

ν f i t t e d   t   q u a n t i l e ,

=   9 . 0 5

//

=z^t

u^t

/

h^t

· left: against the Gaussian · right: against the fitted Student- , scaled to variance 1 as in lecture 9 · same axis limits in

t

both panels · horizontal axis: quantile of the assumed density · vertical axis: quantile of

z^t

### diagnostics: squared returns against the forecast  
*[L10 · slide 64]*

diagnostics and VaR backtests

check 2: compare the forecast variance with the squared return, the nearest thing to an observed variance.

2 =u^t

δ   +0

+1 h^t δ

e  , t

H   : 0

δ   =0

0  and  δ   =1

1

h^t

if   is the expected squared shock, regressing   on it should give intercept 0 and slope 1 (Mincer-Zarnowitz)

2 u^t

warning:   is one noisy draw around  , so   is low even for the true

h  t

2 u^t h  t

R2

the table: intercept near 0, slope near 1, a Wald test that R2 does not reject and a small  . neither fit is contradicted

fit

intercept

slope

R²

Wald (intercept 0, slope 1)

p-value

Gaussian

0.0017 (0.0427)

0.999 (0.164)

0.132

Student-t

0.0052 (0.0416)

0.983 (0.160)

//

=u^t

r   −t

μ^

δ  0

δ  1

·  ,  : intercept, slope ·  : error ·  : share of   explained by   · in brackets: robust standard errors · A.14

e  t

R2

2 u^t

h^t

### diagnostics and VaR backtests  
*[L10 · slide 65]*

backtest: two questions, then the line.

check 3, the risk line, out of sample: with the parameters fixed, forecast each holdout day’s loss threshold.

VaR (value at risk): a loss threshold with exceedance probability p = 2.5%

position: long USD/CAD, so a fall in   is a loss

r  t

hit:

r   <t

ct

, where

c   =t

+μ^

h^t

q p

a right line makes hits independent coin flips with probability p

two checks: does the hit rate match  ? do hits cluster?

p

item

value

estimation sample

2000-01-03 to 2022-12-30 (5768 returns)

holdout

forecasts T

tail probability p

expected hits p T

Gaussian quantile

fitted t quantile (unit variance)

flat line (estimation-sample quantile)

2023-01-03 to 2026-11-13

−1.099 percent per day

//  : tail probability ·  : the  -quantile of the shock   (A.17) · loss VaR:

p

p

z

q  p

−c  t

t

### backtest: a flat line, step 1 of 3  
*[L10 · slide 66]*

diagnostics and VaR backtests

step 1, one number for every day. the simplest line ignores clustering: the 2.5% quantile of the estimation-sample returns, drawn flat over the holdout. it is crossed fewer times than the 2.5% target implies (table):

c

I  t

= the p-quantile of =  the estimation returns = 1{ r   < c } t

return and VaR line (percent per day)

6 hits in 968 days, expected 24.2

flat line −1.10

trading day of the holdout, 2023-01-03 to 2026-11-13

line

flat line

Gaussian GARCH

Student-t GARCH

hits

hit rate

LR_uc

p-value

decision at 5%

< 0.001

reject (too few hits)

do not reject

do not reject

// amber: the flat line · red: hits · vertical axis: return, percent per day ·  : 1 on a hit and 0 otherwise ·

I  t

1{⋅}

: 1 if the statement

holds ·

LR  uc

: the Kupiec statistic for the hit count, cutoff 3.841

### backtest: the GARCH line, step 2 of 3  
*[L10 · slide 67]*

diagnostics and VaR backtests

step 2, a line that moves. the fitted volatility times the quantile gives a threshold that drops when the volatility is high and rises when it is low:

c  t I  t

h^t

μ^ q =   + p = 1{ r   < c   } t

t

return and VaR line (percent per day)

19 hits in 968 days, expected 24.2

trading day of the holdout, 2023-01-03 to 2026-11-13

line

flat line

Gaussian GARCH

Student-t GARCH

hits

hit rate

LR_uc

p-value

decision at 5%

< 0.001

reject (too few hits)

do not reject

do not reject

// navy: the Gaussian GARCH line · red: its hits · faint amber: the flat line’s hits · each   is computed from the data up to

h^t

t − 1

· the

GARCH line is crossed about as often as the target implies, the flat line much less often (table) ·

LR  uc

: the Kupiec statistic for the

hit count

### backtest: counting the hits, step 3 of 3  
*[L10 · slide 68]*

diagnostics and VaR backtests

step 3, the hits as a strip. each line’s hits laid out in time, with the counts at the right. with   holdout days and tail probability   the expected number of hits is

T p

T

:

p

x

expected hits

I  ∑t t

= = T p

return and VaR line (percent per day)

19 hits in 968 days, expected 24.2

trading day of the holdout, 2023-01-03 to 2026-11-13

flat: 6 GARCH: 19

line

flat line

Gaussian GARCH

Student-t GARCH

hits

hit rate

LR_uc

p-value

decision at 5%

< 0.001

reject (too few hits)

do not reject

do not reject

//  : number of hits ·  : number of holdout days · each strip is one line’s hit series on the same dates · the flat line’s hit count is far

T

x

below

T p

, the GARCH line’s count is close to it ·

LR  uc

: the Kupiec statistic for the hit count

### Kupiec: how many hits, step 1 of 2  
*[L10 · slide 69]*

diagnostics and VaR backtests

p

LRuc

step 1, the question and the curve. the Kupiec statistic of the coverage table asks: is the hit rate equal to  ? treat the hit series as   coin flips q with unknown hit probability  . the likelihood has a peak at the =π^ observed rate the target   (amber) sits somewhere on the same curve:

(green);

x/T

T

p

L(q) = x ln q + (T − x) ln(1 − q)

log-likelihood of the hits, relative to its peak

target p = 0.025 observed 19/968 = 0.0196

hit probability q

q

//  : a candidate hit probability ·  : observed hit rate, the peak · amber: the target   · the same Bernoulli curve as lecture 9 · the figure uses the hits of the Gaussian GARCH line; the   line has the same hits

t

π^

p

### diagnostics and VaR backtests  
*[L10 · slide 70]*

Kupiec: how many hits, step 2 of 2.

p

step 2, the drop. the vertical gap between the peak and the curve at   is how much worse the target fits. twice that drop, the likelihood ratio, is the statistic. a large drop rejects, in either direction: too few hits is also a failure.

LR   =uc

2[L( ) −π^

L(p)]

log-likelihood of the hits, relative to its peak

target p = 0.025 observed 19/968 = 0.0196 GARCH: LR = 2 × drop 0.62 = 1.24 95% cutoff 3.84 flat (dashed): 6 hits, LR = 20.0

hit probability q

line

flat line

Gaussian GARCH

Student-t GARCH

hits

hit rate

LR_uc

p-value

decision at 5%

< 0.001

reject (too few hits)

do not reject

do not reject

//

LR  uc

2 χ (1) the drop · the dashed curve is the flat line: its peak is far to the left of  , a big drop · GARCH lines: statistic below 3.841, no

: likelihood ratio for unconditional coverage (the share of hits, whatever the dates) · cutoff: 3.841, the 95% point of

p

· red:

rejection; flat line: far above, rejection for too few hits · edge cases: A.15

### Christoffersen: do hits come together, step 1 of 2  
*[L10 · slide 71]*

diagnostics and VaR backtests

step 1, count the pairs. Kupiec ignores dates. a line can have the right count and still bunch its hits in one wild month. for each pair of consecutive days count what happened yesterday and today:

n  ij i, j

= #{ t :  I ∈ {0, 1}

= i,  I   = j }, t

t−1

each red tick is a hit (GARCH line); circles mark a hit right after a hit

n00 = 929 n01 = 19 n10 = 19 n11 = 0

after a day that was: quiet, quiet, hit, hit; today is: quiet, hit, quiet, hit

trading day of the holdout, 2023-01-03 to 2026-11-13

n  00

: quiet then quiet ·

// in the GARCH line no hit follows a hit

n  01

: quiet then hit ·

n  10

: hit then quiet ·

n  11

: hit then hit · pairs are consecutive trading days of the holdout ·

### Christoffersen: do hits come together, step 2 of 2  
*[L10 · slide 72]*

diagnostics and VaR backtests

step 2, compare two hit rates. the four counts give two hit rates; if hits are independent, they are the same. the statistic compares them with a single common rate. large means they differ, in either direction:

=π^01

n  01 n   + n 01

00

,

π^11

=

n  11 n   + n 11

share of days that are a hit, GARCH line

0.0200 (19 of 948)

p = 0.025

0.0000 (0 of 19)

after a quiet day

after a hit

line

flat line

Gaussian GARCH

Student-t GARCH

n00

n01

n10

n11

π̂01

π̂11

LR_ind

p-value

independence

LR_cc

p-value conditional coverage sparse cell

0.784 do not reject

20.05

< 0.001

reject

0.383 do not reject

0.383 do not reject

do not reject

do not reject

yes

yes

yes

π^01

// fit, cutoff 3.841 ·

: hit rate after a quiet day · π^11

π^11

rests on very few post-hit days (the sparse-cell flag): independence is not rejected, but the test has little to

: hit rate after a hit · grey line: the target   ·

p

LR ind

compares the two-rate fit with the one-rate

work with ·

LR  cc

: the joint test of count and independence · formula and edge cases: A.16

### backtest: both questions at once  
*[L10 · slide 73]*

diagnostics and VaR backtests

LR  uc

checked the count and Christoffersen’s

Kupiec’s order. the joint test asks for both: right hit rate and independent hits.

LR ind

the

Conditional coverage  (Christoffersen’s joint test).

LR   =cc

LR   +uc LR  , ind

cutoff 5.991 (χ (2))

2

line

flat line

Gaussian GARCH

Student-t GARCH

n00

n01

n10

n11

π̂01

π̂11

LR_ind

p-value

independence

LR_cc

p-value conditional coverage sparse cell

0.784 do not reject

20.05

< 0.001

reject

0.383 do not reject

0.383 do not reject

do not reject

do not reject

yes

yes

yes

both GARCH lines: no rejection of LR  uc not reject, but

does (too few hits), so

LRcc

. flat line:

LR ind

does

LR  cc

rejects

a test that does not reject says the hits do not contradict the line. it does not prove the model is correct

: likelihood ratio for conditional coverage · 5.991: the 95% point of

LR  cc

// LR ind

, one fewer than the 968 forecasts

2 χ (2)

· the sum is exact when

LR  uc

uses the same 967 days as

### the volatility line (4): a risk line  
*[L10 · slide 74]*

the backtest is done; back on the same 500-day window, the volatility line times a quantile, and its hits.

diagnostics and VaR backtests

h^t

q p

+μ^

: the cutoff falls

c   =t as volatility rises, so the plotted loss climbs

the flat line of the opening slide stays put while the volatility moves; this one follows it

next: more than one asset

volatility, VaR loss and absolute return (percent per day)

22 hits in 500 days of the window (expected 12.5)

VaR loss, 2.5% line

trading day of the window, 2006-12-29 to 2008-12-19

c  t

//  : the daily loss threshold, in percent ·  : quantile of the shock at tail probability   · hits: returns below   · the window is inside the estimation sample (2000 to 2022): a picture, not the backtest

q  p

c  t

p

√ ( ) h t


## multivariate models

### multivariate: why one asset is not enough  
*[L10 · slide 75]*

so far one asset; portfolio risk also depends on how asset returns move together.

portfolio variance is w H  w′

t

covariances can change from day to day

H  t a positive definite   gives every nonzero portfolio a positive variance

how many entries?   variances plus K(K − 1)/2

covariances.

K

K = 10

for entries each day.

, that gives 55 distinct

//  : asset count ·  : portfolio weight vector ·  : its transpose ·  : conditional covariance matrix of asset shocks

K

w

w′

H  t

### multivariate models  
*[L10 · slide 76]*

multivariate: BEKK and DCC, two names.

two standard models for  ; both keep the matrix valid as asset risks change over time.

H  t

BEKK combines quadratic forms in past shocks and covariances .K 2 to keep the matrix valid. its parameter count grows with

DCC fits each volatility, then correlations with two shared parameters

//  : number of assets · DCC: dynamic conditional correlation · equations: A.18, A.19

K

### the volatility line (5): the day’s numbers  
*[L10 · slide 77]*

back to one asset: the line, every layer and its numbers.

the volatility line and further reading

ω +

volatility, VaR loss and absolute return (percent per day)

part 2 built it: h   =t αu

βh

2 +t−1

t−1

part 4 chose the likelihood

ω, α, β

by

part 5 ran it past the last day

part 6 multiplied it by a quantile and counted the crossings

the answer to the opening question: risk is predictable, because the size of today’s move helps predict the size of tomorrow’s

0 . 9 5 2

0 . 0 4 2 , β 0 . 9 9

α α  β + long-run vol 0.55

half-life 120 d

VaR loss, 2.5% line

trading day of the window, 2006-12-29 to 2008-12-19

// navy:

h^t

· solid navy under the stems: the VaR loss threshold at 2.5% · dashed: the forecast after the window’s last day · green: the

long-run volatility · grey stems:

∣r  ∣t

, percent per day · numbers on the chart: Gaussian GARCH(1,1) on USD/CAD, percent per day

### further reading: models and estimation  
*[L10 · slide 78]*

the volatility line and further reading

Engle (1982), Econometrica 50(4), 987–1007: ARCH and its test

McLeod and Li (1983), J. Time Series Analysis 4(4), 269–273

Bollerslev (1986), J. Econometrics 31(3), 307–327: GARCH

Nelson (1990), Econometric Theory 6(3), 318–334: GARCH(1,1)

stationarity; (1991), Econometrica 59(2), 347–370: EGARCH

Glosten, Jagannathan and Runkle (1993), J. Finance 48(5), 1779–1801: GJR

Bollerslev and Wooldridge (1992), Econometric Reviews 11(2), 143–172: robust standard errors

### further reading: risk checks, several assets, books  
*[L10 · slide 79]*

the volatility line and further reading

J.P. Morgan (1996), RiskMetrics Technical Document, 4th ed.

Kupiec (1995), J. Derivatives 3(2), 73–84

Christoffersen (1998), Int. Economic Review 39(4), 841–862

Engle and Kroner (1995), Econometric Theory 11(1), 122–

150: BEKK

Engle (2002), J. Business and Economic Statistics 20(3), 339– 350: DCC

books: Hurn, Martin, Phillips and Yu (2020), chapters 13 and 14; Ruppert and Matteson (2015), chapter 14; Tsay (2010), chapter 3

software: the arch package by Kevin Sheppard

lecture 11: causality.


## appendix

### appendix: index  
*[L10 · unnumbered]*

A.1 the ARMA form of the squares

A.2 the LM test in detail

A.3 the long-run variance

A.4 the half-life

A.5 stationarity and moment conditions

A.6 stochastic volatility

A.7 IGARCH and EWMA

A.12 the boundary: why the usual cutoff fails

A.13 where the  -step forecast comes from

k

A.14 Mincer-Zarnowitz: the noise in squared returns

A.15 Kupiec: zero hits, all hits, few hits

A.16 Christoffersen: the formula and edge cases

A.8 news impact and GJR persistence

A.17 the   quantile for the VaR line

t

A.9 EGARCH: centring and the arch form

A.10 the first day: the backcast

A.11 the Student-  log-likelihood and its scaling

t

A.18 BEKK: the equation and the parameter count

A.19 DCC: the equations


## Appendix (technical details)

### A.1 the ARMA form of the squares  
*[L10 · A.1]*

h  .t the main slide separated the impact   from the surprise here is where the surprise comes from and what it implies for : the squared shock minus the ACF of squares. define what the model expected.

2 u   −t

e   =t

h  t

α

2 u   −t

E[e t

F  ] = t−1

2 0  because  E[u t

F  ] = t−1

h  t

substitute

h   =t

2 u   −t

e  t

into the GARCH(1,1) equation:

2 u   =t

ω + (α + β) u

2 +t−1

e   −t

β e

t−1

2 u  t

so   follows an ARMA(1,1) (autoregressive moving average) with autoregressive coefficient autocorrelations fade at that rate from lag 1 on: β) e  t same way, with   as its error.

p . an ARCH( ) gives an AR( ) for the squares in the

, and its

ρ  (n) = u2

ρ  (1) u2

α + β

n−1

p

(α +

//

F t−1

: information at the close of day

t − 1

·  : the surprise, uncorrelated over time · ARMA: a series that depends on its own past and on

e  t

past errors · the ACF formula needs a finite fourth moment of  , condition in A.5

u  t

### A.2 the LM test in detail  
*[L10 · A.2]*

lecture 9: the Lagrange multiplier (LM) statistic looks at the slope of the log-likelihood at the value and divided by its information. Engle’s test is that statistic for one particular restriction.

imposes, squared

H  0

h   =t restricted model: it by Gaussian maximum likelihood:   is the average of

says the variance is constant, ω^

H  0

ω 2 u^t

. fit

the slope of the Gaussian log-likelihood in the lag weight at that fit is proportional to : the covariance between today’s square and the square   days ago

2 ω^ u^t−j ) j

−∑t u^t (

2

α  j

m the statistic squares those   slopes and divides by their variability. that ratio, in its outer-product form, equals nR2 from regressing   on a constant and its   own lags

m

2 u^t

degrees of freedom:  , one per weight set to zero. an version differs only by a finite-sample correction

m

F

j //  : ARCH weight at lag   ·  : usable rows · the

α  j

n

2

χ (m)

reference is asymptotic and needs a finite fourth moment

### A.3 the long-run variance  
*[L10 · A.3]*

take the expected value of the GARCH(1,1) equation in a 2 t E[u  ]t stationary world, where

do not depend on  .

and

E[h  ]t

2 E[u  ] =t

2 E[h  z  ] = t t

E[h  ] since z   is independent of h   with E[z  ] =

t

t

t

2 t

1

E[h  ] =t

ω + αE[u

2 ] +t−1

βE[h

] =t−1

ω + (α + β) E[h  ]  ⟹

t

E[h  ] =t

ω 1 − α − β

the last step divides by finite positive answer exists only if stationary solution has a finite variance.

. with

1 − α − β

ω > 0 α + β < 1

and

α, β ≥ 0

, a α + β ≥ 1

. at

no

=σˉ2

ω/(1 − α − β)

// : long-run variance, percent squared · USD/CAD, a fit that starts in 1971 instead of 2000 gives

σˉ2 +α^

: long-run volatility, percent per day · design example: =β^ , on the boundary, so no finite long-run variance

1.000

0.05/0.05 = 1

· on

### A.4 the half-life  
*[L10 · A.4]*

forecast the variance   days ahead from day  . for expected squared shock equals the expected variance, E  [u t

E  [h t

, so

] =

t+k−1

]

2 t+k−1

k

t

k ≥ 2

the

E  [h t

t+k

] =

ω + (α + β) E  [h

t

t+k−1

]

the long-run variance satisfies two lines to get the gap recursion and solve it:

ω + (α + β) σˉ2

=σˉ2

. subtract the

E  [h t

t+k

] −

=σˉ2

(α + β)(E  [h

t

t+k−1

] −

σˉ2

)  ⟹

E  [h t

t+k

] −

=σˉ2

(α + β)

k−1

(h

t+1

−

)σˉ2

m (α + β)m is

days after tomorrow, at

k = m + 1 . it is half its size when α + β = 0.95

. for

m = ln 0.5/ ln(α + β)

, the gap is multiplied by (α + β) =m 1 2 this is 13.5 days.

, so the half-life

//  : expectation given information at the close of day   ·

t

E  t

volatility gap

h

t+1

is known at   · the half-life is of the variance gap, not of the

t

### A.5 stationarity and moment conditions  
*[L10 · A.5]*

four conditions are easy to mix up. each answers a different question, with   iid, mean 0, variance 1.

z  t

positive variance: every day

ω > 0

and

α, β ≥ 0

are sufficient for

h   >t

0

on

finite variance: with a finite variance

α + β < 1

ω/(1 − α − β)

is the condition for a stationary

u  t

strict stationarity is weaker: the distribution of the process does not change over time when β = 1

it can hold with an infinite variance

E ln(αz   +t

β) < 0

2

. at

α +

finite fourth moment, needed for the ACF formula of the 3α +2 squares and for standard errors, with Gaussian  : z  t β <2

1

2αβ +

persistent but stationary is not integrated: finite variance,

α + β = 1

does not and is a different model

α + β = 0.99

has a

//

E ln(⋅)

: expected natural log · the fourth-moment condition changes with the distribution of

z  t

### A.6 stochastic volatility  
*[L10 · A.6]*

in ARCH and GARCH,   is a function of past returns, so it is known at the close of variance have its own shock.

. stochastic volatility lets the

t − 1

h  t

r   =t

μ +

h  t

z  , t

ln h   = t

c + ϕ ln h

+t−1

s η  t

is a second fresh draw each day, independent of  . so

η  t cannot be computed from past returns: it is hidden

z  t

h  t

the likelihood of the returns is then an integral over the hidden path, with no simple product of densities as in lecture 9. estimation needs simulation or filtering methods

this extra work made stochastic volatility less common in practice than GARCH, which stays a product of simple densities

//  : return shock, mean 0, variance 1 ·  : intercept ·  : persistence of

·  : size of the volatility shock ·  : the volatility shock,

ln h  t

s

z  t

ηt

ϕ

mean 0, variance 1 ·

ln h  t

is used so that

c h   >t

0

with no sign constraints

### A.7 IGARCH and EWMA  
*[L10 · A.7]*

IGARCH is GARCH(1,1) with follows from adding   each day:

ω

α + β = 1

. the variance forecast then

h

T +1∣T

=

ω + α u   +T

2

β h  , T

h

T +k∣T

=

ω + (α + β) h

T +k−1∣T

=

h

T +k−1∣T

+

ω  (k ≥ 2)

⇒  h

T +k∣T

=

h

T +1∣T

+

(k − 1) ω

ω > 0

with finite limit

the forecast rises by   per day and has no

ω

EWMA, exponentially weighted moving average: β, so (1 − β)

2 +t−1 : a weighted average of past squared shocks,

. unrolling the recursion gives

(1 − β) u j−1 2 β t−j

α = 1 − h   =t

ω = 0

and

h   =t ∑j≥1

β h

t−1

u

weights adding to one

EWMA forecasts are flat:

h

T +k∣T

=

h

T +1∣T

for every

k

// the expected value of

u

2 T +k−1

given day   is

T

h

T +k−1∣T

, which is why the forecast recursion drops the shock · J.P. Morgan RiskMetrics (1996)

uses EWMA · an IGARCH variance has no finite long-run level, so a variance that is merely persistent is not IGARCH

### A.8 news impact and GJR persistence  
*[L10 · A.8]*

h

fixed at a level   and let yesterday’s shock   vary: hold the news impact curve is today’s variance as a function of  :

t−1

u

u

hˉ

GARCH

h

(u) =

ω + β +hˉ α u , 2

GJR

h (u) =

ω + β +hˉ

(α + γ 1{u < 0}) u2

the two curves agree for ±x

u ≥ 0 the GJR gap is

with

x > 0

. for a matched pair of shocks GJR h (−x) −

h (x) =

γ x2

GJR

z  t persistence: if   is symmetric, 0}) u E[(α + γ1{u persistence is β − γ/2)

∣ α + β + γ/2

] =t−1

<t−1

2 t−1

h

u

<t−1

half the time, so

0 and the variance

(α + γ/2) h

t−1

. the long-run variance is

ω/(1 − α −

another common way to write GJR: βh −γ/(α + γ)

ω + α (1 +∗ it is the same model with is

α + γ > 0 γ > 0

. when

, so

λ < 0

h   =t

t−1

λ 1{u α =∗

≥t−1 α + γ

0}) u and

2 +t−1 λ =

//  : any fixed value of yesterday’s variance ·

hˉ

1{A}

other form

: 1 if   holds ·  : standardised shock, mean 0, variance 1 ·  ,  : the weights of the

α∗

λ

A

zt

### A.9 EGARCH: centring and the arch form  
*[L10 · A.9]*

in the main slide the shock enters as ∣z∣ that centres   at its mean:

α∣z

∣ +t−1

g z

t−1

. a version

ln h   =t

ω + α(∣z

∣ −t−1

E∣z∣) + g z

+t−1

β ln h

t−1

,

E∣z∣ =

2/π

for a standard normal

+main α E∣z∣ centring only moves a constant: dynamics are the same, and with centring the term has mean zero

centred

=

ω

ω

. the α(∣z∣ − E∣z∣)

for a rise ( z < 0 ) it is

z > 0 (α − g) ∣z∣

) the response of

ln h  t

is

(α + g) z

, for a fall (

:

g < 0

makes the response to falls larger

stable log variance needs without any sign constraint

∣β∣ < 1

.

h   =t

exp(ln h  )t

is positive

arch writes this model with the parameters called omega, alpha[1], gamma[1], beta[1] and the centring gamma[1] is our

2/π

g

built in: its

z

=t−1

// value differs, which only changes the constant

·

t−1

t−1

/

E∣z∣

h

u

: expected absolute value of the standardised shock ·

2/π

is for a Gaussian   · for a Student-    the mean absolute

t z

z

### A.10 the first day: the backcast  
*[L10 · A.10]*

2 +t−1 the recursion hˉ0 arch replaces both by one number, the backcast  :

ω + αu

h   =t

needs   and   for day 1.

2 u  0

βh

h  0

t−1

=hˉ0

τ

∑ j=1

w

2 j u^j

,

w   = j

0.94 j−1 τ 0.94 ∑i=1

,

i−1

τ =

min(75, T )

a weighted average of the first   squared residuals, each weight 0.94 times the one before (the arch default)

τ

h  0 the same   stands in for   and   in the first step

hˉ0

2 u  0

it depends on the data, not on  : the starting value is fixed while the optimiser moves

ω, α, β

θ

its effect on day   is long sample only the first days see it

(α + β) β t−1

t

times the change in  : for a

hˉ0

u^j

//  : residuals of the first days (here around the sample mean) ·  : sample size · 0.94 and 75: software defaults of arch 9.0.0 · another choice is the sample variance, a user option

T

### A.11 the Student-  log-likelihood and its scaling  
*[L10 · A.11]*

t

with for

z   =t ν > 2

(ν − 2)/ν t τ

t  ν τ  t , and the day’s contribution is:

and   an ordinary   variable,

Var(z  ) =t

1

ℓ   =t

ln Γ (

ν+1 −2 )

ln Γ

ν −2 (  )

1 2

ln(π(ν −

1 2)) −   ln h   − 2

t

ν+1 2

ln

1 +

(

2 u  t h   (ν − 2)

t

)

as

ν → ∞

this tends to the Gaussian

1 ℓ   =t −  (ln 2π + 2

ln h   +t

u  /h  ) t

2 t

(ν − 2)

the factor ν with   in its place the density is an ordinary  , whose variance is

inside both logs is the variance scaling:

ν/(ν − 2)

, not 1

t  ν

with the ordinary   density instead,   is no longer the conditional variance:  ,   and   move to another scale, and the formula at arch’s parameters does not match arch’s

ω α

h  t

L

h  t

t  ν

the maximiser uses   as a free parameter with

ν

ν > 2

//  : the gamma function ·  : ordinary Student-  variable with   degrees of freedom ·

Γ

τ  t

ν

t

u  /h   = t

2 t

2 z  t

·  : conditional variance

h  t

### A.12 the boundary: why the usual cutoff fails  
*[L10 · A.12]*

the Student-  shock family is indexed by Gaussian is the edge

η = 0

:

t

η = 1/ν ∈ (0,

1 )2

, and the

H   :0 η = 0 against H   :A η > 0,

d

LR

2

χ (0) +

1 2

2 χ (1)

1 2

the null is on the boundary of the parameter space ( not a model), so the interior argument for

η < 0 does not hold

2 χ (1)

is

the limit is a half mass at zero plus half a Liang, 1987): the 5% cutoff is the 90% quantile of the 95% one

2 χ (1)

(Self and

2 χ (1)

, not

conditions: the other parameters interior to their ranges, the mean and variance equations right, and well-behaved Gaussian shocks under the null

LR

we show value as the answer

and the size of the gain and do not report a p-

//

2 χ (0)

: a point mass at zero ·

d

Gaussian on USD/CAD

: converges in distribution · the same boundary issue appeared in lecture 9 for the Student-  against the

t

### A.13 where the  -step forecast comes from  
*[L10 · A.13]*

k

e  t

h   +t

write the squared shock as its forecast plus a surprise, 2 u   =t given the past, because   has variance 1. the GARCH(1,1) recursion becomes:

. the surprise has mean zero

2 h  (z   − t z  t

, with

e   =t

1)

t

h

=t+1

ω + (α + β) h   +t α e  t

T at  , every future surprise has forecast zero, so (α + β) h

k ≥ 2

for

T +k−1∣T

h

T +k∣T

=

ω +

the long-run level solves g   =k − gap

obeys

g   =k

σˉ2

T +k∣T

h

(α + β) g

k−1

=σˉ2

ω + (α + β)σˉ2

. subtract it: the

so

g   =k

(α + β)

k−1

g 1

, the closed form on the main slide

k

the  -day variance adds daily variances because   has mean zero given the past: the shocks are uncorrelated, though not independent

u  t

//  : the variance surprise, the squared shock minus its forecast ·  : the gap to the long-run level   days ahead ·

k

g  k

e  t

defined when

α + β < 1

· the gap halves when

(α + β)

=k−1

1/2

: the half-life is that

k − 1

=σˉ2

ω/(1 − α − β)

,

### A.14 Mincer-Zarnowitz: the noise in squared returns  
*[L10 · A.14]*

for a return measured around its mean, the squared shock is 2 u   =t : the forecast variance times a noisy factor   with mean 1. its variance given the past is large:

2 h  z t t

2 z  t

Var (u   ∣t

2 F  ) = t−1

h   (E[z ] −

1)

4

2 t

for a Gaussian shock h h  t 2 t around   is raise it further

E[z ] =4

2 u  t : larger than the forecast itself. fat tails

, so the standard deviation of

3

2 =u^t so the regression with the true  : a low   is expected

δ   +0 R2

e  t

h  t

+1h^t δ

has a large error term even

the test of robust standard errors, because the errors are heteroskedastic

is a Wald test (lecture 9) with

and

δ   =0

0

δ   =1

1

2 u^t one wild day gives a huge   and drives the regression

//

E[z ]4

: the kurtosis of the shock (3 for the Gaussian) ·

F t−1

: information at the close of day

t − 1

### A.15 Kupiec: zero hits, all hits, few hits  
*[L10 · A.15]*

the statistic stays finite at the edges once 0 (software: xlogy):

0 ln 0

is taken as

LR   =uc

2[L( ) −π^

L(p)],

L(q) = x ln q + (T − x) ln(1 − q)

zero hits: finite number, not a perfect model and not a code error

LR   =uc −2T ln(1 − p)

. this is a

0 L( ) =π^ ,

and

=π^

0

all hits: LR   =uc −2T ln p

the test rejects too few hits as well as too many: a line far out in the tail is too cautious

with few expected hits ( guide: read it beside the count of hits

small) the

T p

2 χ (1)

p-value is a rough

//  : number of hits ·  : number of forecast days ·

T

x

=π^

x/T

·  : target hit probability ·

p

2 χ (1)

: chi-square with one degree of freedom

### A.16 Christoffersen: the formula and edge cases  
*[L10 · A.16]*

two Bernoulli fits to the same pairs: one hit rate for every day, against one rate after a quiet day and one after a hit.

LR   =ind

2[L(

π^01 π^11 ,

) −

L( )]π^

L(π  , π  ) =

0

1

n   ln(1 −

00

π  ) +0

n   ln π   +

01

0

n   ln(1 −

10

π  ) +1

n   ln π 1

11

=π^

n   + n 11 n   + n   + n   + n 11

L( )π^

: the same function at

π   =0

π   =1

π^

. one degree of freedom

an empty cell ( . a cell with few days gives a noisy rate: read the counts beside the statistic

is common) contributes 0, by

0 ln 0 = 0

n   =11

0

no pair is counted across a missing forecast day

LR   +uc LR ind

LR   =cc destination days of the same pairs

holds when

LR  uc

is computed on the

//

n  ij

: days with yesterday’s hit state  , today’s   ·

j

i

=π^01

n  /(n   +

00

01

n  )01

,

=π^11

n  /(n   +

11

10

n  )11

: hit rates after a quiet day, after a hit

### A.17 the   quantile for the VaR line  
*[L10 · A.17]*

t

the fitted   has variance 1, as in lecture 9. an ordinary t  ν rescaled one:

variable   has variance

, so the shock is a

ν/(ν − 2)

t V

z = s V ,

s =

ν − 2 ν

,

q   = p

s t

−1 ν

(p)

the VaR line is then both   and the quantile

s

c   =t

+μ^

h^t

s t

−1 ν^

(p)

with the estimated   in

ν^

the same scale   enters the log-likelihood and the QQ plot: one scaling everywhere

s

t

the   is symmetric, so the upper quantile is r  t the lower tail because a loss is a fall in

−q  p

. we only use

for the Gaussian, q   =p Φ (p)

−1

//

t

−1 ν

: quantile function of the ordinary Student-  with   degrees of freedom (needs

t

ν

function ·  : tail probability

p

ν > 2

for a finite variance) ·

Φ−1

: Gaussian quantile

### A.18 BEKK: the equation and the parameter count  
*[L10 · A.18]*

K

for   assets with shock vector   and one lag of each term (BEKK(1,1)):

u  t

H   =t CC +′ A u

′ u t−1 t−1

A +

′ B H   Bt−1

′

C

is lower triangular,   and   are full

B

K × K

matrices. each

with   positive semidefinite, so

X

term is of the form H  t

is positive semidefinite

A M XM ′

C

with   having a positive diagonal, and so is  , given a positive definite

H  t

CC ′

H  0

is positive definite

the count: 11 , for

K = 5

it is

15 + 50 = 65

K(K + 1)/2 + 2K 2

parameters. for

K = 2

that is

3 + 8 =

H  t

//  : conditional covariance matrix of   ·  : how yesterday’s shocks enter ·  : how yesterday’s matrix enters ·  : transpose · positive semidefinite:

u  t for every   · Engle and Kroner (1995)

w Xw ≥

B

A

w

0

′

′

### A.19 DCC: the equations  
*[L10 · A.19]*

DCC splits the matrix into volatilities and correlations. with h  Kt h  1t D   =t ) standardised shocks

from the univariate fits, and v   =t D u t

diag(

, … ,

:

−1 t

Q   =t

(1 − a − b)

+Qˉ

a v

′ v t−1 t−1

+

b Q t−1

R   =t

diag(Q  ) t

−1/2

Q   diag(Q  ) t

t

−1/2

,

H   =

t D  R  D t t

t

is a pseudo-correlation matrix (its diagonal need not be 1)

Qt that moves like a GARCH(1,1) with weights   and  , b < 1

, and long-run target

a, b ≥ 0

,

a +

Qˉ

a

b

R  t the rescaling to   puts ones on the diagonal, so   is a correlation matrix Qˉ is the sample covariance matrix of the standardised shocks; a and   are the only two dynamic parameters

R  t

b

//  : long-run target of   ·

Q  t

Qˉ

diag(Q  )t

: the matrix with only the diagonal of   ·  : conditional correlation matrix · Engle (2002)

Q  t

R  t

---

# Part 11: Causality

### causality: index members have more fund ownership  
*[L11 · slide 2]*

a stock index admits firms above a size cutoff, and index funds must hold every member.

fund ownership: % of shares held by funds

the bar: how much more members hold

is the gap the index, or just size?

naive gap

12.4 ?

effect (percentage points)

simulated

// the bar is are simulated.

−yˉd=1

yˉd=0

: mean fund ownership of members (

d = 1

) minus non-members (

d = 0

), in the year the index starts. the firms

### introduction  
*[L11 · slide 4]*

data: simulated firms, so the truth is known.

every figure today uses one set of simulated firms. we wrote the rules, so the true effect is known.

item

firms

N

members (size at or above the cutoff)

event time

k

cutoff   (log market value)

c

true effect of membership

fund ownership at mean size, no index (

k = 0

)

ownership per log unit of size

//   counts years from the index start,

k

k = 0

.

value

2000

629 (31.5%)

−5

to  ; the index starts at

4

k = 0

7.75 (mean size 7.0, sd 1.5)

5.0 percentage points, every year from

k = 0

35.0 percent

3.0 percentage points

### references  
*[L11 · slide 5]*

where to read more on today’s topic, causality:

Roberts and Whited (2013), “Endogeneity in empirical corporate finance”, in Handbook of the Economics of Finance 2A

Committee for the Prize in Economic Sciences in Memory of Alfred Nobel (2021), Answering Causal Questions Using

Observational Data, Royal Swedish Academy of Sciences

Angrist and Pischke (2009), Mostly Harmless Econometrics: An Empiricist’s Companion, Princeton University Press

Cunningham (2021), Causal Inference: The Mixtape, Yale University Press


## causality and correlation

### causality: why a correlation is not enough  
*[L11 · slide 6]*

the gap between members and non-members is a correlation. a decision needs more than that.

correlation: two things move together in the data

causality: change one thing, and the other changes because of it

a decision asks the second: what would our change do?

// for our firms: what would a member’s fund ownership be if the same firm were out of the index?

### causality and correlation  
*[L11 · slide 7]*

causality: umbrellas and traffic accidents.

a simulated case of correlation without causality: two things move together, and neither causes the other.

each dot is a day: umbrellas sold and traffic accidents

over all days the line slopes up: >b^

0

within rainy days, and within dry days,  ≈b^

traffic accidents per day

simulated

rain slope 0.02

all days

slope 0.18

no rain slope 0.02

//   is the slope of accidents on umbrellas. rain raises both, and a third variable that drives both is a confounder. the days

b^

are simulated.

umbrellas sold per day

### causality and correlation  
*[L11 · slide 8]*

causality: the experiment is the ideal.

rain was a confounder we could see. to rule out the ones we cannot see, many sciences run an experiment.

take many similar units and assign the change by coin flip

treatment group: gets the change. control group: does not

chance makes the groups alike on average, so their difference is right on average

finance rarely can: nobody assigns firms to an index, a dividend policy or a disclosure rule by coin flip. we observe what firms and regulators chose.


## endogeneity

### endogeneity: one assumption behind every regression  
*[L11 · slide 9]*

without experiments we run regressions on observed data. every regression in this course assumed:

y   =i

α + βX   +i

ε  , i

E(ε   ∣

i X  ) =i

0

in words: the error   averages zero at every value of

ε  i

X  i

then ordinary least squares (OLS) is unbiased: right on average

endogeneity:   is correlated with  . OLS is biased, and more data does not fix it

X  i

ε  i

y  i

//   is the outcome of unit  ,   the regressor,   the intercept,   the slope, and   everything else that moves  . the weaker gives consistency: close to the truth in large samples.

i X  i

y  i

ε  i

α

β

E(ε  X  ) = i

i

0

### endogeneity: three ways the assumption fails  
*[L11 · slide 10]*

the assumption fails when something inside   is linked to  :

X  i

ε  i

E(ε   ∣i X  ) =i  0

omitted variable: size drives membership and ownership

reverse causality: the outcome   also drives

X  i

y  i

measurement error: noise in   shrinks the slope

X  i

the rule

member

size

?

large firms are held more

fund ownership

// the diagram shows the first source. an arrow means that one thing causes another; the question mark is the effect we want.

### endogeneity  
*[L11 · slide 11]*

endogeneity: our firms, ownership against size.

which of the three sources is at work on our firms? plot fund ownership against size.

members sit right of the cutoff: every member is large

ownership rises with size on both sides of the cutoff

so members would hold more even with no index: an omitted variable

f u n d   o w n e r s h i p   ( p e r c e n t   o f   s h a r e s ) ,   k =  0

simulated

members

non-members

cutoff

size: log market value minus cutoff

// each dot is one simulated firm at

k = 0

; the axis is

s −i

c

, size minus the cutoff. we return to controlling for size at the cutoff.

### endogeneity: the sign of the bias  
*[L11 · slide 12]*

size is left out when we compare members with non-members. which way does that push the gap?

bias = γ × δ

sign of the bias: sign of   times sign of

δ

γ

both positive here: the naive gap is too large

recoding   flips the gap and the bias together

d

size raises membership

size lowers membership

size raises ownership

our firms

+  ×  +  =  +

+  ×  −  =  −

gap too large

gap too small

size lowers ownership

−  ×  +  =  −

−  ×  −  =  +

gap too small

gap too large

//   is the effect of size on ownership.   is how much larger members are.   is 1 for a member and 0 otherwise.

d  i

γ

δ

### endogeneity: no direct test  
*[L11 · slide 13]*

a bias we can name, we can sign. can the data test itself? from   and   alone, no.

X

y

E(ε   ∣i X  ) =i

0

no test can look at  : we never see it

ε  i

OLS residuals are uncorrelated with   by construction, so they cannot show the problem

X  i

with an instrument we trust, compare OLS with a second estimate: a test that assumes the instrument

// an instrument is a variable that shifts   for reasons unrelated to  . the comparison is called the Hausman test.

X  i

ε  i

### endogeneity: identification  
*[L11 · slide 14]*

the assumption cannot be tested, so we look for changes in that are unrelated to  .

ε

X

the effect of such a change on the outcome   is the causal effect, or treatment effect

y

controls remove bias only from what we measure; identification argues about what we do not

Definition (identification).  an argument for why a comparison isolates the causal effect. it rests on an assumption we defend. no computation delivers it.


## potential outcomes

### potential outcomes: how much of the gap does the index cause?  
*[L11 · slide 15]*

identification needs a precise target. back to the gap: members hold more fund ownership, for two mixed reasons.

the index: funds that track it must hold every member

size: funds hold more of large firms, index or not

to split them, we need what members would hold without the index

// fund ownership is the percent of shares held by funds. a member’s log market value is at or above the cutoff. the firms are simulated.

### potential outcomes  
*[L11 · slide 16]*

potential outcomes: two outcomes per firm, one observed.

to name that missing ownership, we give every firm two possible outcomes, one for each side of the rule.

y  (1) i

y  (0) i

: fund ownership of firm   with the index, as a member

i

: fund ownership of the same firm without the index

the labels (1) and (0) are not dates: both are for the same year

y   =i

d   y  (1) + i i

(1 − d  ) y  (0) i

i

y  i //   is 1 for a member and 0 otherwise.   is the observed ownership. the effect

d  i

y  (1) −i

y  (0) i

is never observed (Rubin 1974).

### potential outcomes: both outcomes for every firm  
*[L11 · slide 17]*

here are the first firms of our simulated data, one row per firm, with both outcomes.

firm

m e m b e r   d

y ( 1 ) with the index

y ( 0 ) without

simulated

both outcomes exist

for every firm; we see

both only because the

firms are simulated

members have

d   =i

1

and non-members

d   =i

0

.

// writing

y  (0) i

for firm   alone assumes SUTVA (stable unit treatment value assumption): membership comes in one version, and one firm’s

i

membership leaves other firms’ ownership unchanged.

### potential outcomes: the data show one outcome  
*[L11 · slide 18]*

the data reveal members with the index and non-members without it: one question mark per row.

firm

m e m b e r   d

y ( 1 ) with the index

y ( 0 ) without

simulated

? 40.4

42.5

?

?

? 49.8

?

27.4

?

? 28.3

26.9

34.6

? 39.9

data show one outcome

y ( 1 )

p e r   f i r m : m e m b e r s , the others

y ( 0 )

f o r f o r

the other outcome, members ( it: this is the fundamental problem of causal inference.

), is the counterfactual. no data set contains

for members (

for non-

) and

d = 0

d = 1

y(0)

y(1)

### potential outcomes: the hidden block  
*[L11 · slide 19]*

the shaded block is the hardest object of the day: what members would hold without the index.

firm

m e m b e r   d

y ( 1 ) with the index

y ( 0 ) without

simulated

? 40.4

42.5

?

?

? 49.8

?

27.4

?

? 28.3

26.9

34.6

? 39.9

E  y

[  ( 0 ) ∣  =  1 ]

d

ownership members would

have had without the index

E[ ⋅ ∣ d = 1]

// narrower questions.

is an average over members. matching and difference-in-differences estimate this number; an instrument and the cutoff answer

### potential outcomes: three averages of the effect  
*[L11 · slide 20]*

the effect on one firm is never observed, so we target averages of

over a group of firms.

y(1) − y(0)

ATE

ATT

ATU

= E[y(1) − y(0)] = E[y(1) − y(0) ∣ d = 1] = E[y(1) − y(0) ∣ d = 0]

ATE, the average treatment effect: all firms

ATT, the average treatment effect on the treated: members

ATU, the average treatment effect on the untreated: non-members

// the three are equal here, because our simulation gives every firm the same effect. when the effect varies with size, they differ.

### potential outcomes  
*[L11 · slide 21]*

potential outcomes: what the data give.

the data give one comparison: average ownership of members minus that of non-members.

Δ = E[y ∣ d = 1] − E[y ∣ d = 0] = E[y(1) ∣ d = 1] − E[y(0) ∣ d = 0]

the two terms come from different firms: members and non-members

to split  , add and subtract the hidden block

Δ

E[y(0) ∣ d = 1]

//   is the observed difference in means, the naive gap.

Δ

### potential outcomes: the gap splits into the ATT and selection bias  
*[L11 · slide 22]*

adding and subtracting the hidden block splits the observed difference into two pieces.

Δ =

E[y(1) − y(0) ∣ d = 1]

+

E[y(0) ∣ d = 1] − E[y(0) ∣ d = 0]

ATT

selection bias

the difference in means is what data give. it equals the effect on the members plus the difference members would show without the index. only the first part is causal.

// selection bias measures how different the two groups would be with no index at all. it has nothing to do with sampling.

### potential outcomes: OLS on the dummy gives the same gap  
*[L11 · slide 23]*

a regression of ownership on the member dummy by OLS returns the same difference in means.

y   =i

θ   +0

θ   d   +1 i

ε  , i

θ^1

=

−yˉd=1

yˉd=0

ε  i size sits in   and rises with  : the omitted-variable bias of endogeneity

d  i

selection bias is that same bias in new words

//   is the mean ownership of non-members and   the slope on the dummy.

θ  1

θ0

yˉd=1

and

yˉd=0

are the group means.

### potential outcomes: the gap, step 1 of 3  
*[L11 · slide 24]*

on our simulated firms, the naive gap is the bar; the dashed line is the true effect.

naive gap

12.4

t r u e   e f f e c t τ

( k n o w n   o n l y   b e c a u s e   s i m u l a t e d )

effect (percentage points)

simulated

members hold 12.4 percentage points more fund ownership than non-members, well above the true effect of 5.0.

// the bar is members minus non-members at event time

k = 0

. the true effect is known only because the data are simulated.

### potential outcomes: the gap, step 2 of 3  
*[L11 · slide 25]*

both outcomes are known in a simulation, so the same bar splits in two.

naive gap

ATT 5.0

selection bias 7.4

12.4

t r u e   e f f e c t τ

( k n o w n   o n l y   b e c a u s e   s i m u l a t e d )

effect (percentage points)

simulated

the gap splits as most of it comes from size.

12.4 = 5.0 + 7.4

, the ATT plus selection bias:

// green is the ATT, the causal part. red is selection bias: members are larger, and funds hold more of large firms.

### potential outcomes: a coin flip makes the groups comparable  
*[L11 · slide 26]*

an experiment removes selection: membership by a coin flip, with the same expected share of members.

simulated

firms

by the rule

200

150

by a coin flip

non-members

members

tails

heads

size: log market value minus cutoff

size: log market value minus cutoff

by the rule, member and non-member sizes never overlap; by the coin flip (heads are members), they do.

// the axis is

x = s − c

, log market value minus the cutoff. the firms are simulated.

### potential outcomes  
*[L11 · slide 27]*

potential outcomes: the gap, step 3 of 3.

same firms and outcomes, membership by coin flip: a new bar appears below.

t r u e   e f f e c t τ

( k n o w n   o n l y   b e c a u s e   s i m u l a t e d )

naive gap

coin flip

effect (percentage points)

simulated

d independent of (y(0), y(1))  ⟹  E[y(0) ∣ d = 1] = E[y(0) ∣ d = 0]

the coin-flip gap is 5.5, close to the true effect of 5.0; its 95% interval runs from 4.8 to 6.2.

// random assignment makes the groups equal on average; in one sample they still differ by chance. the whisker is a 95% interval.

ATT 5.0selection bias 7.412.4

### potential outcomes  
*[L11 · slide 28]*

potential outcomes: four designs, four assumptions.

firms do not join an index by coin flip. each design swaps randomization for a different assumption.

design

what replaces the coin flip

instrumental variables (IV)

matching

an instrument that moves membership as if by chance, and ownership only through it

given traits  , membership unrelated to

X

y(0)

difference-in-differences (DiD)

parallel trends without the index

regression discontinuity design (RDD)

continuity at a cutoff

// each assumption takes the place of is identification.

E[y(0) ∣ d = 1] = E[y(0) ∣ d = 0]

, which fails for our firms. it is argued, never computed: that argument

### potential outcomes  
*[L11 · slide 29]*

matching: our firms have no twin.

matching compares each member with a non-member of the same size, but here size alone decides membership.

no member has a non-member twin of the same size; only firms near the cutoff are close.

this is the situation RDD is built for.

firms

by the rule

simulated

non-members

members

// navy is members and grey is non-members.

e(s)

, the chance of membership at size  , is

s

1(s ≥ c)

: 1 at or above the cutoff  , 0 below, so the

c

groups never overlap.

size: log market value minus cutoff


## DiD

### DiD: can before and after help?  
*[L11 · slide 30]*

we have no coin flip, instrument or twin, but we see every firm before and after the index starts.

members after minus before: their fixed size advantage cancels

minus the non-members’ change: a shock equal for both groups cancels

difference-in-differences: two differences, one estimate

// before means event time

k < 0

and after means

k ≥ 0

t  0 , with   the years from the index start  .

k

### DiD: our firms as a panel  
*[L11 · slide 31]*

we now follow the same simulated firms for ten years: five before the index starts and five from its start.

D   =i

1(firm i joins the index),

P   =t

1(t ≥ t  )0

: 1 for the firms that join, fixed by size at the

d  i

D   =i ranking date

: 1 from the index start onward, the same year for

P  t every firm

y(1)

and

y(0)

are not periods: “after” is

P  t

//

1(A)

t  0 is 1 if   holds and 0 otherwise.   is the start year, and event time

A

k = t − t  0

runs from

−5

to  .

4

### DiD: members before and after  
*[L11 · slide 32]*

the simplest comparison follows members only: their mean ownership before the index start and after it.

members: minus before

47.3 − 36.9 = 10.4

, after

the 10.4 mixes the index effect and a common shock

we cannot list every omitted change to control for it

fund ownership (percent of shares)

simulated

after 47.3

after minus before

10.4

non-members

before

36.9

index starts

−5 −4 −3 −2 −1 0

event time (years from the index start)

// navy is members and grey is non-members. the dotted line marks the index start  .

t  0

### DiD: the before-after change is split in two  
*[L11 · slide 33]*

on the gap figure, the members’ after minus before becomes a new bar in two parts.

10.4 = 5.0 + 5.4

: the true effect plus a common shock

members alone cannot tell the two parts apart

t r u e   e f f e c t τ

( k n o w n   o n l y   b e c a u s e   s i m u l a t e d )

naive gap

coin flip

after minus before

true effect 5.0

common shock 5.4

effect (percentage points)

simulated

// bars are in percentage points: green is the true effect and red the common shock, the members’ rise without the index.

ATT 5.0selection bias 7.412.45.5

### DiD: step 1 of 2, both groups before and after  
*[L11 · slide 34]*

to remove the common shock, we need firms that felt it without joining the index: the non-members.

non-members rise, 29.2 to 34.8: a shock with no index effect

members rise more, 36.9 to 47.3: the shock plus, perhaps, the effect

fund ownership (percent of shares)

simulated

b e f o r e   (

k <  0

)

a f t e r   ( 47.3

k ≥  0

)

members

non-members

event time (years from the index start)

// navy is members (

D   =i

1

), grey non-members (

D   =i

0

); large dots are the means before and after  . levels may differ: DiD compares changes.

t  0

### DiD: step 2 of 2, members without the index  
*[L11 · slide 35]*

without the index, members would follow the dashed path: 36.9 + 5.6 = 42.5

.

parallel trends: with no index, both groups change equally

members 47.3, dashed path 42.5: DiD

=β^3

4.8

, true effect 5.0

fund ownership (percent of shares)

simulated

b e f o r e   (

k <  0

)

36.9

29.2

a f t e r   ( 47.3

k ≥  0

)

members

β ˆ D i D      =   4 . 8 3 without the index 42.5

34.8

non-members

event time (years from the index start)

// the dashed path is the DiD guess of the members’ mean β^3 place of the members’ 5.4.   estimates the effect on the members.

y(0)

after the start  , never observed. it uses the non-members’ change, 5.6, in

t  0

### DiD  
*[L11 · slide 36]*

DiD: table 1 of 2, four dots, four means.

the four large dots are four means: a table with groups in rows and periods in columns.

members: 36.9 before, 47.3 after

non-members: 29.2 before, 34.8 after

members

before ) ( k <  0

36.9

after ) ( k ≥  0

47.3

non-members

29.2

34.8

simulated

//

yˉDP

is the mean ownership of group   in period  , with

D

P

D = 1

for members and

P = 1

t  0 after  .

### DiD: table 2 of 2, the difference of the changes  
*[L11 · slide 37]*

subtract before from after in each row, then subtract the non- members’ change from the members’ change.

=β^3

−yˉ11 (

) −yˉ10

−yˉ01 (

) =yˉ00

10.4 − 5.6 = 4.8

members

before ) ( k <  0

36.9

after ) ( k ≥  0

47.3

non-members

29.2

34.8

difference of the changes

change

simulated

after − before

10.4

5.6

10.4 − 5.6 β ˆ 3   =   4 . 8

is the mean of group   in period  . the first difference removes each group’s fixed level; the second removes the common shock if

yˉDP

// trends are parallel. two differences give the method its name.

D

P

### DiD: the regression behind the table  
*[L11 · slide 38]*

one regression on all firm-years gives the same four means, so its interaction coefficient is the corner cell.

y   =it

β   +0

β  D   +1 i

β  P   +2 t

β   D  P   + i

t

3

u  it

non-members

members

before

β  0

after

β   +0

β  2

β   +0

β  1

β   +0

β   +1

β   +2

β  3

//   is the ownership of firm   in year  ,   and   mark members and the years from  , and   is the error.   is the members’ gap before and   the non-members’ change. under parallel trends and no anticipation (no reaction before  ),   is the ATT.

β  3

t  0

t D  i

P  t

y  it β  2

u  it

β  1

t  0

i

t  0

### DiD  
*[L11 · slide 39]*

DiD: the estimate on the gap figure.

the DiD bar joins the gap figure, with its 95% interval.

=β^3

4.8

, interval 4.58 to 5.07, contains the true 5.0

standard errors (SE) by firm: a firm’s years are linked

t r u e   e f f e c t τ

( k n o w n   o n l y   b e c a u s e   s i m u l a t e d )

naive gap

coin flip

after minus before

effect (percentage points)

simulated

// the interval is the estimate plus or minus 1.96 firm-clustered SE, in percentage points.

ATT 5.0selection bias 7.4true effect 5.0common shock 5.412.45.510.4

### DiD: what it removes, and what it does not  
*[L11 · slide 40]*

DiD landed close to 5.0. its two differences remove two things; calling the rest the effect rests on parallel trends.

a fixed gap between groups cancels in each group’s change

a shock common to both cancels in the second difference

not removed: a change that hits only one group

DiD removes a shock that moves both groups by the same amount. if members would have trended differently anyway, DiD reports that difference as an effect.

### DiD: checking the years before the index  
*[L11 · slide 41]*

t  0 before   we can at least see whether the groups moved together.

simulated

m e m b e r s   −   n o n - m e m b e r s ,   r e l a t i v e   t o   k =  − 1

main simulation

before: flat

t r u e   e f f e c t   τ

reference k =  − 1

−5 −4 −3 −2 −1

−5 −4 −3 −2 −1

event time (years from the index start)

event time (years from the index start)

left: before  , every estimate is within one SE of zero

t  0

flat pre-trends are evidence, not proof: the assumption is about the years after t  0 β^k

//   is members minus non-members in year  , minus the same gap at

k = −1

k

. bands are 95% intervals clustered by firm.

referencek = − 1members alreadydrifting up

### DiD: when the trends were not parallel  
*[L11 · slide 42]*

in the right panel, funds were already moving into large firms before the index started.

m e m b e r s   −   n o n - m e m b e r s ,   r e l a t i v e   t o   k =  − 1

simulated

members already

drifting up

before: rising

reference k =  − 1

−5 −4 −3 −2 −1

−5 −4 −3 −2 −1

event time (years from the index start)

event time (years from the index start)

before the start   the estimates climb from

t  0

−1.99

to

−0.38

DiD reports as effect

=β^3

7.3

against a true 5.0: drift counted

// on the right, members drift up with no index, so the non-members’ change misses the drift.

referencek = − 1main simulationt r u e  e f f e c t  τ


## regression discontinuity

### RDD: why look at the cutoff?  
*[L11 · slide 43]*

DiD leaned on parallel trends. the cutoff offers another route: firms just either side of it are almost twins in size.

a firm just below and a firm just above have nearly the same size

one is a member, the other is not

comparing the two sides at the cutoff is the regression discontinuity design

f u n d   o w n e r s h i p   ( p e r c e n t   o f   s h a r e s ) ,   k =  0

simulated

almost twins

members

non-members

cutoff

size: log market value minus cutoff

// navy dots are members, grey dots non-members, and the amber line marks the cutoff,

s   −i

c = 0

. the firms are simulated.

### RDD: the setting on our firms  
*[L11 · slide 44]*

the design needs one year of data, and three things measured on every firm.

s  i size  : log market value at the ranking date, before the index starts

running variable cutoff sits at

x = 0

x   =i

s   −i

c

: size minus the cutoff  , so the

c

outcome  : fund ownership in the first index year, after the ranking date

y  i

k = 0

,

// here   is a firm and   is event time, the years from the index start. the firms are simulated.

k

i

### regression discontinuity  
*[L11 · slide 45]*

RDD: the rule decides who joins.

with   measured, membership is a known function of it.

x  i

Sharp rule.

d   =i

1(x   ≥i

0)

: member, at or above the cutoff.

d   =i 1 below it

d   =i

0

: non-member,

RDD needs a variable that decides treatment and that we see on both sides of the cutoff

a 0/1 treatment alone is not a running variable

//

1(A)

is 1 if   holds and 0 otherwise. in a fuzzy design, crossing only changes the probability of membership.

A

### RDD: ownership against size, step 1 of 3  
*[L11 · slide 46]*

draw the outcome against the running variable: one year, the firms around the cutoff.

step 1, the dots. each navy dot is the mean ownership of the firms in one size bin. the grey points behind are single firms. ownership rises with size on both sides, and the dots step up at the cutoff.

f u n d   o w n e r s h i p   ( p e r c e n t   o f   s h a r e s ) ,   k =  0

simulated

non-members

cutoff

members

size: log market value minus cutoff

// the firms are simulated, at

k = 0

.   is size minus the cutoff, and the amber line marks

x

x = 0

.

### RDD: ownership against size, step 2 of 3  
*[L11 · slide 47]*

the dots rise with size, so each side gets its own straight line.

step 2, two lines. one line is fitted to the firms within a distance   below the cutoff, one to the firms within   above. each line is read at

x = 0

.

h

h

f u n d   o w n e r s h i p   ( p e r c e n t   o f   s h a r e s ) ,   k =  0

simulated

non-members

cutoff

members

size: log market value minus cutoff

w i n d o w

x |  | ≤

, h h

=   0 . 5 0

//   is the bandwidth: how far from the cutoff we look. the shaded band holds the firms with

h

∣x  ∣ ≤i

h

, here

h = 0.50

.

### RDD: ownership against size, step 3 of 3  
*[L11 · slide 48]*

the two lines reach the cutoff at different heights.

step 3, the jump. the gap between the two lines at , 6.0 points with the estimate the true effect of 5.0: the 95% interval, 3.97 to 8.06, contains it.

is . this is close to

h = 0.50

τ^RD

x = 0

f u n d   o w n e r s h i p   ( p e r c e n t   o f   s h a r e s ) ,   k =  0

simulated

non-members

cutoff

members

j u m p

τ ˆ R D

=   6 . 0

size: log market value minus cutoff

w i n d o w

x |  | ≤

, h h

=   0 . 5 0

//

τ^RD

is the estimated jump, in percentage points. the true effect   is known only because the firms are simulated.

τ

### RDD: why lines and not two averages?  
*[L11 · slide 49]*

a simpler idea: inside a window, here two average ownerships.

h = 1.00

, subtract the

averages differ by 8.3, lines jump by 5.8, true effect 5.0

the averages keep the rise of ownership with size

the lines remove the slope; the jump is what is left

f u n d   o w n e r s h i p   ( p e r c e n t   o f   s h a r e s ) ,   k =  0

simulated

b a n d w i d t h h

=   1 . 0 0

lines: jump τ ˆ R D   =   5 . 8

means: gap

8.3

512 firms left 410 right

size: log market value minus cutoff

// dashed segments are the two averages, solid lines are the fits. the lines control for size through their shape, which matters least near

the cutoff.

### regression discontinuity  
*[L11 · slide 50]*

RDD: the regression behind the two lines.

both lines come from one OLS regression on the firms inside the window.

y   =i

a

+

τ d  i

+

b  x1 i

+

b   d  x i i 2

+

e  , i

∣x  ∣ ≤ i

h

left level

jump

left slope

change in slope

below the cutoff,

d   =i

0

: the line

a + b x 1 i

above the cutoff,

d   =i

1

: the line

(a + τ ) + (b +1

b  ) x i 2

at

x   =i

0

the two lines differ by  , so   is the estimate

τ^

τ

h

τ^RD

e  i

y  i

//   is ownership at linear regression.

k = 0

x  i

,   is size minus the cutoff,   the bandwidth,   is 1 for a member and   is the error. this is a local

d  i

### RDD: what must hold, continuity  
*[L11 · slide 51]*

when is the jump the effect of the index? when nothing else changes at the cutoff.

Continuity.  with or without the index, mean ownership would change smoothly with size through the cutoff: and E[y  (1) ∣ i

have no jump at

E[y  (0) ∣ i

. then

x   =i

x  ]i

x  ]i

0

τ

=RD E[ y  (1) −i

y  (0) ∣ i

x   =i

0 ]

continuity is about what firms would have without the index

a jump in the observed   is the effect; not jump

y

y(0)

and

y(1)

must

//

y  (1) i

and

y  (0) i

are ownership with and without the index. nothing else also means no other rule at this cutoff.

### regression discontinuity  
*[L11 · slide 52]*

RDD: as good as random near the cutoff.

why would continuity hold? near the cutoff, the side a firm lands on is close to luck (Lee, 2008).

market values move every day, so a firm cannot set its value precisely at the ranking date

then, near the cutoff only, which side a firm lands on is close to a coin flip

if firms know the rule and can push their value across, continuity can fail

// the argument is local: it covers only the firms near the cutoff  .

c

### regression discontinuity  
*[L11 · slide 53]*

RDD: checks on our firms.

we cannot see continuity, so we look for signs that it fails.

density: no pile above the cutoff: 55 below, 47 above

past ownership: no jump at

k = −1

, 0.95 with SE 1.00

fake cutoffs: five of the six intervals include zero

density: 55 below, 47 above

ownership the year before

fake cutoffs

simulated

jump 0.95

(SE 1.00)

size minus cutoff

size minus cutoff

cutoff tried

// the jump also holds across bandwidths:

h = 0.25

give 5.14, 6.02, 5.79, and every 95% interval contains the true 5.0. the firms

are simulated.

### RDD: the gap, with the estimate at the cutoff  
*[L11 · slide 54]*

the three checks show no clear failure. back to the gap: where does the RDD estimate sit?

h = 0.50

the RDD bar. 6.0 with 5.0. its 95% interval, 3.97 to 8.06, is much wider than the DiD one, 4.58 to 5.07: the RDD uses one year and only the firms near the cutoff, 258 below and 223 above.

, close to the true effect of

t r u e   e f f e c t τ

( k n o w n   o n l y   b e c a u s e   s i m u l a t e d )

naive gap

coin flip

after minus before

DiD

R D D   ( h

=   0 . 5 )

effect (percentage points)

simulated

6.0

// bars are in percentage points, with 95% intervals. the true effect is known only because the firms are simulated.

ATT 5.0selection bias 7.4true effect 5.0common shock 5.412.45.510.44.8

### RDD: the effect at the cutoff  
*[L11 · slide 55]*

RDD uses only firms near the cutoff, so whose effect is let the effect grow with size.

τ

RD

?

τ

is the effect at the cutoff, not

RD for the largest firms

τ

=RD

5.00 here estimate 6.02 (SE 1.04)

, the ATT 6.80, the RDD

with the same effect for every firm, as on our main firms, the two coincide

f u n d   o w n e r s h i p   ( p e r c e n t   o f   s h a r e s ) ,   k =  0 x [  ( 1 ) ∣ E y ] with the index

effect grows with size

simulated

E y x [  ( 0 ) ∣ ] without

members' average

6.8

at the cutoff

size: log market value minus cutoff

// navy is

E[y(1) ∣ x]

, mean ownership with the index. amber is

E[y(0) ∣ x]

, without it.


## DiD against RDD

### DiD against RDD  
*[L11 · slide 56]*

DiD against RDD: difference-in-differences.

two designs replaced the coin flip. first, difference-in- differences (DiD), in five rows.

compares

the members’ change with the non-members’ change, before and after the start

must hold

parallel trends: without the index, both groups would change equally

p i h s r e n w o

check

pre-trends: the ownership gap stays roughly constant before the start

event time

breaks it

a change that hits only one group at the same time

data

both groups observed before and after the start

// the estimate is

=β^3

−yˉ11 (

) −yˉ10

(

−yˉ01

)yˉ00

, with

yˉDP

the mean of group   in period  .

D

P

### DiD against RDD: regression discontinuity  
*[L11 · slide 57]*

second, regression discontinuity design (RDD), in the same five rows.

compares

firms just above and just below the cutoff, in one year

must hold

continuity: with or without the index, mean ownership is smooth in size at the cutoff

p i h s r e n w o

check

firm density, past ownership, fake cutoffs, several bandwidths

breaks it

firms sorting around the cutoff, or another rule at the same cutoff

data

a running variable, a known cutoff and many firms near it

// the estimate is

τ^RD

, the jump between the two fitted lines at the cutoff,

x = 0

.

size minus cutoff


## the gap and further reading

### the gap and further reading  
*[L11 · slide 58]*

causality: the gap, with every design.

the day opened with one gap. every comparison since then, on one axis.

naive gap

coin flip

t r u e   e f f e c t τ

( k n o w n   o n l y   b e c a u s e   s i m u l a t e d )

ATT 5.0

selection bias 7.4

12.4

5.5

after minus before

true effect 5.0

common shock 5.4

10.4

DiD

DiD, members already drifting up R D D   ( =   0 . 5 ) h RDD, firms below move above the cutoff

effect (percentage points)

simulated

// red is what each comparison adds to the true effect; the last two bars are designs whose assumption fails. the coin flip estimates the

ATE, DiD the ATT, and RDD

τ

=RD E[y(1) − y(0) ∣ x = 0]

, the effect at the cutoff.

### further reading: books, surveys and RDD  
*[L11 · slide 59]*

Angrist and Pischke (2009), Mostly Harmless Econometrics, Princeton University Press

Cunningham (2021), Causal Inference: The Mixtape, Yale University Press

Roberts and Whited (2013), Endogeneity in empirical corporate finance, Handbook of the Economics of Finance 2A, 493 – 572

Imbens and Lemieux (2008), J. Econometrics 142(2), 615 – 635: regression discontinuity, a guide to practice

Lee and Lemieux (2010), J. Economic Literature 48(2), 281 – 355: regression discontinuity in economics

Thistlethwaite and Campbell (1960), J. Educational Psychology 51(6), 309 – 317: the first RDD

McCrary (2008), J. Econometrics 142(2), 698 – 714: the density test

### further reading: the other designs  
*[L11 · slide 60]*

Rubin (1974), J. Educational Psychology 66(5), 688 – 701: potential outcomes

Imbens and Angrist (1994), Econometrica 62(2), 467 – 475: local average treatment effects

Li and Zhao (2006), J. Empirical Finance 13(3), 351 – 370: propensity score matching

Card and Krueger (1994), American Economic Review 84(4), 772 – 793: a classic DiD

Bertrand, Duflo and Mullainathan (2004), Quarterly J. Economics 119(1), 249 – 275: standard errors in DiD

Arkhangelsky, Athey, Hirshberg, Imbens and Wager (2021), American Economic Review 111(12), 4088 – 4118: synthetic DiD

next: the review class.


## appendix

### appendix: index  
*[L11 · unnumbered]*

A.1 the omitted-variable bias formula

A.2 measurement error and attenuation

A.3 the Hausman idea

A.4 Granger causality is prediction

A.5 the same split with the ATU

A.6 which average each design recovers

A.7 the Wald ratio and LATE

A.8 propensity score and overlap

A.12 RDD: bandwidth choice and robust intervals

A.13 RDD: fuzzy RDD as instrumental variables

A.14 gatherings and infections

A.15 finance questions are about changes

A.16 the 2021 Nobel prize in economics

A.17 IV: a variable that moves only membership

A.9 when firms start in different years

A.18 RDD: past ownership must not jump

A.10 clustered standard errors

A.11 RDD: density tests

A.19 RDD: no jump at fake cutoffs

A.20 RDD: firms that move across the cutoff

A.21 RDD: the estimate across bandwidths


## Appendix (technical details)

### A.1 the omitted-variable bias formula  
*[L11 · A.1]*

the main slide gave the sign rule, bias regressions show where it comes from.

= γ × δ

. three

long:  y   =i

α + τ d   +i

γs   +i

e i

size on membership:  s   =

i

π + δd   +i

v  i

substitute the second into the first to get the short regression, the one without size:

y   =i

(α + γπ) + (τ + γδ) d   +i

(γv   +i

e  )i

the short slope is the bias

τ + γδ

: the effect   of membership plus

τ

is 0 or 1, so   is the mean size of members minus that of

δ

d  i non-members

//   is the size of firm  , and   and   are errors. the OLS estimates satisfy the same equation exactly in every sample.

e  i

v  i

s  i

i

### A.2 measurement error and attenuation  
*[L11 · A.2]*

noise in the regressor shrinks the slope. the reason is one substitution.

the model holds for the true

∗ X  i

, but we observe

X   =i X   +i

∗ w  i

:

y   =i

α + βX   +i

∗

ε     ⟹ i

y   =i

α + βX   +i

(ε   −i

βw  )i

w  i the new error contains  , which is also part of  : endogeneity. in large samples the OLS slope is

X  i

β ×

2 σ  ∗ 2 σ   + σ w

2 ∗

the fraction is between 0 and 1, so the slope keeps its sign but shrinks toward zero.

//   is the variance of

2 σ  ∗

∗ X  i

2 σ  w

and   that of the noise  , which is unrelated to

w  i

∗ X  i

and  .

ε  i

### A.3 the Hausman idea  
*[L11 · A.3]*

the comparison of two estimates of one slope   has a name: the Hausman test.

β

the two: OLS, and instrumental variables (IV), which uses only the part of   moved by the instrument.

X  i

if

E(ε   ∣i X  ) =i

0

β : both are close to  ; OLS is more precise

if it fails and the instrument is valid: only IV stays close, so the two drift apart

a gap large against its standard error (SE) rejects the assumption

H =

β^IV ( Var β^IV (

−

) −

2

β^OLS ) Var β^OLS (

)

// under the assumption,   is approximately

H

2 χ (1)

. the test is only as good as the instrument (Hausman, 1978).

### A.4 Granger causality is prediction  
*[L11 · A.4]*

the word “causality” also names a forecasting idea, Granger causality. it answers a different question from today’s.

y   =t

ϕ   +0

p

∑ j=1

ϕ   y j

t−j

+

p

∑ j=1

ψ   x j

t−j

+

e  , t

H   :

0 ψ   =1 ⋯ = ψ   =p

0

Granger causality asks whether  ’s past improves the forecast of

y

x

nothing today is a forecast: the question is what   would be if   changed

d

y

umbrella sales in the morning help forecast accidents in the afternoon. banning umbrellas prevents none

e  t //   is the number of lags and   the forecast error. rejecting

p

H  0

means   Granger-causes  .   is the treatment. source: Granger (1969).

y

d

x

### A.5 the same split with the ATU  
*[L11 · A.5]*

the observed difference   also splits a second way: add and subtract the index.

Δ , what non-members would hold with

E[y(1) ∣ d = 0]

Δ =

E[y(1) − y(0) ∣ d = 0]

+

E[y(1) ∣ d = 1] − E[y(1) ∣ d = 0]

ATU

selection bias in y(1)

the ATE is the average of the two group effects, each weighted by its share of firms:

ATE = p ATT + (1 − p) ATU,

p = P (d = 1)

: naive gap 12.4 = ATT 5.0 + on our simulated firms at selection bias 7.4 = ATU 5.0 + its bias 7.4, and ATE 5.0 = 0.315 × 5.0 + 0.685 × 5.0.

k = 0

//   is the share of members. both splits hold exactly in any sample.

p

### A.6 which average each design recovers  
*[L11 · A.6]*

in a simulation with the same draws, the effect grows with size and the averages differ: members’ share.

ATE = p ATT + (1 − p) ATU

, with   the

p

each design lands within two standard errors of its own average: the coin flip near the ATE, DiD near the ATT, RDD near the effect at the cutoff.

simulation where the effect grows with size

value

SE

ATE (all firms)

ATT (members)

ATU (non-members)

effect at the cutoff

coin flip

DiD

RDD (h = 0.50)

### A.7 the Wald ratio and LATE  
*[L11 · A.7]*

with a 0/1 instrument  , instrumental variables (IV) divide the change in   (reduced form) by the change in (first stage).

y

Z

d

sort firms by how   responds to  : always, never, compliers (d = Z)

(d = 1 − Z)

, defiers

Z

d

independence and exclusion: always and never members add nothing to the change in y

monotonicity (no defiers): the ratio is the effect among compliers, the local average treatment effect (LATE)

E[y ∣ Z = 1] − E[y ∣ Z = 0] E[d ∣ Z = 1] − E[d ∣ Z = 0]

=

P (complier) E[y(1) − y(0) ∣ complier] P (complier)

=

LATE

// with defiers, their effects enter with a minus sign (Imbens and Angrist 1994). a weak first stage makes IV unstable and pulls it

toward OLS.

### A.8 propensity score and overlap  
*[L11 · A.8]*

matching compares each member with non-members alike on observed traits  ; the propensity score reduces many traits to one number.

X

if membership is unrelated to unrelated given

alone

e(X)

y(0)

given  , it is also

X

so members and non-members with the same

e(X)

can be compared

overlap needs

0 < e(X) < 1

; no matching method can create it

e(X) = P (d = 1 ∣ X),

on our firms: e(s) = 1(s ≥ c)

//   is log market value at the ranking date and   the cutoff. sources: Rosenbaum and Rubin (1983); Li and Zhao (2006).

s

c

### A.9 when firms start in different years  
*[L11 · A.9]*

with one start year, the two-by-two table and the regression with firm and year dummies agree. with several, not always.

the dummy regression then uses treated firms as controls

some weights can be negative, which matters when effects grow over time

newer estimators use never-treated or not-yet-treated firms as controls

// Goodman-Bacon (2021) and de Chaisemartin and D’Haultfœuille (2020) show these weights. Callaway and Sant’Anna (2021) propose one fix.

### A.10 clustered standard errors  
*[L11 · A.10]*

a firm’s ownership moves slowly, so the variance   lets errors correlate within each firm.

V

=V

′ (X X)

−1

G

(

∑ g=1

′ ′ u^gu^g X g

X  )

g

′ (X X)

−1

β^3 SE of   clustered by firm: 0.126, with or without firm dummies

with firm dummies, conventional SE 0.083: too small, it ignores persistent noise

without them, conventional SE 0.199: too large, it treats firm levels as noise

// each firm   is a cluster with rows

g

X  g

and residuals  , and   is the number of firms (Bertrand, Duflo and Mullainathan 2004).

u^g

G

### A.11 RDD: density tests  
*[L11 · A.11]*

the density check as a formal test: is the density of the running variable   continuous at the cutoff?

x

H   : 0

θ = ln f −+

ln f =−

0,

f =+

f (x),

lim x↓0

− f =

f (x)

lim x↑0

McCrary (2008) fits a line to histogram bin heights on each side, then divides   by its SE

θ^

Cattaneo, Jansson and Ma (2020): the same test with no bins to choose

rejecting since moves both ways can cancel

H  0

points to sorting; not rejecting is weaker,

f

//   is the density of  , size minus the cutoff, and SE is the standard error. the cutoff.

x

f +

and

f −

are its limits just above and just below

### A.12 RDD: bandwidth choice and robust intervals  
*[L11 · A.12]*

the bandwidth   trades bias against variance. a data-driven choice minimises the mean squared error (MSE) of

τ^RD

:

h

MSE(h) ≈ B h +2 4

V nh

⇒

h =∗

1/5

V 4B n2

)

(

a line misses a curved V /(nh) variance is about

E[y ∣ x]

by a bias of about

Bh2

; the

h∗

at   the bias is half the standard error (SE), so the usual 95% interval covers less often

Calonico, Cattaneo and Titiunik (2014) subtract the estimated bias and widen the SE

//   is the number of firms, and   and   scale the bias and the variance. our simulated

B

V

n

E[y(0) ∣ x]

is a straight line, so

B = 0

.

### A.13 RDD: fuzzy RDD as instrumental variables  
*[L11 · A.13]*

in a fuzzy design, crossing the cutoff raises the probability of membership by less than one:

τ   =F

x↓0

lim   E[y ∣ x] − lim E[y ∣ x] lim   E[d ∣ x] − lim E[d ∣ x]

x↑0

x↓0

x↑0

numerator: the jump in ownership. denominator: the jump in the share of members, which is 1 under the sharp rule

this is instrumental variables (IV): the side of the cutoff, z   =i

, is the instrument for

1(x   ≥i

d  i

0)

is a local average treatment effect (LATE): the effect for

τ  F firms that are members because they crossed

// it needs a jump in membership, monotonicity (crossing never makes a firm leave) and exclusion (crossing changes ownership only through membership).

### A.14 gatherings and infections  
*[L11 · A.14]*

here there is no third variable: the two variables may drive each other.

a government asks: if we limit public gatherings (bars, hockey games, cinemas), how does the daily infection rate change?

theory 1: gatherings cause infections, so a limit lowers the infection rate

theory 2: infections empty the gatherings, so a limit changes little

the data show one correlation, and it mixes both arrows

// this is reverse causality: the outcome also drives the variable we wanted to change.

### A.15 finance questions are about changes  
*[L11 · A.15]*

most decisions in finance ask the causal question: what would happen if we changed something?

a firm: cross-list our shares? buy back shares or raise dividends?

a regulator: stricter disclosure rules? central clearing of trades?

an investor: do funds with higher fees earn more? does transparency raise liquidity?

// cross-listing means the same shares trade on a second exchange. central clearing puts one third party between every buyer and seller.

### A.16 the 2021 Nobel prize in economics  
*[L11 · A.16]*

learning effects from data nobody randomized earned the prize of 11 October 2021.

one half to David Card “for his empirical contributions to labour economics”

the other half jointly to Joshua Angrist and Guido Imbens “for their methodological contributions to the analysis of causal relationships”

Card used natural experiments; Angrist and Imbens showed what instrumental variables (IV) estimate when effects differ

// a natural experiment is an event that assigns a change as if by chance. none of the three invented difference-in-differences or regression discontinuity.

### A.17 IV: a variable that moves only membership  
*[L11 · A.17]*

without a coin flip, instrumental variables (IV) use an instrument   that moves membership as if by chance.

Z

relevance:   moves membership  , Cov(Z, d) = 0

Z

d

exclusion:   reaches ownership   only through

d

Z

y

independence:   is as good as random, so

Cov(Z, u) = 0

Z

exclusion is argued, never tested with one instrument.

//   stands for unseen causes of both membership and ownership.

u

u n s e e n   u

m o v e s   d

Z

d

y

no direct path

### A.18 RDD: past ownership must not jump  
*[L11 · A.18]*

the second check in detail: a jump in a trait fixed before the index means the two sides already differed.

the trait: fund ownership the year before the index, k = −1

our firms: a jump of 0.95 with SE 1.00, within noise of zero

the variant with movers: 4.71 with SE 0.95. the movers were firms that funds already held more of

f u n d   o w n e r s h i p   a   y e a r   b e f o r e   t h e   i n d e x ,   k =  − 1

simulated

main simulation: τ ˆ R D   =   0 . 9 5   ( S E   1 . 0 0 ) firms below move above: τ ˆ R D   =   4 . 7 1   ( S E   0 . 9 5 )

// navy shows our firms and red the variant with movers. the lines are the same local linear fit, with

h = 0.50

.

−1.00 −0.75 −0.50 −0.25 0.00 0.25 0.50 0.75 1.00

size: log market value minus cutoff

### A.19 RDD: no jump at fake cutoffs  
*[L11 · A.19]*

the third check in detail: where no rule applies, the same regression should find no jump.

move the cutoff to fake values and repeat the regression, using firms on one side of the real cutoff only

five of the six intervals include zero. the one at does not: −4.62 with SE 1.80

x = 1.5

six intervals at 95%: one chance miss is not rare, and the simulation has no jump there

RDD estimate and 95% interval (points)

simulated

real cutoff

grey: fake

cutoffs, firms

on one side only

// navy is the real cutoff. each fake cutoff uses members only or non-members only. bars are 95% intervals.

−1.5 −1.0 −0.5 0.0

cutoff tried (log units from the real cutoff)

### A.20 RDD: firms that move across the cutoff  
*[L11 · A.20]*

the first check in detail: what does the density look like when firms can choose their side?

left, our firms: 55 below, 47 above

firms per bin of 0.1

main simulation

right: 43 firms that know the rule move up

=τ^RD then effect 5.0

9.5

, true

simulated

firms just below move above

43 firms moved τ ˆ R D   =   9 . 5 =   5 . 0

t r u e τ

// a smooth density does not rule out sorting: moves both ways can cancel. movers bias they join.

τ^RD

when their

y(0)

differs from that of the firms

size: log market value minus cutoff

size: log market value minus cutoff

### A.21 RDD: the estimate across bandwidths  
*[L11 · A.21]*

the estimate used one bandwidth  . a credible estimate does not hinge on that choice.

h

h

small  : the firms are more alike, but they are few, so the SE is large

h

large  : more firms, but the straight line must hold further from the cutoff

h = 0.25 give 5.14, 6.02, 5.79; every interval contains the true 5.0

RDD estimate and 95% interval (points)

simulated

true e f f e c t   τ

n a v y : h

=   0 . 2 5 ,   0 . 5 0 ,   1 . 0 0

b a n d w i d t h h

( l o g   u n i t s   o f   s i z e )

// bars are 95% intervals. we fit straight lines, never high-order polynomials (Gelman and Imbens, 2019).
