# Technical note on displacement reduction

The positions in [Table 1](caption.md) were rounded to the nearest micrometre once, at export. No finer record survives. In the first test row the left contrast is (32 − 26 − 20 + 30)/4 = 4 micrometres and the right contrast is (58 − 16 − 14 + 52)/4 = 20 micrometres. The four coefficients have absolute values summing to one. Thus the worst contribution of digitization to either contrast is 0.5 micrometre, even if the rounding errors follow the signs of the coefficients. Taking a mean or a half-difference of the contrasts retains that bound.

Let T be true midpoint travel and Y the true rotational contribution at the right flag, both after reversal reduction. With fixed fractional scale errors eL and eR, the indicated contrasts before rounding effects are

L = (1 + eL)(T − Y)

R = (1 + eR)(T + Y).

The common reference checks allow either error to lie between −0.02 and +0.02. In particular one can bracket a true end contrast by first allowing for the last digit in the indicated contrast and then dividing by the permissible scale factors. These operations apply separately at each end. There is no evidence that scale errors average away across bridges.

For T = 0 the indicated mean before rounding is (eR − eL)Y/2. Its magnitude cannot exceed 0.02 times the magnitude of Y. The corresponding indicated half-difference has magnitude at least 0.98 times that of Y. For an observed half-difference D the resulting upper limit on absolute apparent midpoint travel in micrometres is

0.5 + 0.02 (|D| + 0.5)/0.98.

This conservative calculation permits the rounding contributions to the two summaries to take their worst values separately. It covers neither a changing origin nor physical translation caused by an applied moment through the suspension.

For the within-bridge comparison the six midpoint differences in micrometres are 12, 10, 14, 12, 11 and 13. The squared residuals about their mean sum to 10 square micrometres. Dividing by five and taking the square root gives the sample standard deviation. Dividing that result by the square root of six gives a standard error of 0.58 micrometre under independent sampling of assemblies with common variance.
