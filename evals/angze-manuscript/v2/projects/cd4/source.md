# Larch workshop archive | numerical design study

All names, calculations and records belong to a fictional study. Dates refer to one spring. The bundle follows drawer order.

### H7 | 21 May | service desk

“Your slope fails my difference test.” At centre 0.95, width 0.02, the service desk differenced the returned mapped compliance at offsets plus and minus e, dividing the difference by 2e. Rebuild the map at both arguments, keeping order 16. With e equal to 0.001, 0.00001 and 0.0000001, the readings were −0.363615024, −0.363614412 and −0.363614411. At centre 0.25 the same sequence gave −4.190428067, −4.190434010 and −4.190434011. Last digits vary by arithmetic. These are diagnostics paid for separately. The original ticket accused the gradient programmer of dropping a minus sign.

### B2 | 3 April | drawing office

Larch is a compliant arm for a tabletop curve tracer. Idealise its backbone as a unit cantilever clamped at x=0 under a transverse unit force at x=1. Small deflections, linear bending, no shear or joint compliance. In scaled units the prescribed inverse bending rigidity is a uniform one plus a flexible contribution

f(x;c,h) = h / ((x−c)²+h²).

The design parameter translates the centre c along the beam at fixed positive half-width h. Only material inside [0,1] contributes. Do not renormalise the truncated profile. The bending moment is 1−x. By unit load work the variable compliance C is the integral of g(x)f over this interval with g=(1−x)². Total compliance adds 1/3. D means ∂C/∂c. These dimensionless fields are manufactured functions for a solver trial. There are no manufactured arms or measured stiffnesses. A larger c moves the soft region toward the pen. The clamp can cut off much of that region.

### K4 | 27 May | copied from the refinement ledger

Signed errors (estimate less reference), mapped formulas only. Columns after n are compliance, integrated derivative, derivative of moving sum. Width 0.02 throughout. Extra orders were run after the primary sheet was closed.

    c     n       EC           EI           EM
    .25   8      .000595268  -.00778975   -.0190551
    .25  32     -.00000190228 -.00000125347 .000015008
    .50   8     -.00416928   -1.78e-10    -.0166505
    .50  32     -.000000326447  1.1e-14   -.0000013037
    .95   8     -.00761256    .0106051     .0133695
    .95  32     -.00000750692 .00000274449 .0000514198

At .25 the order-eight compliance error once looked encouraging enough to close the ticket. Nobody had yet checked its slope. No nested reuse between orders.

### D9 | 12 April | sealed trial card, before any production evaluations

Forecast by Mira Vale, numerical analyst. “At sixteen stations, changing variables and integrating the physical derivative will keep absolute slope error at or below 0.001 on every drawing in the sheet. Differentiating the changed-variable sum will meet that same requirement everywhere too. Direct sampling on the beam will reverse the sign at least once.” Score each proposition separately. Sheet fixed today as the Cartesian product of c in {0.02, 0.25, 0.50, 0.73, 0.95} and h in {0.02, 0.08}. No averaging across drawings. A sign reversal means strictly opposite signs. The forecast did not address compliance accuracy.

The design desk uses D to choose a local direction of decreasing compliance and requires the stated absolute accuracy for step sizing. The software desk also has a mode promising a tangent to the actual returned mapped compliance function. For that mode internal consistency is mandatory in addition to the same physical accuracy. Treat the discrete formula in real arithmetic when defining its tangent. No alternate compliance function can be substituted in that mode. A missed requirement sends the drawing for further calculation.

### F3 | 8 May | routine book

All rules use Gauss–Legendre nodes s and weights w on [0,1], sum of weights one. In binary64, for i=0 through n−1 start z=cos(π(i+0.75)/(n+0.5)). Apply twelve Newton updates for P_n(z)=0 using P_0=1, P_1=z,

    j P_j = (2j−1) z P_(j−1) − (j−1) P_(j−2)
    d = n (P_(n−1) − z P_n)/(1−z²).

Use s=(1+z)/2 and w=1/((1−z²)d²) with the last update's derivative. Sum in increasing i, ordinary addition. Differences at roundoff from recomputing d are immaterial.

For fixed_C use x=s, W=w f(x). For mapped_C set k=1−c, A=−atan(c/h), B=atan(k/h), L=B−A, y=A+sL, x=c+h tan(y), W=wL. Both sum Wg. For fixed_D and mapped_D multiply each corresponding summand by 2(x−c)f(x)/h before accumulation. The latter is called I in notebooks. For moving_D (M) differentiate mapped_C at fixed s,w, including changes of L and x. A'=−h/(h²+c²), B'=−h/(h²+k²). In the code x'=1+((1−s)A'+sB')/f(x). Both mapped slopes share the very same compliance samples. Each station allows the profile, polynomial and their analytic derivatives together. Charge by distinct beam locations per drawing, with elementary map operations free. No claim about elapsed time. Exact answers are excluded as production candidates because the eventual field may come from a numerical model.

### N6 | 1 June | thinner insert, exploratory

Same definitions, h=0.002. For each line read c, n, signed I error, signed M error.

    .02 16  -.00349353  -.000740901
    .25 16  -.00209569  -.00767262
    .73 16   .00193059  -.000825960
    .02 32  -.000732227  .000178536
    .25 32  -.000454922 -.000836808
    .73 32   .000422485 -.000778475

At .02 the reference D is now about −0.992129. The team asked whether the apparent advantage near the clamp at this width extends to all intermediate widths. No sweep was made. In the angular coordinate, tan has poles immediately outside the limiting interval as h tends to zero for an interior centre. A smooth real integrand alone gives no uniform resolution guarantee.

### A5 | 18 April | reference algebra, second copy

Set R=ln((k²+h²)/(c²+h²)). Integrating the constant, linear and quadratic terms in x−c gives

    C = (k²−h²)L − khR + h
    D = −A' − 2kL + hR.

An independent route uses ∂c f = −∂x f and integration by parts. Keep the clamp term. The residual integral uses g' instead of g and can itself be evaluated with W=wL. Call this reduced estimate J. At c=.5 its order-eight error was below 2e−15. At c=.25, h=.02, order sixteen it missed by −0.000472506, just like I to the digits printed. Both checks used width .02. To investigate that coincidence write I's angular integrand as (k−h tan y)² sin(2y)/h and subtract g'(x). Use tan² y sin(2y)=2 tan y−sin(2y). Check what remains under reflection about y=0 and what a finite Gaussian rule really integrates exactly.

### G1 | 16 May | export slip

observations.csv holds the locked sixteen-point sheet, one row per design. C and D are analytic references. Other fields are raw estimates rounded to twelve decimal places. A duplicate log for the quarter position on the narrow primary sheet says “direct +45.68515, target −4.19086.” At the very endward position on that sheet the direct compliance differs by only about 0.0001253. For interpreting node placement, the two fixed stations bracketing .25 are approximately .191062 and .270992. Sampling the steep derivative on opposite sides need not cancel. A poor computed slope could also arise from an incorrect analytic reference, which prompted the independent algebra check.

### L2 | 29 May | legacy adapter margin

An older interface supplies f values and g' but no profile derivatives. It can use J. It bills a separate station for each endpoint value of f actually queried, even if available by a simple formula. Analytic map parameters and their derivatives are free, but the adapter contract explicitly bills the nonzero boundary contribution as a query even if obtained from a map derivative. Zero coefficients may be eliminated. The sixteen-location cap still includes all interior stations. For the quarter position at width .02 the adapter recorded its interior sum alone at order fifteen as −4.5094 (rough handwritten estimate, unverified). Recompute from the rule before using that entry. No extra charge for polynomial factors. This adapter is outside the sealed comparison.
