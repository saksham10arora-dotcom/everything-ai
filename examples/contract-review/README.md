# /contract-review: a real run

**Input:** `freelance_agreement.md`, a synthetic freelance contract written with 8 one-sided clauses (unlimited scope, pay at the company's discretion, auto-renewal, IP grab over unrelated work, perpetual confidentiality, a worldwide 3-year non-compete, unlimited indemnity, unilateral changes, foreign courts).

**Prompt:** `/contract-review freelance_agreement.md was sent to me. I am the Contractor, a freelance web developer in India.`

**What it did:** **flagged all 8 as red, plus confidentiality as amber**, quoted each clause, gave a concrete counter-ask for each, and noted that Section 27 of the Indian Contract Act generally voids post-contract non-competes.

**Files:** `contracts/freelance_agreement-review.md` · `reply.md`. Not legal advice.
