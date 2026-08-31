# ADR 002: Prefer Transparent Heuristics For The Fixture Path

## Context

Small fixture datasets can make complex classifiers look more capable than they are. Heavy models would add setup cost without improving the current regression coverage.

## Decision

Use transparent classification, extraction, and quality-control heuristics for the default fixture path.

## Consequences

The behavior is easy to inspect, test, and criticize. A larger implementation could replace individual stages with learned models while preserving the same schemas, evaluation metrics, and API boundary.
