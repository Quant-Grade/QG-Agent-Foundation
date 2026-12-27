# Agent Foundation

[Quant-Grade](https://github.com/Quant-Grade)  /  [Field guide](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/README.md)  /  Agent architecture

I wanted to give a new researcher the team’s tools without giving it another researcher’s history. Agent Foundation creates separate workspaces and ties each turn to an identity, a task and a particular revision of the evidence.

[**Download the offline demo**](https://raw.githubusercontent.com/Quant-Grade/QG-Agent-Foundation/main/demo.html) · [Project ZIP](https://github.com/Quant-Grade/QG-Agent-Foundation/archive/refs/heads/main.zip) · [Engineering notes](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/agent-foundation.md)

## What can a new agent safely inherit?

A shared document may change while two agents are working. A citation needs to keep identifying the earlier revision so that a reviewer can reconstruct the original decision.

![Role → Workspace → Evidence → Checkpoint. Same title. Different revision. Recheck citation.](docs/decision.svg)

**Implemented foundation · restart exercise.** The design notes describe the wider project. The public exercise isolates one behavior with sample data. Operational inputs and the wider implementation stay private.

A researcher should be able to return to an unfinished task, identify the exact document it used and continue from the last accepted decision. Recreating that behavior requires more than copying a conversation. The role, evidence and task revision each have to agree.

## From a template to a committed turn

Provisioning binds an identity to a fresh home and the intended backend. At the start of a turn the runner claims a unique identifier. A bounded retrieval request can then bring back approved shared material alongside the agent’s own context. An artifact produced during that turn is separate from the decision to accept it.

Consider a document titled “Release checklist” that has changed twice. Matching the title alone would let a newer checklist take credit for an older review. The working tree ties source identity, revision and content together. The resume path also checks the mission revision. Finding a newer document does not by itself advance the work.

<details>
<summary>Inspect the responsibilities</summary>

- **Identity** · A role, runtime and home have to agree before an agent uses its tools.
- **Source binding** · A citation identifies the record, revision and content used for a claim.
- **Completion** · The matching turn receipt and a valid checkpoint support recovery. Synchronization alone cannot claim completion.

</details>

## A duplicate is a recovery problem

If the caller loses a response after work has been committed, the previous turn identity is the place to look. Repeating the work under a fresh identifier may create a second result. The archived distribution and later implementation differ here, which is why this guide preserves both perspectives.

## Try the public edition

Save [demo.html](demo.html) with **Download raw file** and open it locally. The browser compares 7 synthetic scenarios evaluated by the [Python model](demo.py). Use **Inspect the sample input** to see the values behind each decision.

![Clean restart — Resume](art/first.svg)

Start with the clean restart. Switch to the edited checklist, then try the lost reply. The first change invalidates a citation. The second asks for a result the caller already owns.

![Edited checklist — Stale citation](art/compare.svg)

| Scenario | Expected result |
| --- | --- |
| Clean restart | Resume |
| Edited checklist | Stale citation |
| Lost reply | Reuse result |
| Other workspace | Wrong owner |
| Earlier mission | Stale mission |
| Wrong receipt | Wrong turn |
| New revision | Stale citation |

This exercise checks synthetic identities, document fingerprints and turn receipts in memory. It does not start an agent or grant access to files.

**Look closer.** Change the words under the same document title. Then restore them and retry a committed turn. The first path should block reuse. The second should find the receipt.

### Run locally

Use Python 3.11 or later in the extracted project directory. The examples use the standard library.

```sh
python demo.py
python -m unittest -v
```

<details>
<summary>Change the input and check the result</summary>

For a custom run, copy the following input into `trial.json`, change one value and run `python demo.py --input trial.json`. Keep the same field names and types.

```json
{
  "owner": "reviewer",
  "document": "release",
  "revision": 3,
  "text": "check the build",
  "checkpoint": 8,
  "receipt": null
}
```

[The tests](test_demo.py) check the expected outcomes in [cases.json](cases.json), repeat each evaluation and verify that the input stayed intact. The offline view contains the original examples and does not read your custom file.

</details>

---

Agent Builder extends the original foundation with an execution and reporting step.

**Continue to [Agent Builder](https://github.com/Quant-Grade/QG-Agent-Builder)** · [All studies](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/README.md) · [RaveBear](https://github.com/Quant-Grade)
