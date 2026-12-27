# RescueBoost — writeup draft (≤1,500 words; fill bracketed numbers from the real Kaggle run)

> Status 26 Dec 2026: draft only. Do NOT submit with synthetic metrics.
> Replace every [bracket] after retraining on the real starter `train.csv`
> and confirm `weights.json` has `"synthetic": false`.

## Problem
The pets who wait longest in shelters are often not the ones donors see first.
Feeds sorted by newest or cutest photo bury senior, sick, shy or poorly
photographed animals — exactly the ones whose care costs rescuers most.
Small rescuers also lack time and writing support to run a good campaign.

## What we built
RescueBoost is a digital fundraising site with a model at its centre.
A rescuer enters basic facts about a pet (species, age, photos, health,
vaccination, story, amount needed). The model estimates long-stay risk —
the probability the pet is still waiting after 30 days. The site then:
1. builds a ready-to-share campaign with donation tiers
   (food for a week ≈10% of goal, vet visit ≈35%, full month =100%),
2. explains the top risk factors and suggests listing fixes
   (e.g. add photos, lengthen the story, state a vaccination plan),
3. ranks the donor feed by risk, so overlooked pets appear first,
4. shows progress (raised vs goal) on every campaign.

Demo donations are simulated and clearly labelled; no real money moves.

## Data and model (30%)
We use only the official starter data: PetFinder Adoption Prediction
(14,993 profiles with AdoptionSpeed). We never scrape PetFinder.my.
Target: `AdoptionSpeed >= 3` (waiting over 30 days or not adopted).
Features mirror what a rescuer can enter: species, log age, log fee,
photo/video counts, description length, vaccinated/dewormed/sterilised/
health, maturity size, fur length, quantity, has-name.
Model: logistic regression implemented in pure Python (no dependency
risk), exported as a small weights file that runs in the donor's browser.
Validation: seeded 80/20 split on the real starter data (14,993 profiles,
run on Kaggle 26 Dec 2026): test AUC 0.6424. [Still to insert from the
notebook output: long-stay base rate, log-loss/Brier, calibration by
risk decile, AUC by species and age band.] A synthetic-data smoke test
(AUC 0.734) was used only to test the pipeline before data access and is
not a performance claim. Next iteration: Pawpularity photo score and a
gradient-boosting comparison, kept only if it wins out-of-sample.

Why logistic regression: interpretable factors rescuers can act on,
tiny model, $0 inference, and honest calibration matter more here than
a small AUC gain from a black box.

## Impact and viability (30%)
Who pays: individual donors giving small amounts to a named pet.
How money reaches rescuers (production design): donor pays through a
payment provider; funds are held against the verified rescuer/shelter
campaign and paid out to their bank/e-wallet, with a receipt, progress
update, and a cap at the stated goal. Verification (identity + shelter/
rescuer evidence + vet estimate for medical goals) gates payout, which
reduces fraud risk. The hackathon demo simulates checkout end to end.
Impact mechanism: attention is reallocated from already-popular pets to
high-risk pets, and campaign creation drops from hours to minutes.
[Insert any pilot/feedback evidence gathered in January, or state plainly
that none was gathered.]

## Functionality and UX (20%)
One static page, works on a phone, no account needed to try it.
Rescuer flow, risk explanation, tiers, copyable share text, risk-ranked
donor feed with progress bars, and a simulated checkout dialog.
Judges can enter fresh pets and see scores change (e.g. old/sick/no-photo
scores far higher than young/vaccinated/many-photos).

## Operating cost and margin (10%)
Static hosting plus in-browser inference: about $0–5 per month per
1,000 users (hosting/CDN only), because there is no server-side model.
Against even a modest campaign (e.g. RM600), serving cost is negligible;
the real production costs would be payment-provider fees and verification
time, which should be disclosed to donors rather than hidden.

## Limitations and honesty
Adoption speed is a proxy for fundraising difficulty, not the same thing.
Historical listings may encode biases (e.g. photo quality, breed demand);
subgroup checks are in the notebook and ranking by need is a deliberate
counterweight, not a claim of fairness achieved. Health goals need vet
evidence. We submit early (mid-February) and keep the demo online
through judging.

## Links
Live demo: [URL]. Public notebook: [URL]. GitHub: [URL]. Video: [URL].
