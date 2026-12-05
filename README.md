# ডেইলি শিক্ষা (Daily Shiksha)

কুরআন পৃষ্ঠা-ভিত্তিক (১৫ লাইনের মাদানি মুসহাফ, ৬০৪ পৃষ্ঠা): প্রতিটি আয়াতে শব্দে শব্দে আরবি · বাংলা · ইংরেজি অর্থ, পুরো আয়াতের বাংলা ও ইংরেজি অনুবাদ, এবং শব্দ-ভিত্তিক ব্যাকরণ ও শব্দ-সম্পর্ক।

- `data/pages/001.json … 604.json` — প্রতিটি পৃষ্ঠার ১৫ লাইন + সেই পৃষ্ঠার আয়াত। যে আয়াত দুই পৃষ্ঠায় ভাগ হয়েছে, সেটা দুই পৃষ্ঠাতেই আসে, `part` = start/mid/end।
- `index.html` — ভিউয়ার (`python3 -m http.server` দিয়ে খুলুন)।
- `tools/build.py` — ডেটা বানানোর স্ক্রিপ্ট (উৎস ক্লোন করে `SRC=` দিন)।

## ⚠️ অবস্থা: প্রথম খসড়া
- **ব্যাকরণ-সম্পর্ক (মাওসূফ–সিফাত, মুযাফ–মুযাফ ইলাইহি, জার–মাজরূর, ফে'ল–ফা'ইল ইত্যাদি) স্বয়ংক্রিয় নিয়মে বের করা**, হাতে-যাচাই করা নয়। "সম্ভাব্য" লেখাগুলো কম নির্ভরযোগ্য। মুবতাদা–খবর, হাল, তামইয, বদল ইত্যাদি এখনো নেই।
- **"দুইয়ে মিলে অর্থ"** এখন শুধু দুই শব্দের অর্থ পাশাপাশি বসানো (`A + B`), প্রকৃত মিলিত অর্থ নয়।
- শব্দার্থ কিছুটা পুরনো ধাঁচের ("(there is) no")। আধুনিক শব্দার্থ-উৎস পেলে বদলানো হবে।

## উৎস ও লাইসেন্স
- শব্দার্থ: [SadaqaWorks/Word-By-Word-Quran-Android](https://github.com/SadaqaWorks/Word-By-Word-Quran-Android) (MIT)
- ব্যাকরণ-ট্যাগ: [mustafa0x/quran-morphology](https://github.com/mustafa0x/quran-morphology) ← Quranic Arabic Corpus v0.4 (Kais Dukes, **GPL**)
- পৃষ্ঠা-বিন্যাস: [zonetecde/mushaf-layout](https://github.com/zonetecde/mushaf-layout) (QPC1, মাদানি ১৫ লাইন)
- অনুবাদ (আধুনিক): Saheeh International (ইংরেজি) ও ড. আবু বকর মুহাম্মাদ যাকারিয়া (বাংলা), [QuranEnc.com](https://quranenc.com) থেকে [risan/quran-json](https://github.com/risan/quran-json) হয়ে। QuranEnc-এর শর্ত: লেখা অপরিবর্তিত, উৎস ও সংস্করণ উল্লেখ। এই খসড়ায় পাদটীকা (footnotes) বাদ আছে।
