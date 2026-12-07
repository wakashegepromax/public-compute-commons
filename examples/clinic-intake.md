# Example: community clinic intake, run locally

A small clinic wants to triage intake notes without sending patient
notes to a cloud API.

1. Run `pcc check` on the clinic's front-desk computer.
2. If it suggests a 1B–3B quantized model, that is the starting point.
3. Run `pcc eval` with 10 intake-style prompts, using the clinic's
   own local model as the responder.
4. Run `pcc cost` to compare local electricity cost with cloud cost.

Status: example only, v0.1. No clinic is using this yet.
