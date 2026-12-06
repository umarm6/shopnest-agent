# 1. Workflow for order tracking, agent for refunds

## Status

Accepted

## Context

Tracking questions always need the same steps (order lookup, courier
lookup, reply). Refund disputes need judgment over policy and history.

## Decision

Tracking is a fixed workflow written in code. Refunds use an agent loop
with tools.

## Alternatives considered

- One agent for everything: simpler to wire, but slower, costlier and
  harder to test for the 60% of tickets that need no judgment.

## Consequences

- Tracking is fast, cheap and fully testable.

* Two code paths to maintain; the router must classify accurately.
