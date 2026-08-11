# Verification logs

The tracked transcript is the sanitized frozen independent replay. Raw model
receipts, thread identifiers, local paths, environment archives, and private
audit packets are excluded.

`verify_public_evidence.py` confirms that stdout and stderr concatenate exactly
to `REPLAY_ACTUAL.txt`, the exit code is zero, every required marker occurs
exactly once, both directions report 184/184 checks, and the recorded minimum
margins are strictly positive.
