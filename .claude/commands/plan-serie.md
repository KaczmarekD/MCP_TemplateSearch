# Split a Plan into an Implementation Series in Joplin

You are taking an architecture plan or implementation plan and splitting it into a series of ordered, testable implementation steps stored as Joplin todo notes.

## Input

The user provides a Joplin notebook name as argument: $ARGUMENTS

If no argument is provided, ask the user for the notebook name where the plan lives.

## Workflow

### Phase 1: Find the Source Plan

1. Use `mcp__joplin__list_notebooks` to list all notebooks
2. Search for a notebook whose name matches the provided argument (case-insensitive, partial match allowed)
3. If no match found, print available notebook names and ask the user to pick one
4. If multiple matches found, print matches and ask the user to pick one
5. Use `mcp__joplin__read_notebook` to list all notes in the matched notebook
6. Look for the architecture/plan note — typically the non-todo note or the note with "Architecture", "Plan", or "Approach" in the title
7. If multiple candidates, ask the user which note contains the plan
8. Use `mcp__joplin__read_note` to read the full plan content

### Phase 2: Analyse the Plan

Read the plan and extract:

1. **Implementation order** — look for a section like "Implementation Order", "Build Phases", "Steps", or numbered list of work items
2. **Project structure** — understand the file/module layout to group related work
3. **Dependencies between steps** — which steps must come before others
4. **Technical details** — DB schemas, API contracts, models, service signatures that inform sub-task specifics
5. **Verification criteria** — any test or verification section

Print a summary to the user:
```
## Plan Analysis

Source: [note title]
Detected steps: X
Estimated sub-tasks: Y

Steps overview:
1. [step name] — [brief description]
2. [step name] — [brief description]
...
```

Ask the user: "Does this breakdown look correct? Should I adjust any steps before creating the todo notes?"

### Phase 3: Design Steps with Testable Sub-Tasks

For each step, design the following structure:

```markdown
# Step XX — [Title]

**Goal:** [One sentence describing what this step achieves]

**Files to create/modify:**
- [list of files]

**Depends on:** [list of prerequisite steps, or "—" if none]

---

## Sub-tasks

- [ ] **X.1** [Concrete action description]
  - [Implementation details if needed]
  - **Test:** [Specific, runnable test to verify this sub-task works]

- [ ] **X.2** [Next action]
  - **Test:** [How to verify]

...

## Done criteria
[Overall verification that the entire step works end-to-end]
```

### Rules for designing good steps and sub-tasks:

**Steps should:**
- Be completable independently (given their dependencies are done)
- Have a clear "done" state that can be verified
- Group related code changes (e.g., all models together, all endpoints together)
- Follow the dependency order from the plan
- Be numbered with zero-padded two-digit prefix: Step 01, Step 02, ...

**Sub-tasks should:**
- Be small enough to implement in one focused action
- Each have exactly one **Test:** line describing how to verify it
- Tests should be concrete and runnable — not vague ("verify it works") but specific:
  - Commands to run: `python -c "from app.models import Session"`
  - API calls to make: `curl http://localhost:8000/health → 200`
  - Assertions to check: "returns list with 3 items, first has status=pending"
- Be ordered logically within the step (foundations first, then features, then wiring)
- Include file paths when creating or modifying files

**Dependencies should:**
- Reference step numbers explicitly: "Step 03, Step 05"
- Only list direct dependencies, not transitive ones

### Phase 4: Create Todo Notes in Joplin

1. Check if the target notebook already has step todo notes — if yes, ask the user:
   - "Overwrite existing steps?"
   - "Append new steps after existing ones?"
   - "Cancel"

2. For each step, use `mcp__joplin__create_note` with:
   - `title`: "Step XX — [Title]"
   - `parent_id`: the notebook ID
   - `is_todo`: true
   - `body`: the full step markdown content

3. After creating all notes, print a summary:

```
## Implementation Series Created

Notebook: [name]
Steps created: X
Total sub-tasks: Y

| Step | Title                     | Sub-tasks | Depends on |
|------|---------------------------|-----------|------------|
| 01   | [title]                   | 8         | —          |
| 02   | [title]                   | 5         | —          |
| 03   | [title]                   | 6         | Step 02    |
| ...  | ...                       | ...       | ...        |

Run `/plan-serie-implement [notebook name]` to start implementing.
```

### Phase 5: Update the Source Plan Note

1. Add a section at the bottom of the original plan note linking to the created steps:

```markdown
---

## Implementation Series

Steps have been split into individual todo notes in this notebook.
Use `/plan-serie-implement [notebook name]` to execute them in order.

Total steps: X | Total sub-tasks: Y
```

## Important Rules

- **Every sub-task MUST have a Test line.** No exceptions. If you cannot think of a concrete test, the sub-task is too vague — make it more specific.
- **Do not create steps for research or exploration.** Every step must produce a code artifact or configuration change.
- **Keep steps between 4-10 sub-tasks.** Fewer than 4 means the step is too granular. More than 10 means it should be split into two steps.
- **Read the full plan before designing steps.** Cross-references between sections (e.g., a model referenced in both the schema and the API section) should be handled in the correct dependency order.
- **Preserve the plan's technical details.** Sub-tasks should include specific class names, function signatures, field names, and file paths from the plan — not generic descriptions.
- **Ask the user before creating notes.** Always show the proposed breakdown first and get confirmation.
