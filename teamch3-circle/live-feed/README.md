# TeamCH3 live banner feed

The orange banner under the header on the TeamCH3 website reads `ontour.json` from
https://teamch3-live.netlify.app/ontour.json (Netlify project "teamch3-live", site id 8f3dd02c-02b2-4d28-99d2-b9cb848116ae).
Changing the banner = edit ontour.json and deploy. No paste into Circle needed.

Fields: show (false hides the banner), until (ISO time; banner hides after it), eyebrow, title, body,
clockLabel, clockTz (IANA zone for the little clock).

Deploy: call the Netlify MCP tool netlify-deploy-services-updater (operation deploy-site, siteId above);
it returns an `npx -y @netlify/mcp@latest --site-id ... --proxy-path ...` command. Run it inside this folder.
The page caches the feed for about a minute.

If the feed can't be reached, the page falls back to the ONTOUR text baked into build_paste.py.
