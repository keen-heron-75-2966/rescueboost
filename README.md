# RescueBoost — overlooked pets first

Built for the Kaggle **PetFinder.my — AI Fur Good** hackathon by Taddeo Mungai.

RescueBoost flags pets likely to wait longest for adoption and builds a ready-to-share
fundraising campaign for them, so donor attention goes to overlooked pets first — not
just the cutest photo.

- **Live demo:** GitHub Pages (link added after publishing). Donations in the demo are
  **simulated — no real money moves**.
- **Model:** logistic regression estimating P(waiting >30 days), trained on the real
  PetFinder starter data on Kaggle: n=14,993, test AUC 0.6424, baseline rate 0.5018,
  `synthetic: false`. Weights in `weights.json`; inference runs in the browser ($0).
- **Code:** `index.html` (static app), `model/train.py`, `model/rescueboost-notebook.ipynb`.
- No PetFinder.my scraping. Demo pets are labelled demo.
