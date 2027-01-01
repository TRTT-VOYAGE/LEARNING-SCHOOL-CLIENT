---
title: TRTT-BONDU — সহজ প্রশ্নোত্তর
layout: default
---

# TRTT-BONDU — সহজ প্রশ্নোত্তর

**নতুন পাঠকের সাধারণ প্রশ্নের সহজ উত্তর।**

এই FAQ-তে TRTT-BONDU documentation website, DAKPIYON, CHAIN এবং IQRA সম্পর্কে সংক্ষেপে বলা হয়েছে। কোনো পরিকল্পনা বা খোলা PR-কে চালু production service বলে ধরে নেবেন না।

## TRTT-BONDU কী?

TRTT-BONDU হলো TRTT VOYAGE-এর এই repository-র documentation website। এখানে প্রকল্পের পরিচয়, কাজের নিয়ম, শেখার নথি এবং GitHub-এ করা কাজের প্রমাণ সাজানো থাকে। এটি নিজে কোনো স্বয়ংক্রিয় AI service বা production application নয়।

## আমি নতুন হলে কোথা থেকে শুরু করব?

প্রথমে [নতুন পাঠকের পরিচিতি]({{ '/TRTT-BONDU-PUBLIC.html' | relative_url }}) পড়ুন। এরপর [TRTT Compound Loop]({{ '/TRTT-COMPOUND-LOOP.html' | relative_url }}), [DAKPIYON]({{ '/TRTT-BONDU-DAKPIYON.html' | relative_url }}), [CHAIN-LEDGER]({{ '/CHAIN-LEDGER.html' | relative_url }}) এবং শেষে [IQRA ক্যাটালগ]({{ '/iqra/IQRA-114.html' | relative_url }}) দেখতে পারেন।

## DAKPIYON কী?

DAKPIYON হলো Human-in-the-Loop কাজের নিয়ম। এতে তিনটি আলাদা ভূমিকা আছে: Meta AI কাজের নকশা ও যাচাই-পরিকল্পনায় সহায়তা করে; ChatGPT অনুমোদিত কাজ তৈরি, পরীক্ষা ও প্রমাণ প্রস্তুত করে; Human Owner দিকনির্দেশ, সিদ্ধান্ত ও চূড়ান্ত merge করেন।

## Meta AI ও ChatGPT কি নিজেরা স্বয়ংক্রিয়ভাবে কথা বলে?

না। এই protocol কোনো স্বয়ংক্রিয় Meta AI ↔ ChatGPT যোগাযোগ-চ্যানেল প্রতিষ্ঠা করে না। আলাদা সেশন হলে Human Owner বার্তা এক দিক থেকে অন্য দিকে পৌঁছে দেন।

## চূড়ান্ত সিদ্ধান্ত কার?

Human Owner-এর। AI পরিকল্পনা, লেখা, নির্মাণ, পরীক্ষা ও প্রমাণ প্রস্তুত করতে পারে; AI Owner নয় এবং মানুষের সিদ্ধান্তের বিকল্প নয়।

## PR কী?

Pull Request (PR) হলো GitHub-এ প্রস্তাবিত পরিবর্তন পর্যালোচনার একটি পথ। PR খোলা মানে পরিবর্তনটি প্রস্তাব করা হয়েছে; merge বা প্রকাশিত হয়েছে—এমন নয়।

## OPEN, MERGED ও PASS-এর অর্থ কী?

- **OPEN:** PR এখনো খোলা আছে; এটি merge হয়েছে এমন নয়।
- **MERGED:** GitHub-এ PR merge হয়েছে—সংশ্লিষ্ট merge evidence দিয়ে যাচাই করতে হবে।
- **PASS:** নির্দিষ্ট commit-এ নির্দিষ্ট পরীক্ষা সফলভাবে শেষ হয়েছে।
- **NOT VERIFIED:** সরাসরি যথেষ্ট প্রমাণ এখনো যাচাই করা যায়নি।
- **PLANNED / PROPOSED:** কাজটি পরিকল্পনা বা প্রস্তাব পর্যায়ে; সম্পন্ন নয়।

## কে PR merge করেন?

Human Owner নিজে PR পর্যালোচনা ও merge করেন। ChatGPT PR প্রস্তুত ও পরীক্ষা করতে পারে, কিন্তু merge করে না।

## CHAIN-LEDGER কী কাজে লাগে?

[CHAIN-LEDGER]({{ '/CHAIN-LEDGER.html' | relative_url }}) PR-গুলোর ক্রম, parent-child branch সম্পর্ক, commit সংখ্যা এবং যাচাইয়ের প্রমাণ নথিভুক্ত করে। কোনো তথ্য সরাসরি যাচাই করা না গেলে সেটিকে NOT VERIFIED বলা উচিত।

## IQRA কী?

IQRA হলো কুরআনের ১১৪টি সূরা নিয়ে সাজানো পাঠ-সহায়তা। [সম্পূর্ণ ক্যাটালগ]({{ '/iqra/IQRA-114.html' | relative_url }}), [Learning Log]({{ '/iqra/IQRA-LOG.html' | relative_url }}) এবং [Reading Plan]({{ '/iqra/IQRA-READING-PLAN.html' | relative_url }}) থেকে পড়া শুরু করা যায়।

## 114/114 কি বোঝায় আমি সব সূরা পড়ে ফেলেছি?

না। 114/114 এখানে website catalogue ও learning-note coverage বোঝায়। এটি কোনো ব্যক্তির পড়া, বোঝা, মুখস্থ করা বা আমল সম্পন্ন হওয়ার প্রমাণ নয়।

## IQRA-র নোট কি তাফসির বা ফতোয়া?

না। এগুলো সংক্ষিপ্ত শিক্ষামূলক reading aid ও reflection prompt। এগুলো তাফসির, ফতোয়া বা যোগ্য আলেমের ব্যাখ্যার বিকল্প নয়। নিজের বোঝাপড়া ও প্রশ্ন নিজে যাচাই করুন।

## আমি নিজের শেখার কথা কোথায় লিখব?

Learning Log-এর **“আমার নিজের ভাষায়”** অংশটি শিক্ষার্থীর নিজের জন্য। নিজের পড়া ও উপলব্ধি নিজে লিখুন; ফাঁকা ঘরকে সম্পন্ন শেখা বলা হয় না।

## এখানে কি production app, payment বা customer account চালু আছে?

এই FAQ কোনো production capability ঘোষণা করছে না। README-তে প্রতিটি অংশের বর্তমান অবস্থা দেখুন। পরিকল্পনা, demo, source code, PR merge এবং production launch—এগুলো আলাদা বিষয়। Payment, authentication বা customer data-র মতো কাজ আলাদা অনুমোদন ও বাস্তব evidence ছাড়া চালু বলে দাবি করা যাবে না।

## নিরাপদে কীভাবে সহযোগিতা করব?

প্রকাশ্য repository-তে password, API key, private token, ব্যক্তিগত যোগাযোগের তথ্য বা student/customer data দেবেন না। কোনো পরিবর্তনের আগে সংশ্লিষ্ট specification ও repository law পড়ুন; অস্পষ্টতা থাকলে অনুমান না করে Owner-এর নির্দেশ নিন।

## আরও তথ্য কোথায় পাব?

- [TRTT-BONDU-PUBLIC — নতুন পাঠকের পরিচিতি]({{ '/TRTT-BONDU-PUBLIC.html' | relative_url }})
- [DAKPIYON protocol]({{ '/TRTT-BONDU-DAKPIYON.html' | relative_url }})
- [CHAIN-LEDGER]({{ '/CHAIN-LEDGER.html' | relative_url }})
- [IQRA — ১১৪ সূরার ক্যাটালগ]({{ '/iqra/IQRA-114.html' | relative_url }})

**BISMILLAH FIRST. TRUTH ALWAYS. HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**

{% include reader-guide.html what="TRTT-BONDU, DAKPIYON, CHAIN ও IQRA সম্পর্কে নতুন পাঠকের সাধারণ প্রশ্নের সহজ উত্তর।" audience="প্রথমবারের পাঠক, সহযোগী ও আগ্রহী দর্শক।" next_label="TRTT-BONDU-PUBLIC" next_url="/TRTT-BONDU-PUBLIC.html" %}
