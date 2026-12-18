# Grade bounded local agent tasks against explicit evidence

Run `python tools/grade_task.py < input.json` from the repository root. Use Python 3.10 or newer. Run `cd tools && python -m unittest test_grade_task` to exercise the fixture.

Provide a contract with task ID, acceptance criteria, attempt limit and cent cap. The corresponding ordered runs carry the same task ID, attempt number, cost and a verified evidence map from the host. Example input below.

```json
{"contract":{"task":"csv-1","criteria":["row count","UTF-8"],"attempts":2,"cap_cents":0},"runs":[{"task":"csv-1","attempt":1,"cents":0,"verified":{"row count":"log/21"}}]}
```

Here UTF-8 still needs checking. Ask the worker for a revised output, independently rerun both checks and append the observation. A stop requires manual review. An accepted task can be handed to the next local worker. A scheduler may poll this result, but it should check eligibility and remaining budget before any execution. This grader never runs a command, verifies the evidence contents or launches providers.
