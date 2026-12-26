# Cerevia drops

A small static follow-gate site for [@Cerevia_](https://x.com/Cerevia_) on X, hosted on GitHub Pages.

Live: https://nepalgunji.github.io/cerevia-drops/

Each offer lives at its own path, e.g. https://nepalgunji.github.io/cerevia-drops/adobe-express-airtel/

## How it works

1. **drop a post link** — the visitor pastes any X post link (`x.com` or `twitter.com` `/status/` URL).
2. **follow** — a Follow button opens `https://x.com/intent/follow?screen_name=Cerevia_` in a new tab. The unlock button appears only after the visitor has tapped Follow and come back to this tab.
3. **unlocked** — the official offer page opens from a big button.

Everything runs in the browser. The pasted link is only checked on the page: nothing is stored, sent, or tracked. No analytics, no cookies, no form submissions.

The site uses its own Cerevia branding. It is not affiliated with any company whose offer is linked, and every offer links only to that company's official page.

## Offers

> Every offer links to the official company or telecom page and was checked on 26 Dec 2026. Re-check eligibility, price and end dates before sharing.

All offers are defined in **`offers.js`**:

```js
window.CEREVIA_OFFERS = [
  {
    slug: "adobe-express-airtel",                  // URL path: /adobe-express-airtel/
    title: "Adobe Express Premium, 12 months",      // used in the page title and on step 3
    headline: "unlock Adobe Express Premium.",      // big heading on the page
    company: "Airtel x Adobe",                      // "Offer is run by <company>."
    officialUrl: "https://www.airtel.in/adobeexpress/", // the OFFICIAL page only (https)
    note: "For active Airtel users in India. Activate by 28 Jan 2027."
  }
];
```

## Add a new offer

1. Open `offers.js` and copy an existing entry.
2. Change `slug`, `title`, `headline`, `company`, `officialUrl` and `note`. Use a new slug with lowercase letters, numbers and dashes.
3. Regenerate the pages:
   ```bash
   python3 build.py
   ```
4. Commit and push. GitHub Pages updates in about a minute.

The new offer is then at `https://nepalgunji.github.io/cerevia-drops/<slug>/` and is listed on the home page.

To remove an offer, delete its entry from `offers.js`, delete its folder, and run `python3 build.py` again.

## Files

- `offers.js` — the offer list (edit this)
- `build.py` — generates `<slug>/index.html` for each offer and the root `index.html`
- `assets/style.css`, `assets/app.js` — shared design and the 3-step flow
- `assets/og.png` — link preview image (text-only Cerevia branding)
