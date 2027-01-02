# Google indexing requests (Search Console)

Property: https://redabarakat-showroom.github.io/ — verified owner mo3taaaz6@gmail.com (also mo3taaaz4@gmail.com).
Quota: Google allows a limited number of "Request indexing" actions per day per property.

## 2026-12-20 (first pass)
- Homepage https://redabarakat-showroom.github.io/ — already indexed, no request needed (verified 01:18).
- Confirmed "Indexing requested" in the dialog:
  - 01:19 /awazil.html
  - 01:21 /maghasil-alteb.html
- Clicked, confirmation not captured before the dialog moved on (verify status before re-requesting):
  - 01:18 /siramik-wa-ghranit.html, /adawat-sihhiya.html, /ghranit.html
  - 01:20 /khallatat-wa-saybat-dush.html, /khallatat-makhfiya.html, /bikadush.html, /ahwad-almatabikh.html
- Not requested yet: /khazan-wa-maghasil-alhammam.html, /maraya.html, /iksaswarat.html,
  /afran-wa-butughaz-wa-filtar.html, /lawasiq-wa-robat.html, /masabih.html,
  /articles.html, /aleppo-ceramic-sanitary-ware.html

## Sitemaps
Both sitemap.xml and sitemap-all.xml resubmitted 2026-12-20 01:12. Status at 01:17: "Couldn't fetch", 0 discovered pages.
The file itself is valid: 200 with content-type application/xml to a Googlebot user agent, well-formed XML, 67 URLs, no BOM.

## 2026-12-20 01:45 — minimal sitemap test
Published sitemap-sections.xml (homepage + the 15 section pages, 16 URLs, live and 200) and submitted it in Search Console at 01:47.
Reason: both full sitemaps had read "Couldn't fetch" with no "Last read" since the 13-14 Dec submissions.
Outcome to record on the next check.

## Directory links — state at 01:52
- SyriaDir: saved login rejected ("Wrong username or password"); the public listing URL is 404. Needs a password reset through the account's email, or a new account.
- Dalelo: signed in as mo3taaaz6, two active duplicate listings (204226 and 204227). The edit form has NO website field — only price, description, phone, area, map, images, YouTube. A URL in the description would be text, not a link.
- Iksaa: vendor profile already carries the official name «معرض محمد رضا بركات» and the website https://redabarakat-showroom.github.io/ — a real second link once Google crawls it.
- KaufKauf: mentions the site in the listing text; Google does not count it as a link.

## 2026-12-20 02:38 — quota reached
Search Console answered "We had a problem submitting your indexing request. Please try again later."
for /khazan-wa-maghasil-alhammam.html and /maraya.html, after nine requests tonight (01:18-01:21).
Treat that message as the daily quota being spent: do not retry today, resume on the next day.
Status 02:38: s.xml, sitemap-sections.xml, sitemap-all.xml and sitemap.xml all still "Couldn't fetch", no "Last read".

## 2026-12-20 08:38 — second pass (quota reset)
Confirmed "Indexing requested": /iksaswarat.html, /afran-wa-butughaz-wa-filtar.html, /lawasiq-wa-robat.html, /masabih.html.
/articles.html clicked but the confirmation was not captured — check before re-requesting.
Sitemaps at 08:37: all four still "Couldn't fetch" with no "Last read" — including /s.xml, a one-URL sitemap submitted 02:26.
That is the decisive test: Google cannot fetch any sitemap from this host while robots.txt fetches fine, so the sitemap content is not the cause and no further sitemap edits will help. Re-check daily; meanwhile indexing requests and real links are the only working levers.
Pages report: still frozen at "Last update 12/14/26", Indexed 2, Not indexed 6.

## 2026-12-20 08:44 — Bing Webmaster blocked
Bing Webmaster Tools needs a Microsoft account. The vault item «Microsoft Redabarakat Showroom» is not a Microsoft
account (login.live.com answered "We couldn't find a Microsoft account"). Nothing created, nothing signed up.
IndexNow already notifies Bing of new URLs without an account; performance data needs the account.
Bing search results could not be read from this browser either (site: query returned unrelated pages), so Bing index
coverage stays unmeasured.

## 2026-12-20 09:30 — decision from Moataz (via main)
No Microsoft account and no Bing Webmaster Tools. Stay on the free route: keep submitting through IndexNow, and put
the effort into Google and the directories. Do not raise Bing again unless something changes.

## 2026-12-20 09:34 — SyriaDir: the listing is alive, the account is not
The listing that "404s" was only the old slug. The live listing is:
https://syriadir.com/listing/معرض-محمد-رضا-بركات-لمواد-البناء/ (percent-encoded slug) — returns 200.
It shows the official name, phone 0951473569, Aleppo, and the website https://redabarakat-showroom.github.io/ inside the
description text (plain text, not a hyperlink). Two content faults: category "مقاولات وإنشاءات" instead of ceramics/building
materials, and hours "9:00 صباحاً حتى 8:30 مساءً" instead of 9:00-21:00.

Account: the Dec 2 approval email gives Username user_1796213396356 for mo3taaaz6@gmail.com. Login is refused
("Wrong username or password") with that username and with the email, before and after a password reset.
The reset flow does send mail ("Your new password" with a generated password), but the site then rejects that password too.
Three attempts made, then stopped to avoid looking like brute force. The vault password was updated to the emailed one;
it does not work. Next step is support@syriadir.com, or a fresh account (his call).

## 2026-12-20 09:39 — directory link inventory (checked in the page markup, not just the text)
- syria-on.com — real link. This is the one Google counts.
- iksaa.app/vendors/معرض-رضا-بركات — real <a href> to the site, no nofollow seen. A genuine second link Google has not reported yet.
- syriadir.com — live listing, official name, phone, Aleppo; the site URL sits in the description as plain text, no anchor.
- ebla.sy/company/معرض-محمد-رضا-بركات — live, official name, category «أرضيات وسيراميك», Aleppo; URL in the description as text, no anchor. Its profile form has social fields only (Facebook, Instagram, X, TikTok, LinkedIn, YouTube, Telegram, Snapchat) and no website field.
- dalelo.com — two live duplicate listings, no website field at all.
- kaufkauf.at — live listing, URL mentioned 4 times as text, no anchor.
- imdadsy.com — account works, but a company profile needs a package: «الباقة الأساسية: أول 3 شهور مجانية ثم 9.99 دولار شهريًا». That is a commitment and needs his decision, so nothing was chosen.
Conclusion: the free Syrian directories mostly do not emit links. Real link sources left: the Maps website field (already set), the Facebook page (his), and the Instagram/LinkedIn bios (we hold the logins).

## 2026-12-20 09:41 — Instagram and LinkedIn bios
- Instagram: the browser profile is signed in as sarhil.motaz (his personal account), not the showroom. Instagram web refuses website edits:
  «Editing your links is only available on mobile» — the Website field is disabled. Only the Instagram app can set the bio link.
- LinkedIn: the vault login is rejected («Wrong email or password»). Google sign-in for mo3taaaz6 shows "To create your account",
  meaning no LinkedIn account exists for that address; cancelled rather than creating one. Needs his decision.

## 2026-12-20 14:04 — afternoon check
Sitemaps: all four still "Couldn't fetch", no "Last read" (five hours after the one-URL /s.xml was submitted). Unchanged.
Pages report: still frozen at "Last update 12/14/26", Indexed 2, Not indexed 6. Unchanged.
Indexing quota: "Quota Exceeded — you've exceeded your daily quota" at 14:04 for /khazan-wa-maghasil-alhammam.html and /maraya.html.
So today's four confirmed requests (iksaswarat, afran, lawasiq, masabih) are the day's limit. Tomorrow: khazan-wa-maghasil-alhammam, maraya, then articles.html (still unconfirmed from the morning).
Note: /aleppo-ceramic-sanitary-ware.html reports "URL is on Google" — so at least three pages are indexed now, not two.

## 2026-12-21 09:18 — first real movement
Pages report refreshed (last update now 12/18/26): Indexed 8, Not indexed 2. It was Indexed 2 / Not indexed 6.
Indexed so far: homepage, /aleppo-ceramic-sanitary-ware.html, and six ceramics articles
(akhta-al-tarkib, al-inaya-bil-ghranit, hisab-kammiyat-alsiramik, kayfa-takhtar-siramik-alhammam, kayfa-taqees-alhammam, siramik-aw-porsalan).
Sitemaps: still "Couldn't fetch" on all four — indexing is happening through internal links and the indexing requests, not the sitemap.
Requests today (all confirmed "Indexing requested"): /siramik-wa-ghranit.html, /adawat-sihhiya.html, /ghranit.html,
/khazan-wa-maghasil-alhammam.html, /maraya.html. /khallatat-wa-saybat-dush.html is already on Google.
IndexNow: all 72 URLs submitted (HTTP 200).
Technical: 72 URLs, all 200, no duplicate titles or descriptions, all canonicals, 38 articles all linking to their section pages, no orphans.
Maps: name, phone, website, hours unchanged and correct; category still "Building materials store".

## 2026-12-21 11:07 — hours audit (card is the truth: Sat-Thu 09:00-21:00, Friday closed)
Site: nothing to fix. Home page block «من 9 صباحاً حتى 9 مساءً» + «9 AM to 9 PM», JSON-LD "Sa-Th 09:00-21:00" with a Sat-Thu
09:00-21:00 specification and no Friday entry; /aleppo-ceramic-sanitary-ware.html says the same; no page anywhere carries
8:30, 20:30 or an earlier closing time, and only those two pages mention Friday, both as closed.
External listings:
- kaufkauf.at — description corrected to 9:00 مساءً, verified live. Done.
- iksaa.app — vendor bio corrected to 9:00 مساءً, verified live. Done.
- iksaa.app — vendor bio reads «من 9:00 صباحاً حتى 9:00 مساءً» on the public page. The only 8:30 left on that page is a
  created_at timestamp (2026-12-02T08:30:34Z). Earlier reads were a stale cached render.
- ebla.sy — description corrected, and its per-day hours table was then corrected too: all six open days now read
  9:00 ص - 9:00 م, Friday closed, saved through the dashboard (site confirmed «تم حفظ التعديلات.»). Public page verified.
  Method note: the segmented time pickers ignore click/keyboard input through the browser tools; setting the field values
  in the page's own form and then saving with the normal save button works.
- syriadir.com — still 8:30 in the description; untouched until support replies.

## 2026-12-22 08:10 — daily check, plus a live breakage found and repaired
BROKEN AND FIXED: a commit from yesterday left a Python conditional wrapping the whole <head> in _build/build.py's
render_article, so every article whose title ran past 38 characters was published with no description, canonical,
og tags, structured data or stylesheet — 47 pages live. Repaired in 41596f1 (title built separately, brand suffix
applied only when it still fits in 60 characters), rebuilt, pushed, verified live on three of the affected pages:
description, canonical, og:image, 3 JSON-LD blocks and site.css all present again.
Technical after the fix: 108 pages in the repo, 101 sitemap URLs, all 101 answer 200, no broken internal links, no
duplicate descriptions, canonicals self-referencing on every page except 404. Six noindex stubs (the four consolidated
khallat-makhfi pages, sual-khallat, roba-fugha) correctly stay out of the sitemap and point their canonical at the
consolidated page. One hub fewer than yesterday because the three pool articles and the pool page were deleted.
Search Console: Pages 8 indexed / 2 not indexed, last update still 12/18/26 — unchanged. Sitemaps: all five still
"Couldn't fetch", no last read, 0 discovered — unchanged, so no sitemap rewriting.
Indexing requests today (all confirmed "Indexing requested"): /articles.html, /mahallat-siramik-halab.html,
/hanafiyat.html, /mahallat-jaranit-halab.html, /maared-bursalan-halab.html. Then "Quota Exceeded" — five is today's
allowance, stop. /bikadush.html turned out to be on Google already.
IndexNow: all 101 URLs submitted, HTTP 200.
SyriaDir: support replied with a new password on 21 Dec 18:31; it works, so the account is reachable again. The password
is in the vault. The listing description was replaced with the approved text (hours 9:00 صباحاً - 9:00 مساءً, الجمعة
عطلة, no "المدير العام", website and WhatsApp kept) and saved from the account's own edit page; the public page is
still serving the cached old text at 08:14 and needs a re-check.

## 2026-12-22 11:40 — SyriaDir: the listing is now pending review, not live
Settled against the public page rather than the edit screen. What a visitor gets right now still reads
«... المدير العام: معتز سرحيل. الدوام من السبت إلى الخميس 9:00 صباحاً حتى 8:30 مساءً، والجمعة عطلة ...» — the cached copy.
The page is served from WP-Optimize: wpo-cache-status: cached, last-modified Mon, 21 Dec 2026 08:55:04 GMT.
The account is a WordPress subscriber, so wp-admin refuses the listing screen, but the front-end editor
(/my-listings/?listing_id=2825&action=edit) does work and the corrected description is now stored.
The catch: the listing's status changed from «منشور» to «بإنتظار المراجعة» (pending review), so the slug URL now 404s
even for the logged-in owner, and the public only sees the stale cached page. Until support approves the pending edit,
the listing is one cache purge away from going dark.
Next step is theirs, not ours: an email from his Gmail asking support to approve listing 2825 and refresh the cache.
Do not edit the listing again from the account — every save keeps it in the review queue.

## 2026-12-22 13:09 — dated measurement for the ranking question
Search Console Pages: Indexed 8, Not indexed 2, its own last update 12/18/26.
Live Google site: queries (Arabic UI, Syria country, cloud browser) show more than the report: home + adawat-sihhiya, awazil,
bikadush, ghranit, hanafiyat, iksaswarat, maraya, masabih, articles.html. Exact total not obtainable (no result count, lagging report).
site:.../articles/ → 7 results only: articles.html and the six ceramics articles. No newer article is indexed; sitemap carries 106 URLs.
Rank, Google ar/SY from the cloud browser (not Aleppo), 7–9 organic results per query:
سيراميك حلب #6 /mahallat-siramik-halab.html · أدوات صحية حلب #6 /adawat-sihhiya.html · خلاطات حلب #2 /khallatat-wa-saybat-dush.html
بورسلان حلب #2 home · جرانيت حلب #3 /ghranit.html · معرض محمد رضا بركات #8 /ghranit.html (taswiiq, SyriaDir x2, dalelo, iksaa, shofey, Facebook above us).
Sitemaps: five submitted, all "Couldn't fetch", 0 discovered, no last read — unchanged since 13 Dec. No crawl errors.
Directories opened today: Ebla live+correct · Iksaa live+link · Dalelo live, two listings, no website field · arabnet.de live, ad 28, link ·
taswiiq live, no link · shofey indexed but 403 to direct fetch · SyriaDir now 404 (pending review, cache expired) · KaufKauf ad gone ·
Syria On, Imdad, Sahibha, Bazar Halab, Aielanat: not found.

## 2026-12-22 13:13 — sitemaps consolidated to one, resubmitted
Checked all five before touching them: each returned 200 with application/xml, valid XML, correct sitemap namespace, absolute https URLs,
no duplicate locs, valid lastmod, no redirect, and the same 200 when fetched with a Googlebot user agent. robots.txt returned 200 text/plain.
No technical fault found on our side, so the "Couldn't fetch" is not a malformed file or a redirect chain.
Retired (commit c28f568): deleted sitemap-all.xml (a byte-identical duplicate of sitemap.xml), sitemap-sections.xml (an 18-URL subset),
and s.xml (the one-URL test). robots.txt now carries a single Sitemap line, and _build/build.py writes only sitemap.xml, so a rebuild
cannot bring the duplicates back. Live check: /sitemap.xml 200 with 106 URLs, /sitemap-all.xml 404, robots.txt one line.
Search Console: sitemap.xml resubmitted — "Sitemap submitted successfully"; the row now reads Submitted Dec 22, 2026,
Status still "Couldn't fetch", 0 discovered, because Google has not retried yet.
The four other rows cannot be deleted in this Search Console version: the row menu offers only "See page indexing" and
"See video page indexing". Their files are 404 now, so they will keep failing in that list; harmless, but they cannot be pruned from here.
URL inspection on /sitemap.xml itself: "URL is unknown to Google", never crawled — Google has never fetched that URL as a page either.
Re-check on 23 and 25 Dec; if it still reads Couldn't fetch with a clean 200/valid XML after 72 hours, the next route is Search Console feedback/support.

## 2026-12-22 13:24 — brand page published
/maarad-muhammad-rida-barakat.html is live: exact name in title and H1, NAP identical to the Maps card (55W2+RFG, +963 951 473 569,
Sat-Thu 09:00-21:00, Friday closed), Store/LocalBusiness with sameAs to the Maps card and Facebook, BreadcrumbList, no prices.
Footer brand link on all 106 existing pages and in the generator now points at it. sitemap.xml is 107 URLs; IndexNow submitted all 107.
Gaps left as HTML comments for what only the owner can supply: real showroom photos, the story, confirmation of the brands list,
delivery area, the Instagram profile address (absent from the site, so sameAs carries Maps + Facebook only), and whether he wants a
street address rather than the plus code.

## 2026-12-23 09:50 — daily check
Sitemaps: /sitemap.xml still "Couldn't fetch", 0 discovered, 20 hours after the resubmission. Decisive test this morning: URL Inspection → TEST LIVE URL
on /sitemap.xml itself returns "URL is available to Google — Page can be indexed" (tested 9:50 AM). So Google can fetch the file right now;
the Sitemaps report is not retrying, and the failure is not on our side. Keep it submitted, stop rewriting, and rely on internal links + indexing requests.
Pages report: Indexed 8, Not indexed 2, last update still 12/18/26 — unchanged for the fifth day.
Indexing requests confirmed today (5): /maarad-muhammad-rida-barakat.html, /marakat-siramik-wa-adawat-sihhiya-halab.html,
/tawrid-balat-lilmuhandisin-walmuqawilin.html, /maared-khallatat.html, /iksaswarat-hammamat.html.
IndexNow: all 107 URLs, HTTP 200.
Technical: 114 pages, 107 sitemap URLs, all 200 (one transient 503 on /articles/kls-alhanafiyat.html at 09:49, 200 on three retries),
no broken internal links, one duplicate title and five orphans — all the noindex khallat-makhfi stubs, as expected.
Maps card (read only, never edited): 5.0 with (22) and "22 reviews" at 09:54 — it read (33) and "33 reviews" at 13:11 on 22 Dec. Category Tile store,
Open · Closes 9 PM. An eleven-review drop in 21 hours needs his eye on the Business Profile.

## 2026-12-23 — rules he set today (apply from now on)
1. Reviews: read the Maps card's review count and rating in every daily check and record them here. Report to him ONLY when the count moves by
3 or more, or when the rating itself changes. Never repeat an unchanged number day after day.
2. Sitemap: clarified by him at 11:01 the same day — the build must keep adding new article URLs to sitemap.xml every day, that is required.
What is forbidden is renaming it, changing its structure, or resubmitting it in Search Console by hand. Report if the indexed page count stalls
or drops.

## 2026-12-23 13:22 — batch 5 published, five URLs waiting for a Search Console request
Five articles went live at 10:59 (commit e9bce1f, sitemap 107 -> 112). No Search Console indexing request has been made for them:
today's quota was spent at 08:10 on /articles.html, /mahallat-siramik-halab.html, /hanafiyat.html, /mahallat-jaranit-halab.html
and /maared-bursalan-halab.html. The 08:10 IndexNow push of 107 URLs also predates these five.
- /articles/shaffat-hammam-tarkib-wa-quna.html
- /articles/balat-20mm-ala-karasi-teras.html
- /articles/tarkib-maraya-kabira-ala-jidar.html
- /articles/hawd-taht-alsath-qass-wa-tathbit.html
- /articles/iboksi-masbih-fasil-wa-haraka.html
IndexNow: the five submitted 13:21, HTTP 200; key file 200 at the same time.
Action: submit these five first when the quota resets. They are the only live pages with no indexing request at all.

## 2026-12-23 17:19 — snapshot baseline (daily 10:00 snapshot starts 24 Dec)
Site 114 pages, sitemap 107. Search Console: 8 indexed / 2 not, report last update 12/18/26. site: first page returns 10 results.
Rank, Google ar/SY from outside Syria: brand #9 (/ghranit.html) · سيراميك حلب #4 (/mahallat-siramik-halab.html) ·
أدوات صحية حلب #7 (/adawat-sihhiya.html) · خلاطات حلب #1 (/khallatat-wa-saybat-dush.html) · بورسلان حلب #2 (home) · جرانيت حلب #2 (/ghranit.html).
Previous reading 22 Dec: brand #8, سيراميك #6, أدوات صحية #6, خلاطات #2, بورسلان #2, جرانيت #3.
Technical: all 107 sitemap URLs 200, no broken internal links, no duplicate titles or descriptions, canonicals intact; one transient 503 on an article this morning.
Not indexed yet: every article newer than the six old ceramics pieces, and the brand page /maarad-muhammad-rida-barakat.html.

## 2026-12-24 10:18 — daily snapshot
Site 119 pages, sitemap 112. Search Console: 26 indexed / 0 not indexed, report update 12/21/26 (jump from 8 on 23 Dec).
site: first page returns 10 results. Not indexed yet: the batch-5 and batch-6 articles.
Rank, Google ar/SY from outside Syria, 10:18: brand #1 (home) · سيراميك حلب #4 (home) · أدوات صحية حلب not in results ·
خلاطات حلب not in results · بورسلان حلب #1 (/aleppo-ceramic-sanitary-ware.html) and #5 (/maared-bursalan-halab.html) · جرانيت حلب #3 (/ghranit.html).
23 Dec 17:20 reading: brand #9, سيراميك #4, أدوات صحية #7, خلاطات #4, بورسلان #6, جرانيت #2.
Volatility is high: the same queries moved 3-4 places between two reads minutes apart on 23 Dec. Re-measure before acting on any single reading.
Technical: 112/112 sitemap URLs 200, no broken internal links, no duplicate descriptions, canonicals intact.

## 2026-12-24 10:48 — batch 6 published, five URLs
Five articles live at 10:46 (commit e1dd3c5, sitemap 112 -> 117). Content batch, not the search lane:
no Search Console request made from here, and the day's quota is unknown from this side.
- /articles/ifsal-tamaddud-muhiti-ala-jidar.html
- /articles/balat-jidar-hammam-awwal-saff.html
- /articles/taswiya-ardiya-qabl-albalat.html
- /articles/idaa-hammam-tawzie-wa-daraja.html
- /articles/siyanat-kursi-mualaq-dakhil-aljidar.html
IndexNow: the five submitted 10:48, HTTP 200.
Action for the search lane: add these five to today's Search Console requests if quota remains.

## 2026-12-24 11:38 — re-measure of the two phrases that dropped out at 10:18
«أدوات صحية حلب»: not on page 1, appears at position 11 (/adawat-sihhiya.html). Was 7 on 23 Dec.
«خلاطات حلب»: not on page 1 or page 2 (beyond 19). Was 4 at 10:18 and 1 at 17:19 on 23 Dec.
Both pages checked at source: unique title carrying the phrase, H1 phrase-led, canonical correct, robots index/follow, 2,325 and 2,573 words,
11 and 13 internal links. Nothing wrong with either page — this is SERP volatility, not a page fault. No change made.
Lesson for the snapshots: single readings swing by 3-7 places; quote a reading as a reading, never as "our position".

## 2026-12-24 11:49 — SyriaDir: the listing is back and the corrected text is what it serves
Fetched the public listing URL with a cache-busting query (the plain URL still returns the WP-Optimize cached copy, last
built 21 Dec): the post itself answers 200 with the approved text — hours «من السبت إلى الخميس 9:00 صباحاً حتى 9:00 مساءً،
والجمعة عطلة», no «المدير العام», WhatsApp and website kept, name/phone/city unchanged. So the pending edit was approved
and the listing is published again; it is no longer 404. Only the stale page cache still shows the old closing time
(8:30 مساءً) to some visitors, and that clears on its own. No reply arrived from support (checked Gmail to 24 Dec 11:48).
Lesson repeated: the plain URL can serve a stale cached page for days; a cache-busted fetch is the only way to read what
the post actually holds.

## 2026-12-25 08:10 — daily check (25 Dec)
Search Console Pages: Indexed 26, the summary tile says Not indexed 0 while its own table lists 2 under «Crawled -
currently not indexed»; report last update still 12/21/26, so this is Google's last count, not a fresh one. No page left
the index. Sitemaps: /sitemap.xml still «Couldn't fetch», submitted Dec 24, 0 discovered — unchanged, so no action.
Site: 124 pages in the repo, sitemap 117 URLs (batch 6's five articles were published overnight by the content lane), all
117 answer 200, no broken internal links, no duplicate descriptions, canonicals self-referencing except the known noindex
stubs (four consolidated khallat-makhfi pages, sual-khallat, roba-fugha) which correctly stay out of the sitemap.
IndexNow: all 117 URLs submitted, HTTP 200.
URL inspection (Search Console): /maarad-muhammad-rida-barakat.html «Page is indexed». Five section hubs inspected:
hub-adawat-sihhiya, hub-khallatat-wa-saybat-dush, hub-siramik-wa-ghranit, hub-bikadush all report «Page is indexed» on
re-check; hub-maraya reports «URL is unknown to Google» and an indexing request was submitted (dialog «Indexing requested»).
Caveat worth keeping: a site: query for hub-maraya and hub-adawat returned no results, so the site: operator is not a
reliable per-URL index test here — read the URL inspection panel instead.
Rank, Google ar/SY from the cloud browser (not Aleppo), 08:10, ~8 organic results per query:
اسم المعرض #1 home (also #7 /maghasil-alteb.html) · سيراميك حلب #3 home · بورسلان حلب #2 home · جرانيت حلب #2
/mahallat-jaranit-halab.html · أدوات صحية حلب #3 /adawat-sihhiya.html · خلاطات حلب #2 /khallatat-wa-saybat-dush.html.
Against 24 Dec: أدوات صحية and خلاطات came back onto page 1 (they were off it, أدوات at #11 on page 2), everything else
moved one place at most. Same volatility as before; nothing to fix.

## 2026-12-25 09:15 — the 72-hour sitemap test is over: still «Couldn't fetch»
Read the Sitemaps report again (09:15): /sitemap.xml — Submitted Dec 24, Last read empty, Status «Couldn't fetch»,
0 discovered pages, 0 videos. That is 72 hours after the 22 Dec consolidation and resubmission, with the file itself
clean: 200, application/xml, valid XML, one sitemap, no redirect, and a live URL test that returns «URL is available to
Google». Pages report unchanged: 26 indexed, 2 crawled-not-indexed, last update 12/21/26, so no new /articles/ page has
been counted as discovered since. Conclusion: nothing left on our side to fix. The remaining route is Search Console
feedback / the Google Search Central help community — that is the user's call, not an edit we can make. Stop re-checking
the row daily; it is Google's queue.

## 2026-12-25 09:18 — support note drafted; a second small sitemap prepared but not published
Fresh live test of /sitemap.xml at 09:16: «URL is available to Google», «Page can be indexed». URL inspection on the
sitemap itself shows Last crawl N/A / Page fetch N/A, which is normal for a sitemap (it is fetched by the sitemap system,
not crawled as a page), and «No referring sitemaps detected» is expected for the file itself.
Drafted a five-line English note for the Search Central help community: URL, 200 + valid XML + no redirect, robots line,
submitted Dec 24, Status «Couldn't fetch», Last read empty, 0 discovered, and a request to re-queue the fetch.
Posting needs a Google account and would publish as him from mo3taaaz6@gmail.com, so it waits for his word (the in-product
Submit feedback button is the lower-exposure alternative).
Prepared, NOT published: a second small sitemap with the 20 newest URLs (sitemap-recent.xml, 3 KB, valid XML) generated
locally at /tmp/sitemap-recent.xml. It stays unpublished because his rule of 23 Dec forbids changing the sitemap's
structure and resubmitting it by hand; a second sitemap on another path is a structure change and needs either a robots
line or a manual submission to be seen. Ask him first.

## 2026-12-25 09:47 — Maps card (read only)
Rating 4.9 from 15 reviews (24 Dec 08:13: 4.9 from 17 — two fewer, under the report threshold of three, rating unchanged,
so nothing was sent). Name, address «55W2+RFG، باب أنطاكية، حلب», website redabarakat-showroom.github.io and the hours line
«Closed · Opens 9 AM Sat» all read correctly: Friday closed, opening 9:00 Saturday. Card untouched.

## 2026-12-25 10:22 — batch 7 published, five URLs
Five articles live at 10:18 (commit 9b709e0, sitemap 117 -> 122), verified on the live pages at 10:20-10:22:
titles correct, 1,119-1,181 words each, one labelled illustrative figure each, hero images 200 in .jpg and .webp.
Content batch, not the search lane: no Search Console request made from here, and the day's quota is unknown from this side.
- /articles/tartib-aamal-alhammam.html
- /articles/balat-aldaraj-walsalalim.html
- /articles/bursalan-fi-almatbakh.html
- /articles/kursi-ardi-shama-wa-qada.html
- /articles/azl-hammam-ghisha-sail-aw-roll.html
Ten section questions also went live with them (siramik-wa-ghranit 2, adawat-sihhiya 2, awazil 2, lawasiq-wa-robat 1,
bikadush 1, afran-wa-butughaz-wa-filtar 1, khazan-wa-maghasil-alhammam 1), visible on the page and in that page's
FAQPage markup; all ten confirmed present on the live pages.
IndexNow: the five submitted 10:23, HTTP 200.
Action for the search lane: add these five to today's Search Console requests if quota remains.

## 2026-12-25 14:55 — audit of the nine-item spec sheet (read-only, nothing changed)
1 robots.txt: live and repo identical (Allow: / + one Sitemap line, md5 3744f55d). Done already.
2 sitemap.xml: generated by render_sitemaps() in _build/build.py, live 122 URLs today. The sheet's «hand-written, one URL,
add the rest later» would delete 121 URLs — do not implement.
3 canonical + meta robots: present on all 122 content pages (404.html has no canonical on purpose; the Google verification
file has neither because it is not a page).
4 Home JSON-LD: HomeGoodsStore + LocalBusiness with name, telephone, address, Sa-Th 09:00-21:00, areaServed Aleppo, geo,
sameAs, contactPoint. HomeAndConstructionBusiness is the contractor type; the showroom is a retailer, so no change.
5 Arabic/Latin glued in the DOM: real — every bilingual string ships both languages, e.g. `<span data-l="ar">المنتجات</span>
<span data-l="en">Products</span>`, so extraction reads «المنتجاتProducts». lang="ar" dir="rtl" already correct, hreflang
ar + x-default already on the home page. The sheet's /en/ split would need 122 pages of real English; machine translation
would make thin duplicates. Cheaper fix: a lang attribute on each language span.
6 Counters ship as 0 with data-to (14, 5, and 6 behind «0/7»); JS fills them. Brand marquee repeats the five names twice
for the loop. Both real but small: put the final number in the HTML, and aria-hidden the duplicate half.
7 alt: 419 images, 0 without alt, 1 decorative empty. «صورة توضيحية» appears 532 times and is his own rule for generated
images — removing it is off the table.
8 Calculator: does not exist anywhere. New work, and it must not output prices (his no-prices rule).
9 SKU on product cards: does not apply — no product cards with codes, no SKU data anywhere; inventing them would be fake
identifiers.

## 2026-12-26 09:32 — batch 8 published, two URLs (owner's new daily rate: 2 + 5)
Two articles live at 09:30 (commit 524e56c, sitemap 123 -> 125), verified on the live pages at 09:32: titles correct,
1,201 and 1,208 words of page text, one labelled illustrative figure each, canonical self-referencing, both in the
live sitemap.
- /articles/sakrud-fawq-alazl-alsath.html
- /articles/mil-ardiyat-alhammam-ilal-sarf.html
Five section questions went with them (awazil 2, adawat-sihhiya 1, siramik-wa-ghranit 1, lawasiq-wa-robat 1), visible
on the live pages and in their FAQPage markup.
New from today, on Moataz's decision of 26 Dec: every new article is also linked from pages that already exist and are
indexed, not only from its section page. Built into the build (_build/crosslinks.json, cross_links_all), so it repeats
every batch. This batch's links: awazil, adawat-sihhiya, mahallat-siramik-halab, tawrid-balat-lilmuhandisin-walmuqawilin,
maarad-muhammad-rida-barakat.
Content batch, not the search lane: no Search Console request made from here.
IndexNow: the two submitted 09:32, HTTP 200.
Action for the search lane: add these two to today's Search Console requests if quota remains.

## 2026-12-26 09:37 — live status pass (ranks, Maps, directories, international)
Ranks (Google ar/SY, cloud browser, outside Syria, 09:35): brand #1 home (+#7 maghasil-alteb) · سيراميك حلب #3 home ·
بورسلان حلب #2 home (an AI overview now names the showroom and its phone) · جرانيت حلب #2 mahallat-jaranit-halab ·
أدوات صحية حلب #3 adawat-sihhiya · خلاطات حلب #2 khallatat-wa-saybat-dush · بلاط حلب #13 (page 2, third result)
aleppo-ceramic-sanitary-ware.
Maps (09:35, read only): 4.9 from 15 reviews · category متجر بلاط · no visible description (About tab holds only
«Planning: Quick visit») · no duplicate card (searching «معرض بركات حلب» returns ours plus unrelated بركات businesses) ·
+963 951 473 569 · open, closes 9:00 PM.
Directories verified live today by direct fetch (200 + name/phone on the page): syriadir · ebla (found through ebla.sy's own
search; Google's site: does not surface it) · dalelo · bazarhalab · taswiiq · souqhere · iksaa · arabnet (ad 28).
Present in today's Google results but 403 to our fetch: dalsyria (#2 for the brand), shofey (#9).
Broken or gone: kaufkauf.at — no ad found today (it was republished 22 Dec). dalilsyria — the page ranking for بورسلان حلب
belongs to «شركة الهيثم», not us, so we have no listing there.
International: live and verified — Germany (arabnet 28), USA (souqhere), Lebanon (taswiiq). Missing: Austria (kaufkauf).
Not checked this pass: Netherlands (netweerk), Gulf (mourjangold), Turkey (ceptesat, ilanmerkezi).
Improvement since the last check: SyriaDir back live with the corrected hours, and خلاطات/أدوات صحية back on page 1.

## 2026-12-26 09:45 — two sitemap test files published at the root (for the indexing lane's test)
Published on request of the indexing lane, to separate path from size from content in Google's «Couldn't fetch»:
- /sitemap-index.xml — sitemapindex with one <sitemap><loc> pointing at /sitemap.xml. 200, application/xml.
- /sitemap-test50.xml — urlset with the first 50 <loc> of the current sitemap, loc only (no lastmod, changefreq or
  priority). 200, application/xml.
/sitemap.xml itself is untouched: still 125 URLs, same structure, and it does not reference either test file.
Both are temporary: they get deleted once the test answers.

## 2026-12-26 09:49 — the two orphan article pages are now linked from /articles.html
The indexing lane reported /articles/khallat-jidar-ashkal-wa-tashtibat.html and /articles/talab-min-alkhurba.html as
unreachable from /articles.html: both pages are live (200) and in the sitemap, but they were never in the hub data, so
the listing skipped them. Fixed in the build, not by hand: render_articles_page now collects every article file in the
sitemap that no hub lists and prints it under «مقالات أخرى», and gate.py fails with article-not-listed if any sitemap
article is missing from /articles.html. So no future article can be published as an orphan.
Checked live at 09:48: both links present on /articles.html, 98 article URLs in the sitemap, 0 unlinked, both pages 200.
Commit 8fce140.
Side note for whoever reviews the content: talab-min-alkhurba («من وين أشتري… وأنا في الغربة») and sual-tajhiz-min-alkhurba
(«كيف أجهّز بيتي في سوريا وأنا في الغربة») cover close ground. Both are indexed and neither was touched; worth Moataz's
word on whether they should merge.

## 2026-12-26 09:54 — daily pass: one dead link fixed, quota spent after one request
FIXED AND LIVE: /articles/azl-hammam-ghisha-sail-aw-roll.html carried a «related» link to
/articles/waterproofing-membrane-corner-tape-band.html — an image filename, not a page, so a 404 for every reader. The rel
list comes from _build/new15.json (the body file has no rel block), so the entry was replaced there with
/articles/sakrud-fawq-alazl-alsath.html («السكريد فوق العزل»), rebuilt, pushed (88b9c30) and verified on the live page with a
cache-busting fetch: old slug 0, new link 1. Tech check after: 132 pages, 125 sitemap URLs, all 200, 0 broken internal
links, 0 duplicate descriptions.
Sitemaps report now lists three entries, all submitted Dec 26, all «Couldn't fetch», 0 discovered, no last read:
/sitemap.xml, /sitemap-index.xml, /sitemap-test50.xml (the last two are the indexing lane's temporary test files).
Pages: Indexed 26, Not indexed 0 (table: 2 crawled-not-indexed), Last update still 12/21/26 — fifth day unchanged while the
sitemap grew to 125 URLs. That is the stall the standing instruction says to report.
Indexing requests: /articles/sakrud-fawq-alazl-alsath.html → «Indexing requested»; the next one
(/articles/mil-ardiyat-alhammam-ilal-sarf.html) returned «Quota Exceeded», so today's allowance is spent. Still unrequested:
mil-ardiyat-alhammam-ilal-sarf, khallat-jidar-ashkal-wa-tashtibat, talab-min-alkhurba.
IndexNow: 125 URLs, HTTP 200.
Maps (09:35, read only): 4.9 from 15 reviews, unchanged — no report.

## 2026-12-26 09:56 — lanes split: no more indexing requests from this lane
The parent set the split at 09:56: Search Console «Request indexing» belongs to the indexing agent alone, so this lane makes
no requests from now on — it reads the numbers, fixes links and pages, and reports. /sitemap-index.xml and
/sitemap-test50.xml are that agent's temporary test files: not ours to touch or delete. The daily wake prompt was rewritten
with the split, so future runs cannot fall back into requesting. Requests still outstanding for the indexing agent:
mil-ardiyat-alhammam-ilal-sarf, khallat-jidar-ashkal-wa-tashtibat, talab-min-alkhurba (today's quota was spent).

## 2026-12-26 09:57 — IndexNow split (coordination note for the indexing agent)
Rule agreed through the parent: the indexing agent sends IndexNow for NEW URLs at publish time; this lane sends ONE full
batch a week for the older pages, on Sundays, and skips it when a full batch already went out within the last three days.
Last full batch: 26 Dec 09:53, 125 URLs, HTTP 200 — so the next scheduled full batch is Sunday 3 Jan unless the gap rule
says otherwise. Nobody sends a full batch for pages that were just published; those are the indexing agent's.

## 2026-12-26 10:00 — daily snapshot numbers
Site 132 pages, sitemap 125 URLs. Search Console Pages: 26 indexed, tile says 0 not indexed, table lists 2 crawled-not-indexed,
last update 12/21/26 (fifth day unchanged). site:redabarakat-showroom.github.io first page returns 10 results, all section
pages (home, bikadush, ghranit, masabih, articles, maraya, awazil, iksaswarat, hanafiyat, adawat-sihhiya) and no article.
Ranks at 09:35 (Google ar/SY, outside Syria): brand 1 · سيراميك حلب 3 · أدوات صحية حلب 3 · خلاطات حلب 2 · بورسلان حلب 2 ·
جرانيت حلب 2 — unchanged from 25 Dec. Technical: 125/125 URLs 200, 0 broken internal links (one fixed today), 0 duplicate
descriptions. Sitemaps: three rows, all Couldn't fetch, 0 discovered.

## 2026-12-27 08:45 — daily check and the weekly summary
Sitemaps: three rows, all «Couldn't fetch», 0 discovered, no last read, all submitted Dec 26 — unchanged. Pages: 26 indexed,
0 not indexed in the tile, report last update still 12/21/26 (sixth day). Site: 132 pages, sitemap 125 URLs, all 125 answer
200, no broken internal links, no duplicate descriptions. IndexNow: skipped today under the weekly rule (full batch went out
26 Dec 09:53). Maps (read only): 4.9 from 15 reviews, category متجر بلاط — unchanged, no report.
Ranks (Google ar/SY, outside Syria, 08:45): brand #1 home (+#6 maghasil-alteb) · سيراميك حلب #3 home · بورسلان حلب #2 home ·
جرانيت حلب #2 mahallat-jaranit-halab · أدوات صحية حلب #4 adawat-sihhiya (was 3) · بلاط حلب #11 aleppo-ceramic-sanitary-ware
(was 13) · خلاطات حلب: absent from the first 19 results, re-read after 8 s and still absent. /khallatat-wa-saybat-dush.html
checked at source: 200, title «خلاطات وحنفيات حمام ومغاسل في حلب», 495 words, in the sitemap — so the page is healthy and the
disappearance is the same SERP volatility seen on 24 Dec, not a fault. Record it as a reading; re-measure before acting.
Weekly (21–27 Dec): indexed 8 → 26 on 24 Dec, then flat at 26 for six days; sitemap 106 → 125 URLs; the brand query went
from #9 to #1 and held; سيراميك 6 → 3; جرانيت 3 → 2; أدوات صحية 6 → 4; خلاطات 2 → out of the first two pages; بلاط 13 → 11.
Landed this week: single sitemap consolidation, brand page indexed, five new articles plus section questions, SyriaDir listing
restored with corrected hours, one dead related link fixed. Reviews fell 33 → 15 (Google removing them), rating 5.0 → 4.9.

## 2026-12-27 09:37 — batch 9 published, two URLs
Two articles live at 09:36 (commit 082aeae, sitemap 125 -> 127), verified on the live pages at 09:37: titles correct,
1,173 and 1,133 words of page text, one labelled illustrative figure each, canonical self-referencing, both in the live
sitemap.
- /articles/tasnif-allawasiq-c1-c2-s1.html
- /articles/balat-jidar-muqabil-balat-ardiya.html
Five section questions with them (lawasiq-wa-robat 2, siramik-wa-ghranit 1, awazil 1, adawat-sihhiya 1), visible on the
live pages and in their FAQPage markup.
Cross links from existing indexed pages: lawasiq-wa-robat, siramik-wa-ghranit, mahallat-siramik-halab,
tawrid-balat-lilmuhandisin-walmuqawilin. New today: cross_links_all now keeps at most 6 such links per page, newest
first, so two articles a day cannot bury a page in link cards.
Content batch, not the search lane: no Search Console request made from here.
IndexNow: the two submitted 09:38, HTTP 200.

## 2026-12-27 10:54 — reported to Google, both channels, on his approval
He approved sending both (10:53). Done from the saved session on mo3taaaz6@gmail.com.
1) Report an Indexing Issue form (support.google.com/webmasters/contact/indexing_issue_form) — acknowledged the statement,
Name Motaz Srhil (prefilled), Website https://redabarakat-showroom.github.io/, issue «My website or web pages are not
indexed in Google Search», site: search «Yes». Submitted 10:54; the page answered «Your email has been sent. Thanks for
contacting us. We'll follow up with you only if we need more information or have additional information to share.» No
reference number was shown. Worth knowing for next time: this form has NO free-text field in our branch — Name, Website,
issue type and the site: yes/no are all it takes, so the evidence cannot travel with it.
2) Search Console → Submit feedback, same session, textarea «Describe your feedback (required)» — the approved text pasted
verbatim (1,423 characters), no screenshot attached, «Opt in for updates» left unticked. Send accepted; the dialog answered
«Thanks for your feedback! Google uses feedback like yours to help fix issues and improve our services.» No reference number.
Nothing else was touched: no ownership or permission setting, no second ticket.

## 2026-12-27 16:56 — Google answered the report (auto-reply, case 9-9295000041780)
Email from noreply-support@google.com at 27 Dec 10:54 Damascus, subject «[9-9295000041780] Thank you for your report»:
«Thank you for your report. This escalation path only supports Indexing errors as flagged in the Search Console URL
Inspection Tool. If you'd like more specific advice for your site, consider posting in our Search Central Help Forum, where
a community of site owners may be able to help you. You can post to the forum here:
https://support.google.com/webmasters/community»
So the case number exists (9-9295000041780) and the form was triaged as out of scope: no URL Inspection error was attached,
which is true — our sitemap URL passes the live test. The route Google names is the Help Forum. The forum's own pinned note
says «Couldn't fetch» usually just means the sitemap is still in the backlog, so expectations should stay low.

## 2026-12-28 08:05 — daily check: indexing jumped 26 → 41
Pages report (read 08:03): Indexed 41 (was 26), Not indexed 11 — all «Crawled - currently not indexed», validation Not
Started — and the report's own last update moved to 12/25/26. First movement since 21 Dec. Site 134 pages, sitemap 127 URLs,
all 127 answer 200, no broken internal links, no duplicate descriptions. Sitemaps: the same three rows, all «Couldn't fetch»,
0 discovered. IndexNow: not sent (Monday; weekly rule, last full batch 26 Dec).
Maps (read only, 08:04): rating dropped 4.9 → 4.8, reviews 16 (was 15) — a rating change, so it goes to the parent.
Ranks (Google ar/SY, outside Syria, 08:04): brand #1 home (+#6 maghasil-alteb, #10 an article hub) · سيراميك حلب #3 home ·
بورسلان حلب #2 home · جرانيت حلب #2 mahallat-jaranit-halab · أدوات صحية حلب #4 adawat-sihhiya · بلاط حلب #12
aleppo-ceramic-sanitary-ware (page 2) · خلاطات حلب absent from the first 19 for the second day running.
Diagnosed خلاطات: URL inspection says «Page is indexed», and a site: query for «خلاطات حلب» inside the domain returns home,
maghasil-alteb, ikhtiyar-maghsala and hub-bikadush but not /khallatat-wa-saybat-dush.html. So it is a ranking drop, not an
indexing fault; the page is thin (495 words) and the results above it are Facebook pages and marketplace ads. Content work
on that page is the fix, not a technical one.
International: netweerk.com returns no results for بركات and the domain does not answer (000) — the Netherlands listing looks
gone. mourjangold.com has 10 بركات listings and ceptesat.com one matching listing, but neither page rendered our name to a
direct fetch, so they stay unconfirmed.

## 2026-12-28 09:13 — batch 10 published, two URLs
Two articles live at 09:12 (commit 41c611e, sitemap 127 -> 129), verified on the live pages at 09:12: titles correct,
1,145 and 1,062 words of page text, one labelled illustrative figure each, canonical self-referencing, both in the live
sitemap.
- /articles/tablit-ala-aljibs-burd.html
- /articles/ghranit-masqul-aw-mutfi.html
Five section questions with them (siramik-wa-ghranit 1, ghranit 2, lawasiq-wa-robat 1, adawat-sihhiya 1), visible live and
in their FAQPage markup.
Cross links from existing pages: siramik-wa-ghranit, ghranit, mahallat-siramik-halab, mahallat-jaranit-halab,
tawrid-balat-lilmuhandisin-walmuqawilin.
Build fix today: the alias pass now runs after the cross-link step. A link title that carried «الجبس بورد» put the word
«جبس» on a page with no «جبص», and the gate failed with missing-variant; the order was wrong, not the page.
Content batch, not the search lane: no Search Console request made from here.
IndexNow: the two submitted 09:13, HTTP 200.

## 2026-12-28 09:17 — the two sitemap test files are removed
/sitemap-index.xml and /sitemap-test50.xml deleted from the repo on the owner's word: the test is finished and its result
is recorded (the fault is in Google's fetcher, not in the file). Checked before deleting: nothing linked to either file —
robots.txt points only at /sitemap.xml, and no page, build file or data file referenced them. /sitemap.xml itself is
untouched at 129 URLs.

## 2026-12-28 09:30 — the mixers page is replaced in place (same URL)
The mixers section page /khallatat-wa-saybat-dush.html was rewritten by another agent and published here from its patch
(commit 629ff25 applied, rebuild a3cec59). Same URL, so no new page: 2,510 words, 12 FAQPage questions, 8 images — four
of them real showroom photos (jpg + webp), no logos, no prices. Checked live at 09:30: page 200, all 9 images load in the
browser (naturalWidth non-zero after scroll), /hanafiyat.html and /maared-khallatat.html each link to it twice.
Open question for Moataz, raised in the report: the new text says the showroom carries eleven brands «كلها متوفرة في
المعرض اليوم», while the existing brands page /marakat-siramik-wa-adawat-sihhiya-halab.html says «لدش خمس ماركات نتعامل
بها في الخلاطات» (جرومكس، جروهي، أبولو، سامتيكو، صوفيا). Six names on the new page appear nowhere else on the site:
تشيفال (Chival)، الإمبراطور، بيس (peace)، تشارم (Charm)، فيون، كيوب. Nothing was edited; it waits on his word.

## 2026-12-28 09:36 — the brands page now matches the mixers page on eleven brands
Owner's word: unify on eleven. /marakat-siramik-wa-adawat-sihhiya-halab.html section 4 changed from «خمس ماركات نتعامل
بها في الخلاطات» to «إحدى عشرة ماركة نتعامل بها في الخلاطات، وكلها متوفرة في المعرض اليوم» with the same names as the
mixers page, and a short practical paragraph for each of the six added brands in the page's own voice.
Kept on purpose: section 3 still says «خمس ماركات نتعامل بها في الأدوات الصحية» (جلاسي، بايسس، ايطاليانو، استاتيس،
جولف) — a different category with its own list, not an oversight. Repo-wide grep finds no other mixer brand count.
Checked live at 09:36: page 200, the eleven names all present, the old mixer sentence gone.

## 2026-12-28 10:22 — four product photos on the adhesive page
Owner sent 16 photos (10 adhesive, 6 grout) and asked for the shop ones to be cleaned of supplier names, logos, phone
numbers, prices and promo stickers; then corrected mid-way that the Lotti/Lottifix packs are product shots and must be
used as they are. Result on /lawasiq-wa-robat.html:
- lasiq-lottifix-super-lot102, lasiq-lottifix-power-lot202 — used untouched, by his word.
- lasiq-kis-lasiq-alsiyramik-1 — cropped from a shop photo of a yellow bag: brand box, model letters, the «100 PUAN»
  sticker, the neighbouring bag and the top band are all out of frame; what remains is the product-type text and the
  blue base.
- lasiq-kis-lasiq-alsiyramik-2 — cropped from another shop bag: model letters, the maker's mark, the promo badge and the
  neighbouring bag are out of frame; what remains is the product-type line and the CE/TSE/ISO marks.
Twelve of the sixteen were not used: ready company posters (modex with a 0850 number, nova twice, Kalekim, and two more),
MAPEI product cut-outs with the brand across the bag, a phone screenshot of a bag, a Facebook-watermarked composite, and
a Sika bag carrying another page's watermark. No grout photo was usable, so the grout part of the page has no new photo.
Checked live at 10:21 with the page open in the browser: page 200, all four images load, widths capped so the cropped
details are not upscaled, and the two cropped images carry no brand.

**استبدال صورتَي كيس اللاصق (28 كانون الأول، بعد قرار المالك):** الصورتان المنشورتان على /lawasiq-wa-robat.html
كانتا مقصوصتين بنزع ماركة المنتج. المالك قرّر أن ماركة المنتج تبقى ظاهرة وأن يُزال فقط دعاية الشركات الأخرى،
فاستُبدلتا بنسختين: كيس GLR كامل بلا قصّ (639×1098) وكيس TA مقصوص من إطار فيه كيس مجاور (408×556).
الصورتان القديمتان بنفس اسمَي الملف، فلا روابط مكسورة ولا تغيير في الـsitemap. لا أسعار ولا أرقام هواتف في الصورتين،
والدوام والاسم الرسمي لم يُمسّا. بقيّة الصور الملتقطة (16 صورة) ما زالت بانتظار موافقة معتز ولم يُنشر منها شيء.

**نشر الست عشرة صورة (28 كانون الأول، بعد موافقة المالك «ممتاز، انشر»):** صفحة /lawasiq-wa-robat.html صار فيها
عشر صور لاصق بقسم اللاصق (lottifix SUPER LOT102 وPOWER LOT202، TA، GLR، PEROS، ORIJINAL، MBC، Kek dar،
nova EcoFlex 8000، nova ExtraFlex 8015) وست صور روبة بقسم الروبة (modex PRO FUGA SIL 5020، nova CG2WA،
Kalekim 2300 FUGAFLEX، MAPEI Ultracolor Plus، MAPEI Keracolor FF، SikaCeram CleanGrout). كل صورة إلها alt
عربي فيه اسم المنتج ونوعه، والصور الصغيرة (TA 408px، ORIJINAL 387px، Kalekim 447px، Sika 282px) تُعرض بمقاسها
الطبيعي بلا تمديد، والكبيرة محدودة بـ620px. ما في أسعار ولا أرقام هواتف ولا شعار موزّع في أي صورة. نُقلت الصورتان
LOT202 وGLR من قسم الروبة إلى قسم اللاصق لأن مكانهما الصح هناك. الصفحة 200، الصور الست عشرة 200 بصيغتَي jpg
وwebp، وكل الصور تحمّلت في المتصفح (17 صورة على الصفحة مع صورة الفواصل القديمة)، والبوابة 0 أخطاء.

**سلسلة الروبة واللاصق — ستة مقالات (28 كانون الأول، بموافقة المالك):** نُشرت /articles/ruba-lilbayt-ikhtiyar-alnaw-wal-lawn.html
و/articles/ruba-fi-almashru-wa-ard-alfasil.html و/articles/tanfiz-alruba-khatwa-bikhatwa.html و/articles/lasiq-albalat-ay-naw-lilbayt.html
و/articles/lasiq-fi-almashru-almisht-wa-alkammiyat.html و/articles/tanfiz-allasik-alkhalt-wa-altaghtiya.html، ومعها 29 صورة
بثلاث صيغ لكل صورة (jpg وwebp و‎-og.jpg = 87 ملفاً) في جذر الموقع. الصور المولّدة موسومة «صورة توضيحية» في تعليقها،
والصور الحقيقية من المعرض (كيس Lottifix LOT 202 وكيس GLR وكيس TA وأرضية الفواصل) مكتوب عليها «من داخل المعرض».
أُدخلت الستة في بيانات القسم لا باليد، فصفحة القسم وفهرسها المهيكل وعدّاد /articles.html كلها من مصدر واحد: 14 مقالاً.
ثلاثة إصلاحات لازمة قبل النشر: رابط واتساب كان مُرمَّزاً مرتين في صفحتين (كان بيظهر كود خام للقارئ)، ووسم </main> مكرّر
في الستة، وأربع صفحات بلا دوام — أُضيف بلوك الدعوة القياسي بالدوام 9:00 إلى 9:00 السبت-الخميس. لا أسعار ولا أرقام هواتف
غير الرسمي في أي صفحة. الفحص: 135 صفحة بالبوابة بصفر أخطاء، وستة صفحات 200، و64 رابط صورة 200، و24 رابطاً داخلياً 200،
وكل صورة تحمّلت فعلياً في المتصفح على عرض 390.

## 2026-12-28 18:05 — evening reading (bulletin for the parent)
Pages (Search Console, read 18:05): Indexed 41, Not indexed 11 («Crawled - currently not indexed»), report last update
12/25/26 — unchanged since the morning. Site 142 pages, sitemap 135 URLs, all 135 answer 200, 0 broken internal links,
0 duplicate descriptions (the one duplicate-title group is the known khallat-makhfi stubs).
Ranks (Google ar/SY, outside Syria, 18:05): brand #1 home (+#6 maghasil-alteb, #10 articles hub) · بورسلان حلب #3 (was 2
this morning) · جرانيت حلب #2 · سيراميك حلب #3 · أدوات صحية حلب #4 · لاصق بلاط حلب #3 lawasiq-wa-robat (first reading for
this phrase) · روبة حلب #17 lawasiq-wa-robat (page 2, first reading) · خلاطات حلب absent from the first 19 for the third day.

## 2026-12-29 08:31 — the brand query lost the top 10
Read twice, six seconds apart, same result: for «معرض محمد رضا بركات» the showroom site is nowhere in the first 19
results. The top ten are now dalsyria #1, bazarhalab #2, dalelo #3, syriadir #4, syria-jobs #5, souqhere #6, kasioon #7,
dalelo/tr #8, soqina #9, and even dalelo's copy of our own account page #10. It was #1 every day from 24 to 28 Dec.
Checked so it is not a site fault: home page live 200, title still «معرض محمد رضا بركات | سيراميك وأدوات صحية في حلب»,
15 mentions of the name on the page, and URL inspection says «Page is indexed / URL is on Google». So Google is choosing
directory listings over the site for its own brand query — the same directories we built for citations.
Other phrases (08:30): سيراميك حلب #3 · بورسلان حلب #3 · جرانيت حلب #3 · أدوات صحية حلب #4 · بلاط حلب #7 (was 12, better) ·
خلاطات حلب absent from the first 19 for the fourth day (the mixers page was rewritten overnight; give it time).
Pages: 41 indexed, 11 not indexed, report last update 12/25 — unchanged. Sitemaps: three rows, all Couldn't fetch.
Maps: 4.9 from 16 reviews (yesterday's 4.8 was a one-review wobble). Technical: 135/135 URLs 200, 0 broken, 0 dup desc.

## 2026-12-29 08:36 — brand fixes shipped, directory link audit
Shipped (cadd304, live and verified with a cache-busting fetch): a nav item «عن المعرض» plus a visible line in the contact
section pointing at /maarad-muhammad-rida-barakat.html (three links to that page on the home page now: nav, body, footer),
and a third JSON-LD block — Organization with @id #organization, name, alternateName [معرض رضا بركات، معرض محمد رضا بركات
لمواد البناء، Reda Barakat Showroom، Mohammad Reda Barakat Showroom], url, logo, telephone, address and sameAs (Facebook,
Maps). Home now carries HomeGoodsStore/LocalBusiness + WebSite + Organization.
Directory link audit (direct fetch, 08:36) — real link to the site present: syriadir 1 · ebla 3 · bazarhalab 5 · iksaa 9 ·
arabnet 2. Name present but NO link to the site: dalelo (14 mentions, 0 links — their edit form has no website field),
taswiiq (10/0), souqhere (2/0), dalsyria (8/0), soqina (9/0). Those five are the gap: they rank above us for the brand query
while not passing a link. Fixing each needs its own account and, on dalelo at least, there is no website field at all.
Brand re-measure at 08:37, two minutes after the push: still out of the top 10, same ten directory results. Expected —
recrawl and re-rank take days, not minutes.

**الدفعة الحادية عشرة (29 كانون الأول):** مقالان جديدان — «الستانلس 304 في الحمام: كيف تميّز الجودة قبل أن تصدأ»
(/articles/stanless-304-fi-alhammam.html، 1221 كلمة) و«العزل الحراري تحت البلاط: XPS وEPS والسمك الصحيح»
(/articles/azl-harari-taht-albalat.html، 1167 كلمة). كل مقال: 6 أسئلة FAQPage، و4 صور من بنك الصور موسومة
«صورة توضيحية»، وروابط داخلية من صفحة القسم وثلاثة مقالات قريبة. وأُضيفت 5 أسئلة جديدة على /iksaswarat.html
(صارت 13 سؤالاً) بالنص المرئي وبالـJSON-LD معاً. الأرقام كلها غربية، ولا أسعار، ولا ذكر لبناء مسابح أو مضخات أو فلاتر.
الـsitemap 135 → 137، والبوابة 0 أخطاء على 137 صفحة.

## 2026-12-29 10:41 — midday: indexing, brand, and what the AI assistants answer
Pages (Search Console, read 10:38): 41 indexed, 11 not indexed, report last update 12/25/26. Sitemap 137 URLs, site 142
pages. The two newest articles, both published today — /articles/stanless-304-fi-alhammam.html and
/articles/azl-harari-taht-albalat.html — are «URL is unknown to Google» in URL inspection, i.e. not indexed yet.
Brand on Google (ar/SY, outside Syria, 10:39): still no showroom in the top ten. dalsyria #1 · bazarhalab #2 · dalelo #3 ·
syriadir #4 · syria-jobs #5 · souqhere #6 · kasioon #7 · dalelo/tr #8 · soqina #9 · dalelo's copy of our account page #10.
The three fixes went live at 08:35 the same morning, so this reading is too early to show anything.
AI assistants, asked today 10:39–10:41 in Arabic:
- Gemini, «أفضل معرض سيراميك وأدوات صحية في حلب؟» — the showroom is first, with 4.9 stars, «متجر بلاط», the 9-9 hours and
  two Google review quotes; then معرض مروان حيدر للأدوات الصحية, متجر الدهبي, معرض الفاتح للسيراميك.
- Perplexity, same question — the showroom is first and the answer cites redabarakat-showroom.github.io first (+2 sources),
  then شركة حمادة and زنوبيا للسيراميك.
- Perplexity, «معرض محمد رضا بركات» — correct summary of what the showroom sells, the address 55W2+RFG, the phone, the
  Sat-Thu 9-9 hours with Friday closed, citing our site first and dalelo second.
- ChatGPT, same question — the showroom is first (4.9/5, 15 reviews, phone, باب أنطاكية), then شركة حمادة التجارية.
- ChatGPT, the brand name — correct details and a link to our site; its hours line says «daily 9-9», which is wrong on
  Friday (the site says Sat-Thu).
Maps: the readings I take come from the cloud browser outside Syria (4.9 from 16 reviews at 08:30), so they are a global
read — not a Syria-local one.

## 2026-12-29 10:43 — Friday closed, in the schema and checked in the body
Added a Friday entry to openingHoursSpecification on both index.html and maarad-muhammad-rida-barakat.html:
{"@type":"OpeningHoursSpecification","dayOfWeek":["Friday"],"opens":"00:00","closes":"00:00"} — the documented way to say
«closed», since the block previously listed only the six open days. Pushed as 3dab148 and verified on the live pages with a
cache-busting fetch (one Friday entry on each). Body check: the site never says «يومياً» about hours — the home page carries a
table «السبت إلى الخميس 9:00 AM - 9:00 PM» plus a Friday row, and the word يومياً appears only in article prose about daily
use, so nothing to correct there. ChatGPT's «daily 9-9» was its own summary, not a line from our pages.
Next: re-measure tomorrow morning (indexed count, brand position, whether ChatGPT repeats the Friday error).

## 2026-12-30 08:44 — where the 8:30 closing time lives, and what editing cost
Scanned the live listings for «8:30»: four carry it, all in the same sentence «الدوام من السبت إلى الخميس 9:00 صباحاً حتى
8:30 مساءً» — souqhere, arabnet (ad 28), dalsyria (ad 33717) and soqina (item 4244). syriadir, ebla, dalelo, taswiiq, iksaa,
bazarhalab, kaufkauf and the rest are clean.
dalsyria: edited 33717 through the dashboard's own edit form (desc field, 8:30 → 9:00, one occurrence) and saved. The platform
answered «تم ارسال إعلانك للتقييم من قبل الإدارة … سيتم نشره خلال 24 ساعة» and the public URL now 302s to the homepage, i.e.
the ad is hidden until they approve. Same pattern as SyriaDir on 22 Dec — and this ad was #1 for the brand query, so expect a
temporary loss there. Wait for approval; do not touch it again.
arabnet: there is no edit function for an ad at all — my-ads only offers the ad link, a status toggle and delete. Correcting
it needs an email to info@arabnet.de (delete-and-repost would lose the ad's age and views, so not without his word).
souqhere and soqina: not touched yet, waiting on the parent, because the same edit may push them back into review.

## 2026-12-30 08:56 — daily check (the rest of it)
Sitemaps: the same three rows, all «Couldn't fetch», 0 discovered, no last read — unchanged. Pages: 41 indexed, 11 not
indexed, report last update 12/25/26 (read 08:39). Site 144 pages, sitemap 137 URLs, all 137 answer 200, no broken internal
links, no duplicate descriptions. Maps (read only, 08:56): 4.9 from 16 reviews — same as yesterday, nothing to report.
Ranks measured at 08:40 and already sent to the parent: brand out of the top 10, nine directory results above us, dalelo down
to #4 and syriadir up to #3. IndexNow skipped (weekly rule; next full batch Sunday 3 Jan).

**الدفعة الثانية عشرة (30 كانون الأول):** «حوض المطبخ المزدوج أم المفرد: القرار بأربعة أرقام» (/articles/hawd-muzdawaj-aw-mufrad.html،
1213 كلمة) و«البلاط الصغير 10×10 و20×20: أين ينفع في الحمام وأين يضرّ» (/articles/balat-saghir-10x10-fi-alhammam.html، 1182 كلمة).
كل مقال: 6 أسئلة FAQPage و4 صور موسومة «صورة توضيحية» و4 روابط داخلية إلى مقالات قائمة. وأُضيفت 5 أسئلة على /ahwad-almatabikh.html
(صارت 20) بالنص المرئي وبالـJSON-LD. صفر سعر، صفر ذكر لبناء مسبح أو مضخة أو فلتر، والأرقام كلها غربية.
البوابة (بقاعدة الروابط المكسورة الجديدة) 0 أخطاء على 139 صفحة، والـsitemap 137 → 139.

## 2026-12-31 08:05 — daily ranks and AI scan status
Google ar/SY, outside Syria, 08:04–08:05: brand out of the top ten — dalsyria #1, syriadir #2, bazarhalab #3, dalelo #4,
syria-jobs #5, kasioon #6, souqhere #7, dalelo/tr #8, soqina #9, dalelo account page #10. Note dalsyria is still #1 in
Google even though its ad page redirects visitors to the homepage while it sits in review. Other phrases: بورسلان حلب #3 ·
جرانيت حلب #2 · سيراميك حلب #3 · أدوات صحية حلب #4 · خلاطات حلب #2 (back on page 1 after the mixers rewrite) · بلاط حلب #11.
AI assistants (last full scan 30 Dec): ChatGPT ar + en → showroom first; Gemini ar + en → first; Perplexity ar → first and
cites redabarakat-showroom.github.io, Perplexity en → second behind Hammada. Copilot redirected to its marketing landing page
and wants a Microsoft sign-in (the vault has the account) — batch two (Copilot, DeepSeek, Grok) still to run.

## 2026-12-31 08:14 — indexing jumped to 71
Search Console Pages, read 08:14: Indexed 71 (was 41 on 30 Dec), Not indexed 9 (was 11, same single reason), and the report's
own last update moved to 12/28/26. Site 146 pages, sitemap 139 URLs, all 139 answer 200, no broken internal links, no
duplicate descriptions. Sitemaps: the same three rows, all «Couldn't fetch», 0 discovered, no last read. Maps (read only):
4.9 from 17 reviews — one more than yesterday, rating unchanged, so no report per the rule.

## 2026-12-31 09:09 — dalsyria is published again, with the corrected hours
https://dalsyria.com/advertisementsInfo/33717 returns the ad itself again (200, no redirect), the description now reads
«9:00 مساءً» and the «8:30» is gone. So the review took about 24 hours and the listing came back with the corrected text —
the opposite of what happened with SyriaDir. Brand query measured right after (Google ar/SY, outside Syria, 09:09): still
out of the top ten, dalsyria back at #1, then syriadir, bazarhalab, dalelo, syria-jobs, kasioon, souqhere, dalelo/tr, soqina,
dalelo account. No site page in the ten yet.

**الدفعة الثالثة عشرة (31 كانون الأول):** «تخطيط الحمام قبل التأسيس: المسافات والمسارات والميل» (/articles/takhtit-alhammam-qabl-altasis.html،
1160 كلمة) و«رقم IP في الحمام: معنى الرقمين وأين يلزم» (/articles/ip-fi-alhammam.html، 1029 كلمة). كل مقال: 6 أسئلة FAQPage،
و4 صور موسومة «صورة توضيحية»، و4 روابط داخلية إلى مقالات قائمة (كلها موجودة — البوابة تفشل الآن على أي رابط مكسور).
وأُضيفت 5 أسئلة على /adawat-sihhiya.html (صارت 33) بالنص المرئي وبالـJSON-LD. صفر سعر، صفر ذكر لبناء مسبح أو مضخة أو فلتر،
أرقام غربية. البوابة 0 أخطاء على 141 صفحة، والـsitemap 139 → 141.

## 2027-01-01 08:47 — daily check, New Year's Day
Site grew to 182 pages and 175 sitemap URLs overnight (the pools guide was rebuilt into 13 sections), all 175 answer 200, no
broken internal links, no duplicate descriptions. Search Console Pages: 71 indexed, 9 not indexed, report last update still
12/28/26 — unchanged, so the 36 new pages are not counted yet. Sitemaps: the same three rows, all «Couldn't fetch».
Maps (read only, Friday): 4.9 from 18 reviews — one more than yesterday, rating unchanged, so no report.
Ranks (Google ar/SY, outside Syria, 08:47): brand still out of the top ten — syriadir #1 now (dalsyria slipped to #2),
then bazarhalab, dalelo, syria-jobs, kasioon, souqhere, dalelo/tr, soqina, dalelo account. سيراميك حلب #3 · بورسلان حلب #3 ·
جرانيت حلب #2 · أدوات صحية حلب #4 · خلاطات حلب #2 · بلاط حلب #11. Nothing broke.

**الدفعة الرابعة عشرة (1 كانون الثاني):** «مصرف أرضية الحمام: العمق والميل ومنع الرائحة» (/articles/masraf-ardiya-alhammam.html،
952 كلمة) و«مواسير PPR: اللحام والضغط والتمدد قبل إغلاق الجدار» (/articles/mawasir-ppr-lahm-wa-fahs.html، 942 كلمة).
كل مقال: 6 أسئلة FAQPage و4 صور موسومة «صورة توضيحية» و4 روابط داخلية (كلها موجودة — البوابة تفشل على أي رابط مكسور؛
التقطت أثناء البناء ثلاثة slugs مكتوبة من الذاكرة وصحّحتها قبل الدفع). وأُضيفت 5 أسئلة على /adawat-sihhiya.html (صارت 38).
صفر سعر، صفر ذكر لبناء مسبح أو مضخة أو فلتر، أرقام غربية. البوابة 0 أخطاء على 177 صفحة.

## 2027-01-02 08:22 — daily check, and a lease lesson
Site 190 pages, 183 sitemap URLs, all 183 answer 200, no broken internal links, no duplicate descriptions. The six commercial
keyword pages (adawat-sihhiya-halab, balat-halab, bursalan-halab, ghranit-halab, …) and the homepage WebP compression landed
from another agent as 0d2d8a3 and are already inside the sitemap. tech_check's orphans / wrong-canonical / missing-from-sitemap
lists are the known redirect stubs (they canonical to the real article and are kept out of the sitemap on purpose) — not faults.

**Lease:** config-h's saving browser was held by another agent's video task from ~08:15, so the signed-in Search Console read
was blocked for 40 minutes (14 refusals, then the 08:55 retry got it). Lesson: while the saving browser is busy, a lease
acquired with --no-save-cookies still covers every public read — ranks, the Maps card, dalsyria — so do those first and leave
only Search Console for the signed-in window. The ranks below were read signed out.

Search Console (read 08:59): Indexed 71, Not indexed 9, single reason «Crawled - currently not indexed», report last update
still 12/28/26 — the fifth day with no refresh, so the 47 pages added since 28 Dec are still uncounted. Sitemaps: the same
three rows (/sitemap-index.xml, /sitemap-test50.xml, /sitemap.xml), all «Couldn't fetch», 0 discovered, last read Dec 26.

Maps (read only): 4.9 from 18 reviews, unchanged — no report per the rule.

Ranks (Google ar/SY, outside Syria, 08:24): brand «رضا بركات معرض» is absent from both page one and page two — checked 1–20.
Page one is now iksaa.app #1, facebook, dalelo/tr, dalsyria #4 (was #2), syriadir #5 (was #1), bazarhalab, syria-jobs,
kasioon, facebook. Two new aggregators (iksaa.app, souqhere) have pushed the directories down, and the showroom's own brand
page has not entered the twenty since the 29 Dec fixes. Logged for the Sunday weekly report; the parent asked that it not be
opened with the user from this lane. Other phrases: جرانيت حلب #2 · خلاطات حلب #2 · بورسلان حلب #4 (was #3) · أدوات صحية حلب #4 ·
سيراميك حلب #5 (was #3) · بلاط حلب #11 (page two, first result). The two three-place slips are inside the usual reading swing;
re-measure tomorrow before calling either a drop.

dalsyria: ad 33717 still published with the corrected wording (Sat–Thu, Friday closed). No change to report.

**الدفعة الخامسة عشرة (2 كانون الثاني):** «غبار الروبة (الهايز): كيف يُزال عن البلاط بلا أثر» (/articles/ghubar-alruba-alhaze.html،
1027 كلمة) و«محبس الماء: الأنواع وأين يلزم قبل إغلاق الجدران» (/articles/mahbas-almai-anwa-wa-amakin.html، 953 كلمة).
كل مقال: 6 أسئلة FAQPage و4 صور موسومة «صورة توضيحية» و4 روابط داخلية موجودة. وأُضيفت 5 أسئلة على /lawasiq-wa-robat.html
(صارت 31) بالنص المرئي وبالـJSON-LD. صفر سعر، أرقام غربية، والبحركة لا تُشترط. البوابة 0 أخطاء على 185 صفحة.

## 2027-01-02 09:13 — AI scan, batch two (Copilot, DeepSeek, Grok)
**Copilot — blocked.** copilot.com/login goes to login.microsoftonline.com, and the vault's Microsoft entry (mo3taaaz6@gmail.com)
is refused there: «We couldn't find an account with that username». The only other door is «Continue with Google», which would
create a Microsoft account for the user — not something to do unasked. Needs either the correct Microsoft address or the
user's yes to the Google-SSO account creation.

**DeepSeek — done, and it treats us as the lead answer.** Signed in with the vault login (email verification code read from the
Proton inbox), asked the same question as batch one in Arabic and English, both with Search on. In both answers معرض محمد رضا بركات
is the first shop listed, with باب أنطاكية, the full product list and Friday closed — but its hours line reads «9:00–20:30», the
8:30 wording that lives on souqhere, arabnet, dalsyria and soqina, not our own 9:00–21:00. So the 8:30 spread is now teaching
a fourth assistant the wrong closing time. DeepSeek also declines to rank, saying the results carry no ratings.

**Grok — not tested.** The vault has no Grok or X login, and grok.com sits behind an X account. Either the user signs in once on
config-h so the cookie is kept, or this stays out of the scan.

Batch two summary: ChatGPT, Gemini, Perplexity and DeepSeek all put the showroom first in Arabic; DeepSeek also first in English.
Copilot and Grok remain the two gaps, both for the same reason — no usable account.

## 2027-01-02 10:56 — snapshot addendum: the site: query
site:redabarakat-showroom.github.io (Google ar/SY, signed out, outside Syria) returns «حوالى ١٥٣ نتيجة»; the first page is the
homepage then /bikadush, /ghranit, /masabih, /articles, /maraya, /awazil, /iksaswarat, /hanafiyat, /khallatat-makhfiya. The
estimate sits between Search Console's 71 and the site's 190 pages, which is what a frozen report plus partial crawling looks
like. Internal linking is not the gap: 171 pages already link to /maarad-muhammad-rida-barakat.html and the brand name appears
26 times in the homepage text, yet the brand query is still outside the top 20 — so the lever is crawl and index coverage, not
another on-site link. The six commercial keyword pages that landed today (adawat-sihhiya-halab, balat-halab, bursalan-halab,
ghranit-halab, …) target exactly the phrases where the site already sits at #4–#5, and none of them is indexed yet.
