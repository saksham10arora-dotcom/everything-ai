# REG WATCH: resume upload and weekly job-match emails

Date: 2026-12-08. Jurisdiction: India. First run, so there is no earlier report to compare. Not legal advice.

## The thing
- Free web app: users upload a resume PDF, it is stored, and job matches are emailed weekly. No payments.
- Data: personal data (name, contacts, education, work history, anything else on the resume). Possibly under-18 users.
- Assumed: run by you alone (no company or firm), users in India, no revenue or ads, employers do not post or receive resumes. **If any of these is wrong, the answer changes.**

## Bottom line
The main law is the DPDP Act 2023. Its core duties are due to start about **13 May 2027**. Build to it now. A solo individual probably falls outside the CERT-In Directions and the older SPDI Rules today.

## How far to trust this
- meity.gov.in, indiacode.nic.in and labour.gov.in refused automated reading. **DPDP Act and Rules text below comes from dpdpa.com, an unofficial copy.** Check it against the Gazette.
- CERT-In Directions and FAQ: read from the official PDFs.
- The 13 May 2027 date (13 November 2025 plus 18 months) comes from secondary sources. One says 14 May.

## MUST DO (by 13 May 2027)
DPDP Act and Rules: passed and notified; these provisions are not yet in force.

| Rule | Requirement | Meets it? | Cheapest action |
|---|---|---|---|
| [s.5](https://dpdpa.com/dpdpa2023/chapter-2/section5.html), [Rule 3](https://dpdpa.com/dpdparules/rule3.html) | Standalone plain notice: itemised data, purpose, how to withdraw, use rights and complain to the Board | Unclear | One short screen before upload; offer English or an Eighth Schedule language |
| [s.6](https://dpdpa.com/dpdpa2023/chapter-2/section6.html) | Free, specific, informed, affirmative consent; withdrawal as easy as giving it; you must be able to prove it | Unclear | Unticked checkbox; store timestamp and notice version; one-click unsubscribe and "delete my account" |
| [s.8(7)](https://dpdpa.com/dpdpa2023/chapter-2/section8.html) | Erase on withdrawal or when the purpose ends, unless law requires retention; processors too | Unclear | Delete button; auto-delete inactive accounts (e.g. 12 months, my suggestion). See retention conflict below |
| [s.8(5)](https://dpdpa.com/dpdpa2023/chapter-2/section8.html), [Rule 6](https://dpdpa.com/dpdparules/rule6.html) | Encryption or masking, access control, access logs and review, backups, logs kept 1 year | Unclear | Private bucket, short-lived signed URLs, encryption at rest, HTTPS, 2FA on admin accounts, logging kept 1 year |
| [s.8(2)](https://dpdpa.com/dpdpa2023/chapter-2/section8.html), Rule 6(1)(f) | Processors only under a valid contract with security terms | Unclear | Accept the data processing terms of your host, email provider and any AI/parsing API; avoid tiers that train on your data |
| [s.8(6)](https://dpdpa.com/dpdpa2023/chapter-2/section8.html), [Rule 7](https://dpdpa.com/dpdparules/rule7.html) | On a breach: tell affected users and the Board without delay; detailed Board report within 72 hours | No plan assumed | Write a one-page incident plan and email template |
| [s.8(9)](https://dpdpa.com/dpdpa2023/chapter-2/section8.html), [Rule 9](https://dpdpa.com/dpdparules/rule9.html) | Publish a contact person for data questions | Unclear | A dedicated email address on the site and in rights replies |
| [ss.11-13](https://dpdpa.com/dpdpa2023/chapter-3/section11.html), [Rule 14](https://dpdpa.com/dpdparules/rule14.html) | Access, correction, erasure, grievance (within 90 days at most), nomination | Unclear | Publish how to ask; handle by email |
| [s.9](https://dpdpa.com/dpdpa2023/chapter-2/section9.html) | Under 18: verifiable parental consent; no tracking or targeted ads | Unclear | Restrict to 18+, ask age at signup, delete accounts found to be under 18. Whether self-declaration is enough is unverified (Rule 10 not retrieved) |

Maximum penalties ([Schedule](https://dpdpa.com/theschedule.html)): security failure ₹250 crore; breach notice or children ₹200 crore; other ₹50 crore. These are ceilings; s.33 applies them to significant breaches after a hearing, weighing factors including proportionality.

No student exemption was found. The personal/domestic exclusion ([s.3](https://dpdpa.com/dpdpa2023/chapter-1/section3.html)) does not fit a public service. The startup relief in [s.17(3)](https://dpdpa.com/dpdpa2023/chapter-4/section17.html) needs a government notification and covers recognised companies, firms and LLPs.

## SHOULD DO (now)
- **Use the MUST DO design from your first user.** Retrofitting notice and consent is harder (s.5(2) also requires a notice for earlier consents).
- **Collect less.** Tell users to remove Aadhaar, PAN, photo, date of birth and home address.
- **[CERT-In Directions, 28 Apr 2022](https://www.cert-in.org.in/PDF/CERT-In_Directions_70B_28.04.2022.pdf)** (in force): 6-hour incident reporting, 180-day logs kept in India, NTP sync, point of contact. The [FAQ](https://www.cert-in.org.in/PDF/FAQs_on_CyberSecurityDirections_May2022.pdf) Q7 says individual citizens are not covered. "Body corporate" (Q25) includes a sole proprietorship or association of individuals in commercial or professional activity, and Q28 and Q31 use "all entities" for reporting. If you add teammates or register anything, assume it applies. If breached, report to incident@cert-in.org.in anyway.
- **IT Act s.43A and SPDI Rules 2011** (in force until omitted, reported as 13 May 2027): bind a "body corporate", so probably not you alone. Official text not read. Do not collect passwords in plain text, financial, health or biometric data.
- **Job listings:** use sources whose terms allow reuse; show the source; screen out listings that ask applicants for fees.
- **Never send resumes to employers or third parties** without a separate, specific consent.
- **Email:** include unsubscribe in every message. I found no TRAI rule covering email (its rules found here concern calls and SMS); unverified.

## Open question: retention conflict
Rule 6(1)(e) and [Rule 8(3)](https://dpdpa.com/dpdparules/rule8.html) require keeping personal data and logs for at least one year, unless other law requires otherwise. This sits awkwardly with erasure on request. Rule 8(3) is tied to Seventh Schedule purposes, which I did not read. Ask a lawyer or college legal clinic whether a deleted resume file must be retained. Until answered: stop using it at once, keep logs for a year, and say in the notice what is retained.

## WATCH
- DPDP core duties: about 13 May 2027.
- Proposal (January 2026) to shorten 18 months to 12, mainly for Significant Data Fiduciaries. No notification found ([report](https://dpdprules.org/blog/dpdp-18-months-to-12-months-proposal)).
- Consent Manager provisions: about 13 November 2026. These do not require you to act.
- Data Protection Board: secondary reports say no chairperson or members appointed ([TechTimes, 13 Nov 2026](https://www.techtimes.com/articles/330613/20261113/india-data-protection-board-has-no-appointed-members-consent-manager-rule-takes-effect-friday.htm)).
- Cross-border transfer: allowed unless the government restricts a country ([s.16](https://dpdpa.com/dpdpa2023/chapter-4/section16.html), not yet in force). Stricter sector laws still apply.
- [Draft Private Placement Agency (Regulation) Bill, 2025](https://labour.gov.in/sites/default/files/draft_ppa_bill.pdf): draft, not enacted as far as found. Would require agency registration. I could not read its definition, so whether a free matching service counts is unknown ([summary](https://leglobal.law/2025/10/23/india-indian-government-introduces-the-private-placement-agency-regulation-bill-2025/)).

## RECENT ENFORCEMENT ON SIMILAR COMPANIES
- No DPDP penalty found, and no action found against an Indian resume or job-matching service. This reflects a limited search.
- Related only: police action against fee-charging fake job rackets, e.g. [Delhi, November 2026](https://aninews.in/news/national/general-news/delhi-police-bust-fake-job-racket-in-dwarka-main-accused-arrested-for-cheating-job-seekers20261122125522/). These are fraud cases, not data protection.

## What would change this
- Users in the EU or UK: GDPR applies in many such cases, and AI matching may be high-risk under the EU AI Act.
- Employers posting jobs or viewing resumes: check intermediary rules and the placement bill.
- Charging money, ads, or registering a business: re-run.
