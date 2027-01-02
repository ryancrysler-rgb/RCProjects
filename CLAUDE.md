# Memory for Claude: TeamCH3 / TeamFLO work with Ryan Crysler

Loaded automatically at the start of every Claude Code session in this repo. Keep it current.
Detailed history lives in `teamch3-circle/STATUS.md` (read it first when resuming) and `teamch3-circle/README.md`.

## Who and what
- Ryan Crysler runs the TeamCH3 Circle community with Claude Harmon III. Ryan is the **TeamFLO Head Coach** (not Claude).
- Community: **www.teamch3.com** (custom domain live since Dec 14, 2026; ch3.circle.so redirects there).
- Academies (basecamps): TeamFLO (The Floridian, Florida), CH3 Dubai (Head Coach Mike Bolt), CH3 Thailand (Head Coach Joe Marshall).
- TeamFLO Opening Day: **Tuesday, January 5, 2027**. TeamCH3 launch: **Monday, January 4, 2027**.

## Standing rules (from Ryan)
- **Show Ryan drafts before posting anything new**, unless he explicitly says "post this".
- Every new Circle post: `is_pinned: true` and `is_truncation_disabled: true`. Never unpin older posts unless asked.
  CHANGED (Ryan, Jan 2): no featured/pinned posts in any basecamp, so new posts use `is_pinned: false`. All unpinned Jan 2
  (Parents welcome post still pinned). The daily season pin task below is still on; Ryan asked whether to stop it.
  Exception (approved): daily TeamFLO season session posts pin today, unpin yesterday, in TeamFLO and Junior Basecamp.
  Circle allows only ONE pinned post per space (checked Dec 29): each new pin silently unpins the last. In Junior Basecamp
  Day 1 is pinned now; from Jan 5 the daily task pins one session at a time in both spaces.
- Copy: Basecamp naming; juniors are 13 to 19 and adults can't access junior spaces; welcome posts signed "Claude";
  no phone-app mentions; no swing videos; **no prices in public copy** (beta, no paywalls). Prices are fine on
  private handouts such as the one-pagers.
- Elite Basecamp (Circle space 2904217): only Ryan and Claude. Coaches never get Elite Basecamp access.
- Cam Smith round posts: confirm the report is in Ryan's Gmail before writing them.
- Never evade bot checks (Circle, DP World Tour, Cloudflare challenges). Never ask Ryan for passwords or 2-step codes.
- Never share Ryan's personal email with outside services without approval.
- Git: work on branch `claude/stoic-meitner-nkkvvp`, commit and push everything, no PRs unless asked, no model IDs in commits.
- Scheduled tasks: disable with update_trigger rather than deleting (deleting erases run history).

## Circle reference
- Space ids: Global Basecamp 2904207, Junior 2904211, CH3 Dubai 2904213, CH3 Thailand 2904214, TeamFLO 2904215,
  Elite Basecamp 2904217 (chat), Coaches 2925010. Topics: Practice plans 610844, Pressure & mental game 610839.
- Uploads: `create_direct_upload` then PUT within 5 minutes with
  `teamch3-circle/teamflo-games/season/publish/circle_put.sh <file> <content-type> <md5-b64> '<url>'` (200 = ok).
  Image nodes need both `signed_id` and `url`. Always use `tiptap_body`.
- Live banner feed: Netlify site teamch3-live, `teamch3-circle/live-feed/ontour.json`. Countdown banner is live;
  a scheduled task swaps in `drafts/ontour-launch-jan4.json` on Jan 4.

## Brand kit (print and graphics)
- Navy #253746, orange #E04E39, accent #F47C67, red label #C9432F. Fonts Anton + Barlow 600/700
  (`teamch3-circle/teamflo-games/assets/`), CH3 mark `mark.png`, Floridian logo `flor-white.png`.
- Render HTML to PDF with Playwright (node), previews with pdftoppm. Check "overflow 0" so the page fits.

## Reusable builders
- Gift cards: `teamch3-circle/gift-cards/` (US Letter). Booking line uses rcrysler@floridian.cc.
- **TeamFLO one-pagers:** `teamch3-circle/teamflo-onepagers/build.py` + `render.js` (US Letter). One dict per programme;
  shared sections: facility (`FACILITY`), Clippd + RC Greenlight (`DATA`), TeamFLO digital community (`FEATURES`).
  Render: `python3 build.py && node render.js "TeamFLO <Name> one-pager.pdf" <name>.html`.
- Son of a Butch vs The Nest one-pager (internal): `teamch3-circle/son-of-a-butch/build.py`.
- Junior / Premier / Elite price comparison one-pager (internal): `teamch3-circle/pricing-onepager/build.py`.
- Elite agreement one-pagers (summary + attorney notes): `teamch3-circle/elite-agreement/onepagers.py`, render with `sh onepagers.sh`. Keep in step with `build.js` (the full agreement).
- 12 Days of Christmas card: `teamch3-circle/ch3-dubai/12-days/build.py`.

## TeamFLO programmes (one-pagers, Dec 15 2026; not posted anywhere)
- **Alumni:** limited to 4 players, $2,000/month, practice Tue–Fri, rounds with Floridian members when possible.
- **Elite Team:** limited to 4 players, $2,500/month, HIGT (High Intensity Golf Training) Scripted Practice Tue–Fri, Round Defense on Fridays,
  interaction with the CH3 Elite Team in Dubai (30+ players) and in Thailand (13+ players).
- **Collegiate** (named by Ryan Jan 1, 2027): College Golf Preparatory Program, limited to 6 players, ages 17-19, October to May, Tue-Sat, $10,000/month, training only (family arranges housing and school; Mason Veranda and ICL Academy named as preferred partners, per Ryan). One-pager built; college recruiting help and Saturday format to be confirmed.
- Alumni and Elite: **Wednesday TeamFLO Challenge Day** = course challenge on the Harmon Course and the Championship Course,
  tee times 10am–12pm. Both include the TeamFLO digital community, Clippd data and RC Greenlight.
- **Facility:** private coaching area with brand new chipping and putting greens; two swing studios; putting studio;
  private gym; simulators with hundreds of courses for gameplanning and precision practice; Harmon Short Course
  practice facility and proving ground.
- Digital community = Premier-level TeamCH3 access with TeamFLO as home basecamp: TeamFLO Basecamp, Global Basecamp,
  Son Of A Butch Podcast + live recordings, live events, Premier Sessions, Ask CH3 (AI coach; its member link is
  not set yet) and posting to the coaches.

## Main website (membership page)
- `teamch3-circle/membership-page/build_paste.py`; prices in `PRICE`, basecamp cards in `BASECAMPS`, `EVENTS` + `LATEST_EPISODE` to refresh before each paste. Ryan pastes the .txt into Circle.
- Redesigned Dec 30: seven basecamps with perks first (the podcast is a basecamp too), then the podcast section, feed, how it works, membership, FAQ.
- No Cam Smith on the main website for now (Ryan). Graphics saved in `membership-page/saved-sections/cam-smith-range-session/`. Cam posts inside Circle stay.

## Video Library (Circle space 3004101, built Dec 31)
- YouTube-style cards space in the Global Basecamp group, 30 videos copied from TeamFLO, Global and the podcast (originals stay put). OPEN since Dec 31 to all memberships and coaches (Ryan): in access groups (Pod, Junior x3, Premier x3, Elite, Coaches x3) plus Parents = 12; Claude Harmon added by hand. Any new access group needs it added.
- Playlist topics: TeamFLO sessions 638259, Cam Smith 638260, Sean Fitzpatrick 638261, Ralph Baxley 638262, Podcast episodes 638263, plus the skill topics. Nothing pinned (Ryan, Dec 31).
- New video: 1280x720 thumbnail as `cover_image`, embed first then text, original `published_at`, `skip_notifications` true, a playlist topic + skill topics; don't pin. Post ids in `teamch3-circle/video-library/posts.json`; thumbnail maker `mk.py` + `r.js` there.
- Podcast space 2904208 uses the same cards look (Dec 31). New episode: 1280x720 cover from `video-library/podcast/podmk.py` + `podr.js`, Omny embed first (create_embed on the omny.fm episode URL), then text; do NOT pin it (Ryan, Dec 31: no featured posts there).

## Grid (cards) look in the basecamps (Jan 2, Ryan)
- Global, Junior, CH3 Dubai, CH3 Thailand, TeamFLO, Coaches' and Parents use `display_view: cards`, newest first. Covers that show a handout must be remade when the handout changes. Elite is a chat room, so it can't. The pinned post shows as the large featured one.
- Every new basecamp post needs a 1280x720 `cover_image`: `teamch3-circle/grid-covers/` (add to `C` in `mk.py`, then `node r.js`; uploaded ids in `ids.json`). Member-written posts are left alone (Billy Fyfe's 39441422 has no cover).

## Recent work log
- Jan 2: MENA Tour Championship date corrected to Mar 31-Apr 2 (was Apr 1-3) on the Middle East handout and its three Circle posts. The Jan 1 Instagram carousel can't be edited; correction post scheduled for Jan 2, noon ET (Buffer 6b3913e55871fb99d50e30e3).
- Jan 2: 2027 qualifiers, Q-Schools and tournaments added to Google Calendar "TeamFLO | LC Schedule" (all-day, free, no reminders). Record, sources and colors: `teamch3-circle/pathways/calendar/`.
- Jan 2: Women's pathways (LPGA home TeamFLO, LET home CH3 Dubai in the fall, Asia home CH3 Thailand) posted and pinned with a "No data yet" section: TeamFLO 39836625 (all three), CH3 Dubai 39836626 (LET), CH3 Thailand 39836627 (Asia); not in Coaches'. Instagram carousel scheduled Mon Jan 4, 7am ET (Buffer 6b390dcc4ded4d9c91921ce7), Story 7:30am (6b390fe85491fab350c5b1a1). Files in `teamch3-circle/pathways/womens/`, facts in `womens-pathways-research.md`. Ryan: if we don't have data, say so.
- Jan 2: India Pathway built (home base CH3 Dubai) and scheduled on Instagram for Jan 3: post 7am ET (Buffer 6b390aab5871fb99d5096b59), Story 7:30am (6b390aac5871fb99d5096b5b). Circle: TeamFLO 39836443 and CH3 Dubai 39836444, pinned; not in Coaches'. Files in `teamch3-circle/pathways/india/`.
- Jan 2: India pathway researched (DP World PGTI; no "PGA Tour India" exists): `teamch3-circle/pathways/india-pathway-research.md`. Next PGTI Q-School not announced; 2027 No. 1 DP World Tour card unconfirmed.
- Jan 1: searched for a distressed 18-hole course within 30 miles of Palm City for a TeamFLO facility (homes OK, no homes preferred). None confirmed for sale; best lead is the closed Sandpiper course in Port St. Lucie. Notes: `teamch3-circle/facility-research/golf-course-search-2027-01-01.md`; one-pager built by `build.py` there. Nobody contacted. Ryan to send LoopNet screenshots.
- Jan 1: researched a 6-day full-time junior TeamFLO program (IMG, Saddlebrook, DeJohn prices; Mason Veranda housing; ICL school): `teamch3-circle/teamflo-onepagers/full-time-academy-research-2027-01-01.md`. Ryan, Jan 1: tuition expected to be $10,000/month, ages 17-19, TeamFLO training only, Tue-Sat (Sunday and Monday off); players pay their own rent or live with a relative; ICL recommended, not included. Season October to May (8 months = $80,000). What is included not decided.
- Jan 1: China Pathway posted in CH3 Thailand (39816455), TeamFLO (39818298) and Coaches' (39818300), all pinned; Instagram scheduled Jan 2 7am ET (Buffer 6b37bea45491fab35030d9cd), Story 7:30am (6b37d6fbbb0f54f22d863748). Files in `teamch3-circle/pathways/china/`.
- Dec 31: Middle East Pathway posted in TeamFLO (39794965), Coaches' (39794967) and CH3 Dubai (39794968); on the Jan 1 Instagram carousel.
- Dec 30: Seamus O'Holleran full session cross-posted from TeamFLO (39775416) to Global Basecamp (39775804), pinned.
- Dec 29: full TeamFLO season (84 daily posts) cross-posted to Junior Basecamp (Days 1-4 live, 5-84 scheduled 6am ET). Edits to a TeamFLO season post must be repeated on its Junior copy; ids in `teamch3-circle/teamflo-games/season/publish/results_circle_junior.jsonl`.
- Dec 17: TeamFLO coaches Jason Sedan (jason@oncourse.golf, 103469208), Matt Gallant (mdgallant18@gmail.com, 103469209), Josh Littell (josh@jlrehabfitness.com, 103469211) added via Coaches · TeamFLO (167200).
- Dec 14: custom domain live; 12 Days of Christmas challenge posted in CH3 Dubai (post 39339711).
- Dec 16: Sean Fitzpatrick Development Session posted in Global Basecamp (post 39429637), video leads like the Dec 3 playing lesson; topics Long game, Short game, Putting.
- Dec 17: 2027 America + Europe Pathway handouts posted in TeamFLO (post 39465186) and Coaches' Basecamp (39465193); Asia Pathway in TeamFLO (39465417) and Coaches' (39465418) and CH3 Thailand (39465527); Europe also in CH3 Dubai (39465540); files in `teamch3-circle/pathways/`. Ryan Crysler Training Day + Training Series agendas in `teamch3-circle/agendas/` (`python3 agenda.py [visits] [--player "Name"]`; Brian Connelly Training Day version built).
- Dec 17: CH3 Thailand coach Abbie O'Riordan (abigail.o@reignwoodth.com, member 103420770) added via Coaches · CH3 Thailand (167199).
- Dec 16: CH3 Dubai Head Coach Mike Bolt (mike@ch3performancegolf.com, member 103408927) added via Coaches · CH3 Dubai (167198).
- Dec 16: CH3 Thailand Head Coach Joe Marshall (joe.m@reignwoodth.com, member 103408899) added via Coaches · CH3 Thailand (167199).
- Dec 16: CH3 Thailand coach Billy Fyfe (billyfyfe@hotmail.com, member 103408861) added via Coaches · CH3 Thailand (access group 167199).
- Dec 16: CH3 Dubai coach Scott (scottg@ch3performancegolf.com, member 103389156) added via Coaches · CH3 Dubai (access group 167198) to test the coach workflow; tags applied.
- Dec 15: CH3 Dubai Nov/Dec 2026 newsletter posted in CH3 Dubai (post 39388475, PDF + 7 page images),
  files in `teamch3-circle/ch3-dubai/newsletter/`. TeamFLO Alumni and Elite Team one-pagers built.

## Elite membership terms (Ryan, Dec 30)
- $999/mo Elite (Circle, 8 members; not the $2,500 TeamFLO Elite Team): 2 video conferences a month, 2 in-person day visits a year in Florida (on their own or coordinated with other Elite Basecamp members), binding 12-month obligation. No juniors in Elite (18+). Draft agreement: `teamch3-circle/elite-agreement/build.js`. Paywall 195893 has self-cancel off; monthly price is 12 installments of $999 (price 412754, set Dec 30). Yearly is one $9,990 payment (price 412756). `can_be_repurchased` is false, so turn it on before the first renewal. Access may not end by itself after 12 months: check at the test sign-up, and remove access by hand if someone doesn't renew. Needs a signed agreement; early-exit, renewal and travel-cost terms not decided.
- Only Elite signs an agreement. Pod, Junior and Premier go by Circle's membership policies (Ryan, Dec 30).
- Premier Sessions: TeamFLO Round Defense Session 1 is lesson 5146549, PUBLISHED Dec 30; add the recording after Jan 8. Intro lesson 4766716 renamed "Welcome to Premier Sessions" and reworded Dec 30; refresh its "First up" line after Jan 8.

## Open items
- Ryan, Jan 2: keep looking for 2027 dates we don't have yet (Q-Schools, other Monday qualifiers). List: "Dates to watch for" in `teamch3-circle/pathways/calendar/README.md`. PGA Tour Americas Q-School first (2026 sign-up opened Jan 12).
- Payments plan (Dec 30): Circle's built-in Stripe checkout; Stripe NOT connected yet (Ryan says bank is ready). 8 DRAFT paywalls made Dec 30, unpublished: Pod 195886; Junior TeamFLO 195887, Dubai 195888, Thailand 195889; Premier TeamFLO 195890, Dubai 195891, Thailand 195892; Elite 195893 (link only for approved applicants; home academy added by hand). Any price change must go in both `PRICE` and these. Publish only with Ryan's OK. Coaches, parents and current beta members are free.
  Juniors: any email, parent pays by card. Pricing research and recommendations: `teamch3-circle/onboarding/pricing-research-2026-12-30.md` . Decided Dec 30, all FOUNDING RATES: Pod $9/mo, Junior $29, Premier $49, Elite $999; a year = 10 months. Founding members keep their rate for as long as they stay members (Ryan, Dec 30); so never raise price on existing subscriptions. Open: when the founding rate closes to new members.
  Parent invites: daily task trig_01WqJ4QLCGwfW8w39Vtr8RMz (main session, 4:41pm ET, approved by Ryan Dec 30). No open Parents link.
- Live Round Defense event published (Circle Events 39469172, Jan 8 9-11am ET). Website countdown
  updated in `membership-page/build_paste.py` EVENTS; pasted by Ryan Dec 17.
- Buffer (@teamflogolf, 7am ET): "TeamFLO Returns" announcement scheduled Dec 31; "Four Pathways" carousel (Middle East added Dec 31) scheduled Jan 1
  (`season/instagram/make_pathways.py`). Re-check pathway info with Ryan on Dec 31 (reminder trig_01QKKoxK6mAA4Q57bPkmHztM); add a Middle East Pathway (CH3 Dubai base) if enough new info drops, draft to Ryan first.
- Daily pin scheduled task is trig_011PKv6hVaBzvLoe1PFfAWuv (runs in the main session, which has Circle; Tue-Fri 6:10am ET, acts from Jan 5,
  TeamFLO + Junior Basecamp). Old ones trig_012mVMz9fRoTRu2EQtJgJ9Tz and trig_01KJhcWrCYyNk56VY6hrqMmV are off (no Circle access).
- Offered, no answer yet: unpin Laurie post 39168846; TeamFLO space cover; Instagram bio line 2; cancel the
  Squarespace "Coming Soon" plan.
- More TeamFLO one-pagers may follow (Ryan to give details per programme).
