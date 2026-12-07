# Retained CLI demonstration

Actual stdout from the verified frozen archive run, not invented output or a screenshot. This is a CLI/library project; no GUI is claimed. Machine-specific launcher paths are omitted.

## CLI

Exit code: 0

```text
[
  {
    "rule": "dynamic-eval",
    "line_start": 3,
    "line_end": 3,
    "byte_start": 107,
    "byte_end": 117,
    "span": "eval(user)",
    "source_sha256": "59bc212965e595557b41ce9ced86e0d000fd39e92bf16c2baedfa1ee20145ea9",
    "scope": "seeded static pattern; contextual exploitability not certified"
  },
  {
    "rule": "shell-true",
    "line_start": 7,
    "line_end": 7,
    "byte_start": 167,
    "byte_end": 199,
    "span": "subprocess.run(user, shell=True)",
    "source_sha256": "59bc212965e595557b41ce9ced86e0d000fd39e92bf16c2baedfa1ee20145ea9",
    "scope": "seeded static pattern; contextual exploitability not certified"
  },
  {
    "rule": "sql-interpolation",
    "line_start": 10,
    "line_end": 10,
    "byte_start": 235,
    "byte_end": 290,
    "span": "cursor.execute(f\"SELECT * FROM sample WHERE id={user}\")",
    "source_sha256": "59bc212965e595557b41ce9ced86e0d000fd39e92bf16c2baedfa1ee20145ea9",
    "scope": "seeded static pattern; contextual exploitability not certified"
  }
]

```
