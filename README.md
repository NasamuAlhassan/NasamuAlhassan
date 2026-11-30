<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:1a1a2e,50:16213e,100:0f3460&height=200&section=header&text=Prince%20Nasamu%20Alhassan&fontSize=40&fontColor=e94560&animation=fadeIn&fontAlignY=38&desc=Accessibility%20and%20language%20technology%20for%20Africa&descAlignY=60&descColor=a8dadc" />

[![Typing SVG](https://readme-typing-svg.herokuapp.com?font=JetBrains+Mono&size=18&duration=3000&pause=800&color=E94560&center=true&vCenter=true&multiline=true&width=700&height=80&lines=Voice+assistants+for+blind+and+low-vision+users;Speech+and+translation+models+for+African+languages;Lead+Researcher%2C+Northern+Languages+%40+UG+HCI+Lab)](https://git.io/typing-svg)

</div>

## About

I'm an independent researcher in Accra, originally from Bawku in the Upper East Region. I build accessibility tools and language technology for African languages. Most of that means training speech, translation and voice models, then building the apps people actually use them through.

I lead research on northern languages at the University of Ghana HCI Lab and I'm an affiliated NLP researcher with [GhanaNLP](https://github.com/GhanaNLP). I also build with the Claude Builders Club at UG, where I lead our hackathon team. I study Mathematical Sciences with Computer Science at the University of Ghana, Legon (CGPA 4.0/4.0).

## Nexus

Nexus (formerly Tɛkyerɛma AI) is a voice-first Android assistant for blind and low-vision users. It speaks Asante Twi and Ghanaian English and handles Mobile Money, messages, calls and some app use. When a payment reaches the PIN step, Nexus stops and the user types the PIN in privately.

It runs on a Samsung Galaxy A20e, a budget phone, and has more than 2,000 automated tests. Nexus was a top-five finalist at the MTN Ghana Tɛkyerɛma Pa Hackathon 2026, built with the UG HCI Lab.

[Watch the demo](https://drive.google.com/file/d/1w4fU-1mnp789gmVBlWaZALNAinRliDP1/view) · [Download the APK (1.1 GB)](https://drive.google.com/file/d/1m0UvroYYty5xisGbC0HXehdJRM1nNftS/view)

## Live apps

| App | What it does |
|---|---|
| [Tɛkyerɛma Language Service](https://huggingface.co/spaces/PrinceAlhassanNasamu/tekyerema-lang) | Speech for six Ghanaian languages |
| [Mabia AI](https://mabia-ai.vercel.app) | Maternal and child health outreach over GSM |
| [CampusLink](https://campus-link-sigma.vercel.app) | Student verification, piloting at UG Legon |
| [Forge](https://forge-study-theta.vercel.app) | AI study scheduler |
| [Dawuro](https://dawuro.vercel.app) | Scripture sent as WhatsApp voice notes |
| [GreenReS: Climate Now](https://green-res.vercel.app) | Climate app built for the GreenRes Hackathon |

## Research

### Kusaal-English machine translation

A Kusaal-English parallel corpus of about 48,000 pairs, released under CC BY 4.0. Around 13,659 of those pairs were mined from Kusaal Wikipedia, which brings encyclopedic text into a corpus that started out mostly as scripture. The fine-tuned NLLB-200 (600M) model scores 47.73 BLEU from Kusaal to English on the Kusaal Wikipedia benchmark.

Preprint: *Machine Translation for Kusaal: A Parallel Corpus and an Open-Source System* (Research Square)

[Model](https://huggingface.co/PrinceAlhassanNasamu/kusaal-nllb-600M) · [Corpus](https://huggingface.co/datasets/PrinceAlhassanNasamu/kusaal-english-parallel-corpus) · [Benchmark](https://huggingface.co/datasets/PrinceAlhassanNasamu/kusaal-wikipedia-benchmark) · [Demo](https://huggingface.co/spaces/PrinceAlhassanNasamu/kusaal-mt) · [Code](https://github.com/NasamuAlhassan/kusaal-mt)

### Kusaal speech recognition

The speech corpus has 30,820 verse-level clips, 81.7 hours in total, recorded at 16 kHz mono. A Whisper-small model with LoRA trained on it gets 30.41% WER on books it never saw during training.

[Model](https://huggingface.co/PrinceAlhassanNasamu/kusaal-whisper-small-lora) · [Dataset](https://huggingface.co/datasets/PrinceAlhassanNasamu/kusaal-asr-dataset) · [Demo](https://huggingface.co/spaces/PrinceAlhassanNasamu/kusaal-asr) · [Code](https://github.com/NasamuAlhassan/kusaal-asr)

### In progress

- KASA-42, one speech model for 42 Ghanaian languages
- Kusaal text-to-speech that restores missing vowels
- A Twi language model and voice assistant
- A multilingual ambient clinical scribe (research prototype)

### Papers and talks

Three papers are in preparation with Dr. Anthony Agoswin Musah (University of Education, Winneba):

- *The Kusaal Wikipedia Parallel Corpus*
- *Beyond Religious Texts: Improving Kusaal-English Machine Translation through Wikipedia Corpus Mining*
- *Anchor-First, MT-Bridged Alignment for Parallel Corpus Construction in Low-Resource African Languages*

I presented the translation work at the Google Research Africa Monthly Student Tech-Talk (AICC Accra, 31 July 2026) and at a GhanaNLP community session.

## Open models and data

Everything below is on [Hugging Face](https://huggingface.co/PrinceAlhassanNasamu). Licences differ, so check each card before you reuse something.

| | |
|---|---|
| Models | [kusaal-nllb-600M](https://huggingface.co/PrinceAlhassanNasamu/kusaal-nllb-600M) · [kusaal-whisper-small-lora](https://huggingface.co/PrinceAlhassanNasamu/kusaal-whisper-small-lora) · [tekyerema-asr-ctc-kus-v2](https://huggingface.co/PrinceAlhassanNasamu/tekyerema-asr-ctc-kus-v2) · [tekyerema-asr-ctc-twi-v2](https://huggingface.co/PrinceAlhassanNasamu/tekyerema-asr-ctc-twi-v2) · [tekyerema-tts-kus](https://huggingface.co/PrinceAlhassanNasamu/tekyerema-tts-kus) · [kasa42-asr](https://huggingface.co/PrinceAlhassanNasamu/kasa42-asr) |
| Datasets | [kusaal-english-parallel-corpus](https://huggingface.co/datasets/PrinceAlhassanNasamu/kusaal-english-parallel-corpus) · [kusaal-wikipedia-benchmark](https://huggingface.co/datasets/PrinceAlhassanNasamu/kusaal-wikipedia-benchmark) · [kusaal-asr-dataset](https://huggingface.co/datasets/PrinceAlhassanNasamu/kusaal-asr-dataset) |
| Demos | [kusaal-mt](https://huggingface.co/spaces/PrinceAlhassanNasamu/kusaal-mt) · [kusaal-asr](https://huggingface.co/spaces/PrinceAlhassanNasamu/kusaal-asr) · [tekyerema-lang](https://huggingface.co/spaces/PrinceAlhassanNasamu/tekyerema-lang) |

## Other builds

| Project | What it is | Status |
|---|---|---|
| [Farm to Market](https://github.com/NasamuAlhassan/F2M) | USSD-first platform linking farmers to buyers | Working prototype, 170 tests passing |
| [Ghana AI-NCD Navigator](https://github.com/NasamuAlhassan/NCD) | Risk layer for non-communicable diseases on DHIS2 | Connected prototype |
| RBAS | Biosafety permit system for the National Biosafety Authority | Client project |
| Mabia Voice Line | Voice line built for the SafeTech Africa HackLab | Hackathon submission |

<details>
<summary>Earlier and hackathon builds</summary>

KasaVoice, Zigi Voice, Wake the Word, Editorial Board Hub, WhatsApp Agent Dashboard, DecodeLabs Climate Data Pipeline, NSMQ Team Selection Platform, FieldMind, HyperFlow Risk Agent, Nasamu Workspace, VerifiQ.

</details>

## Where this is going

- Sodown, community-owned speech infrastructure (concept)
- Speech data and models for the Mabia languages (planned)
- A multilingual ambient clinical scribe (exploring a pilot)
- AI safety evaluation in low-resource languages (concept)

## Recognition

- Top-five finalist, MTN Ghana Tɛkyerɛma Pa Hackathon (Oct 2026)
- MTN Ghana Foundation Bright Scholarship (2026)
- Claude for Open Source Program, Anthropic (2026)
- Official Ambassador, International Organization of Youth (2026 to 2027)
- TechCrush Data Science Bootcamp Scholarship (2026)

## Stack

On the ML side I work with NLLB-200, Whisper with LoRA and QLoRA, w2v-BERT 2.0 and CTC, plus back-translation and parallel-corpus mining. I evaluate with BLEU, chrF++ and WER.

<div align="center">

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white)
![HuggingFace](https://img.shields.io/badge/🤗%20HuggingFace-FFD21E?style=for-the-badge&logoColor=black)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-007ACC?style=for-the-badge&logo=typescript&logoColor=white)
![React](https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB)
![Next.js](https://img.shields.io/badge/Next.js-000000?style=for-the-badge&logo=nextdotjs&logoColor=white)
![Expo](https://img.shields.io/badge/Expo-000020?style=for-the-badge&logo=expo&logoColor=white)
![Flutter](https://img.shields.io/badge/Flutter-02569B?style=for-the-badge&logo=flutter&logoColor=white)
![Android](https://img.shields.io/badge/Android-3DDC84?style=for-the-badge&logo=android&logoColor=white)
![Supabase](https://img.shields.io/badge/Supabase-3ECF8E?style=for-the-badge&logo=supabase&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-316192?style=for-the-badge&logo=postgresql&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Vercel](https://img.shields.io/badge/Vercel-000000?style=for-the-badge&logo=vercel&logoColor=white)

</div>

I also use Africa's Talking, DHIS2 and FHIR. I speak Kusaal and English natively and have done project work in Twi, Dagbani, Ewe and Hausa.

## GitHub stats

<div align="center">

<img height="180em" src="https://github-readme-stats.vercel.app/api?username=NasamuAlhassan&show_icons=true&theme=tokyonight&include_all_commits=true&count_private=true&border_color=e94560&title_color=e94560&icon_color=a8dadc"/>
<img height="180em" src="https://github-readme-stats.vercel.app/api/top-langs/?username=NasamuAlhassan&layout=compact&langs_count=8&theme=tokyonight&border_color=e94560&title_color=e94560"/>

</div>

## Get in touch

If you work on low-resource speech, accessibility or language data, I'd like to hear from you.

<div align="center">

[![Portfolio](https://img.shields.io/badge/Portfolio-0f3460?style=for-the-badge&logo=vercel&logoColor=white)](https://prince-alhassan.vercel.app)
[![CV](https://img.shields.io/badge/CV-e94560?style=for-the-badge&logo=readthedocs&logoColor=white)](https://prince-alhassan.vercel.app/Resume.pdf)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://linkedin.com/in/alhassan-prince)
[![HuggingFace](https://img.shields.io/badge/🤗%20HuggingFace-FFD21E?style=for-the-badge&logoColor=black)](https://huggingface.co/PrinceAlhassanNasamu)
[![Email](https://img.shields.io/badge/Email-D14836?style=for-the-badge&logo=gmail&logoColor=white)](mailto:pnalhassan@gmail.com)

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0f3460,50:16213e,100:1a1a2e&height=120&section=footer" />

</div>
