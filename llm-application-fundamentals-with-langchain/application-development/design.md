# Bug Report Analyzer — Design

## Input

| Field      | Type         | Description                                                   |
| ---------- | ------------ | ------------------------------------------------------------- |
| `bug_id`   | `str`        | unique id                                                     |
| `date`     | `date`       | when the issue was reported                                   |
| `user_id`  | `str`        | who reported about the bug                                    |
| `bug_code` | `int`        | code og the bug                                               |
| `bug_text` | `str`        | bug text                                                      |
| `note`     | optional `str` | optional notes about how to reproduce the bug and what happened |

### Example

```
bug_id: 'bcucboelcnbowi164dc6wdc4',
date: '2026-11-12',
user_id: '24edw1d54desd',
bug_code: 429,
bug_text: 'Ran out of credits',
note: 'I have sent a request to you ai chat, but it showed this error under propmt input'
```

### Validation rules

```
bug_id: 'cecev1we41c5we',  — should be unique and not be empty
date: '2026-11-12', — should be a pst date, not future and can not be emoty
user_id: '24edw1d54desd', — should not be empty
bug_code: 503, — should ni=ot be emoty and an integer with 3 digits
bug_text: 'Ran out of credits', — should not be empty
note: 'I have sent a request to you ai chat, but it showed this error under propmt input' — optional, may leave empty
```

## Task

**Web development:** Analyze bug reports to extract the affected feature, reported problem, reproduction steps, and urgency.

## Output

| Field                 | Type                          | Description                                    |
| --------------------- | ----------------------------- | ---------------------------------------------- |
| affected feature      | `str`                         | what was broken                                |
| what was the problem  | optional `str`                | why it broke                                   |
| fixing steps          | optional `list[dict[int, str]]` | how to fix the problem, or to wait needed      |
| urgency               | `int` (1–10)                  | how fast we are going to solve it              |
