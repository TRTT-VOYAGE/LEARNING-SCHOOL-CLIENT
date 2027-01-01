🔥🦅👑💎🤖🦅🔥
# IQRA-001 — Reading & Learning Plan

**সম্পূর্ণ ক্যাটালগ:** [IQRA — ১১৪ সূরার তালিকা]({{ '/iqra/IQRA-114.html' | relative_url }})। এখানে ১১৪/১১৪ ক্যাটালগ ও learning-note coverage দেখানো হয়েছে; ব্যক্তিগত পাঠ সম্পন্ন হওয়ার দাবি নয়।

**উদ্দেশ্য:** কী পড়ব, কোন ক্রমে পড়ব, কীভাবে বুঝব এবং কখন build-এ যাব—তার ব্যবহারিক পথ।

## শেখার ক্রম

### 1. নিজের কাজের মানচিত্র
পড়বে:
- Repository `README.md` — উদ্দেশ্য, architecture, বর্তমান verified status ও কাজের ক্রম।
- `docs/DIAMOND-AI-SYSTEM-MAP.md` — প্রধান অংশ ও তাদের সম্পর্ক।
- `docs/START-WITH-THE-SYSTEM-MAP-EXECUTION-PLAN.md` — পরিকল্পনা, সীমা ও ধাপ।

শিখবে: repository কী, কোন অংশ বাস্তব, কোনটি কেবল পরিকল্পনা।

### 2. নিজের repository-র আইন
পড়বে:
- `AGENTS.md`
- `OWNER-LAW.md`
- `LOOP-STATE.md`
- `docs/PR-MERGE-AUTHORITY-AND-EVIDENCE-LEDGER.md`
- প্রাসঙ্গিক feature specification ও README-র linked documents।

শিখবে: কে সিদ্ধান্ত নেয়, AI কী করতে পারে, PR কীভাবে review হয়, exact-head checks কেন জরুরি, Mother #53 কেন সুরক্ষিত। আইন না বুঝে কোনো পরিবর্তন নয়।

### 3. Git ও GitHub-এর ভিত্তি
এই ক্রমে শিখবে:
1. Repository, file, folder ও default branch।
2. Git-এর working tree, diff, staging ও commit।
3. Branch কেন তৈরি হয়; branch ও commit-এর পার্থক্য।
4. Pull Request, base/head, review ও conversation।
5. GitHub Actions, workflow run, job, check এবং exact commit SHA।
6. Merge কী, merge-এর পরে main read-back কেন দরকার।

অনুশীলন: প্রথমে read-only পর্যবেক্ষণ; পরে অনুমোদিত ছোট documentation change। কোনো PR নিজে merge করার অনুমতি এই পরিকল্পনা দেয় না।

### 4. AI সম্পর্কে শেখা
পড়বে/অনুশীলন করবে:
- AI-কে পরিষ্কার কাজ, scope ও acceptance criteria দেওয়া।
- উত্তর, অনুমান, source evidence ও অজানা তথ্য আলাদা করা।
- hallucination, stale context, ভুল tool result ও confidence-এর সীমা শনাক্ত করা।
- private data, credential ও secret নিরাপদ রাখা।
- AI-কে reviewer/Owner ভেবে নেওয়া যাবে না; GitHub evidence দিয়ে কাজ যাচাই করতে হবে।

অনুশীলন: একটি ছোট প্রশ্নে AI-এর উত্তর repository source-এর সঙ্গে মিলিয়ে দেখা; ভুল বা অপ্রমাণিত অংশ লগ করা।

### 5. নিজের DIAMOND AI repository পড়া
এই ক্রমে:
1. `IQRA.md` — বিদ্যমান IQRA উদ্দেশ্য ও namespace।
2. `iqra.py` — বর্তমান in-memory tracker কী করে।
3. `test_iqra.py` — কোন আচরণ পরীক্ষা করা হয়।
4. প্রাসঙ্গিক IQRA feature files ও তাদের PR evidence।
5. README-র project status এবং বর্তমান `LOOP-STATE.md`।

শিখবে: documentation, source code, tests এবং GitHub evidence কীভাবে একে অন্যকে সমর্থন করে। কোনো বিদ্যমান IQRA Feature ID বা কাজ নীরবে বদলাবে না।

### 6. ছোট অনুশীলন
- একটি document পড়ে ৫–৭ বাক্যে নিজের ভাষায় সারাংশ লেখা।
- একটি GitHub diff দেখে কোন লাইন কেন বদলেছে ব্যাখ্যা করা।
- একটি workflow run খুলে commit SHA, job ও conclusion শনাক্ত করা।
- একটি test পড়ে কী যাচাই করে এবং কী যাচাই করে না তা বলা।

### 7. তারপর build
শুধু তখনই build শুরু হবে যখন:
- উদ্দেশ্য ও scope লিখিত;
- acceptance criteria ও non-goals পরিষ্কার;
- প্রাসঙ্গিক আইন/specification পড়া;
- প্রয়োজনীয় Owner authorization আছে;
- test ও evidence plan নির্ধারিত।

প্রথম build ছোট, reversible এবং reviewable হবে। README → Specification → Code → Tests → Evidence ক্রম বজায় থাকবে।

### 8. প্রতিদিনের reflection
প্রতিদিন লিখবে:
- কী পড়লাম?
- নিজের ভাষায় কী বুঝলাম?
- কী অনুশীলন করলাম?
- কী যাচাই হলো, কী হলো না?
- কোন প্রশ্ন বাকি?
- পরের ছোট ধাপ কী?

## সীমা ও উৎসনীতি

- এই পরিকল্পনা শুধু `TRTT-VOYAGE/TRTT-DIAMOND-AI-PLATFORM`-এর নিজস্ব repository-তে সীমাবদ্ধ।
- অন্য repository বা account-এ প্রবেশ/পরিবর্তনের অনুমতি নয়।
- শেখার জন্য public GitHub documentation বা নির্দিষ্ট official AI documentation পরে reference হিসেবে যোগ করা যেতে পারে; বর্তমান PR কোনো external service সংযুক্ত বা ব্যবহার করে না।
- Gist-এর public content/synchronization এখনো **NOT VERIFIED**; এই learning plan সেটিকে PASS ঘোষণা করে না।

**ক্রম মনে রাখো: GitHub → AI → নিজের repository → ছোট অনুশীলন → অনুমোদিত build।**


## 9. Surah 031–040 — IQRA PR-8

পড়ার ক্রম ও মূল পাঠ:

- 031 Luqman — https://quran.com/luqman
- 032 As-Sajdah — https://quran.com/as-sajdah
- 033 Al-Ahzab — https://quran.com/al-ahzab
- 034 Saba — https://quran.com/saba
- 035 Fatir — https://quran.com/fatir
- 036 Ya-Sin — https://quran.com/ya-sin
- 037 As-Saffat — https://quran.com/as-saffat
- 038 Sad — https://quran.com/sad
- 039 Az-Zumar — https://quran.com/az-zumar
- 040 Ghafir — https://quran.com/ghafir

প্রতিটি সূরার জন্য IQRA-LOG-এ একটি সংক্ষিপ্ত পড়ার-সারাংশ ও একটি প্রয়োগ-ভাবনা যোগ করা হয়েছে। এগুলো শিক্ষামূলক পাঠ-সহায়তা; তাফসির, ফতোয়া বা ব্যক্তিগত আমলের প্রমাণ নয়। **আমার নিজের ভাষায়** ঘরগুলো শিক্ষার্থীর জন্য ফাঁকা থাকবে।


## 10. Surah 041–050 — IQRA PR-9

পড়ার ক্রম ও মূল পাঠ:

- 041 Fussilat — https://quran.com/fussilat
- 042 Ash-Shura — https://quran.com/ash-shura
- 043 Az-Zukhruf — https://quran.com/az-zukhruf
- 044 Ad-Dukhan — https://quran.com/ad-dukhan
- 045 Al-Jathiyah — https://quran.com/al-jathiyah
- 046 Al-Ahqaf — https://quran.com/al-ahqaf
- 047 Muhammad — https://quran.com/muhammad
- 048 Al-Fath — https://quran.com/al-fath
- 049 Al-Hujurat — https://quran.com/al-hujurat
- 050 Qaf — https://quran.com/qaf

প্রতিটি সূরার জন্য IQRA-LOG-এ একটি সংক্ষিপ্ত পড়ার-সারাংশ ও একটি প্রয়োগ-ভাবনা যোগ করা হয়েছে। এগুলো শিক্ষামূলক পাঠ-সহায়তা; তাফসির, ফতোয়া বা ব্যক্তিগত আমলের প্রমাণ নয়। **আমার নিজের ভাষায়** ঘরগুলো শিক্ষার্থীর জন্য ফাঁকা থাকবে।


## 11. Surah 051–060 — IQRA PR-12

পড়ার ক্রম ও মূল পাঠ:

- 051 Adh-Dhariyat — https://quran.com/adh-dhariyat
- 052 At-Tur — https://quran.com/at-tur
- 053 An-Najm — https://quran.com/an-najm
- 054 Al-Qamar — https://quran.com/al-qamar
- 055 Ar-Rahman — https://quran.com/ar-rahman
- 056 Al-Waqi'ah — https://quran.com/al-waqiah
- 057 Al-Hadid — https://quran.com/al-hadid
- 058 Al-Mujadila — https://quran.com/al-mujadila
- 059 Al-Hashr — https://quran.com/al-hashr
- 060 Al-Mumtahanah — https://quran.com/al-mumtahanah

প্রতিটি সূরার জন্য IQRA-LOG-এ একটি সংক্ষিপ্ত পড়ার-সারাংশ ও একটি প্রয়োগ-ভাবনা যোগ করা হয়েছে। এগুলো শিক্ষামূলক পাঠ-সহায়তা; তাফসির, ফতোয়া বা ব্যক্তিগত আমলের প্রমাণ নয়। **আমার নিজের ভাষায়** ঘরগুলো শিক্ষার্থীর জন্য ফাঁকা থাকবে।


## 12. Surah 061–070 — IQRA PR-13

পড়ার ক্রম ও মূল পাঠ:

- 061 As-Saff — https://quran.com/as-saf
- 062 Al-Jumu'ah — https://quran.com/al-jumuah
- 063 Al-Munafiqun — https://quran.com/al-munafiqun
- 064 At-Taghabun — https://quran.com/at-taghabun
- 065 At-Talaq — https://quran.com/at-talaq
- 066 At-Tahrim — https://quran.com/at-tahrim
- 067 Al-Mulk — https://quran.com/al-mulk
- 068 Al-Qalam — https://quran.com/al-qalam
- 069 Al-Haqqah — https://quran.com/al-haqqah
- 070 Al-Ma'arij — https://quran.com/al-maarij

প্রতিটি সূরার জন্য IQRA-LOG-এ একটি সংক্ষিপ্ত পড়ার-সারাংশ ও একটি প্রয়োগ-ভাবনা যোগ করা হয়েছে। এগুলো শিক্ষামূলক পাঠ-সহায়তা; তাফসির, ফতোয়া বা ব্যক্তিগত আমলের প্রমাণ নয়। **আমার নিজের ভাষায়** ঘরগুলো শিক্ষার্থীর জন্য ফাঁকা থাকবে।


## 13. Surah 071–080 — IQRA PR-14

পড়ার ক্রম ও মূল পাঠ:

- 071 Nuh — https://quran.com/nuh
- 072 Al-Jinn — https://quran.com/al-jinn
- 073 Al-Muzzammil — https://quran.com/al-muzzammil
- 074 Al-Muddaththir — https://quran.com/al-muddaththir
- 075 Al-Qiyamah — https://quran.com/al-qiyamah
- 076 Al-Insan — https://quran.com/al-insan
- 077 Al-Mursalat — https://quran.com/al-mursalat
- 078 An-Naba — https://quran.com/an-naba
- 079 An-Nazi'at — https://quran.com/an-naziat
- 080 Abasa — https://quran.com/abasa

প্রতিটি সূরার জন্য IQRA-LOG-এ একটি সংক্ষিপ্ত পড়ার-সারাংশ ও একটি প্রয়োগ-ভাবনা যোগ করা হয়েছে। এগুলো শিক্ষামূলক পাঠ-সহায়তা; তাফসির, ফতোয়া বা ব্যক্তিগত আমলের প্রমাণ নয়। **আমার নিজের ভাষায়** ঘরগুলো শিক্ষার্থীর জন্য ফাঁকা থাকবে।


## 14. Surah 081–090 — IQRA PR-15

পড়ার ক্রম ও মূল পাঠ:

- 081 At-Takwir — https://quran.com/at-takwir
- 082 Al-Infitar — https://quran.com/al-infitar
- 083 Al-Mutaffifin — https://quran.com/al-mutaffifin
- 084 Al-Inshiqaq — https://quran.com/al-inshiqaq
- 085 Al-Buruj — https://quran.com/al-buruj
- 086 At-Tariq — https://quran.com/at-tariq
- 087 Al-A'la — https://quran.com/al-ala
- 088 Al-Ghashiyah — https://quran.com/al-ghashiyah
- 089 Al-Fajr — https://quran.com/al-fajr
- 090 Al-Balad — https://quran.com/al-balad

প্রতিটি সূরার জন্য IQRA-LOG-এ একটি সংক্ষিপ্ত পড়ার-সারাংশ ও একটি প্রয়োগ-ভাবনা যোগ করা হয়েছে। এগুলো শিক্ষামূলক পাঠ-সহায়তা; তাফসির, ফতোয়া বা ব্যক্তিগত আমলের প্রমাণ নয়। **আমার নিজের ভাষায়** ঘরগুলো শিক্ষার্থীর জন্য ফাঁকা থাকবে।


## 15. Surah 091–100 — IQRA PR-16

পড়ার ক্রম ও মূল পাঠ:

- 091 Ash-Shams — https://quran.com/ash-shams
- 092 Al-Layl — https://quran.com/al-layl
- 093 Ad-Duha — https://quran.com/ad-duha
- 094 Ash-Sharh — https://quran.com/ash-sharh
- 095 At-Tin — https://quran.com/at-tin
- 096 Al-Alaq — https://quran.com/al-alaq
- 097 Al-Qadr — https://quran.com/al-qadr
- 098 Al-Bayyinah — https://quran.com/al-bayyinah
- 099 Az-Zalzalah — https://quran.com/az-zalzalah
- 100 Al-Adiyat — https://quran.com/al-adiyat

প্রতিটি সূরার জন্য IQRA-LOG-এ একটি সংক্ষিপ্ত পড়ার-সারাংশ ও একটি প্রয়োগ-ভাবনা যোগ করা হয়েছে। এগুলো শিক্ষামূলক পাঠ-সহায়তা; তাফসির, ফতোয়া বা ব্যক্তিগত আমলের প্রমাণ নয়। **আমার নিজের ভাষায়** ঘরগুলো শিক্ষার্থীর জন্য ফাঁকা থাকবে।


## 16. Surah 101–114 — IQRA PR-17

পড়ার ক্রম ও মূল পাঠ:

- 101 Al-Qari'ah — https://quran.com/al-qariah
- 102 At-Takathur — https://quran.com/at-takathur
- 103 Al-Asr — https://quran.com/al-asr
- 104 Al-Humazah — https://quran.com/al-humazah
- 105 Al-Fil — https://quran.com/al-fil
- 106 Quraysh — https://quran.com/quraysh
- 107 Al-Ma'un — https://quran.com/al-maun
- 108 Al-Kawthar — https://quran.com/al-kawthar
- 109 Al-Kafirun — https://quran.com/al-kafirun
- 110 An-Nasr — https://quran.com/an-nasr
- 111 Al-Masad — https://quran.com/al-masad
- 112 Al-Ikhlas — https://quran.com/al-ikhlas
- 113 Al-Falaq — https://quran.com/al-falaq
- 114 An-Nas — https://quran.com/an-nas

এই ধাপে 101–114 পর্যন্ত শেষ 14টি সূরার সংক্ষিপ্ত পড়ার-সারাংশ ও প্রয়োগ-ভাবনা যোগ করা হয়েছে; ফলে IQRA catalogue-এর 114টি সূরার জন্য learning/application entry coverage সম্পূর্ণ। **আমার নিজের ভাষায়** ঘরগুলো শিক্ষার্থীর জন্য ফাঁকা থাকবে। এটি নোটের coverage, ব্যক্তিগত পাঠ সম্পন্ন হওয়ার দাবি নয়; নোটগুলো তাফসির বা ফতোয়া নয়।
