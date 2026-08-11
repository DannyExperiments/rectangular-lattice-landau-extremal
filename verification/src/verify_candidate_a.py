#!/usr/bin/env python3
"""Directed-interval verifier for the Q10-A rectangular-lattice certificate.

Canonical dependency: mpmath 1.3.0 exactly, with mpmath.iv dps=50.
All transcendental quantities are evaluated in mpmath.iv interval arithmetic.
Frozen box geometry is constructed in an explicit trapped Decimal context and
independently checked in exact rational arithmetic before interval evaluation.
"""
from __future__ import annotations

import json
import platform
import sys
from decimal import Decimal, Inexact, ROUND_HALF_EVEN, Rounded, localcontext
from fractions import Fraction
from pathlib import Path
from typing import Dict, Iterable, List, Tuple

import mpmath
from mpmath import iv

EXPECTED_MPMATH_VERSION = "1.3.0"
IV_DPS = 50
BOX_DECIMAL_PRECISION = 100
BOX_DECIMAL_ROUNDING = ROUND_HALF_EVEN

# mpmath.iv precision is mutable process-global state.  Set and assert it
# before constructing any interval constant.
iv.dps = IV_DPS
if iv.dps != IV_DPS:
    raise RuntimeError(f"failed to set mpmath.iv dps={IV_DPS}: got {iv.dps}")

ROOT = Path(__file__).resolve().parent
ZERO = iv.mpf(0)
ONE = iv.mpf(1)
TWO = iv.mpf(2)
PI = iv.pi
K0 = iv.sqrt(TWO / PI) * iv.gamma(iv.mpf(3) / 4) ** 2
K_SQUARE = K0 / iv.sqrt(TWO)


def I(x) -> object:
    """Parse a frozen decimal/integer as a zero-width directed interval."""
    return iv.mpf(str(x))


def invsinh_pos(z):
    q = iv.exp(-z)
    return TWO * q / (ONE - q * q)


def coth_pos(z):
    q = iv.exp(-z)
    return (ONE + q * q) / (ONE - q * q)


def abs_upper(z):
    return abs(z).b


def addto(d: Dict[int, object], n: int, z) -> None:
    d[n] = d.get(n, iv.mpc(0)) + z


def conv(c: Dict[int, object], d: Dict[int, object]) -> Dict[int, object]:
    out: Dict[int, object] = {}
    for i, x in c.items():
        for j, y in d.items():
            addto(out, i + j, x * y)
    return out


def deriv_x(c: Dict[int, object]) -> Dict[int, object]:
    return {n: iv.mpc(0, TWO * PI * n) * z for n, z in c.items()}


# ---------------------------------------------------------------------------
# Local square certificate
# ---------------------------------------------------------------------------

def potential_square_coeff(j: int, n: int):
    z = PI * n
    f = invsinh_pos(z)
    c = coth_pos(z)
    if j == 0:
        fj = f
    elif j == 1:
        fj = -z * f * c
    elif j == 2:
        fj = -z * f * c + z * z * f * (ONE + TWO * f * f)
    else:
        raise ValueError(j)
    return PI**2 * ((-1) ** (n + 1)) * n * fj


def geometric_power_tail(p: int, n0: int, q):
    """Upper bound sum_{n>n0} n^p q^n, 0<q<1."""
    m = n0 + 201
    total = ZERO
    for n in range(n0 + 1, m):
        total += n**p * q**n
    ratio = q * (ONE + ONE / m) ** p
    return total + m**p * q**m / (ONE - ratio)


def potential_square_tail(j: int, n0: int):
    q = iv.exp(-PI)
    cf = TWO / (ONE - q ** (2 * (n0 + 1)))
    cc = (ONE + q ** (2 * (n0 + 1))) / (ONE - q ** (2 * (n0 + 1)))
    if j == 0:
        core = cf * geometric_power_tail(1, n0, q)
    elif j == 1:
        core = PI * cf * cc * geometric_power_tail(2, n0, q)
    elif j == 2:
        factor = ONE + TWO * cf**2 * q ** (2 * (n0 + 1))
        core = (
            PI * cf * cc * geometric_power_tail(2, n0, q)
            + PI**2 * cf * factor * geometric_power_tail(3, n0, q)
        )
    else:
        raise ValueError(j)
    # |1-cos| <= 2
    return TWO * PI**2 * core


def local_complex_coeffs(local: dict, idx: int):
    A = [I(x) for x in local["coeffs"][idx]["A"]]
    B = [I(x) for x in local["coeffs"][idx]["B"]]
    kj = [K_SQUARE, -K_SQUARE / 2, -K_SQUARE / 4][idx]
    c: Dict[int, object] = {0: iv.mpc(kj - sum(A, ZERO), 0)}
    for n, (a, b) in enumerate(zip(A, B), 1):
        c[n] = iv.mpc(a / 2, -b / 2)
        c[-n] = iv.mpc(a / 2, b / 2)
    return c, A, B


def local_residual_sup(local: dict, cs: List[Dict[int, object]], j: int, nv: int = 80):
    r: Dict[int, object] = {}
    for n, z in deriv_x(cs[j]).items():
        addto(r, n, z)
    if j == 0:
        for n, z in conv(cs[0], cs[0]).items():
            addto(r, n, z)
    elif j == 1:
        for n, z in conv(cs[0], cs[1]).items():
            addto(r, n, TWO * z)
        addto(r, 0, I(local["E1"]))
    elif j == 2:
        for n, z in conv(cs[0], cs[2]).items():
            addto(r, n, TWO * z)
        for n, z in conv(cs[1], cs[1]).items():
            addto(r, n, TWO * z)
        addto(r, 0, I(local["E2"]))
    else:
        raise ValueError(j)

    # Subtract V_j.  V_j = sum v_n(1-cos 2pi n x).
    for n in range(1, nv + 1):
        v = potential_square_coeff(j, n)
        addto(r, 0, -v)
        addto(r, n, v / 2)
        addto(r, -n, v / 2)

    kmax = max(abs(n) for n in r)
    sup = abs_upper(r.get(0, iv.mpc(0)))
    for n in range(1, kmax + 1):
        sup += TWO * abs_upper(r.get(n, iv.mpc(0)))
    return sup + potential_square_tail(j, nv)


def trig_norm_bounds(local: dict, idx: int):
    c, A, B = local_complex_coeffs(local, idx)
    c0 = c[0].real
    osc = ZERO
    for a, b in zip(A, B):
        osc += iv.sqrt(a * a + b * b)
    return c0 - osc, abs(c0).b + osc


def verify_local_square() -> dict:
    local = json.loads((ROOT / "local_certificate.json").read_text())
    if local["M"] != 14:
        raise AssertionError("unexpected local degree")
    cs = [local_complex_coeffs(local, j)[0] for j in range(3)]
    r0 = local_residual_sup(local, cs, 0)
    r1 = local_residual_sup(local, cs, 1)
    r2 = local_residual_sup(local, cs, 2)
    bounds = [trig_norm_bounds(local, j) for j in range(3)]
    mins = [x[0] for x in bounds]
    qnorm = [x[1] for x in bounds]

    # Stable Riccati a-posteriori bounds.
    m0 = mins[0].a
    eta0 = r0 / m0
    if not ((TWO * m0 - eta0) * eta0 >= r0):
        raise AssertionError("p0 invariant tube failed")
    pmin = m0 - eta0

    d1 = r1 + TWO * eta0 * qnorm[1]
    eta1 = d1 / pmin
    d2 = r2 + TWO * eta0 * qnorm[2] + TWO * eta1 * (TWO * qnorm[1] + eta1)
    eta2 = d2 / pmin

    e1 = I(local["E1"])
    e2 = I(local["E2"])
    e1lo = e1 - d1
    e2lo = e2 - d2
    c_lower = (e2lo + TWO * e1lo).a
    if not (e1 + d1 < 0 and e2lo > 0 and c_lower > I("0.195")):
        raise AssertionError("square Hessian enclosure failed")

    # Uniform Barta-Taylor remainder for |s| <= 10^-3.
    delta = I("0.001")
    sbox = iv.mpf(["-0.001", "0.001"])
    tau = iv.exp(sbox)
    v3sup = ZERO
    nv3 = 80
    for n in range(1, nv3 + 1):
        z = PI * n * tau
        f = invsinh_pos(z)
        c = coth_pos(z)
        f3 = (
            -z * f * c
            + 3 * z**2 * f * (ONE + TWO * f * f)
            - z**3 * f * c * (ONE + 6 * f * f)
        )
        v3sup += TWO * abs_upper(PI**2 * n * f3)

    q = iv.exp(-PI * tau.a)
    cf = TWO / (ONE - q ** (2 * (nv3 + 1)))
    cc = (ONE + q ** (2 * (nv3 + 1))) / (ONE - q ** (2 * (nv3 + 1)))
    taumax = tau.b
    f2factor = ONE + TWO * cf**2 * q ** (2 * (nv3 + 1))
    f6factor = ONE + 6 * cf**2 * q ** (2 * (nv3 + 1))
    v3tail = TWO * PI**2 * cf * (
        PI * taumax * cc * geometric_power_tail(2, nv3, q)
        + 3 * (PI * taumax) ** 2 * f2factor * geometric_power_tail(3, nv3, q)
        + (PI * taumax) ** 3 * cc * f6factor * geometric_power_tail(4, nv3, q)
    )
    v3sup += v3tail

    p0 = qnorm[0] + eta0
    p1 = qnorm[1] + eta1
    p2 = qnorm[2] + eta2
    # From log k: |L'|<=1, |L''|<=1/2, |L'''|<=1, and K0<6/5,
    # hence |k'''|<4.2; use the rational upper bound 5.
    if not (K0.b < I("1.2")):
        raise AssertionError("K0 upper bound failed")
    k3 = I(5)
    qmax = p0 + delta * p1 + delta**2 * p2 / 2
    cr = (
        v3sup / 6
        + p1 * p2
        + delta * p2**2 / 4
        + k3 * qmax / 3
        + k3**2 * delta**3 / 36
    )
    main = TWO * e1lo + e2lo * (ONE + iv.exp(-TWO * delta)) / 2
    local_coefficient = (main - TWO * cr * delta).a
    if not (local_coefficient > I("0.17")):
        raise AssertionError("local Barta-Taylor coefficient failed")

    if not (iv.exp(delta).a > I("1.001")):
        raise AssertionError("local/global overlap failed")

    return {
        "r0_upper": str(r0),
        "r1_upper": str(r1),
        "r2_upper": str(r2),
        "hessian_lower": str(c_lower),
        "v3_upper": str(v3sup),
        "local_coefficient_lower": str(local_coefficient),
    }


# ---------------------------------------------------------------------------
# Global Fourier-Barta boxes
# ---------------------------------------------------------------------------

def affine(line: List[str], t):
    value, slope, mid = map(I, line)
    return value + slope * (t - mid)


def box_coeffs(t, k, kp, alines, blines):
    M = len(alines)
    aa = [affine(line, t) for line in alines]
    bb = [affine(line, t) for line in blines]
    ap = [I(line[1]) for line in alines]
    bp = [I(line[1]) for line in blines]
    c: Dict[int, object] = {0: iv.mpc(k - sum(aa, ZERO), 0)}
    cp: Dict[int, object] = {0: iv.mpc(kp - sum(ap, ZERO), 0)}
    for n in range(1, M + 1):
        c[n] = iv.mpc(aa[n - 1] / 2, -bb[n - 1] / 2)
        c[-n] = iv.mpc(aa[n - 1] / 2, bb[n - 1] / 2)
        cp[n] = iv.mpc(ap[n - 1] / 2, -bp[n - 1] / 2)
        cp[-n] = iv.mpc(ap[n - 1] / 2, bp[n - 1] / 2)
    return c, cp


def residual_arrays(
    tcoef,
    tpot,
    tauprime,
    k,
    kp,
    alines,
    blines,
    nv: int,
    constant,
    constant_prime,
):
    M = len(alines)
    c, cp = box_coeffs(tcoef, k, kp, alines, blines)
    K = max(2 * M, nv)
    r = {j: iv.mpc(0) for j in range(-K, K + 1)}
    rp = {j: iv.mpc(0) for j in range(-K, K + 1)}

    for j, zj in c.items():
        for ell, zell in c.items():
            r[j + ell] -= zj * zell
            rp[j + ell] -= cp[j] * zell + zj * cp[ell]
    for j in range(-M, M + 1):
        r[j] -= iv.mpc(0, TWO * PI * j) * c[j]
        rp[j] -= iv.mpc(0, TWO * PI * j) * cp[j]

    for n in range(1, nv + 1):
        z = PI * n * tpot
        f = invsinh_pos(z)
        cth = coth_pos(z)
        v = PI**2 * ((-1) ** (n + 1)) * n * f
        vp = PI**2 * ((-1) ** (n + 1)) * n * (-PI * n * f * cth) * tauprime
        r[0] += v
        rp[0] += vp
        r[n] -= v / 2
        r[-n] -= v / 2
        rp[n] -= vp / 2
        rp[-n] -= vp / 2

    r[0] += constant
    rp[0] += constant_prime
    return r, rp


def potential_tail(tpot, nv: int):
    # Uniformly, csch(pi n tau) <= 2 q^n/(1-q^2), q=e^{-pi tau_min}.
    tau_min = tpot.a
    q = iv.exp(-PI * tau_min)
    series = q ** (nv + 1) * ((nv + 1) - nv * q) / (ONE - q) ** 2
    return 4 * PI**2 * series / (ONE - q * q)


def exact_box_geometry(lo_text: str, hi_text: str) -> tuple[str, str]:
    """Return an exact midpoint and an outward-covering decimal radius.

    The exact decimal strings returned here are the same strings passed to I().
    Coverage is asserted independently in exact Fraction arithmetic.
    """
    lo = Decimal(lo_text)
    hi = Decimal(hi_text)
    if not (lo.is_finite() and hi.is_finite() and lo < hi):
        raise AssertionError(f"invalid box endpoints: {lo_text}, {hi_text}")

    with localcontext() as ctx:
        ctx.prec = BOX_DECIMAL_PRECISION
        ctx.rounding = BOX_DECIMAL_ROUNDING
        ctx.traps[Inexact] = True
        ctx.traps[Rounded] = True
        midpoint = (lo + hi) / Decimal(2)
        left_distance = midpoint - lo
        right_distance = hi - midpoint
        radius = max(left_distance, right_distance)

    # Fraction(Decimal(...)) is exact.  This directly asserts the required
    # invariant radius >= max(midpoint-lo, hi-midpoint) for the exact decimal
    # values represented by the strings that will be passed to I().
    lo_q = Fraction(lo)
    hi_q = Fraction(hi)
    midpoint_q = Fraction(midpoint)
    radius_q = Fraction(radius)
    required_radius_q = max(midpoint_q - lo_q, hi_q - midpoint_q)
    if radius_q < 0:
        raise AssertionError("negative box radius")
    if radius_q < required_radius_q:
        raise AssertionError(
            "exact radius invariant failed: "
            f"lo={lo_text}, hi={hi_text}, midpoint={midpoint}, "
            f"radius={radius}, required={required_radius_q}"
        )
    if midpoint_q - radius_q > lo_q or midpoint_q + radius_q < hi_q:
        raise AssertionError(
            "center/radius does not cover exact endpoints: "
            f"lo={lo_text}, hi={hi_text}, midpoint={midpoint}, radius={radius}"
        )
    return str(midpoint), str(radius)


def box_lower(box: dict, side: str, midpoint_text: str, radius_text: str):
    lo = box["lo_decimal"]
    hi = box["hi_decimal"]
    td = iv.mpf([lo, hi])
    tm = I(midpoint_text)
    radius = I(radius_text)

    def A(t):
        return affine(box["A"], t)

    Aslope = I(box["A"][1])
    if side == "horizontal":
        def data(t):
            k = K0 / iv.sqrt(ONE + t * t)
            kp = -k * t / (ONE + t * t)
            return t, ONE, k, kp, -A(t), -Aslope, box["hA"], box["hB"], 100
    elif side == "vertical":
        def data(t):
            tau = ONE / t
            tauprime = -ONE / (t * t)
            kh = K0 / iv.sqrt(ONE + t * t)
            k = t * kh
            kp = kh / (ONE + t * t)
            at = A(t)
            const = t * t * at
            constp = TWO * t * at + t * t * Aslope
            return tau, tauprime, k, kp, const, constp, box["vA"], box["vB"], 140
    else:
        raise ValueError(side)

    # Center value, plus a mean-value enclosure using the interval derivative.
    tau, tp, k, kp, aa, bb, al, bl, nv = data(tm)
    r0, _ = residual_arrays(tm, tau, tp, k, kp, al, bl, nv, aa, bb)
    tauI, tpI, kI, kpI, aaI, bbI, al, bl, nv = data(td)
    _, rp = residual_arrays(td, tauI, tpI, kI, kpI, al, bl, nv, aaI, bbI)

    K = max(max(abs(j) for j in r0), max(abs(j) for j in rp))
    lower = r0[0].real.a - radius * abs_upper(rp[0])
    for n in range(1, K + 1):
        lower -= TWO * (abs_upper(r0[n]) + radius * abs_upper(rp[n]))
    lower -= potential_tail(tauI, nv)
    return lower


def verify_global_boxes() -> dict:
    data = json.loads((ROOT / "boxes_certificate.json").read_text())
    boxes = data["boxes"]
    if data["degree"] != 24 or len(boxes) != 184:
        raise AssertionError("unexpected global certificate shape")
    if boxes[0]["lo_decimal"] != "1.001" or boxes[-1]["hi_decimal"] != "2.36":
        raise AssertionError("wrong global endpoints")
    for i in range(len(boxes) - 1):
        if boxes[i]["hi_decimal"] != boxes[i + 1]["lo_decimal"]:
            raise AssertionError(f"coverage gap at box {i}")

    geometries = []
    for i, box in enumerate(boxes):
        try:
            geometries.append(
                exact_box_geometry(box["lo_decimal"], box["hi_decimal"])
            )
        except Exception as exc:
            raise AssertionError(
                f"box-radius coverage failed at zero-based box {i}: {exc}"
            ) from exc
    if len(geometries) != 184:
        raise AssertionError(
            f"box-radius coverage count is {len(geometries)}, expected 184"
        )

    min_h = None
    min_v = None
    min_hi = -1
    min_vi = -1
    horizontal_count = 0
    vertical_count = 0
    for i, (box, geometry) in enumerate(zip(boxes, geometries)):
        midpoint_text, radius_text = geometry
        h = box_lower(box, "horizontal", midpoint_text, radius_text).a
        if not (h > 0):
            raise AssertionError(
                f"horizontal box check failed at zero-based box {i}: margin={h}"
            )
        horizontal_count += 1

        v = box_lower(box, "vertical", midpoint_text, radius_text).a
        if not (v > 0):
            raise AssertionError(
                f"vertical box check failed at zero-based box {i}: margin={v}"
            )
        vertical_count += 1

        if min_h is None or h < min_h:
            min_h, min_hi = h, i
        if min_v is None or v < min_v:
            min_v, min_vi = v, i
        if (i + 1) % 20 == 0:
            print(f"verified boxes 1..{i+1}")

    if horizontal_count != 184 or vertical_count != 184:
        raise AssertionError(
            "box-side check counts are not both 184: "
            f"horizontal={horizontal_count}, vertical={vertical_count}"
        )
    return {
        "box_count": len(boxes),
        "box_radius_coverage_count": len(geometries),
        "horizontal_box_check_count": horizontal_count,
        "vertical_box_check_count": vertical_count,
        "minimum_horizontal_margin": str(min_h),
        "minimum_horizontal_box": min_hi,
        "minimum_vertical_margin": str(min_v),
        "minimum_vertical_box": min_vi,
    }


# ---------------------------------------------------------------------------
# Exact outer overlap, square value, endpoint separation
# ---------------------------------------------------------------------------

def verify_outer_constants() -> dict:
    gamma14 = iv.gamma(iv.mpf(1) / 4)
    fsquare = gamma14**2 / (2 * iv.sqrt(2) * PI ** (iv.mpf(3) / 2))
    endpoint = TWO / PI
    if not (fsquare.a > endpoint.b):
        raise AssertionError("square/end-point separation failed")

    K = gamma14**4 / (32 * PI)
    c = K - ONE
    if not (c.a > 0 and c.b < 1):
        raise AssertionError("outer quadratic parameter failed")
    tplus = (ONE + iv.sqrt(ONE - c * c)) / c
    if not (tplus.b < I("2.36")):
        raise AssertionError("outer/finite overlap failed")
    return {
        "F_square": str(fsquare),
        "endpoint_limit": str(endpoint),
        "t_plus": str(tplus),
    }


def verify_environment() -> None:
    if mpmath.__version__ != EXPECTED_MPMATH_VERSION:
        raise AssertionError(
            f"mpmath version is {mpmath.__version__}, expected exactly "
            f"{EXPECTED_MPMATH_VERSION}"
        )
    if iv.dps != IV_DPS:
        raise AssertionError(f"mpmath.iv dps is {iv.dps}, expected {IV_DPS}")


def main() -> int:
    verify_environment()
    print("PYTHON_VERSION:", sys.version.replace("\n", " "))
    print("PLATFORM:", platform.platform())
    print("MACHINE:", platform.machine())
    print("MPMATH_VERSION:", mpmath.__version__)
    print("IV_DPS:", iv.dps)
    print(
        "DECIMAL_CONTEXT: precision=100 rounding=ROUND_HALF_EVEN "
        "traps=Inexact,Rounded"
    )

    local = verify_local_square()
    print("LOCAL_CERTIFICATE: PASS")
    print(json.dumps(local, indent=2))
    outer = verify_outer_constants()
    print("OUTER_CONSTANTS: PASS")
    print(json.dumps(outer, indent=2))
    global_result = verify_global_boxes()

    if global_result["box_radius_coverage_count"] != 184:
        raise AssertionError("post-check box-radius coverage count is not 184")
    if global_result["horizontal_box_check_count"] != 184:
        raise AssertionError("post-check horizontal box count is not 184")
    if global_result["vertical_box_check_count"] != 184:
        raise AssertionError("post-check vertical box count is not 184")

    print("BOX_RADIUS_COVERAGE: PASS (184/184)")
    print("HORIZONTAL_BOX_CHECKS: PASS (184/184)")
    print("VERTICAL_BOX_CHECKS: PASS (184/184)")
    print("GLOBAL_BOX_CERTIFICATE: PASS")
    print(json.dumps(global_result, indent=2))
    print(
        "MINIMUM_REPAIRED_HORIZONTAL_MARGIN:",
        global_result["minimum_horizontal_margin"],
    )
    print(
        "MINIMUM_REPAIRED_HORIZONTAL_BOX_INDEX:",
        global_result["minimum_horizontal_box"],
    )
    print(
        "MINIMUM_REPAIRED_VERTICAL_MARGIN:",
        global_result["minimum_vertical_margin"],
    )
    print(
        "MINIMUM_REPAIRED_VERTICAL_BOX_INDEX:",
        global_result["minimum_vertical_box"],
    )
    print("FULL_INTERVAL_COVERED: t in [1, infinity), with equality only at t=1")
    print("VERIFICATION_RESULT: PASS")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"VERIFICATION_RESULT: FAIL: {exc}", file=sys.stderr)
        raise
