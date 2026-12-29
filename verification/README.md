# Checking small photon sectors

Run `python3 verification/check.py` from the root with Python 3.10 or later, NumPy and SciPy with HiGHS support. Keep assertions enabled. Each row gives the number of slots and fractions returned for total photon number zero through five.

```text
1 [-0.0, -0.0, 0.75, 0.75, 0.9375, 0.9375]
2 [-0.0, -0.0, 0.5625, 0.65625, 0.8789062, 0.9082031]
```

The code checks 30 sectors. It compares the optical Gram spectrum with an independent random walk, optimizes both [packing descriptions](../science/packing.md), and tests the slack bound. Through three slots it builds the successful effects, checks every input and verifies a positive remainder to numerical tolerance. At two slots and two photons a false independent-phase substitution predicts 3/16. The common phase yields 9/16. See the [worked example](../learning/README.md).

The checks concern small sectors and floating-point LP solutions. The limiting slope requires the [pointwise tail argument](../science/attainment.md).
