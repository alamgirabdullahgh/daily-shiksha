# ডেইলি শিক্ষা (Daily Shiksha)

কুরআন পৃষ্ঠা-ভিত্তিক (১৫ লাইনের মাদানি মুসহাফ, ৬০৪ পৃষ্ঠা): প্রতিটি আয়াতে শব্দে শব্দে আরবি · বাংলা · ইংরেজি অর্থ, পুরো আয়াতের বাংলা ও ইংরেজি অনুবাদ, এবং শব্দ-ভিত্তিক ব্যাকরণ ও শব্দ-সম্পর্ক।

- `data/pages/001.json … 604.json` — প্রতিটি পৃষ্ঠার ১৫ লাইন + সেই পৃষ্ঠার আয়াত। যে আয়াত দুই পৃষ্ঠায় ভাগ হয়েছে, সেটা দুই পৃষ্ঠাতেই আসে, `part` = start/mid/end।
- `index.html` — ভিউয়ার (`python3 -m http.server` দিয়ে খুলুন)।
- `tools/build.py` — প্রথম ধাপের ডেটা (শব্দার্থ, অনুবাদ, পৃষ্ঠা-বিন্যাস) বানায় (উৎস ক্লোন করে `SRC=` দিন)।
- `tools/add_masaq.py` — MASAQ-এর হাতে-যাচাই করা ই'রাব ডেটায় জোড়ে (`SRC/MASAQ.csv` ও `SRC/MASAQ.db` লাগে)। `build.py`-এর পরে চালাতে হয়।

## অ্যান্ড্রয়েড অ্যাপ (APK)
- main-এ পুশ হলে `.github/workflows/build-apk.yml` APK বানিয়ে Releases-এ `Daily-Shiksha.apk` প্রকাশ করে (সংস্করণ `1.0.<run>`, versionCode `100+run`)।
- অ্যাপের নিজের আপডেট ডেইলি রুকিয়া থেকে নেওয়া: `native/` (UpdaterPlugin, BgUpdater, UpdateService …) ও `update.js`/`update.css`।
- সাইনিং কী ও পাসওয়ার্ড রিপোতে নেই; GitHub Secrets-এ আছে (`KEYSTORE_B64`, `KS_PASS`, `KEY_ALIAS`, `KEY_PASS`)। এই কী বদলালে বা হারালে পুরনো অ্যাপের ওপর আপডেট বসবে না, তাই Secrets সংরক্ষিত রাখুন।

## অবস্থা
- **হাদিস ট্যাব:** আয়াতের হুবহু উদ্ধৃতি (৬+ শব্দ) ধরে ছয় কিতাবের ১৯৭৯টি লিংক, `tools/link_hadith.py` → `data/hadith/`। উৎস [fawazahmed0/hadith-api](https://github.com/fawazahmed0/hadith-api) (Unlicense)। বিষয়ভিত্তিক মিল নেই (৪:৫৯-এর দুটি হাতে-বাছাই বাদে)।
- **অন্য খোলা ডেটা যাচাই (২০২৬-১২-০৫):** [UmmahLibrary](https://github.com/UmmahLibrary/ummah-library/pull/263) একই উদ্ধৃতি-পদ্ধতি (১৩৮৯ লিংক)। [Itqan](https://github.com/R3GENESI5/Itqan) শুধু শব্দমূল-ভিত্তিক, লিংক হাতে-যাচাই নয়, তাই নেওয়া হয়নি।
- **ফন্ট:** `fonts/`-এ Amiri Quran ও Hind Siliguri (OFL, লাইসেন্স ফাইল সঙ্গে)।
- **ই'রাব (প্রতিটি শব্দের ভূমিকা):** [MASAQ](https://data.mendeley.com/datasets/9yvrzxktmr) থেকে, যা আরবি ভাষাবিদদের হাতে ই'রাবের নিয়মে যাচাই করা। মুবতাদা, খবর, ফা'ইল, মাফ'ঊল বিহি, হাল, তামইয, নাত, বদল, মা'তূফ, মুযাফ ইলাইহি, জার–মাজরূর ইত্যাদি এবং মারফূ'/মানসূব/মাজরূর ও চিহ্ন (যাম্মা/ফাতহা/কাসরা/উহ্য) প্রতিটি শব্দের `ir` ক্ষেত্রে আছে।
- **শব্দের সংযোগ (কোন সিফাত কোন মাওসূফের, কোন ফা'ইল কোন ফে'লের):** MASAQ ভূমিকা দেয় কিন্তু সংযোগ দেয় না, তাই সংযোগটা কাছাকাছি-শব্দ নিয়মে অনুমান করা। এগুলোর পাশে "সম্ভাব্য" লেখা আছে। জার–মাজরূর ও মুযাফ–মুযাফ ইলাইহি তুলনায় নির্ভরযোগ্য।
- **১০টি আয়াতে** (৩:৭৫, ৩:১১২, ৫:১৩, ৫:২৪, ৫:৯৬, ৫:১১৭, ৭:৬১, ১১:১০৭, ১৬:১০৯, ২৩:৪৪) MASAQ ও মুসহাফের শব্দ-ভাগ আলাদা, তাই ওখানে ই'রাব নেই (`irab: "unverified"`)।
- **"দুইয়ে মিলে অর্থ"** এখনো শুধু দুই শব্দের অর্থ পাশাপাশি বসানো (`A + B`), প্রকৃত মিলিত অর্থ নয়।
- শব্দার্থ কিছুটা পুরনো ধাঁচের ("(there is) no")। আধুনিক শব্দার্থ-উৎস পেলে বদলানো হবে।
- শব্দের ধরন (`gr`), মূল ও লেমা এখনো Quranic Arabic Corpus থেকে (নিচে লাইসেন্স দেখুন)।

## উৎস ও লাইসেন্স
- শব্দার্থ: [SadaqaWorks/Word-By-Word-Quran-Android](https://github.com/SadaqaWorks/Word-By-Word-Quran-Android) (MIT)
- ব্যাকরণ-ট্যাগ: [mustafa0x/quran-morphology](https://github.com/mustafa0x/quran-morphology) ← Quranic Arabic Corpus v0.4 (Kais Dukes, **GPL**)
- পৃষ্ঠা-বিন্যাস: [zonetecde/mushaf-layout](https://github.com/zonetecde/mushaf-layout) (QPC1, মাদানি ১৫ লাইন)
- অনুবাদ (আধুনিক): Saheeh International (ইংরেজি) ও ড. আবু বকর মুহাম্মাদ যাকারিয়া (বাংলা), [QuranEnc.com](https://quranenc.com) থেকে [risan/quran-json](https://github.com/risan/quran-json) হয়ে। QuranEnc-এর শর্ত: লেখা অপরিবর্তিত, উৎস ও সংস্করণ উল্লেখ। এই খসড়ায় পাদটীকা (footnotes) বাদ আছে।
- ই'রাব: **MASAQ** — Sawalha, Al-Shargi, Yagi, AlShdaifat, Hammo et al., University of Jordan, *Data in Brief* 2025, [Mendeley Data DOI 10.17632/9yvrzxktmr](https://data.mendeley.com/datasets/9yvrzxktmr), লাইসেন্স **CC BY 3.0** (উৎস উল্লেখ বাধ্যতামূলক)। কপি: [umarcodes/masaq-quran-morphology-csv](https://github.com/umarcodes/masaq-quran-morphology-csv), ট্যাগের আরবি বর্ণনা: [app-furqan/dependency_graphs_masaq](https://github.com/app-furqan/dependency_graphs_masaq) (MIT)।


## তাহকিকের ক্রিয়া-বাব ডেটা
`sources/triverbtable.py` — Arramooz Alwaseet (GPL, https://github.com/linuxscout/arramooz) এর TriVerbTable: ত্রিবর্ণী ক্রিয়ার ধাতু→মাযি→বাব (১–৬)। `tools/make_tahqiq.py` কুরআনের লেমার সাথে মিলিয়ে `data/verbs.json` বানায়। মুযারি' রূপ নিয়ম থেকে গঠিত (শুধু সালিম/আজওয়াফ/নাকিস/মিছাল); যেখানে নিশ্চিত নয় সেখানে খালি।
