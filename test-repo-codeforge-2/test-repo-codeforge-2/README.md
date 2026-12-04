# test-repo-codeforge-2

A small Python repository for testing CodeForge AI's repository ingestion, hybrid retrieval,
Bug Agent, Code Review Agent, Test Agent, and controlled repair workflow.

## Project overview
This package contains a simple library-loan eligibility service. It determines whether a
member can borrow another book based on the number of active loans and the member's loan limit.

## Setup
Python 3.10+ is recommended.

```bash
python -m pip install -e ".[dev]"
pytest -q
```

## Repository structure
```text
src/library_manager/
  __init__.py
  borrowing.py
tests/
  test_borrowing.py
```

## Expected behaviour
A member may borrow another book only while their active-loan count is below their
configured loan limit. When the active-loan count has reached the limit, another loan
must be rejected.

The test suite includes boundary cases for zero loans, below-limit, at-limit and
over-limit counts.

## CodeForge AI test suggestion
Synchronise this repository, run repository analysis, and inspect the findings for
`can_borrow`. Then use the test workflow to verify the reported behaviour before
attempting any repair. This repository intentionally contains a small logic defect.
