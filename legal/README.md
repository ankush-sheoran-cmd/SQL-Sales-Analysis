# Desire Matrix — legal policies

Paste-ready policy text for desirematrix.com.

## Why these are files and not already live

The Shopify connector used for this work does not hold the `write_legal_policies`
scope, so `shopPolicyUpdate` is rejected. These have to be pasted in by hand.

## How to install

Shopify admin → **Settings → Policies**. Each file maps to one field. Open the
file, copy the HTML, and paste it into the matching box using the `<>` (Show
HTML) view in the editor — pasting as rich text will mangle the markup.

| File | Shopify field | Resulting URL |
|---|---|---|
| `privacy-policy.html` | Privacy policy | `/policies/privacy-policy` |
| `terms-of-service.html` | Terms of service | `/policies/terms-of-service` |
| `refund-policy.html` | Refund policy | `/policies/refund-policy` |
| `shipping-policy.html` | Shipping policy | `/policies/shipping-policy` |
| `contact-information.html` | Contact information | `/policies/contact-information` |

Only the privacy policy currently exists on the store, and it is Shopify's
unedited default template with no Indian data-protection content. Replace it
with `privacy-policy.html` rather than appending to it.

## What still needs your input

- **Phone number.** Every policy lists email only. Add a contact number to
  `contact-information.html` and to the Privacy and Refund policies once you
  have one — the Consumer Protection (E-Commerce) Rules expect a working
  contact channel, and a phone number materially improves COD conversion.
- **Grievance Officer.** You asked to defer this. The Consumer Protection
  (E-Commerce) Rules 2020, Rule 4(5) requires a *named* officer with published
  contact details. As an interim measure every policy here routes complaints to
  `contact@desirematrix.com` with the 48-hour acknowledgement and one-month
  resolution commitments the Rules require. That covers the process obligation
  but not the naming obligation — add the name before you scale.
- **GSTIN.** Removed from the footer entirely rather than left as a placeholder,
  since the business is not registered. Add it back to
  `sections/dm-footer.liquid` when registration comes through.

## Note on the email domain

You gave `contact@desirematrix.com` for customer care and `contact@desirematrix.in`
for the Organization schema. Everything here uses **`.com`**, matching the live
domain. If `.in` is correct, it needs changing in these five files and in
`snippets/dm-structured-data.liquid`.

## Legal review

These are drafted against the text of the applicable Indian rules by an
engineer, not a lawyer. The disclosure and policy obligations they cover are
unambiguous. Three areas are genuinely contested and need Indian counsel before
launch: the obscenity position under BNS ss.294–295, licensing for the creams,
sprays and supplements under the Drugs and Cosmetics Act and FSSAI, and customs
exposure on imported stock under s.11 of the Customs Act.
