# Public Candidate-A verification

This directory contains the curated public subset of the Candidate-A finite
certificate:

- `src/verify_candidate_a.py`: the exact repaired interval verifier;
- `data/boxes_certificate.json`: the 184-box certificate;
- `data/local_certificate.json`: the local Riccati-jet certificate;
- `logs/EXPECTED_OUTPUT.txt`: the output contract;
- `logs/REPLAY_STDOUT.txt`, `REPLAY_STDERR.txt`, `REPLAY_EXIT_CODE.txt`, and
  `REPLAY_ACTUAL.txt`: the public-safe frozen replay transcript; and
- `src/verify_public_evidence.py`: a dependency-free integrity, geometry, and
  replay validator.

Run the public-safe validator with:

```bash
python3 verification/src/verify_public_evidence.py
```

It checks the exact verifier/certificate hashes, all 184 box endpoints and
midpoint/radius identities, transcript concatenation and exit status, required
PASS markers, counts, and strictly positive recorded margins. It does not
execute the interval verifier.

A fresh execution requires exactly `mpmath==1.3.0` and the arithmetic contract
printed in the expected output. No dependency is vendored or automatically
installed by the public evidence workflow. The finite certificate is
load-bearing; these checks support the manuscript but do not replace its
analytic reductions or independent mathematical review.
