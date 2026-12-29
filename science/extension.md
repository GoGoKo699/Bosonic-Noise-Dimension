# Feedback between individual displacements

In the [correlated model](08-correlated-blocks.md), allow Alice and Bob arbitrary local operations with two-way classical messages after each oscillator arrives. The next input can depend on this record and on quantum memory. The noise vector is exogenous. No label, output environment or preview of a future kick is delivered. With E ≥ 1 the unconditional input energy still averages at most E over transmitted modes. Use complete blocks with no free probes and no initial entanglement.

**Claim.** The assisted quantum rate per oscillator is at most

    log₂(E+1) − H_{√(E+1)}^(m)(μ) / m + C(M).

Here the entropy is the joint label entropy of one block as defined in the correlated model. The constant depends only on the bound M on average second moment. The earlier product thermal input still attains this expression up to a constant. In particular the coefficient does not change even when the receiver can probe a shared kick early and send back an estimate.

## The accounting register

Fix B independent blocks and write L = Bm. Sample the full noise sequence Z and auxiliary independent standard circular Gaussians G. Put v = 1/(E+1) and Y = Z + √v G. Carry **only the unconsumed Y coordinates** as an analytical classical register R. Its joint state with the real protocol includes all actual correlations. Nothing in the real protocol can act on R. The G coordinates are absent from that protocol.

Compare this extended state by relative entropy, in bits, with a state of the form

    separable comparison memory σ_AB  ⊗  independent standard Gaussian labels on R.

Initially take exactly the same separable starting state. The initial divergence is B times D(law(Y_block) ∥ standard Gaussian product). By the [joint smoothing estimate](08-correlated-blocks.md) this is at most

    B [m log₂(E+1) − H_{√(E+1)}^(m)(μ) + m C₁(M)].

One can see the sign directly. Gaussian cross entropy costs O(m(1+M)). In units of √v the integer part of Z/√v is estimable from Y/√v with O(m) entropy of the integer error by Gaussian tails. Conditional differential entropy is at least that of the independent Gaussian by concavity. Rescaling back costs m log₂ v. This reasoning needs no density of Z. Classical registers here are ordinary probability kernels, with relative entropy equal to classical divergence plus average conditional quantum divergence.

## One step of the induction

1. Apply the actual local encoder and messages identically to the two sides of the comparison. Data processing can only reduce divergence. The comparison remains separable and independent of the future.
2. Consume Y_i by displacing the transmitted mode by that value, transfer it to Bob and erase the label. In the comparison this is the unit-variance entanglement-breaking channel. All remaining labels are independent of the comparison memory. In the true joint state the result is **the real unsmoothed output followed by independent Gaussian smoothing**, including in its joint state with the later labels. Indeed G_i is independent of the true memory, all true kicks and the remaining G variables. Multiplication phases of the two displacements cancel under conjugation. No factorization of Z_i from the input was used.
3. Realize this last smoothing by the [two-mode dilation](03-converse.md#the-two-modes-discarded-by-gaussian-smoothing). Let F denote its two unused outputs. Choose as extension of the true side the joint state from this dilation applied to the real output. On the comparison side append the true marginal of F in product on Bob’s side. Writing W for all retained systems including the remaining register, the extra divergence is exactly

       D(ρ_WF ∥ σ_W ⊗ ρ_F) − D(ρ_W ∥ σ_W) = I(W:F) ≤ 2 S(F).

   This chain rule holds for the classical register as well. The bound uses finite entropy only on F. No physical operation that reconstructs F from the smoothed output is presumed.
4. Apply the inverse dilation locally on Bob's side and discard the two ancillary modes. The true side now has its **original** output and all genuine future correlations. The comparison is still separable with independent future labels. Data processing proves the inductive step with cost at most 2 S(F).

## Summing the cost

If input energy in slot i is e_i and noise moment is M_i, the real pre-smoothing output energy x_i is at most 2(e_i+M_i). This follows by conditioning on the actual classical noise and using the quadratic form bound for a displaced annihilation operator, then averaging. In particular the cross term need not vanish. The dilation outputs have energies at most v x_i and v(x_i+1). By thermal entropy maximization and concavity, the total extra divergence is at most

    4L g(v(2E+2M+1)) ≤ 4L g(3+2M),

where g is the thermal entropy in bits. The finite-energy bound justifies the chain rule throughout. Infinite classical histories can equivalently be treated by finite measurable partitions and monotone approximation of relative entropy.

After the final decoder test a Bell state of dimension K. The true acceptance is at least 1−ε and every separable comparison has acceptance at most 1/K. The binary divergence is at least (1−ε) log₂ K − 1. Divide by L, take the coding limit at fixed block law and vanishing error, and use the initial bound. No charge scales with the number of future labels at an intermediate step. Conditioning on the exact past noise or repeatedly charging the full joint divergence would lose this property.

[Overview](../README.md) · [Adaptive comparison tools](03-converse.md) · [References](../references/README.md)
