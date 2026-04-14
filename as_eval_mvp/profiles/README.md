# Profiles

This directory stores user profiles for `AI Station` (`AS`) research.

Purpose:

- describe concrete user types from the user's point of view
- anchor scenario discovery in real workflows instead of product features
- separate stable persona traits from day-level workflow details

Recommended split:

- `profiles/*.md`: who the user is, what they care about, how they buy, what they fear
- `workflows/*.md`: what their day or week actually looks like
- `scenarios/*.md`: where AS can fit into that workflow
- `cases/*.json`: executable evaluations derived from stable scenarios

Preferred profile structure:

- `Layer 1`: first-person immersive profile
- `Layer 2`: third-person calibration
- `Layer 3`: workflow handoff
- `Layer 4`: product-fit analysis
- optional structured task table

Minimum standards:

- direct inputs and inferred traits must be visibly separated
- workflow hints should be present, but full time-ordered work belongs in `workflows/`
- product-fit analysis should identify both pull and resistance
- each profile should link to a dedicated workflow file when available

Current profiles:

- `us_austin_solo_saas_founder.md`
- `us_chicago_ios_subscription_founder.md`
- `us_denver_shopify_app_founder.md`

Important rule:

- Keep direct facts and inferred traits visibly separate.
- If a profile cites public research, label what is observed vs inferred.
