# ADR 002: Prefer Transparent Heuristics For The Reference Implementation

## Context

Small portfolio datasets can make complex classifiers look more impressive than they are. Heavy models would add setup cost without improving the evidence this repository needs to show.

## Decision

Use transparent classification, extraction, and quality-control heuristics for the clean-room reference implementation.

## Consequences

The behavior is easy to inspect, test, and criticize. A production implementation could replace individual stages with learned models while preserving the same schemas, evaluation metrics, and API boundary.
