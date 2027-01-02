# TeamCH3 · where we left off

Updated October 23, 2026. The invite and sign-up flow works end to end, and the tester invites are ready to send.

## Fixed on October 23

- **Default onboarding access now grants nothing.** Circle's default onboarding access had included all 9 access
  groups, so every new member got Junior Basecamp, Parents and Elite on top of their own group. Circle AI removed
  them. Claude confirmed it: a silent test member got no groups, where before the fix all 9 were added within
  2 seconds. Only test accounts were ever affected.
- **Welcome emails have a sender.** They come from "TeamCH3" at rcrysler@email.circle.so, and replies go to
  rcrysler@floridian.cc. They had failed because Email Hub had no sender address.
- **Test accounts deleted.** Ryan Tester October and the silent test members are gone.
- **Re-test passed (memberships).** Ryan Crysler Tester 2 October (ryancrysler+test2@gmail.com, member 99557738)
  got only Premier · TeamFLO and the Beta tester tag, and its sidebar showed no junior spaces or other academies.
  The account has since been deleted.
- **Welcome email confirmed.** The welcome emails first failed for lack of a marketing footer mailing address. Ryan
  added 3700 SE Floridian Dr, Palm City, FL 34990. On re-test, "Welcome to TeamCH3 Premier" arrived in Ryan's
  Gmail (Updates tab) within a minute, word for word as in the brief.
- **How to re-test a welcome email.** Circle skips a workflow if the same member triggers it again within one hour
  ("Duplicate Skipped"), and every skipped re-add restarts the hour. So use a new member, or wait more than an hour
  since the last re-add. The Gmail connector can read mail sent to ryancrysler+…@gmail.com, but its search can lag
  20–30 minutes.
- **Sign-up fields reworked.** Date of birth is now three required dropdowns: Date of birth: day / month / year
  (ids 7123603, 7123604, 7123605). The year runs from 2013 back to "1964 or earlier", and each January needs a new
  year added. Home city is now Circle's platform location field (7040786, relabelled), which has place search and
  so corrects typos. It is required, and shown only at sign-up and in Edit profile. The old free-text Date of birth
  (7040793) and Home city (7064457) fields are archived.

## Next steps, in order

1. **Send the tester invites:** `onboarding/TeamCH3 - beta tester invite.txt`.
2. **Sidebar and form tidy-up.**
   - Done: Circle AI removed "Download the mobile app" from the checklist, and "Messages" is gone from Links.
   - Done: Premier Sessions is published, so "Premier + Elite → Join a space" should be gone. Premier members were
     already members of it through their access group, but it was a draft. It now has a "Start here" module with one
     published "Premier Sessions: coming soon" session (comments off). The Premier + Elite space group is now hidden
     from non-members.
   - Done: the "Course archive" and "Live recordings" sidebar links are deleted. The head snippet's same-window rule
     had been closing their ⋯ menus. v3.12 fixes that and is pasted into Circle.
   - To do: move the three Date of birth dropdowns to the top of the sign-up form, before Age group (Circle AI or by
     hand).
   - To do: re-upload the Ask CH3 guide, since its Premier Sessions line changed.
3. **Junior and parent tests passed (October 23).**
   - The junior **Ryan Junior** (ryancrysler+junior1@gmail.com, member 99568272) signed up through the TeamFLO
     junior link. They got only Junior Basecamp · TeamFLO and the Beta tester tag, and the date of birth dropdowns
     and the Home city location (Stuart, Florida) saved as real places. They landed in Junior Basecamp, and "Welcome
     to the Junior Basecamp" arrived (Gmail filed it in Promotions).
   - The old "Ryan Tester" Pod test account (ryancrysler@gmail.com, member 98567787) was repurposed as **Test
     Parent**: taken out of Pod Community, put in Parents, with Parent of set to Ryan Junior. Its spaces are only
     Parents, Junior Events and Community Rules. Ryan saw the Parents welcome email arrive.
   - The sign-up form order is now day, month, year, Age group, Parent's email, Home city.
4. **Son Of A Butch Live, Wed Oct 28, 12–2pm Eastern (16:00–18:00 UTC).** See the section below.
5. **Coaches and the academy rollout** (see section 8 of the sign-up doc).
   - Done: 3 coach access groups created with their spaces: Coaches · CH3 Dubai (167198), Coaches · CH3 Thailand
     (167199) and Coaches · TeamFLO (167200). The public "Coach" member tag (304513) is created.
   - Done (October 26): **Coaches' Basecamp** (space 2925010, ch3.circle.so/c/coaches) in a new hidden "Coaches"
     space group (1236243). It's in all 3 coach access groups, and Claude Harmon III and Ryan are members. Topics:
     Ask the team, Best practice, Drills and sessions, Juniors. Claude's welcome post with the ground rules is pinned
     (post 37784681). Head snippet v3.13 adds its CB code, COACHES button and header card.
   - Done: head snippet v3.13 is pasted into Circle.
   - Done (checked by Claude): 3 coach welcome workflows, all active. Each starts on its coach access group, sends
     Email F, then adds the Coach tag (304513). Ids: CH3 Dubai 34b24d10-80fc-4c0d-9161-429b3df39b94, CH3 Thailand
     78413f73-2dbc-4b5f-bc01-ff444489212c, TeamFLO 68d130a0-e4e1-4d04-84ed-dee13da7e98f. Circle AI again reported
     things done that weren't (Thailand was a draft with no tag step). Always check through the connector.
   - Tested (October 26): Claude invited one test coach per academy through the connector: Test Coach Dubai,
     Test Coach Thailand and Test Coach TeamFLO (ryancrysler+coach1/2/3@gmail.com, members 99802348, 99802357,
     99802358). Each got only their Coaches membership and its 11 spaces. Circle's invitation arrived within seconds.
     About a minute later, before anyone accepted, Email F arrived (word for word as in the brief) and the Coach
     tag was added. All of it landed in Gmail's Updates tab.
   - Coaches can be added by Ryan in Circle, or by Claude from a list of names, emails and academy. Either way the
     workflow sends Email F and adds the Coach tag. Moderators are set by hand in Circle (or by Circle AI).
   - Changed (October 27, Ryan's call): coaches see every academy and every coach is a moderator. Claude added
     CH3 Dubai, CH3 Thailand and TeamFLO to all 3 Coaches access groups (13 spaces each; Elite Basecamp stays out)
     and checked it on the test coaches. To do (Ryan → Circle AI, after the Dubai coaches are added, so one pass
     covers them all): paste Part 4 of the Circle AI brief. It makes
     every coach a space moderator of the 3 academies and Junior Basecamp, adds that to the coach workflows if
     Circle allows it, and updates Email F's first bullet. Then Claude checks the moderator flags and workflows.
   - Wave 1, CH3 Dubai: Ryan sends the 13 coaches' names and emails and marks the head coach (Mike Bolt). Claude
     invites them with Coaches · CH3 Dubai (the workflow adds the Coach tag), and each coach is made a moderator
     (Part 4, or by hand if Circle can't automate it). Then Mike sends the Junior · CH3 Dubai link to families, and
     Claude invites the parents afterwards.
   - Wave 2 is TeamFLO (coaches, then players). Wave 3 is CH3 Thailand (head coach Joe Marshall).

## Son Of A Butch Live (October 28)

- **The plan:** Riverside records and streams live to an unlisted YouTube video, and members watch it embedded in
  Circle. Circle Live can't take an RTMP feed from outside tools. Riverside webinars, which give an audience link,
  aren't on Ryan's Grow plan.
- **Riverside:** session "Son Of A Butch Live: Claude with Cam Smith and Ryan Crysler" in the Son Of A Butch Podcast
  studio (event id dee77114-0194-4b95-af2e-e9f3dbdcc48a). No guests invited yet. Invites email the guests straight
  away, so get Ryan's go-ahead and the emails first.
- **YouTube:** scheduled stream https://youtube.com/live/rMhYtMJGw3U.
- **Circle event:** in Live Recordings, id 37711750,
  https://ch3.circle.so/c/live-recordings/son-of-a-butch-live-cam-smith. Its location is "virtual" and links to the
  podcast post. The link shows only to members who RSVP, and reminders are on. The event description is still the
  generic original, which the connector can't edit.
- **Circle post:** "Live this Wednesday" in Son Of A Butch Podcast, id 37711755, with the YouTube player embedded and
  questions invited in the comments.
- **To do (Ryan):**
  - fix the YouTube description, which says "Live look-in to a tour player lesson";
  - confirm the stream is Unlisted;
  - connect YouTube in the Riverside Live stream panel, select this broadcast, and do a test stream;
  - send Claude and Cam's emails for the Riverside guest invites.
- **Afterwards:** the same YouTube video is the replay. Optionally add it to Live Recordings, or swap in the edited
  episode later.

## What's in place

No swing videos (Oct 28). For now the coaches take questions, round reports and playing stats, not swing videos:
TeamCH3 coaches how players play the game. The membership page (step 03 and the FAQ, now "What do I need to bring?")
and the Ask CH3 guide say so, and the coaches help players who don't track rounds get set up. To do (Ryan): paste
the new page, re-upload the Ask CH3 guide, and paste Part 6 of the Circle AI brief (the Premier emails' step 2).
Part 4's coach email text was updated too, so paste the current version when the coaches are added.
Done and checked (Oct 28): Circle AI applied Part 6 with no duplicate workflows. A test member added to Premier ·
TeamFLO got the new step 2 within a minute and the TeamFLO badge; the test member was then deleted.

Welcome workflows. Circle AI built these from `onboarding/TeamCH3 - Circle AI build brief.txt`, and Claude checked
each one through the connector. All are on. Each has the trigger "added to access group" and one Send email action,
with no filter or delay.

| Workflow | Access group (id) | Workflow id |
|---|---|---|
| Welcome · Pod Community | Pod Community (163806) | 282b6e92-d969-40d7-bb00-f931c33eaaf9 |
| Welcome · Junior Basecamp · CH3 Dubai | 164397 | 5f1a608a-9851-4a4c-ab05-41342281c131 |
| Welcome · Junior Basecamp · CH3 Thailand | 164398 | 29009c6e-2c02-4415-8700-f990c76c46b8 |
| Welcome · Junior Basecamp · TeamFLO | 164399 | 02ff927a-1ee0-46f0-bec4-c6cb0d518779 |
| Welcome · Premier · CH3 Dubai | 164400 | 4e2638b2-d879-42fb-9364-85cde0e5afb1 |
| Welcome · Premier · CH3 Thailand | 164401 | 389077d5-f945-48d5-be9b-8772d7b0c8ae |
| Welcome · Premier · TeamFLO | 164402 | d7618f61-a631-43a5-9320-0027150e5ef8 |
| Welcome · Elite | Elite (163809) | 7b3e9e93-4405-480f-bba9-c5976dfe6796 |
| Welcome · Parents | Parents (163974) | 22e5bce6-dffd-41cc-b988-3a09050df0db |

- **Circle AI over-reports.** It said all 9 were built and on when one was missing and one was a draft. Always check
  through the connector, not its summary.
- **The connector can't read the email text.** Each email is a broadcast, which the connector can't open. Check the
  wording from the received email instead.
- **The 16 old workflows** ("Academy · …", "Cleanup · …", "Elite Basecamp", "Podcast basecamp", "Junior Basecamp")
  are off. Leave them.
- **Ryan's admin account** (97652537) has been in Premier · TeamFLO since 21:21 UTC on October 22, from opening the
  tester link while signed in. It's harmless. Leave it: removing it could take spaces away from the admin account.

## Membership page

- **Member badges and Elite (October 28).** Public badges: Coach (304513, orange), Elite (305717, navy), Junior (305721,
  light orange), Son of a Butch (305723, dark, for Pod Community members) and one per academy: CH3 Dubai (305718), CH3 Thailand (305719), TeamFLO (305720). No Premier or Pod badge
  (Ryan's call). Tagged so far: Ryan (TeamFLO), Ryan Junior (Junior, TeamFLO), the test coaches (their academy). To do
  Done (checked by Claude, Oct 28): all 11 welcome workflows add their badges after the email (Junior + academy,
  Premier academy, Coaches Coach + academy, Elite, Pod Son of a Butch). Email D's new line can't be read through the
  connector: check it on the first Elite welcome.
  Elite is now defined as: application only; private coaching with Claude and Ryan; the Elite Basecamp for exclusive
  conferences with the 8 members; RC Greenlight Data Services; plus Son of a Butch and the home academy basecamp. The
  page, FAQ and Ask CH3 guide say so.
- **Sales and SEO pass (October 28, Ryan: "do everything you recommend", paywalls not possible yet, mock data stays).**
  - Beta sign-up: 12 "REQUEST AN INVITE" buttons and 2 "APPLY FOR ELITE", each opening a pre-filled email to
    ryancrysler@gmail.com (changed Nov 6 for a Gmail automation; the membership is in the subject). They are stored in the Gmail label
    "TeamCH3 requests" (created Nov 6; Ryan adds the filter: subject contains "TeamCH3", skip inbox, apply label) until
    payments are set up with the membership workflows; then invite them and switch BETA off.. One switch (BETA in build_paste.py) flips them to
    "START 2 WEEKS FREE" and the checkout links at launch. A Circle form can replace the email: send Claude its link.
  - Countdowns run off the real Circle calendar (EVENTS in build_paste.py): Son of a Butch Live today, the three
    Basecamp Spotlights and the Junior night; "LIVE NOW" during a session; "new dates soon" after Nov 19. Refresh
    EVENTS before each paste.
  - New order: hero → coaches strip (Claude, Mike Bolt, Joe Marshall, Ryan) → How it works (3 steps) → What's Inside →
    On the range → academies → feed → Son of a Butch → pricing → FAQ (8 questions) → final call to action. Nav and
    footer match, with an FAQ link.
  - Pricing: three cards (Pod, Premier "most popular", Elite) with annual prices, a Junior Basecamp bar under them,
    Elite "Limited to 8 members" and "8 seats in total". Beta copy says membership is by invitation for now.
  - SEO: the H1 now carries "Online golf coaching from Claude Harmon III and the CH3 academies in Dubai, Thailand and
    Florida"; Organization + FAQ structured data; a 1200x630 share image (Circle file 80hq8wshxgnbb7izhorxgb9ynu37).
  - To do (Ryan): paste the page and Publish; set the page settings from "TeamCH3 page settings - SEO.txt" (rename
    from "TeamCH3 Preview", SEO title, description, share image); send Claude's and the coaches' credentials and
    headshots for the coaches strip, and testimonials when there are some.
- **Fixed (October 28): "Hello, world!" text under the footer.** It comes from Circle code boxes saved with Circle's sample code
  (not from our files). Delete them in Site → Code snippets and check the page's own custom code settings.
- **Signed-out landing page (October 27).** Claude set Circle's logged-out landing page to the website page
  "TeamCH3 Preview" (page 76685, ch3.circle.so/settings/pages/edit/76685) through the connector. The community
  stays private. Members still land in the Global Basecamp after signing in. The page's LOG IN links go to
  ch3.circle.so/sign_in. Check it in a private window after each paste and Publish. Ryan checked it in incognito:
  the page loads and the top navigation jumps to each section.
- **Hero photo: CH3 cap (October 27).** Claude's cap in the top photo now carries the CH3 mark where the "P" was,
  tilted to the seam and blended in, and the white logo on the side of the cap is removed. Circle file
  d85q2vrd3kilwhzo17w9x39764zx, kept on the draft images post. `brand/Claude range-side (CH3 cap).jpg` is the edit;
  `brand/Claude range-side.jpg` is the untouched original. Paste the latest membership page file to put it live.
- **Hero line and basecamp box (October 27).** Hero: "Play better golf with Claude and the CH3 coaches from Dubai, Thailand
  and TeamFLO, wherever you live. Then go live with Claude: Son of a Butch recordings and his updates from tour. One
  membership." The "There's a basecamp near you" box now spans the full width under the Junior banner, with
  the same rounded corners and type sizes as the academy cards (it was squeezed into one column).
- **What's Inside, reordered (October 27, Ryan's brief).** First the golf, for Junior, Premier and Elite: 01 Live
  webinars (inside the coaches' minds, for Premier members at every academy and the Junior Basecamp), 02 Premier
  Sessions (lessons from every academy), 03 Basecamp Spotlights (a day inside each academy: practice schedule,
  coaching insights, the experience). Then the cherry on top, for every membership: 04 Live with Claude (the live
  podcast recordings), 05 On tour with Claude (his tour updates, posted in the Global Basecamp). Tier rows now read
  "Global feed + Claude's tour updates" (all) and "Basecamp Spotlights" (not Pod). The Ask CH3 guide's Events
  entry matches: re-upload it to Ask CH3's knowledge.
- **No "Coaches' Room" for members (October 27).** The coaches' own space (the Coaches' Basecamp) stays coaches-only,
  so the page no longer sells it. Card 05 is now Basecamp Spotlights (Claude and each academy's head coach, live, in
  Events), and the tier row reads "On tour with Claude + Basecamp Spotlights" (Junior, Premier, Elite; not Pod).
- **Free trial is 2 weeks (October 27, Ryan's call), not 4.** The page now says "2 weeks free" and "cancel before day
  14" everywhere, and Part 2 of the Circle AI brief (the paywalls, not built yet) asks for a 14-day trial, still none
  for Elite.
- **No course archive (October 27).** The page no longer promises a course archive: the hero line is gone, the
  What's Inside card 02 is now Premier Sessions ("opening soon"), the tier row reads "Live webinars + Premier
  Sessions" and the footer link is Premier Sessions.
- **"Inside TeamCH3" screenshot replaced (October 27).** The old Global Basecamp screenshot (old GP/JP/P1 codes,
  past events) is now Ryan's screenshot of a Premier · CH3 Dubai test member's Feed: GLOBAL, CH3 DUBAI and SON OF A
  BUTCH buttons and the current events. Circle file 3hy9hkputoabzbwq6hcweyd3sw24 (on the draft images post); the frame's
  address now reads ch3.circle.so/feed. Retake it when the feed changes a lot, from a member account, not an admin's.
- **Done: head snippet v3.14 is pasted** (Ryan, October 27). v3.13 showed the basecamp buttons (GB, DU, TH, FL, SB, EB) above
  the membership page for signed-out visitors. v3.14 hides them on that page and leaves members' pages unchanged
  (tested in a browser against v3.13).
- **Paste the latest file.** `membership-page/teamch3-membership-circle.html` has all three academy photos, the head
  coaches (Mike Bolt, Joe Marshall, Ryan Crysler) and, since October 27, the "CH3NologoCoaching" photo from Drive in
  the "On the range" panel (Claude on the putting green; Circle file 7j18iax3nfe4yh5w5pa6k9qt4n59, kept on the
  draft images post). Ryan still needs to paste it into Pages → TeamCH3 Preview → Custom HTML and Publish.
- **Open: "On the range" copy is still the mock-up.** That's "Cam Smith × Claude", the shot numbers, "Claude's cue"
  and the ticker's "NEW: CAM SMITH RANGE SESSION ON FORESIGHT". Is there a real session, or should it be retitled
  (e.g. "On the range at CH3 Dubai")?
- **Open: the TeamFLO photo is low resolution** (477 px wide). Ask for the original.
- **Done: card tags (October 27).** The What's Inside cards for live webinars, Premier Sessions, On tour with Claude
  and Basecamp Spotlights are tagged "JUNIOR · PREMIER · ELITE" (was "PREMIER +"), on their own line above the number.
  Live recordings stays "ALL TIERS", which is true: every membership, Pod included, has it.
- **Open: photo rights.** The hero is an agency-style photo with a tour player, and the junior group photo needs
  parental consent for a public page.

## Later

- **Ask CH3:** re-upload `ask-ch3/Ask CH3 - TeamCH3 community guide.txt` to its knowledge.
- **Payments:** after the LLC, bank and Stripe are set up, paste Part 2 of the Circle AI brief (8 paywalls, 14-day trial). Then make
  the checkout links and point the membership page buttons at them.
- **Before launch:** delete the test accounts: Test Junior, Test Junior Two, Test Adult, the old Test Parent (on
  rcrysler+…@floridian.cc), Ryan Junior (ryancrysler+junior1@gmail.com), Test Parent (ryancrysler@gmail.com,
  formerly Ryan Tester) and the three test coaches (ryancrysler+coach1/2/3@gmail.com).
- **Riverside Grow is a free trial**, ending about October 30 (Riverside's email of October 23). Wednesday's show
  is covered. Start paying for Grow before the trial ends to keep live streaming and custom destinations.
- **Junior Events:** tick "Hide attendees" on each new one.
- **When teamch3.com is live:** update the ch3.circle.so references and recheck the tester links.

## Academy newsletters (Nov 7)
- CH3 Dubai October 2026 newsletter rebranded into the TeamCH3 PDF template (`newsletters/newsletter-template.html`,
  rendered with Playwright) and posted in Junior Basecamp (post 38177986) and CH3 Dubai (post 38178003).
- Post format Ryan approved: full newsletter as text (no photos), the TeamCH3 cover banner, PDF link at top and
  bottom, and "truncation disabled" so the whole post shows in the feed without opening it.
- Each month: send the new newsletter, Claude rebuilds the PDF and posts it the same way.

## Topics (post tags), Nov 9
Admin-only topics (only coaches/admins can tag), so members filter the coaching library by area of the game.
- Member basecamps (Global, CH3 Dubai, CH3 Thailand, TeamFLO, Junior Basecamp): Pressure & mental game 610839,
  Course strategy 610840, Long game 610841, Short game 610842, Putting 610843, Practice plans 610844,
  Results & news 610845, Tour updates 610846.
- Son Of A Butch Podcast: the six game topics above plus Swing & technique 610847, With Ryan Crysler 610848,
  Tour pro guests 610849, Coach & expert guests 610850, Majors & tour talk 610851, Golf world & culture 610852,
  Live recordings 610853.
- Tagged: all 160 podcast episodes (most have 1 to 3 topics), the live-recording post, the Ralph Baxley pressure
  session (Global + TeamFLO: Pressure & mental game, Practice plans) and the October newsletters (Results & news).
  The mapping is in the session's scratchpad (topics/batch*.json). Welcome posts are left untagged.
- New posts: pick the topic(s) when posting. Coaches' Basecamp keeps its own 4 topics.

## Pricing change (Nov 11)
Pod Community is now $19/month ($190/year), down from $49: the value is watching and hearing the podcast first, sometimes live. Page, Circle AI brief (Part 2) and Ask CH3 agent setup updated. Junior $69, Premier $99, Elite $999 unchanged.

## Gift card template (Nov 17)
Reusable 8.5 x 11 gift card in `gift-cards/` (template, fonts, logos, render script, README). First card: Claude Harmon III, one 90-minute lesson at TeamFLO at the Floridian. For a new card, change the text in the template and re-render.

## On-tour banner + Sydney clock (Nov 25, 2026)
- Membership page: SYDNEY added to the header clocks; orange "On tour this week" banner under the header for the BMW Australian PGA Championship (The Lakes, Sydney, Nov 26–29) with Claude + Cameron Smith.
- Banner hides itself after Nov 30 12am Sydney (`ONTOUR['until']` in build_paste.py). Edit ONTOUR for the next event; delete the Sydney clock EDIT when no longer wanted.
- Nov 29: Australian PGA final post in Global (Cam T18, -8). Banner switched to the Floridian Pro-Member (hides Dec 7, 12am Florida); Sydney header clock removed.
- Dec 1: Global post with Cam's Australian Open R1/R2 tee times (Kingston Heath, Dec 3-6). Banner: Claude home for the Pro-Member + Cam R1 tee time, Melbourne clock in the banner.
- Dec 3: Aus Open R1 report posted + pinned in Global (post 39010267). Banner: Cam R2 tee 6:55am Melbourne. Scheduled tasks post R2/R3/R4 reports (Gmail report must exist first), pin latest, update banner.
- Dec 3: All basecamp posts set to "truncation disabled" (full post shows in the feed, no click into the pop-up). RULE: every future post Claude creates uses is_truncation_disabled true. New admin-only topic "Playing lessons" 625341 (member basecamps + Son of a Butch). Sean Fitzpatrick playing lesson (39022207): Cam cover removed (video leads), topics Playing lessons + Course strategy.
- Dec 3 RULE (Ryan): every future post is pinned (is_pinned true: top of the space and the sidebar). Never unpin earlier posts unless asked. Also is_truncation_disabled true.
- Dec 4: R2 report posted + pinned (39035956). Banner: Cam +1 on the cut line, R3 tee time pending.
- Dec 4 10:30 UTC: Cam made the cut (+1; cut +2). R3 tee time not yet published; post 39035956 and banner say it follows.
- Dec 4 15:00 UTC: Cam R3 tee 8:05am AEDT Sat with Nathan Barbieri (4:05pm Fri Florida); added to post 39035956 and banner.
- Dec 4: LIVE BANNER. The website banner now loads its text from https://teamch3-live.netlify.app/ontour.json (teamch3-circle/live-feed, Netlify project teamch3-live). To change the banner, edit ontour.json and deploy (see live-feed/README.md); Ryan only re-pastes the page for bigger changes. ONTOUR in build_paste.py is just the fallback.
- Dec 4: New Cam cover photo (brand/Cam Smith Titleist 2000x1125.jpg, Circle signed_id ...2a3e1652bc37) on all 5 Cam tour posts; future Cam round posts copy the cover from post 39010267. R1 post re-pinned.
- Dec 5: R3 report posted + pinned (39068493). Live banner: R4 tee 7:55am AEDT Sun with Wade Ormsby.
- Dec 6: Aus Open final report posted + pinned (39088603): Cam T52, +3 (73-70-72-72); Niemann won playoff over Hisatsune at -14; top 10 included. Live banner: Cam's final finish + Pro-Member (until Dec 7 05:00Z). Scheduled R4 task done.
- Dec 8: Live banner: Laurie Canter R1 Mauritius Open (DP World Tour) 7:25am Thu Mauritius with Cole Stevens, Martin Couvra (10:25pm Wed Florida); until Dec 11 05:00Z. Tee time from one source (pairings article).
- Dec 8: Global post 39168846 (pinned): Laurie Canter Mauritius Open R1 tee times; Claude teaching at the Floridian this week (banner updated to match).
- Dec 8: Laurie cover photo added to post 39168846 (brand/Laurie Canter 2000x1125.jpg; signed_id eyJfcmFpbHMiOnsibWVzc2FnZSI6IkJBaHBCRm9BY1EwPSIsImV4cCI6bnVsbCwicHVyIjoiYmxvYl9pZCJ9fQ==--61c0808914e0c16822a84db8f7527d688478f32c) — reuse for future Laurie posts.
- Dec 10: Live banner: Laurie R2 12:35pm Fri Mauritius (3:35am Fri Florida), same group; until Dec 12 05:00Z.
- Dec 10: Scheduled task trig_016JB97qXrm6RsPAdX9zsBs4 fires Dec 11 17:30Z: check Laurie's cut; if made, R3 tee time to banner + post 39168846, then schedule R4 check (~Dec 12 17:30Z).
- Dec 10 (Ryan's call): coaches see all basecamps (13 of 14 spaces, checked on all 3 test coaches). Elite Basecamp stays coaches-free: only Ryan, Claude and Elite members.

## Dec 10 2026: new TeamCH3 TeamFLO logo
- Instagram logo, 1080 navy plus transparent versions: brand/instagram/ (make-instagram-logo.py.txt).
- TeamFLO header card tile: head snippet **v3.15** points the TeamFLO logo to https://assets-v2.circle.so/h7jpazzedv44x1e849dtmkyx4bzh (navy text, transparent, stacked).
  **Done: v3.15 pasted** (Ryan, Dec 10); the new TeamFLO logo shows in the header card. Code snippets now live under Website in the left sidebar (ch3.circle.so/settings/code_snippets).
- A TeamFLO space cover (1960x400) is uploaded but NOT applied (cover signed_id eyJfcmFpbHMiOnsibWVzc2FnZSI6IkJBaHBCTjhqZVEwPSIsImV4cCI6bnVsbCwicHVyIjoiYmxvYl9pZCJ9fQ==--2dc140c4e9a73278adef4cc240f6a27a69d786e4). Use it only if Ryan wants a space cover.

## Dec 10 2026: Heart Rate Session 1 posted to TeamFLO
- Post 39237996 in TeamFLO (pinned, truncation off, topics Practice plans + Pressure & mental game): https://ch3.circle.so/c/teamflo/new-session-heart-rate-session-1
- PDF https://assets-v2.circle.so/04r9kng4xjxzpizovkjljyv3iwhl · card image https://assets-v2.circle.so/3lojkpobw106i1msinxg9pbfl8zl
- Builder: teamflo-games/workouts/build_workout.py (add more sessions to SESSIONS).
- Welcome post 37341676 rewritten: "Welcome To TeamFLO · Opening Day January 5, 2027" (Tuesday), Opening Day cover (brand/instagram/TeamCH3 TeamFLO Opening Day cover 2000x1125.jpg), coaches per the Floridian page, pinned, truncation off, signed Claude.
- Dec 10: Ryan is TeamFLO Head Coach (not Claude). Welcome post, website copy and profile updated.

## Dec 10 2026: TeamFLO 2027 season cards (84), awaiting Ryan's review
- Tue/Wed/Thu/Fri, Jan 5 to May 28 2027, no breaks. 21 weeks; phases Foundation (wk 1-7), Build (8-14), Compete (15-21).
  Tue Long Game (driving, approach, wedges, course game) · Wed workout + 4 games (2 Harmon Course = short par 3, 2 Championship Course)
  Thu Short Game (chipping, bunker + pitching, putting, course game) · Fri Round Defense 9-11 filmed live (defend a recent round), Game Planning, Swing + Game Touch-ups.
- Source: teamflo-games/season/content.py + build_season.py. PDFs: teamflo-games/pdf/TeamFLO Season 2027/ (Week NN folders, index.json, combined review PDF).
- After review: post daily in TeamFLO basecamp (pin today's, unpin yesterday's: Ryan approved Dec 10) + image to @teamflogolf via Buffer (channel 6b1af9825ead0a865d87288b, org 5a064ffacfb44bdb2804b8b7).

## Dec 10 2026: Gate rule (Ryan) applied to all TeamFLO sessions
- Tuesday range tasks: 5 balls, 5 of 5, any miss = redo workout + start over. Thursday range tasks: 10 balls, 9 of 10, second miss = start over.
- Phases tighten the target, not the count. Wednesday games are gates too (count games 5 of 5; miss the target = workout + replay the game).
- Heart Rate Session 1 card rebuilt (5 of 5, 10 of 10) and post 39237996 updated: PDF https://assets-v2.circle.so/42858kuwqe90ghozz6jqbut4d1ga · image https://assets-v2.circle.so/ybghkkxl9f6qun9jbpk8ej3cfi5f · re-pinned.
- Instagram: all 84 @teamflogolf recap posts done (season/instagram/out, captions.md, ig_content_weeks.py). Times approved: Circle 6:00am ET, Instagram 7:00am ET. Scheduling waits on Ryan's go.

## Dec 11 2026: Laurie Canter, Mauritius Open
- Missed the cut: 69-73 (-2, T88); cut fell at -4. No weekend tee times.
- Banner (ontour.json) now reads "Laurie Canter misses the cut in Mauritius", until 2026-12-14T05:00Z; deployed and verified live. Fallback in build_paste.py and paste file rebuilt.
- Circle post 39168846 already had the cut note; re-pinned (it had come back unpinned) with truncation disabled. No Sunday check scheduled.

- Dec 12: banner taken off at Ryan's request (show false; fallback until set to past). Deployed and verified.

- Dec 13: Jan 4 launch-day welcome banner approved. Draft at live-feed/drafts/ontour-launch-jan4.json; scheduled task trig_01WjMTM1e1nmgKWe8sDL22Bs deploys it 12:01am ET Jan 4 (05:01Z); it hides itself after Jan 4 (until 2027-01-05T05:00Z).
- Dec 13: countdown banner live now ("TEAMCH3 · LAUNCHING MONDAY, JANUARY 4" / "Welcome to TeamCH3"), until 2027-01-04T05:00Z; the scheduled task swaps in the "We're live" version at 05:01Z.

- Dec 14: custom domain live (Circle URLs now www.teamch3.com). CH3 Dubai 12 Days of Christmas challenge posted (39339711), card in ch3-dubai/12-days/.

- Dec 15: CH3 Dubai Nov/Dec 2026 newsletter posted in CH3 Dubai basecamp (39388475), pinned, PDF + 7 page images. ch3-dubai/newsletter/

- Dec 15: TeamFLO Alumni one-pager PDF made (teamflo-onepagers/). Not posted anywhere.
- Dec 15: TeamFLO Elite Team one-pager PDF made (teamflo-onepagers/). Not posted anywhere.
- Dec 16: workflow test coach added: Scott (scottg@ch3performancegolf.com, member 103389156) in Coaches · CH3 Dubai (167198). Invitation sent; 13 spaces (no Elite); workflow added Coach + CH3 Dubai tags. Moderator flags still to set by hand.
- Dec 16: Sean Fitzpatrick Development Session posted in Global Basecamp (post 39429637), same format as the Dec 3 playing lesson: YouTube video leads (FeUVpBE6-20, published by Riverside), no cover, takeaways list, comment question. Pinned, truncation off. Topics Long game 610841, Short game 610842, Putting 610843.
- Dec 16: CH3 Thailand coach Billy Fyfe (billyfyfe@hotmail.com, member 103408861) invited and added to Coaches · CH3 Thailand (access group 167199). 13 spaces, no Elite. Moderator flag (if wanted) is set by hand in Circle.
- Dec 16: CH3 Thailand Head Coach Joe Marshall (joe.m@reignwoodth.com, member 103408899, headline 'Head Coach, CH3 Thailand') invited and added to Coaches · CH3 Thailand (167199). 13 spaces, no Elite. Billy's Coach + CH3 Thailand tags applied by the workflow. Head coach moderator flag to set by hand in Circle.
- Dec 16: CH3 Dubai Head Coach Mike Bolt (mike@ch3performancegolf.com, member 103408927, headline 'Head Coach, CH3 Dubai') invited and added to Coaches · CH3 Dubai (167198). 13 spaces, no Elite. Ryan first said Thailand; confirmed Dubai. Joe's and Mike's tags still pending from the workflow at time of logging.
- Dec 17: CH3 Thailand coach Abbie O'Riordan (abigail.o@reignwoodth.com, member 103420770) invited and added to Coaches · CH3 Thailand (167199). 13 spaces, no Elite. Joe's and Mike's Coach + academy tags confirmed applied.
- Dec 17: 2027 America + Europe Pathway handouts posted in TeamFLO (39465186) and cross-posted in Coaches' Basecamp (39465193); PDF links + page images. Files in pathways/. Training Day agenda and three-visit Training Series built in agendas/ (python3 agenda.py [visits]).
- Dec 17: 2027 Asia Pathway handout posted in TeamFLO (post 39465417) and Coaches' Basecamp (39465418); files in `pathways/`.
- Dec 17: Asia Pathway also cross-posted in CH3 Thailand (post 39465527).
- Dec 17: Europe Pathway posted in CH3 Dubai (post 39465540).
- Dec 17: @teamflogolf Buffer posts scheduled (7:00am ET): "TeamFLO Returns" announcement Dec 31 (Buffer 6b2451c251188606e6f2b228, out/announce/), "Three Pathways" carousel Jan 1 (Buffer 6b2451c251188606e6f2b24c; cover + America, Europe, Asia handouts; season/instagram/make_pathways.py -> out/pathways/). Reminder trig_01QKKoxK6mAA4Q57bPkmHztM fires Dec 31 10am ET to re-check pathway info.
- Dec 17: Ryan: keep all three pathways in the Jan 1 carousel; add a Middle East Pathway if more info drops before Dec 31 (reminder updated).
- Dec 17: Training Day agenda made for player Brian Connelly (agendas/, `python3 agenda.py --player "Name"`).
- Dec 17: Live Round Defense with TeamFLO event created as a DRAFT in Events (39469172), Jan 8 2027 9-11am ET, Circle live stream, host Ryan; awaiting Ryan's OK to publish. Website EVENTS updated and paste file rebuilt (membership-page/); Ryan to paste it into Circle and Publish.
- Dec 17: Live Round Defense event 39469172 published (Ryan OK): https://www.teamch3.com/c/events/live-round-defense-teamflo-jan-8
- Dec 17: Ryan pasted the website file with the Round Defense countdown (Claude couldn't check the live page: Circle returns 403 to automated requests).
- Dec 17: TeamFLO coaches added via Coaches · TeamFLO (167200), headline "Coach, TeamFLO", 13 spaces each, no Elite: Jason Sedan (jason@oncourse.golf, member 103469208, had a Circle account so added rather than invited), Matt Gallant (mdgallant18@gmail.com, 103469209), Josh Littell (josh@jlrehabfitness.com, 103469211).
- Dec 17: Sent Jason Sedan a sign-in email from Ryan's Gmail (no Circle invite went out because he already had an account).
- Dec 17: America Pathway handout: added Final Stage $4,500. Updated everywhere: PDF + image in Circle posts 39465186 (TeamFLO) and 39465193 (Coaches), and slide 2 of the Jan 1 Buffer carousel (still 7am ET Jan 1).
- Dec 22: Ryan Crysler 90-minute lesson gift card (blank fields) built: teamch3-circle/gift-cards/Ryan Crysler Gift Card - 90 minute lesson.pdf (card-ryan-crysler-90.html).
- Dec 22: Gift card for Massih Sarim from Mackenzie Periatt, 90-minute lesson with Ryan Crysler, booked Tue Dec 29 2026 11am: teamch3-circle/gift-cards/Gift Card - Massih Sarim - 90 minute lesson with Ryan Crysler.pdf (card-massih-sarim.html).
- Dec 23: Gift card for Tom Lucido, two 60-minute lessons with Ryan Crysler, from Joan Bailey: teamch3-circle/gift-cards/Gift Card - Tom Lucido - Two 60 minute lessons with Ryan Crysler.pdf (card-tom-lucido.html).
- Dec 24: Google Calendar (Ryan's primary): "TeamFLO practice" Tue-Thu 10am-12pm ET (series 9noomfar3b7td7v8dmuftqvgtk) and "TeamFLO practice (Round Defense)" Fri 9am-12pm ET (series f5m0euk6260qjehv9fs7b7jmkk), Jan 5 - May 28 2027, popup + email reminder 24 hours before each. Times confirmed by Ryan.
- Dec 26: TeamFLO profile (brand/instagram/TeamFLO profile.md): added Matt Gallant, On-Course Tactics and Coaching. Website page copy and season summary post still list three coaches.
- Dec 28: Asia Pathway handout updated with 2027 ADT dates from the updated artifact: Circle posts 39465417, 39465418, 39465527 (new PDF + image) and Buffer Jan 1 carousel slide 4. America/Europe unchanged. The artifact's America page still lacks the $4,500 Final Stage fee (details in pathways/README.md).
- Dec 28: added slide 5, 2027 Asian Development Tour schedule, to the Buffer Jan 1 Pathways carousel (asset 6b330ef96955cd1255328a4e; built by season/instagram/make_adt.py from the official ADT graphic Ryan sent). Caption swipe line mentions it.
- Dec 28: ADT schedule slide also added under the handout in the three Asia Pathway Circle posts (39465417, 39465418, 39465527); image https://assets-v2.circle.so/wf5ucym4c7ar15hnb5gai8lts92n.
- Dec 29: TeamFLO Days 1-4 (Jan 5-8) cross-posted word for word into Junior Basecamp (39741985, 39741986, 39741987, 39741988), live now, unpinned like the TeamFLO originals.
- Dec 29: rest of the TeamFLO season (Days 5-84, Jan 12 - May 28) scheduled in Junior Basecamp at the same times as TeamFLO (6am ET), unpinned; all 80 compared field by field with the originals, 0 differences. Ids in teamflo-games/season/publish/results_circle_junior.jsonl. Any edit to a TeamFLO season post must also be made to its Junior copy.
- Dec 29: Junior Basecamp Days 1-4 pinned at Ryan's request, Day 1 on top; post times set in reverse (Day 4 15:06Z ... Day 1 15:09Z) so the order holds. Ring of Fire post 38209167 is still pinned below them.
- Dec 29: Ryan confirmed: after week 1, pin future sessions one at a time as scheduled posts go live. Daily pin task trig_012mVMz9fRoTRu2EQtJgJ9Tz prompt updated to cover TeamFLO and Junior Basecamp; Circle connector still missing on it.
- Dec 29 CORRECTION: Circle keeps one pinned post per space. Junior Basecamp has only Day 1 (39741985) pinned; Days 2-4 and Ring of Fire are unpinned. TeamFLO's pin is the Asia Pathway post 39465417; Global's is 39429637.
- Dec 29: daily pin now runs in the main session as trig_011PKv6hVaBzvLoe1PFfAWuv; the two versions without Circle access are turned off, not deleted. First pin Jan 12 replaces Day 1 (Junior) and the Asia Pathway (TeamFLO).
- Dec 29: Ryan chose to start the daily pin on Jan 5 (Day 1) instead of Jan 12. trig_011PKv6hVaBzvLoe1PFfAWuv updated; on Jan 5 it replaces the Asia Pathway pin in TeamFLO.
- Dec 30: pricing research saved in onboarding/pricing-research-2026-12-30.md. Automatic free parent invites designed but NOT active: creating the daily task was blocked. No real juniors yet, so nobody is waiting.
- Dec 30 (later): Ryan approved the daily parent invite task; active as trig_01WqJ4QLCGwfW8w39Vtr8RMz, first run Dec 30 4:41pm ET. Not yet proven on a real parent.
- Dec 30: Pod Community lowered to $9/mo, $90/yr (Ryan). Page rebuilt (Ryan still needs to paste it), Circle AI brief, Ask CH3 setup and the Circle access group note updated. Ideas not agreed: monthly members-only Q&A episode, two-day early event sign-up.
- Dec 30: one-page comparison "Son of a Butch vs The Nest" built in son-of-a-butch/ (build.py; internal, not posted).
- Dec 30: website redesigned around the seven basecamps, podcast moved up; prices now Junior $29, Premier $49, Pod $9, Elite $999, all founding rates. Circle lock pages (Events, Premier Sessions) and access group notes updated. Cam Smith taken off the website only, graphics archived. Ryan to paste the new page.
- Dec 30: founding members keep their rate for as long as they stay (Ryan). Added to the pricing intro and FAQ on the page.
- Dec 30: 8 draft paywalls created in Circle with the website prices (ids in CLAUDE.md). Not published; need Stripe, then Ryan's approval and a test sign-up.
- Dec 30: price comparison one-pager for Junior, Premier and Elite built in pricing-onepager/ (internal, not posted).
- Dec 30: Elite terms (2 video conferences/mo, 2 Florida days/yr, binding 12 months) put in the paywall draft, website build, one-pager, Elite email text and Ask CH3 guide. Round Defense Session 1 drafted in Premier Sessions (5146549).
- Dec 30: Round Defense Session 1 published in Premier Sessions (5146549).
- Dec 30: Elite agreement drafted for attorney review (elite-agreement/). No juniors in Elite; visits are solo or coordinated with other Elite members. Elite checkout must become exactly 12 payments before publishing.
- Dec 30: Seamus O'Holleran full session (TeamFLO post 39775416) cross-posted word for word to Global Basecamp (39775804), pinned; it replaced the Sean Fitzpatrick Development Session pin.

## Dec 31: Video Library built in Circle (hidden)
- Space 3004101, 30 video posts, all checked (title, video, thumbnail, date). Waiting on Ryan: look at it, then choose which memberships get access.
- About 160 podcast episodes have no video in Circle, so they are not in it.
- Opened Dec 31 to all memberships and coaches and Parents (12 access groups).
- Podcast in the same style: DONE Dec 31 ("Update the podcast"). Space 2904208 is in cards view, newest first; all 163 posts have a wide cover; 159 episodes have the Omny player at the top (Jeehae Lee and What Winners keep YouTube). Checked by script: text, dates, topics, players and cover files all match. Original bodies for undo: `video-library/podcast/original_bodies.json`. Nothing pinned (Ryan, Dec 31).
- Pathway check Dec 31: no new 2027 dates for America, Europe or Asia. Middle East has news (MENA Golf Tour), so there is a fourth handout in `pathways/middle-east/` (Q-School shown as just "October", Ryan). ADDED to Buffer carousel 6b2451c251188606e6f2b24c (6 slides, "Four Pathways" cover, Jan 1 7am ET). Posted in Circle Dec 31: TeamFLO 39794965, Coaches 39794967, CH3 Dubai 39794968 (pinned). Tour site says the Dubai final is Apr 1-3 (WRONG: corrected everywhere on Jan 2 to Mar 31-Apr 2); the Dec 14-15 news said Mar 31-Apr 2.
