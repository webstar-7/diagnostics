# NYANSATEK Diagnostics

For laboratories and diagnostic centres: test requests and billing, sample barcode labels, results with normal ranges and High/Low flags, approval by a senior scientist or radiologist, printed reports, results-ready texts, referring doctors and commission, insurers, and reagent stock.
Served at https://webstar-7.github.io/diagnostics/ and sold through https://nyansatek.systems/product-diagnostics.html (GH₵500/month, GH₵5,000/year).

- **Live edition** (default): owners sign in with their email, staff with a username the owner creates in Settings › Users.
  Roles: Administrator, Front desk (requests, payments, release), Scientist (samples and results), Approver (checks and approves results).
  Data lives in the shared business-apps backend in the nyansatek-misc Supabase project (`public.biz_*`), with a copy on the device for offline use.
  A new centre starts with a ready test catalogue (common lab tests, scans, X-ray and ECG with typical adult ranges) to set prices and adjust.
- **Demo** (`#demo`): the sample centre, stored only in the browser. The live demo business (Clearview Diagnostic Centre) has one login per role: admin@, frontdesk@, scientist@ and approver@diagnostics.demo.

`cloud.js` is the sign-in, sync and offline layer shared by all the business apps (the copy in the accounts repo is the original).
The app is built from the shared kit in the Clinic app plus its own screens; sample labels use JsBarcode (MIT licence, Code 128), included in the page so labels print offline.
