#!/usr/bin/env python3
"""Check the five saved Chen-Xie benchmarks using exact rational arithmetic.

This checks the published sector enclosures and normalization. Running the
radial solver or checking the classification proof are separate procedures.
"""

from argparse import ArgumentParser
from dataclasses import dataclass
from decimal import Decimal
from fractions import Fraction
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import re
from zipfile import BadZipFile, ZipFile


EVIDENCE_SHA256 = "620993ce11da5411236ac6b858279dc0c05b4ff979598315192555539b781f70"
REFEREE_SHA256 = "9adb1398862ee0516bc464c44e2c703f2b2475a6b1afd18c8a32bf6272f93388"
SOLVER_REVISION = "edf894d29d1ed07166e1b043c22b490fa3eaad85"
CASES = {(2, Fraction(3, 8), 1), (2, Fraction(3, 8), 2),
         (3, Fraction(1, 4), 1), (3, Fraction(1, 4), 2),
         (4, Fraction(1, 2), 2)}
STUDY = "verification/investigations/gw-likelihood-opportunities-20261101/scattering"
ELL3 = f"{STUDY}/ell3-second-mixture-integration-20261117"
RADIAL_SOURCES = {
    (2, 1): ("benchmarks/ell2-mixture-1.json", ("body", "value")),
    (2, 2): ("benchmarks/ell2-mixture-2.json", ("body", "Q_direct")),
    (3, 1): (f"{ELL3}/comparison/compare-A/RESULT.json",
             ("body", "legacy_first_mixture_corrected", "fine", "value")),
    (3, 2): (f"{ELL3}/admit-A/RESULT.json", ("body", "values", "fine", "value")),
    (4, 2): (f"{STUDY}/ell4-second-mixture-direct-20261123/DIRECT-fine.json", ("strain",)),
}
BALL_PATTERN = re.compile(r"\[([^ ]+) \+/- ([^ ]+)\]")


@dataclass(frozen=True)
class Interval:
    center: Fraction
    radius: Fraction

    def scale(self, factor):
        return Interval(self.center * factor, self.radius * abs(factor))

    def __add__(self, other):
        return Interval(self.center + other.center, self.radius + other.radius)

    def __sub__(self, other):
        return self + other.scale(-1)

    def abs_upper(self):
        return abs(self.center) + self.radius


def read_interval(value):
    match = BALL_PATTERN.fullmatch(value)
    if match is None:
        return Interval(Fraction(value), Fraction(0))
    center, radius = map(Fraction, match.groups())
    if radius < 0:
        raise ValueError("An evidence interval has a negative radius.")
    return Interval(center, radius)


def read_complex(value):
    return read_interval(value["real"]), read_interval(value["imag"])


def gamma(ell):
    return Fraction((ell - 1) * ell * (ell + 1) * (ell + 2), 12)


def sector_weights(ell, frequency, mixture):
    """Return exact complex weights for EE, EO and OO, including parent counts."""
    if mixture == 1:
        ratio = frequency / gamma(ell)
        same_real = (1 - ratio**2) / 8
        return (same_real, -ratio / 4), ((1 + ratio**2) / 4, 0), (same_real, ratio / 4)

    parent = gamma(ell)
    daughter = gamma(2 * ell) / 2
    even = (daughter - parent) / (2 * daughter)
    odd = (daughter + parent) / (2 * daughter)
    return (even**2 / 2, 0), (even * odd, 0), (odd**2 / 2, 0)


def response(sectors, weights):
    real = imag = Interval(Fraction(0), Fraction(0))
    for parity, (weight_real, weight_imag) in zip(("ee", "eo", "oo"), weights):
        sector_real, sector_imag = read_complex(sectors[parity]["strain_per_parent_strain"])
        real += sector_real.scale(weight_real) - sector_imag.scale(weight_imag)
        imag += sector_real.scale(weight_imag) + sector_imag.scale(weight_real)
    return real, imag


def distance_upper_squared(first, second):
    return sum((left - right).abs_upper()**2 for left, right in zip(first, second))


def read_radial_references(archive_bytes):
    if sha256(archive_bytes).hexdigest() != REFEREE_SHA256:
        raise ValueError("The referee ZIP has a different SHA-256 from the published archive.")
    readings = {}
    with ZipFile(BytesIO(archive_bytes)) as archive:
        for key, (member, fields) in RADIAL_SOURCES.items():
            value = json.loads(archive.read(member))
            for field in fields:
                value = value[field]
            readings[key] = read_complex(value)
    return readings


def verify(data, references):
    if data["schema_version"] != 1 or data["solver"]["commit"] != SOLVER_REVISION:
        raise ValueError("Unexpected evidence schema or solver revision.")
    rows = data["comparisons"]
    keys = [(row["ell"], Fraction(row["M_omega"]), row["mixture"]) for row in rows]
    if len(keys) != len(CASES) or set(keys) != CASES:
        raise ValueError("Expected the five published input and mixture combinations.")

    for row, (ell, frequency, mixture) in zip(rows, keys):
        context = f"ell={ell}, M*omega={frequency}, mixture={mixture}"
        weights = sector_weights(ell, frequency, mixture)
        runs = data["sector_outputs"][str(ell)]
        primary = response(runs["primary"], weights)
        changed = response(runs["changed_contour"], weights)
        radial_reference = references[(ell, mixture)]
        bound = read_interval(row["published_radial_error_limit"])
        lower_limit = bound.center - bound.radius
        if lower_limit <= 0:
            raise ArithmeticError(f"{context}: the radial error limit must be positive.")
        for run, output in (("primary", primary), ("changed contour", changed)):
            for computed, digits in zip(output, row["published_decimal"], strict=True):
                number = Decimal(digits)
                half_last_place = Fraction(10)**number.as_tuple().exponent / 2
                difference = computed - Interval(Fraction(number), Fraction(0))
                if difference.abs_upper() >= half_last_place:
                    raise ArithmeticError(f"{context}, {run}: printed strain does not round as published.")
            if distance_upper_squared(output, radial_reference) >= lower_limit**2:
                raise ArithmeticError(f"{context}, {run}: published radial error limit was exceeded.")
        if distance_upper_squared(primary, changed) >= Fraction("6.5e-42")**2:
            raise ArithmeticError(f"{context}: the contour comparison exceeded 6.5e-42.")
        print(f"{context}: both contours agree at printed precision and meet the radial error limit.")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("evidence", type=Path, help="Published Chen-Xie benchmark JSON")
    parser.add_argument("referee_zip", type=Path, help="Original referee-supplement.zip")
    args = parser.parse_args()
    try:
        raw = args.evidence.read_bytes()
        if sha256(raw).hexdigest() != EVIDENCE_SHA256:
            parser.error("The evidence has a different SHA-256 from the published JSON.")
        verify(json.loads(raw), read_radial_references(args.referee_zip.read_bytes()))
    except (ArithmeticError, BadZipFile, KeyError, OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
