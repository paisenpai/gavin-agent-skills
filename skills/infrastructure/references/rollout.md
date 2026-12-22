# Review a proposed change

Confirm credentials point at the intended account, workspace and region. Check the state lock, encryption and recovery history. Validate offline where possible. Review provider changes and generated plans in a trusted environment because evaluation can read remote data. Never attach raw plans containing secrets to public logs.

For each replacement identify the trigger, persistent data, address changes, dependencies and overlap cost. A renamed database resource may need a state move or import. Stop on unexplained deletion and verify a restored copy before any authorized replacement.

For a cluster rollout compare desired replicas plus surge against schedulable resources and disruption limits. Keep dependency outages out of liveness probes when restarts cannot help. Verify readiness removes an unavailable replica from traffic and pending requests drain on shutdown. Compare actual endpoints and error rates with the baseline. Halt on saturation or data mismatch and verify the previous configuration still works before routing traffic back.
