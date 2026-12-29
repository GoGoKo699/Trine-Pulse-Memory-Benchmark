# Checking small photon sectors

Run `python3 verification/check.py` from the root with Python 3.10 or later, NumPy and SciPy with HiGHS support. Keep assertions enabled. Each row gives the number of slots and fractions returned for total photon number zero through five.

```text
1 [-0.0, -0.0, 0.75, 0.75, 0.9375, 0.9375]
2 [-0.0, -0.0, 0.5625, 0.65625, 0.8789062, 0.9082031]
```

The code checks 30 sectors. It compares the optical Gram spectrum with an independent random walk, optimizes both [packing descriptions](../science/packing.md), and tests the slack bound. Through three slots it builds the successful effects, checks every input and verifies a positive remainder to numerical tolerance. At two slots and two photons a false independent-phase substitution predicts 3/16. The common phase yields 9/16. See the [worked example](../learning/README.md).

The checks concern small sectors and floating-point LP solutions. The limiting slope requires the [pointwise tail argument](../science/attainment.md).

## Moving phases

Run `python3 verification/check_moving_phase.py` with the same dependencies. The test builds all four pilot vectors and the three data effects, checks the expected moments for every label and confirms that dephasing erases the pilot signal. A wrong phase by half a turn gives accepted loss 2/3. It tests the reference compensation in a three-slot truncation, the two projection bounds and the simultaneous-return inequality.

The last diagnostic samples 4,096 phase paths on 128 cells at unit scaled noise with a fixed seed. It checks the pilot characteristic function at one argument on selected paths and evaluates limiting Gaussian tail weights in log space. It illustrates the [two successive limits](../science/moving-phase.md) and does not estimate the cost of large thresholds at finite brightness.
