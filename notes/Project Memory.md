Last updated: 2026-12-03

## প্রজেক্ট
- সাইট: pixelnooks.com — ইউজারের hosting/security সাপোর্ট বিজনেসের সাইট (WordPress)
- কাজ: পুরনো v3.5 থিমের ব্যাকএন্ড (Dashboard পেজ, DB-তে রাখা কন্টেন্ট, সব URL) অক্ষত রেখে, সম্পূর্ণ নতুন ("vibe-coded"/AI-looking না) ফ্রন্টএন্ড ডিজাইনসহ "Pixel Nooks" নামে নতুন থিম বানানো হচ্ছে
- বর্তমান ভার্সন: **4.9.3**
- লাইভ সাইট (pixelnooks.com) কখনো সরাসরি টাচ করা হয় না — শুধু prototype আর test.pixelnooks.com-এ কাজ হয়
- GitHub (private): https://github.com/CodeX71G/Pixel-Nooks.git

## ফোল্ডার ম্যাপ (/home/claude/v4 — Claude-এর সেশন ওয়ার্কিং ফোল্ডার)
- `build_v4.py` — মূল থিম জেনারেটর স্ক্রিপ্ট (পুরো `pixelnooks/` থিম ফোল্ডার এটা থেকেই তৈরি হয়)
- `core.php` — পুরনো v3.5 ব্যাকএন্ড (হুবহু কপি হয়ে `inc/core.php`-তে যায়; Dashboard মেনু, settings পেজ, admin_post হ্যান্ডলার সব এখানে)
- `security.php` — নতুন লগইন-সিকিউরিটি ফিচার (হুবহু কপি হয়ে `inc/security.php`-তে যায়)
- `qrcodegen.js` — qrcodegen লাইব্রেরি (Project Nayuki, MIT), GitHub সোর্স (TypeScript) থেকে নিজে কম্পাইল করা, `assets/js/qrcodegen.js`-এ কপি হয়
- `pn-2fa-qr.js` — ছোট wrapper, qrcodegen দিয়ে otpauth URI থেকে QR SVG বানিয়ে প্রোফাইল পেজে বসায়, `assets/js/pn-2fa-qr.js`-এ কপি হয়
- `cron-fallback.php` — শিডিউল-পোস্ট সেফটি নেট (হুবহু কপি হয়ে `inc/cron-fallback.php`-তে যায়)
- `build_v4.0.bak`, `build_v4.3.bak`, `build_v4.4.bak`, `build_v4.8.bak`, `build_v4.9.2.bak` — আগের ভার্সনের ব্যাকআপ, রেফারেন্স/রিভার্টের জন্য
- `pixelnooks/` — জেনারেট হওয়া থিম (build_v4.py চালালে এখানেই আউটপুট হয়; এটা .gitignore-এ আছে, রিপোতে যায় না কারণ এটা সোর্স না, আউটপুট)
  - `functions.php` → `inc/core.php` + `inc/front.php` + `inc/security.php` require করে
  - `inc/front.php` — নতুন ডিজাইনের সব ফাংশন/হেল্পার (এই ফাইল build_v4.py-ই জেনারেট করে)
  - `templates/` — about.php, blog.php, contact.php, pricing.php, service.php, services.php
  - `assets/`, `js/`, `parts/` — CSS, JS, পার্শিয়াল টেমপ্লেট
- ডিপ্লয় টেস্ট: লোকাল SQLite WordPress `/home/claude/wp/site` (PHP বিল্ট-ইন সার্ভার `localhost:8800`)-এ থিম কপি করে Playwright/curl দিয়ে টেস্ট করা হয়
- Prototype artifact (ভিজুয়াল রিভিউর জন্য static HTML): slug `d8652f96-967d-419f-9dad-187935e51edf`, URL: https://claude.ai/artifact/TiqpYDLYcWCjiY1MW6Bmxz — export পাইপলাইন: `export.py` → `trim.py` → `teamopts.py`, তারপর publish

## ডিজাইন সিস্টেম — badge/staff-card কিট (class `.bx`)
- টিম কার্ড/ব্লগ কার্ডে প্রথম ব্যবহৃত স্টাইল, পরে Services পেজ, process steps, finder result card, Pricing-এর "Pay only for what you need" সেকশনেও প্রয়োগ করা হয়েছে
- টপ কালার স্ট্রাইপ (`--ac` CSS ভ্যারিয়েবল, `nth-child` দিয়ে সাইকেল করে), hover-এ `swing` অ্যানিমেশন, নিচে action strip (arrow আইকন, hover-এ ভরে যায়)
- **Pricing plan cards (`.pc`) এবং About-এর "How we look after you" (`.vcard`) কার্ড ইউজারের অনুরোধে পুরনো (4.9.2-এর আগের) প্লেইন স্টাইলেই রাখা হয়েছে — এগুলো আর badge স্টাইলে বদলানো হয়নি**
- হোম পেজের hero quick cards (3টা) — কয়েকবার সাইজ/স্টাইল নিয়ে আলোচনার পর এখন **4.8.2-এর সাথে বাইট-ফর-বাইট একই** (কোনো পরিবর্তন নেই)

## Login Security ফিচার (inc/security.php) — ৪টা অংশ
1. ডিফল্ট `/wp-login.php`, `/wp-admin` ব্লক (404) — গোপন slug দিয়ে যেতে হয়, ডিফল্ট `pn-secure-access` (Dashboard → Pixel Nooks → Login Security পেজে বদলানো যায়, ওখানেই বর্তমান ঠিকানা দেখা যায়)
2. ৫ বার ভুল পাসওয়ার্ডে সেই IP ৩০ মিনিট ব্লক (সংখ্যা দুটোই Login Security পেজ থেকে বদলানো যায়)
3. IP হোয়াইটলিস্ট (Login Security পেজে বক্সে লিখে, বা "Add it" বাটনে নিজের IP এক ক্লিকে)
4. 2FA — পুরোপুরি থিমের নিজের কোডে বানানো TOTP (সার্ভার সাইড — কোনো বাইরের সার্ভিস/লাইব্রেরি লাগে না, Google Authenticator/Authy দিয়ে কাজ করে), প্রতি ইউজার নিজের Profile পেজ থেকে নিজে চালু করে (self-service, opt-in — কেউ না চালালে তার লগইনে কোনো প্রভাব নেই)
   - QR কোড স্ক্যান অপশন আছে (২০২৬-১২-০৩-এ যোগ করা) — ব্রাউজারে qrcodegen দিয়ে বানানো, কোনো বাইরের সার্ভিসে কিছু পাঠায় না; manual key এন্ট্রিও আগের মতো আছে
- **Kill-switch (জরুরি অবস্থায় বের হওয়ার পথ):** `wp-config.php`-তে `define('PN_SECURITY_OFF', true);` বসালে পুরো ফিচার সাথে সাথে বন্ধ হয়ে যায় (ফাইল-ম্যানেজার লেভেলের রিকভারি, WordPress-এ লগইন করতে না পারলেও কাজ করে)

## পুরনো v3.5 সাইটের কনফার্মড ইস্যু (আগের ডায়াগনসিস, এখনো লাইভে ফিক্স করা হয়নি — ইউজারকে নিজে করতে হবে)
- [bug] WP General Settings-এ timezone_string খালি, gmt_offset='0' → সাইট নিজেকে UTC মনে করে, Asia/Dhaka (UTC+6) না
- [bug] wp-config.php-তে DISABLE_WP_CRON/ALTERNATE_WP_CRON সেট নেই, কোনো রিয়েল সার্ভার cron-ও নেই → শিডিউল পোস্ট মাঝে মাঝে পাবলিশ হয় না, কারণ পুরোপুরি ভিজিটর-নির্ভর pseudo wp-cron-এর উপর চলে
- ফিক্স (ইউজারকে নিজের সার্ভারে করতে হবে): timezone Asia/Dhaka-তে বদলানো + wp-config.php-তে DISABLE_WP_CRON সেট + cPanel-এ রিয়েল cron job বসানো — **এটা এখনো করা হয়নি, লাইভ সার্ভারে ইউজারকেই করতে হবে, Claude-এর পক্ষে করা সম্ভব না (লাইভ অ্যাক্সেস নেই)**
- **থিমে self-healing সেফটি নেট যোগ করা হয়েছে (২০২৬-১২-০৩)** — `inc/cron-fallback.php`: সাধারণ পেজ ভিজিটে সরাসরি (wp-cron-এর loopback HTTP রিকোয়েস্ট ছাড়াই) চেক করে কোনো পোস্ট শিডিউল টাইম পেরিয়ে এখনো "future" থাকলে সাথে সাথে পাবলিশ করে দেয় — এটা অনেক শেয়ার্ড হোস্টিং-এ loopback ব্লক থাকার সমস্যা এড়িয়ে যায়। রেট-লিমিটেড (৫ মিনিটে একবার চেক)। আলাদা kill-switch: `PN_CRON_FALLBACK_OFF`। লোকালি DISABLE_WP_CRON অন করে টেস্ট করা হয়েছে — overdue পোস্ট পাবলিশ হয়, future পোস্ট অক্ষত থাকে, kill-switch কাজ করে।
- [bug, পুরনো v3.5 থিমে — v4-তে resolved] ডেস্কটপে ডুপ্লিকেট "Menu" টেক্সট — কারণ ছিল: `header.php`-এ mobile-drawer-only `.nav-drawer-header` (লেবেল "Menu") একই `<ul class="nav-links">`-এর ভেতরে বসানো, যেটা ডেস্কটপেও রেন্ডার হত; নতুন v4 থিমের `header.php` সম্পূর্ণ নতুনভাবে লেখা (শুধু একটা `pn_menu()` কল), এই স্ট্রাকচার নেই — কোড চেক করে কনফার্ম করা হয়েছে (২০২৬-১২-০৩)

## স্ট্যান্ডিং রুল (এই প্রজেক্টে)
- নতুন কোনো সমস্যা/পরিবর্তনে আগে আলোচনা, "Start" বলার আগে কোনো টুল-কাজ না
- লাইভ সাইট কখনো টাচ না — prototype আর test.pixelnooks.com-এ কাজ
- প্রিভিউ ভিডিও শুধু চাইলে বানানো (টোকেন খরচ)
- "vibe-coded"/AI-looking UI না; হোম সেকশন অন্য পেজে কপি না; খালি জায়গা অপছন্দ
- প্রতিটা কাজের পর নিজে থেকেই এই দুটো নোট ফাইল (Project Memory.md, Chat History.md) আপডেট — জিজ্ঞেস না করেই
- প্রতি টেস্ট করা ধাপের পর local git commit; push শুধু ইউজার বললে
