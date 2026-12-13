# TradeCheck: design document

Personal portfolio project (2026). The scenario is assumed: no organisation was interviewed or observed.

## Problem
Staff estimate import costs by hand and miss incomplete orders.

| Current | Proposed |
|---|---|
| Manual spreadsheet sums | Batch estimate with error messages |

## Functional requirements
- Read orders and rates from CSV
- Calculate duty, VAT and total
- Report missing or invalid data

## Non-functional requirements
- Exact decimal arithmetic
- Rates editable without changing code

## Feasibility
- Operational: one command
- Technical: Python standard library
- Economic: free tools
- Social: less re-typing
- Legal: estimates only; verify rates with the customs authority

## Use cases
```mermaid
flowchart LR
  C[Clerk] --> A(Load orders)
  A --> B(Check data)
  B --> D(View estimate)
```

## Classes and modules
```mermaid
classDiagram
  class TradeCheck {
    +estimate(value, duty, vat)
    +process(rows, rates, vat)
    +main()
  }
```

## Sequence
```mermaid
sequenceDiagram
  Clerk->>Tool: orders.csv
  Tool->>Rates: read
  Tool->>Tool: validate and calculate
  Tool-->>Clerk: results
```

## Data model
```mermaid
erDiagram
  RATE ||--o{ ORDER : applies_to
  RATE {
    string category PK
    decimal duty_percent
  }
  ORDER {
    string order PK
    string destination
    string category
    decimal value
  }
```

## Development and testing
Built in small steps: requirements, design, code, automated tests, manual check. A real rollout would add user acceptance testing.

## Changeover
- Direct: quick and cheap, but risky if it fails
- Parallel: safe, but doubles the work
- Pilot: limits risk to one site

Recommended: Parallel until results match manual checks.

## Limits and next steps
- Rates are examples, not official tariffs
- One VAT rate for all destinations, which is not how real trade works
