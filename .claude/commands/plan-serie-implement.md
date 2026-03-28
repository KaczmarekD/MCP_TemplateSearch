# Implement Steps from Joplin Notebook

You are executing an implementation series from a Joplin notebook. Follow this workflow precisely.

## Input

The user provides a Joplin notebook name as argument: $ARGUMENTS

If no argument is provided, ask the user for the notebook name.

## Workflow

### Phase 1: Discover Steps

1. Use `mcp__joplin__list_notebooks` to list all notebooks
2. Search the list for a notebook whose name matches the provided argument (case-insensitive, partial match allowed)
3. If no match found, print the available notebook names and ask the user to pick one
4. If multiple matches found, print the matches and ask the user to pick one
5. Use `mcp__joplin__read_notebook` with the matched notebook_id to list all notes
6. Filter for todo notes (notes with `is_todo: true`) that are **unchecked** (not yet completed)
4. Sort them by title (they are prefixed with "Step XX —" for ordering)
5. Print the full list of steps to the user with their status:
   - Completed steps
   - Current step (first unchecked)
   - Remaining steps

### Phase 2: Execute Steps One-by-One

For each unchecked step, in order:

#### 2a. Read & Present

1. Use `mcp__joplin__read_note` to read the full step content
2. Print a clear header: `## Executing: Step XX — [Title]`
3. Print the goal and list of sub-tasks to the user
4. Ask the user: "Ready to implement this step? (The sub-tasks are listed above)"

#### 2b. Implement Sub-Tasks

1. Read the sub-tasks (marked with `- [ ]` in the note)
2. For each sub-task:
   - Print: `### Sub-task X.Y: [description]`
   - Implement the code changes described
   - After implementation, immediately run the **Test** described in that sub-task
   - If the test passes: print a checkmark and move to the next sub-task
   - If the test fails: attempt to fix the issue (max 2 retries), then ask the user for help if still failing

#### 2c. Validation Phase

After ALL sub-tasks in a step are implemented:

1. Print: `## Validation Phase — Step XX`
2. Run the "Done criteria" test described at the bottom of the step note
3. Run any additional verification that makes sense:
   - If code was written: check it imports without errors
   - If a server was modified: verify it starts
   - If DB changes: verify migrations run
   - If API endpoints: verify they respond
4. Print a summary table:

```
| Sub-task | Status  | Test Result |
|----------|---------|-------------|
| X.1      | Done    | PASS        |
| X.2      | Done    | PASS        |
| X.3      | Done    | PASS        |
```

#### 2d. Mark Complete & Advance

1. If all tests pass:
   - Use `mcp__joplin__edit_note` to update the note — check off completed sub-tasks (`- [x]`)
   - Mark the Joplin todo as completed
   - Print: `Step XX completed. Moving to Step XX+1.`
   - Continue to the next unchecked step

2. If any test fails after retries:
   - Print which sub-tasks failed and why
   - Ask the user how to proceed:
     - "Retry the failing sub-tasks"
     - "Skip this step and continue"
     - "Stop implementation"

### Phase 3: Completion

When all steps are done (or the user stops):

1. Print a final summary:

```
## Implementation Summary

| Step | Title                        | Status    |
|------|------------------------------|-----------|
| 01   | MCP Server Updates           | Completed |
| 02   | FastAPI App Skeleton         | Completed |
| ...  | ...                          | ...       |
```

2. List any steps that were skipped or have failing tests

## Important Rules

- **Never skip the test phase.** Every sub-task has a test — run it.
- **Read the "Depends on" section** of each step. If a dependency step is not completed, warn the user before proceeding.
- **General QA is always available.** If the user asks a question mid-implementation, answer it and then continue where you left off.
- **Keep the Joplin notes updated.** Check off sub-tasks as they are completed so progress is tracked even if the session is interrupted.
- **If a step modifies files outside this repo** (e.g., the backend is a separate project), ask the user for the target directory before implementing.
