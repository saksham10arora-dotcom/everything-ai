The main law for your app is the **Digital Personal Data Protection (DPDP) Act 2023** and its 2025 Rules. The duties that matter to you are due to start around **13 May 2027**, about five months from now, so build to them from your first user.

I assumed you run this alone with no registered business, your users are in India, and employers don't post jobs or see resumes.

```
REG WATCH  resume job-matching  2026-12-08  jurisdictions: India

MUST DO (by ~13 May 2027; DPDP notified, these parts not yet in force)
- Notice + consent (s.5, s.6, Rule 3) → plain screen before upload: what you collect,
  why, how to withdraw, exercise rights and complain; unticked box; log it
- Deletion (s.8(7)) → unsubscribe link, "delete my account", purge inactive users
- Security (s.8(5), Rule 6) → private storage, expiring links, encryption, 2FA,
  access logs kept 1 year, backups
- Vendors (s.8(2)) → accept data processing terms for host, email and any AI API
- Breach (s.8(6), Rule 7) → tell users and the Data Protection Board without delay;
  detailed Board report within 72 hours
- Contact + rights (s.8(9), ss.11-14, Rules 9, 14) → publish a privacy email; handle
  access, correction, erasure, nomination; grievances within 90 days at most
- Under-18s (s.9) → simplest is 18+ only; otherwise you need verifiable parental consent

SHOULD DO (now)
- Ask users to strip Aadhaar, PAN, photo, date of birth and address from resumes
- Never share a resume with employers without separate consent
- Use job sources that permit reuse; drop listings that charge applicants
- If breached, report to incident@cert-in.org.in even though you're likely not required to

WATCH
- Proposal to shorten the DPDP timeline (mainly for large "significant" firms):
  no notification found
- Data Protection Board: reported to have no members appointed yet
- Draft Private Placement Agency Bill 2025: would require agency registration;
  unknown whether a free matching service counts

RECENT ENFORCEMENT ON SIMILAR COMPANIES
- None found for DPDP or for resume/job-matching services (limited search)
```

**What probably doesn't bind you today**
- **CERT-In's 6-hour breach reporting:** its [official FAQ](https://www.cert-in.org.in/PDF/FAQs_on_CyberSecurityDirections_May2022.pdf) says individual citizens aren't covered. That could change if you add teammates or register a business.
- **The 2011 sensitive-data rules:** these apply to a "body corporate", which you probably aren't. I didn't read their official text.

**Being a free student project doesn't exempt you from DPDP**, as far as I found. The maximum penalties are large (up to ₹250 crore for security failures), but they are ceilings for significant breaches, and proportionality is weighed.

**One question for a lawyer or your college's legal clinic:** if a user deletes their resume, must you still keep it for a year? Rules 6 and 8(3) require some one-year retention, which sits awkwardly with erasure on request.

**How far to trust this:** the government sites hosting the DPDP texts refused automated reading. The DPDP section and rule details come from [dpdpa.com](https://www.dpdpa.com/), an unofficial copy, and the May 2027 date from secondary sources. Check both against the Gazette before launch. This isn't legal advice.

**Tell me if any of these apply,** because the answer changes: users in the EU or UK, employers using the app, anyone under 18, teammates or a registered entity, or ads or payments later.

The full table, with whether you meet each requirement and the source links, is saved in `compliance/resume-job-matching-2026-12-08.md`. Most items are marked "unclear" because I haven't seen your app.

Sources:
- [CERT-In Directions, 28 April 2022 (official)](https://www.cert-in.org.in/PDF/CERT-In_Directions_70B_28.04.2022.pdf)
- [CERT-In FAQ (official)](https://www.cert-in.org.in/PDF/FAQs_on_CyberSecurityDirections_May2022.pdf)
- DPDP copies: [s.5](https://dpdpa.com/dpdpa2023/chapter-2/section5.html), [s.8](https://dpdpa.com/dpdpa2023/chapter-2/section8.html), [s.9](https://dpdpa.com/dpdpa2023/chapter-2/section9.html), [Rule 6](https://dpdpa.com/dpdparules/rule6.html), [Rule 7](https://dpdpa.com/dpdparules/rule7.html), [Rule 8](https://dpdpa.com/dpdparules/rule8.html), [penalties](https://dpdpa.com/theschedule.html)
- [Timeline-shortening proposal](https://dpdprules.org/blog/dpdp-18-months-to-12-months-proposal)
- [Board appointment status](https://www.techtimes.com/articles/330613/20261113/india-data-protection-board-has-no-appointed-members-consent-manager-rule-takes-effect-friday.htm)
- [Placement Agency Bill summary](https://leglobal.law/2025/10/23/india-indian-government-introduces-the-private-placement-agency-regulation-bill-2025/)
