# Notation and Mathematical Background

This appendix fixes the notation used in the book and reviews the mathematics that the chapters assume. It is a refresher, not a course: each topic is stated, illustrated with one small example, and tied to the chapters that use it.

## A.1 Notation

| Symbol | Meaning |
|---|---|
| $x$, $x_j$ | a feature vector for one patient; its $j$-th entry |
| $X$ | a matrix of features with one row per patient, or a random feature vector |
| $y$, $Y$ | an outcome; the outcome as a random variable |
| $n$, $d$ | number of examples; number of features |
| $\theta$, $w$, $b$ | model parameters; weights; intercept |
| $\hat{p}$, $\hat{\theta}$ | an estimate (the hat denotes "estimated from data") |
| $\Pr(A)$, $\Pr(A \mid B)$ | probability of $A$; probability of $A$ given $B$ |
| $\mathbb{E}[Y]$, $\text{Var}(Y)$ | expected value (mean) and variance of $Y$ |
| $\sigma(z)$ | the logistic function $1/(1 + e^{-z})$ |
| $\ln$, $\log_2$ | natural logarithm; logarithm to base 2 |
| $\sum_{i=1}^{n}$, $\prod_{i=1}^{n}$ | sum and product over $i$ from 1 to $n$ |
| $\mathbb{1}[\cdot]$ | indicator: 1 if the statement is true, 0 otherwise |
| $Y(a)$ | potential outcome under action $a$ |
| $T$, $S(t)$, $h(t)$ | time to event; survival function; hazard |
| $\arg\min_\theta$ | the value of $\theta$ at which the expression is smallest |

Vectors are columns unless stated. $x^{\top}$ is the transpose of $x$, so $w^{\top}x = \sum_j w_j x_j$.

## A.2 Probability

**Events and conditional probability.** The probability of $A$ given $B$ is $\Pr(A \mid B) = \Pr(A \text{ and } B)/\Pr(B)$. If 30 of 200 patients have a mutation and 12 of those 30 respond to a drug, then $\Pr(\text{response} \mid \text{mutation}) = 12/30 = 0.4$.

**The law of total probability.** A probability can be assembled from its values within subgroups: $\Pr(A) = \sum_k \Pr(A \mid B_k)\Pr(B_k)$ when the $B_k$ are mutually exclusive and cover all cases. This identity underlies standardization (Chapters 20 and 21).

**Bayes' rule** reverses a conditional probability:

$$
\Pr(B \mid A) = \frac{\Pr(A \mid B)\,\Pr(B)}{\Pr(A)}.
$$

With a disease prevalence of 1%, a test sensitivity of 90% and specificity of 95%, the probability of a positive test is $0.9 \times 0.01 + 0.05 \times 0.99 = 0.0585$, and the probability of disease given a positive test is $0.009/0.0585 = 0.154$. Chapter 6 is built on this calculation.

**Independence.** $A$ and $B$ are independent if $\Pr(A \text{ and } B) = \Pr(A)\Pr(B)$. Measurements on the same patient, slide or donor are generally *not* independent, a fact with consequences in Chapters 5, 9 and 12.

**Odds.** The odds of an event with probability $p$ are $p/(1-p)$; the log-odds, or logit, is $\ln(p/(1-p))$. An odds ratio compares the odds in two groups.

## A.3 Random variables and estimation

**Expectation and variance.** The expected value $\mathbb{E}[Y]$ is the long-run average of $Y$. The variance $\text{Var}(Y) = \mathbb{E}[(Y - \mathbb{E}[Y])^2]$ measures spread, and its square root is the standard deviation. For a binary variable with $\Pr(Y = 1) = p$, the mean is $p$ and the variance is $p(1-p)$.

**The standard error** is the standard deviation of an estimate across hypothetical repetitions of a study. For a proportion estimated from $n$ independent observations it is approximately $\sqrt{p(1-p)/n}$. With $p = 0.2$ and $n = 100$ this is 0.04. The formula assumes independence; with clustered data the effective $n$ is smaller (Section 29.4).

**Confidence intervals.** A 95% confidence interval is a range produced by a procedure that covers the true value in 95% of repetitions. The simple interval for a proportion, $\hat{p} \pm 1.96 \times \text{SE}$, behaves poorly for small samples or extreme proportions; Chapter 22 uses the Wilson interval, and Chapter 5 the bootstrap.

**Hypothesis tests and p-values.** A p-value is the probability, if the null hypothesis were true, of a result at least as extreme as that observed. It is not the probability that the null hypothesis is true. When many hypotheses are tested, some small p-values arise by chance; Chapter 9 introduces control of the false discovery rate.

**Common distributions.** The *binomial* distribution describes the number of events in $n$ independent trials. The *normal* (Gaussian) distribution, with mean $\mu$ and variance $\sigma^2$, describes many averaged quantities. The *Poisson* distribution describes counts of rare events, including sequencing reads. The *exponential* distribution describes waiting times under a constant hazard.

## A.4 Vectors and matrices

A **vector** is an ordered list of numbers; a **matrix** is a rectangular array. A dataset of $n$ patients and $d$ features is an $n \times d$ matrix $X$.

**Dot product.** $w^{\top}x = \sum_j w_j x_j$. With $w = (0.8, 1.2)$ and $x = (1, 0.5)$, $w^{\top}x = 0.8 + 0.6 = 1.4$.

**Matrix-vector product.** $Xw$ is the vector whose $i$-th entry is the dot product of row $i$ of $X$ with $w$: one weighted sum per patient, computed at once. In NumPy this is `X @ w`.

**Norms and distance.** The Euclidean norm is $\lVert x \rVert = \sqrt{\sum_j x_j^2}$. The distance between two vectors is the norm of their difference.

**Cosine similarity.** $\cos(x, z) = x^{\top}z/(\lVert x \rVert\,\lVert z \rVert)$ lies between $-1$ and 1 and measures whether two vectors point the same way regardless of length. It is the standard measure of similarity between embeddings (Chapters 13 and 14).

**Shapes.** Most bugs in numerical code are mismatched shapes. An image batch in PyTorch has shape (batch, channels, height, width); a medical volume adds depth. Chapter 5 and Chapter 11 return to this.

## A.5 Calculus for optimization

The **derivative** of a function is its slope: the rate at which the output changes as the input increases. For a function of several parameters, the **partial derivative** $\partial f/\partial \theta_j$ is the slope with respect to one parameter with the others held fixed, and the **gradient** $\nabla f$ is the vector of all partial derivatives. It points in the direction of steepest increase, so stepping against it reduces the function, which is the basis of gradient descent (Section 2.4).

Three derivatives are used repeatedly:

$$
\frac{d}{dz}\,z^2 = 2z, \qquad \frac{d}{dz}\ln z = \frac{1}{z}, \qquad \frac{d}{dz}\,\sigma(z) = \sigma(z)\bigl(1 - \sigma(z)\bigr).
$$

The **chain rule** gives the derivative of a composition: if $\ell$ depends on $p$, and $p$ on $z$, then $d\ell/dz = (d\ell/dp)(dp/dz)$. Backpropagation in neural networks is the chain rule applied layer by layer.

## A.6 Logarithms, exponentials and information

Logarithms convert products into sums: $\ln(ab) = \ln a + \ln b$. This is why likelihoods, which are products of many probabilities, are handled as log-likelihoods. $e^{a}$ and $\ln a$ are inverse operations. A hazard ratio or odds ratio of $e^{\beta}$ corresponds to a coefficient $\beta$ on the log scale, and effects that multiply on the natural scale add on the log scale.

The **softmax** function turns a vector of scores into probabilities: $\text{softmax}(z)_k = e^{z_k}/\sum_j e^{z_j}$. Dividing the scores by a *temperature* before applying it makes the result sharper (low temperature) or flatter (high temperature), as used in Chapter 14.

The **cross-entropy** between an observed outcome and a predicted distribution is the negative log of the probability assigned to what occurred, the log loss of Section 2.3.

## A.7 A note on numerical computing

Computers represent real numbers approximately. Three consequences matter in practice. Probabilities very close to 0 or 1 lose precision, so libraries compute losses from scores (logits) and not from probabilities. Sums of many small numbers can depend on the order of addition, so results may differ slightly between machines. And equality tests on floating-point numbers are unreliable; the companion code compares with a tolerance (`np.allclose`) for this reason.
