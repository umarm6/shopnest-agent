```mermaid
flowchart LR
  T[Ticket] --> R[Router - Haiku]
  R -->|order status| W[Tracking workflow]
  R -->|refund| A[Refund agent - Sonnet]
  A --> PS[(Policy search)]
  A --> RG{Refund gate - code}
  RG -->|<= $100| AUTO[Auto refund]
  RG -->|> $100| HQ[Human queue]
  W & AUTO & HQ --> LOG[(Audit log)]
```
