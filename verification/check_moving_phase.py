"""Check trine filters, pilot scaling, rare selection and the phase gauge."""
import numpy as np
from scipy.special import log_ndtr, logsumexp


def check_filters(mu):
    # Vacuum, +, -, --, ++, +-. All higher sectors are rejected.
    a = np.sqrt(mu / 2)
    basis = np.eye(6)
    signs = np.array([1, -1, 1, -1])
    pilots = (basis[[1, 1, 2, 2]] + signs[:, None] * basis[[3, 3, 4, 4]]) / np.sqrt(2)
    w = np.exp(2j * np.pi * np.arange(3) / 3)
    letters = np.column_stack((w, w.conj())) / np.sqrt(2)
    data = (a * basis[0] + w[:, None] * basis[1] + w.conj()[:, None] * basis[2]) / np.sqrt(3)
    for rows in (pilots, data):
        assert np.linalg.eigvalsh(rows.conj().T @ rows)[-1] <= 1 + 1e-12
    for j in range(3):
        loss = 1 - abs(letters.conj() @ letters[j])**2
        for phi in [0, 0.54, np.pi / 2, np.pi]:
            x, y = np.sqrt(mu) * np.exp(1j * phi) * letters[j]
            pulse = np.exp(-mu / 2) * np.array([1, x, y, y*y/np.sqrt(2), x*x/np.sqrt(2), x*y])
            p = abs(pilots.conj() @ pulse)**2
            r = abs(data.conj() @ pulse)**2
            dephased = abs(pilots)**2 @ abs(pulse)**2
            assert abs(signs @ dephased) < 1e-13
            np.testing.assert_allclose(
                [signs @ p, p.sum(), r.sum(), loss @ r / r.sum()],
                [np.exp(-mu) * mu**1.5 * np.cos(phi), np.exp(-mu) * (mu + mu**2/4),
                 1.5 * mu * np.exp(-mu), (1 - np.cos(phi)) / 3], atol=1e-13)
            if phi == np.pi:
                assert abs(loss @ r / r.sum() - 2/3) < 1e-13


def check_selection(flips):
    # Sample phase paths only. Integrate the limiting Gaussian tail analytically.
    rng = np.random.default_rng(184)
    dt = 2 / 128
    shape = (4096, 128)
    steps = np.pi * rng.poisson(dt / 4, shape) if flips else rng.normal(0, np.sqrt(dt), shape)
    phase = rng.uniform(0, 2*np.pi, (shape[0], 1)) + steps.cumsum(axis=1)
    means = np.cos(phase).mean(axis=1)
    # Exact characteristic function at t=1, with each path cell repeated.
    mu = 1 / 256
    q = np.exp(-mu) * (mu + mu**2/4)
    m = np.exp(-mu) * mu**1.5 * np.cos(phase[:16])
    one = 1 + q * (np.cos(np.sqrt(mu)) - 1) + 1j * m * np.sin(np.sqrt(mu))
    cf = np.exp(np.log(one).mean(axis=1) / mu**2)
    assert np.max(abs(cf - np.exp(1j * means[:16] - 0.5))) < 2 * mu
    previous = (0, 1)
    for h in [0, 3, 8, 40]:
        log_p = log_ndtr(means - h)
        z = logsumexp(log_p)
        log_rate = np.log(3/4) + z - np.log(len(means))
        error = np.exp(log_p - z) @ (1 - means) / 3
        assert log_rate < previous[0] and 0 < error < previous[1]
        previous = log_rate, error
    assert error < 0.05
    print("flips" if flips else "Wiener", "H=40 log(R/mu), L/R:", round(float(log_rate), 3),
          round(float(error), 5))


def check_gauge(mu):
    # One central site, one site on each side. Truncate at two photons per site.
    q = np.array([0, 1, 1, 2, 2, 2])
    b = np.array([0, 1, 1, 1, 1, 0])
    p = np.exp(-mu) * np.array([1, mu/2, mu/2, mu**2/8, mu**2/8, mu**2/4])
    masses = np.einsum("i,j,k->ijk", p, p, p)
    for shift in [[0, np.pi, 0], [0.9, np.pi, 1.8]]:
        f, g, h = np.outer(shift, q - b)
        d = masses * abs(np.exp(1j * (f[:, None, None] + g[None, :, None] + h)) - 1)**2
        assert d.sum() <= 6 * mu**2
        assert (d * b[None, :, None]).sum() <= 6 * mu**2 * (1 + mu)


def check_simultaneous_returns():
    # Verify the operator inequality for all vector pairs, including the
    # cross terms from the difference of the two purifications.
    identity = np.eye(3)
    charge = np.diag([0., 1., 1.])
    correct = np.ones((3, 3)) / 3
    flip = identity - 2 * charge
    shifted = flip @ correct @ flip
    assert np.linalg.eigvalsh(charge + identity - correct).min() > 1/3
    np.testing.assert_allclose(np.linalg.eigvalsh(2*identity - correct - shifted),
                               [2/3, 4/3, 2])
    # Without compensation the putative conflict would disappear.
    assert abs(np.linalg.eigvalsh(2*identity - 2*correct).min()) < 1e-12
    for k in (1, 2, 3, 4):
        def total(op):
            return sum(np.kron(np.kron(np.eye(3**j), op), np.eye(3**(k-j-1)))
                       for j in range(k))
        eye = np.eye(3**k)
        cost = 9*total(charge) + 3*eye
        audit = np.block([[8*total(identity-correct) + cost - k*eye, -cost],
                          [-cost, 9*total(identity-shifted) + cost]])
        assert np.linalg.eigvalsh(audit).min() >= -1e-11
    print("Reference inequalities and simultaneous reports through four slots agree.")


if __name__ == "__main__":
    for brightness in [0.2, 0.03, 0.001]:
        check_filters(brightness)
        check_gauge(brightness)
    check_simultaneous_returns()
    check_selection(False)
    check_selection(True)
