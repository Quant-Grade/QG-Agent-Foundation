# Agent Foundation

**[Quant-Grade](https://github.com/Quant-Grade) / RaveBear**   ·   Agent identity, citations and recovery

An agent comes back after a restart. Its role looks right and the document has the same title. Is this still the assignment it was working on?

[**Download the offline demo**](https://raw.githubusercontent.com/Quant-Grade/QG-Agent-Foundation/main/demo.html) · [Project ZIP](https://github.com/Quant-Grade/QG-Agent-Foundation/archive/refs/heads/main.zip) · [Engineering notes](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/agent-foundation.md)

![Clean restart — Resume](art/first.svg)

## Try the public edition

Save [demo.html](demo.html) with **Download raw file** and open it locally. The browser compares 7 synthetic scenarios evaluated by the [Python model](demo.py). Use **Inspect the sample input** to see the values behind each decision.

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

## Run it with your own inputs

Use Python 3.11 or later in the extracted project directory. The examples use the standard library.

```sh
python demo.py
python -m unittest -v
```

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

---

**Inside the wider project** · The following design notes cover the source project. Any historical results refer to those earlier builds.

## The smallest useful restart

A researcher should be able to return to an unfinished task, identify the exact document it used and continue from the last accepted decision. Recreating that behavior requires more than copying a conversation. The role, evidence and task revision each have to agree.

## From a template to a committed turn

Provisioning binds an identity to a fresh home and the intended backend. At the start of a turn the runner claims a unique identifier. A bounded retrieval request can then bring back approved shared material alongside the agent’s own context. An artifact produced during that turn is separate from the decision to accept it.

Consider a document titled “Release checklist” that has changed twice. Matching the title alone would let a newer checklist take credit for an older review. The working tree ties source identity, revision and content together. The resume path also checks the mission revision. Finding a newer document does not by itself advance the work.

| Component | What to check |
| --- | --- |
| **Identity** | A role, runtime and home have to agree before an agent uses its tools. |
| **Source binding** | A citation identifies the record, revision and content used for a claim. |
| **Completion** | The matching turn receipt and a valid checkpoint support recovery. Synchronization alone cannot claim completion. |

## A duplicate is a recovery problem

If the caller loses a response after work has been committed, the previous turn identity is the place to look. Repeating the work under a fresh identifier may create a second result. The archived distribution and later implementation differ here, which is why this guide preserves both perspectives.
