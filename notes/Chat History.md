Last updated: 2026-12-03

## ২০২৬-১১-৩০
- টাস্ক: pixelnooks.com-এ মাঝে মাঝে শিডিউল পোস্ট পাবলিশ না হওয়ার কারণ বের করা + ডিজাইন রিভিউ
- কাজ করা হয়েছে: লাইভ সার্ভারে সরাসরি অ্যাক্সেস ছিল না, তাই ২০২৬-০৭-১৭ এর wpvivid ব্যাকআপ (db + wp-config.php + theme) এবং লোকাল importer স্ক্রিপ্টগুলো বিশ্লেষণ করা হয়েছে
- পাওয়া গেছে: (১) timezone/gmt_offset ভুল সেট (UTC, Dhaka না), (২) কোনো রিয়েল সার্ভার cron নেই, পুরোপুরি wp-cron pseudo-cron এর উপর নির্ভরশীল, (৩) একটা অব্যবহৃত লোকাল importer স্ক্রিপ্টে GMT বাগ আছে, (৪) ডেস্কটপ ডুপ্লিকেট "Menu" বাগের রুট কারণ কোডে চিহ্নিত হয়েছে
- শুধু বিশ্লেষণ, কোনো কোড পরিবর্তন হয়নি

## ২০২৬-১২-০১ থেকে ২০২৬-১২-০২ (v4 রিডিজাইন সেশন)
- ইনসিডেন্ট-রিপোর্ট কার্ড চ্যাট কার্ডের সমান উচ্চতায় আনা (খালি জায়গা বাদ, দরকারে রিপোর্ট ছোট করে)
- ব্লগ পোস্ট কার্ড (হোম, ব্লগ পেজ, related posts) টিম/badge স্টাইলে বদলানো
- হোম হিরোর ৩টা quick card নিয়ে কয়েক রাউন্ড সাইজ/স্টাইল ইটারেশন — শেষে ইউজার "4.8.2 ar moto koro" বলায় `build_v4.8.bak` থেকে কোড হুবহু বসিয়ে **বাইট-ফর-বাইট 4.8.2-এর সমান** করা হয়েছে (diff দিয়ে কনফার্ম)
- Services, process steps, finder result card, Pricing-এর "Pay only for what you need" সেকশন → badge (`.bx`) স্টাইলে বদলানো
- Pricing plan cards (`.pc`) এবং About-এর "How we look after you" (`.vcard`) → প্রথমে badge স্টাইলে বদলানো হয়েছিল, পরে ইউজার "pricing card r about card ager moto koro" বলায় **হুবহু আগের (4.9.2) চেহারায় ফেরত** (diff দিয়ে কনফার্ম)
- শিডিউল পোস্ট ফিক্স করার ৩-ধাপের ম্যানুয়াল গাইড দেওয়া হয়েছে (timezone + DISABLE_WP_CRON + cPanel cron) — ইউজারকে নিজের সার্ভারে করতে হবে
- **inc/security.php (নতুন ফিচার)** — ইউজারের অনুরোধে ৪টা সিকিউরিটি ফাংশন যোগ:
  - wp-login.php/wp-admin ডিফল্ট ঠিকানা ব্লক, গোপন slug (ডিফল্ট `pn-secure-access`)
  - ৫ বার ভুল পাসওয়ার্ডে IP লকআউট (৩০ মিনিট, দুটোই কনফিগারযোগ্য) + whitelist
  - from-scratch TOTP 2FA, self-service প্রোফাইল পেজ থেকে প্রতি ইউজার নিজে চালু করে
  - PN_SECURITY_OFF kill-switch (wp-config.php)
  - বাগ পাওয়া-ফিক্স করা হয়েছে: `wp_login_failed` হুকে username প্যারামিটার IP-কে ওভাররাইট করছিল (accepted_args=0 দিয়ে ফিক্স)
  - লোকাল SQLite WordPress-এ curl দিয়ে পুরো ফ্লো টেস্ট করা হয়েছে (404, লকআউট, 2FA রাউন্ড-ট্রিপ, kill-switch) — সব পাস
  - "Pixel Nooks 4.9.3 theme.zip" পাঠানো হয়েছে, test.pixelnooks.com-এ আগে টেস্ট করতে বলা হয়েছে
- ইউজার জানিয়েছে 2FA-তে QR কোড অপশন নেই (ঠিক — শুধু manual key আছে, এখনো যোগ করা হয়নি, ইউজারের সিদ্ধান্তের অপেক্ষায়)
- local git repo-তে প্রথম commit করা হয়েছে (`.gitignore` দিয়ে screenshots/zip/generated pixelnooks/ ফোল্ডার বাদ রেখে) এবং GitHub-এ push (https://github.com/CodeX71G/Pixel-Nooks.git)

## ২০২৬-১২-০৩
- "pending kaj koro" বলায় pending লিস্টের যেগুলো Claude-এর কাজ ছিল তা করা হয়েছে:
  - **2FA QR কোড যোগ করা হয়েছে (done)** — setup পেজে এখন QR স্ক্যান অপশন আছে (manual key-ও আগের মতো আছে)। qrcodegen লাইব্রেরি (Project Nayuki, MIT লাইসেন্স) নিজে কম্পাইল করে `assets/js/qrcodegen.js` + ছোট wrapper `assets/js/pn-2fa-qr.js`-এ বসানো হয়েছে — সম্পূর্ণ ব্রাউজারে চলে, কোনো বাইরের সার্ভিসে কিছু পাঠায় না। পুরো ফ্লো টেস্ট করা হয়েছে: QR ডিকোড করে exact otpauth URI মিলেছে, এবং স্ক্যান করা secret থেকে standard authenticator (pyotp দিয়ে সিমুলেট) কোড দিয়ে 2FA enable + লগইন দুটোই কাজ করেছে।
  - **ডেস্কটপ ডুপ্লিকেট "Menu" বাগ চেক করা হয়েছে (resolved)** — নতুন v4 থিমের `header.php` পুরনো থিমের সেই স্ট্রাকচারের সাথে মিল নেই (শুধু একটা `pn_menu()` কল, কোনো ডুপ্লিকেট `.nav-drawer-header` নেই) — এই বাগ v4-তে নেই।
- local git commit + rebuild + "Pixel Nooks 4.9.3 theme.zip" (আপডেটেড) পাঠানো হয়েছে

- "pending 2 ta kaj koro" বলায়:
  - **থিমে self-healing শিডিউল-পোস্ট সেফটি নেট যোগ করা হয়েছে (done)** — নতুন `inc/cron-fallback.php`। সাধারণ পেজ ভিজিটে সরাসরি (wp-cron-এর loopback HTTP রিকোয়েস্ট ছাড়াই) চেক করে কোনো পোস্ট শিডিউল টাইম পেরিয়ে এখনো "future" থাকলে সাথে সাথে পাবলিশ করে দেয় — শেয়ার্ড হোস্টিং-এ loopback ব্লক থাকলেও কাজ করবে। রেট-লিমিটেড (৫ মিনিটে একবার চেক)। আলাদা kill-switch `PN_CRON_FALLBACK_OFF`। লোকালি DISABLE_WP_CRON চালু রেখে টেস্ট করা হয়েছে: overdue পোস্ট পাবলিশ হয়েছে, genuinely future পোস্ট অক্ষত থেকেছে, kill-switch অন/অফ দুটোই কাজ করেছে।
  - **cron ফিক্স (timezone + DISABLE_WP_CRON + cPanel cron job) করা হয়নি** — এটা লাইভ সার্ভারের wp-config.php আর cPanel-এ করতে হয়, যেখানে Claude-এর অ্যাক্সেস নেই। এটা ইউজারকে নিজেই করতে হবে (আগের গাইড অনুযায়ী)।
- local git commit + rebuild + "Pixel Nooks 4.9.3 theme.zip" (আরো আপডেটেড) পাঠানো হয়েছে

## Pending
- cron ফিক্স করা (timezone + DISABLE_WP_CRON + cPanel cron job) — **লাইভ সার্ভারে ইউজারকে নিজে করতে হবে**, Claude-এর অ্যাক্সেস নেই, তাই Claude এটা করতে পারবে না
- ইউজারের test.pixelnooks.com টেস্ট ফিডব্যাক এখনো আসেনি (security feature + 2FA QR + cron fallback নিয়ে)
- GitHub push বাকি (এই সেশনের সব নতুন কমিট push করা হয়নি এখনো — ইউজার বললে পরের push-এ যাবে)
