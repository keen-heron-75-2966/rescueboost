# RescueBoost — demo video script (≤3:00, target 2:40)

Record on phone or screen capture. Show the working product in the first
20 seconds (reviewers shortlist from video). Speak plainly; captions on.
Never show ID documents, passwords, or real payment details.
State "simulated donation" out loud — honesty is part of the pitch.

| Time | Show | Say |
|---|---|---|
| 0:00–0:20 | App home, donor feed | "This is RescueBoost. Donor feeds usually show the cutest pets first. We show the pets most likely to be overlooked first." |
| 0:20–0:50 | Rescuer form: Milo, senior cat, 1 photo, health issue, RM600 | "A rescuer enters basic facts — no writing skill needed. Milo is senior, needs dental care, and has one photo." |
| 0:50–1:20 | Tap Build campaign; risk %, top factors, tips | "Our model, trained on the PetFinder starter data, estimates his long-stay risk and explains why: age, few photos, health. It also suggests fixes." |
| 1:20–1:50 | Tiers + Copy share text | "It builds the campaign for her: food for a week, a vet visit, a full month — plus a share message she can paste anywhere." |
| 1:50–2:15 | Donor feed re-ranked; progress bars; Donate (simulated) dialog | "Donors see highest-risk pets first, with progress on each campaign. This checkout is simulated — no real money moves in the demo. In production, funds pay the verified rescuer with a receipt." |
| 2:15–2:40 | Change inputs to a young vaccinated kitten, 8 photos; low risk | "Same form, young vaccinated kitten with many photos: risk drops sharply. The model is live, not a mock-up." |
| 2:40–3:00 | Notebook metrics screenshot + app | "Validation, calibration and subgroup checks are in our public Kaggle notebook. The site is static with in-browser inference, so cost per thousand users is near zero. RescueBoost: overlooked pets first." |

## Shot list / screenshots for the writeup
1. Donor feed (risk order + progress bars).
2. Milo campaign (risk, factors, tiers).
3. Simulated-donation dialog.
4. Notebook: metrics + calibration table (real data only).
5. Young-kitten contrast shot.

## Before recording
- [ ] Real-data weights in app (`synthetic:false`), numbers in script match notebook.
- [ ] Live demo URL works on a phone, logged out.
- [ ] No personal data on screen; notifications off.
- [ ] Video ≤3:00, captions checked, uploaded unlisted/public per rules.
