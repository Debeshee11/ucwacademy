# Careers: setup and daily use

**Share this one link with every applicant: `https://ucwacademy.in/#/careers`**
To open a specific role, use `#/careers/apply?role=er&level=intern` (open roles: `er`, `rm` at `intern` or `job`; `da` at `job` only. To open or close a position, edit `OPEN_POSITIONS` in `functions/lib/careers_core.js` and `OPEN` in `one/js/careers.js`). Add `&src=naukri` (any word) to see where people came from.

## What candidates get
1. A page with the open roles, the five stages and an honest promise: every application gets a reply.
2. An apply form: details, CV (PDF or Word, up to 4 MB), links, consent.
3. A private link (shown on screen and emailed). No password. It opens their journey: Aptitude, Role knowledge, Work sample, Judgement and behaviour, Video introduction.
4. Each stage is timed on our server from the moment they press Begin. Answers save as they go and resume after a reload.
5. Knock-out after Stage 1 (below 35%) and Stage 2 (below 40%), with a kind email. You can reopen any stage from the admin page.
6. A status they can check any time, reminders after 3 and 8 days of silence, and a decision promise of 7 days.

## What you get (Admin > Careers pipeline, `#/careers-admin`)
- Every applicant with composite score, stage scores, integrity signals (left the page, pasted, left full screen), overdue marker.
- The CV, work-sample text with the scoring breakdown, stories, the video, a 1 to 5 video rating.
- One click: Shortlisted, Interview, Offer, On hold, Rejected (each emails the candidate), bulk actions, Export CSV, reopen a stage, copy a candidate's link.
- A daily digest email to the admin of finished applications with no decision for more than 7 days.

## One-time setup
1. **Push.** The existing GitHub Action tests and deploys the functions and the rules. The daily reminder job needs the Cloud Scheduler API: if the deploy says so, enable it in Google Cloud Console and re-run the Action.
2. **Storage.** Firebase Console > Storage > Get started (the default bucket must exist; CVs and videos are stored there, private).
3. **Upload the question bank.** Admin > Careers pipeline > Setup > Upload question bank > `careers-bank.json` (from the private zip, never from the repository). Candidates cannot start until this is done.
4. **Emails.** Firebase Console > Extensions > install **Trigger Email from Firestore**. Collection: `mail`. Give it an SMTP login (your company mailbox or any email service). Every email the system writes to `mail` is then sent. Until you do this, nothing is emailed: copy a candidate's link from their page and send it yourself.
5. **Optional, AI marking of the work sample.** Add a GitHub secret `ANTHROPIC_API_KEY`, then re-run the "Deploy backend" Action. Without it the work sample gets a keyword first-pass score and you read it. With it, an AI marks against the rubric, and a person still decides.
6. Test the whole path once with your own email and a test CV.

## Honest limits
- The question bank was written by us and is a good start, not a validated psychometric test. Read the shortlist, not just the score. Review the bank every quarter and replace questions that leak.
- Proctoring is light (tab switches, paste, full screen, random papers and option order, server-side timers). It cannot stop someone with a second device. Treat the signals as prompts to ask questions in the interview.
- Video is not auto-scored. You rate it for people you are considering.
- Applicants' data: the privacy notice now has a section for applications and says 12 months retention. Have your lawyer read it, and delete old applications on that schedule.

## Application form (December 2026)
Four short steps: eligibility (must-have rules stop the application, flags go to the team), about you and CV, three written stories plus one short role task, consent. A reference such as UC-2026-00001 is issued on submit. The rules live in `eligibility()` in `careers_core.js` and run in the browser and again on the server. Pay: no range is shown; candidates give last monthly pay (jobs) and expected monthly pay or stipend. The Data Analyst bank is already inside `careers-bank.json` (upload it again from Admin, Careers pipeline, Setup).
