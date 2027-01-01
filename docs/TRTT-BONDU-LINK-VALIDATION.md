---
title: TRTT-BONDU-LINK-VALIDATION
layout: default
---

# TRTT-BONDU-LINK-VALIDATION
## Site-wide internal documentation link validation

**BISMILLAH FIRST. TRUTH ALWAYS. HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**

এই checker docs/ এর Markdown ও HTML পৃষ্ঠা স্ক্যান করে স্থানীয় navigation link, image/source path এবং Jekyll relative_url-এর স্থির path resolve করে। কোনো local target না থাকলে CI ব্যর্থ হয়।

## কী যাচাই হয়

- Markdown link ও image destination syntax: `[label](path)` এবং `![alt](path)`
- HTML href, src ও poster attribute
- Jekyll relative_url-এর মতো স্থির route
- Root-relative route docs/ site root থেকে; relative route বর্তমান source page থেকে
- .html website route-এর জন্য সংশ্লিষ্ট .md source page mapping
- Static asset-এর বাস্তব file presence

## কী যাচাই হয় না

- External website uptime, DNS, HTTP response বা third-party content
- GitHub Pages-এর live rendered output বা deployment status
- Fragment/heading anchor-এর অস্তিত্ব
- Liquid expression যা compile-time-এ নির্দিষ্ট path হিসেবে resolve করা যায় না

এই সীমাগুলো ইচ্ছাকৃত: external service-এ network request, publication বা deployment করা হয় না।

## চালানোর নিয়ম

~~~bash
python scripts/validate_internal_links.py
python -m unittest discover -s tests -p 'test_internal_links.py' -v
~~~

GitHub Actions-এর **Site-wide internal link validation** workflow প্রতিটি pull request এবং main push-এ validator চালায়। Existing static-site build workflow অপরিবর্তিত থাকে। Fail হলে missing source path ঠিক করতে হবে; checker দুর্বল বা skip করা যাবে না।

## Evidence boundary

- PASS মানে repository source tree-তে আবিষ্কৃত local path গুলো resolve হয়েছে।
- PASS মানে external link reachable, page deployed বা live website সম্পূর্ণ—এমন নয়।
- Gist continuity ledger আলাদা; এই checker সেটি পড়ে বা লেখে না।
- No Gist token, secret, Pages setting, deployment or release operation is performed.

{% include reader-guide.html what="Jekyll documentation-এর local link validation কীভাবে কাজ করে এবং এর সীমা কী।" audience="Contributor, reviewer ও website documentation maintainer।" next_label="TRTT-BONDU-LINKS" next_url="/TRTT-BONDU-LINKS.html" %}
