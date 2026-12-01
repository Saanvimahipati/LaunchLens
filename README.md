# LaunchLens
Student startup validator · CIEn, RV University · June–July 2026

A reconstructed full-stack local prototype based on the internship report and two review decks. Dark responsive UI, authentication, SQLite persistence, five-factor scoring, eight-week roadmap, funding application tracking and historical benchmark dataset.

## Run locally
Requires Python 3.10+; no dependencies. Run `python server.py`, then open http://localhost:8000. Create a local account. Offline mode works without credentials. For optional live integrations set `GEMINI_API_KEY`, `GEMINI_MODEL` (a model available to your account), and `BRAVE_API_KEY` in your environment before starting. Idea details are transmitted to configured providers; do not submit confidential information without permission.

## Architecture
Browser HTML/CSS/JS → Python HTTP JSON API → SQLite; optional Gemini and Brave Search calls are server-side. The report describes React and direct API calls; Review 2 describes Firebase and a 100-point score. This reconstruction uses vanilla JS and SQLite for zero-dependency local execution, keeps keys server-side, and uses a transparent equal-weight rubric (five ratings of 1–5, sum × 4). It is not a trained ML predictor. Historical scores are preserved separately on the original 10-point scale. Gemini generates qualitative analysis, not the rubric score. No actual payment, investor transmission, or Firebase integration. Local-only authentication is not production-ready (no TLS, rate limiting, session expiry or password recovery).

## Dataset
`data/benchmarks.csv` transcribes Table 5.1 of the final report. Five cases only; not ground truth or training data. Live search is optional; no static competitor dataset was supplied. Offline recommendations are templates, not live market research.

## API
POST /api/signup, /api/login, /api/logout, /api/validate, /api/funding; GET /api/records, /api/benchmarks. Protected endpoints use bearer session tokens.

## Tests
`python -m unittest discover -s tests`.

## GitHub
Create an empty private repository named `launchlens` in GitHub, then run:
```sh
git init
git add .
git commit -m "Add LaunchLens full-stack reconstruction"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/launchlens.git
git push -u origin main
```
Review team permissions before making public. Do not commit credentials, local databases or original signed reports. GitHub Actions runs unit tests. For public deployment, replace the development server with a production framework, add managed authentication, HTTPS, rate limits, privacy controls and persistent storage.

## Academic credit
Original project team: Saanvi Mahipati, Sanjana Gothe, Sneha Bagewadi, Yashvi Jain. Guide: Prof. Shilpa Hiremath. This repository is a new reconstruction, not the original internship source or a reproduction of original experimental results.

## India edition billing
Proposed plans: Starter ₹199, Growth ₹499, Scale ₹999 per 30 days. Funding amounts are INR. The checkout is a local PhonePe-style simulation, not an actual PhonePe integration. Server-side prices are stored in paise, and simulated orders are saved to history. No UPI credentials are collected. Actual sandbox integration requires authorized merchant credentials and server-side order verification. See https://developer.phonepe.com/phonepe-payment-gateway/pg-v2-standard-checkout-integration . No recurring payments or feature gating implemented.

## Cloud and dataset upgrade
Install `pip install -r requirements.txt`. Enable Email/Password authentication and Firestore in your Firebase project. Set FIREBASE_PROJECT_ID, FIREBASE_WEB_API_KEY and GOOGLE_APPLICATION_CREDENTIALS in your shell (do not commit credentials). The backend verifies Firebase ID tokens and stores records in per-user Firestore collections. Existing SQLite records are not automatically transferred. Firebase sessions currently require re-login after token expiry. Deploy the deny-all client Firestore rules; the backend Admin SDK uses IAM.

Run `python datasets.py` to retrieve India population, internet usage, GDP growth and unemployment from World Bank Open Data, 2015–2025. The generated CSV preserves source URLs and missing values. Latest available observations are passed to Gemini as macroeconomic context, not direct startup demand. No external observations are bundled because network retrieval has not been verified. The original benchmark CSV remains included.

PhonePe remains a local simulation, not a real merchant connection. GitHub Actions runs tests; repository publication and cloud hosting require authorized account access. Do not deploy this prototype publicly without HTTPS, rate limits, session hardening and security review.

## Professional edition
Horizontal navigation, persistent light/dark theme, business and investor registration, opt-in startup listings and investor applications. New role profiles, listings and applications use local SQLite even when optional Firebase authentication is enabled. Use fictional demo contact details; identity and company registration are not verified. Revenue is a founder-entered scenario, not a prediction. Score remains a self-assessment; optional live search and economic evidence are displayed separately. No real funding or payment occurs. Not production ready. Existing accounts without profiles need a fresh demo account. Academic credits retained in documentation only.
