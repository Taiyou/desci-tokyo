"""DeSci Tokyo のサイトを日本語と英語の HTML に書き出す。使い方: python3 build.py

文章は t("日本語", "English") の形で並べて書く。日本語は /、英語は /en/ に出力される。
リンクの {r} はサイトの一番上、{h} はその言語のトップページを指す。
"""
from pathlib import Path

ROOT = Path(__file__).parent
# GitHub Pagesの「Enforce HTTPS」が保存できないため、httpで開かれたらブラウザ側でhttpsへ移す
HTTPS_JS = '<script>if(location.protocol==="http:"&&location.hostname==="desci-tokyo.jp")location.replace("https:"+location.href.slice(5))</script>'
SITE = "https://desci-tokyo.jp/"
YT = "https://www.youtube.com/"
FTC, CONF, HIST, MISSION = "desci-ftc-tokyo-ja", "descitokyo-conference-2023", "desci-history", "mission"
EN_DIR = {FTC: "ftc-tokyo-2024", CONF: "conference-2023", HIST: "history", MISSION: "mission", "": ""}
NOTE = "https://note.com/hirotaiyohamada/n/nc81587ae258c"
DISCORD = "https://discord.com/invite/E9NgFuzee4"
X = "https://twitter.com/descitokyo"
PROG = "https://academist-cf.com/projects/290/progresses"
LANG = "ja"


def t(ja, en): return ja if LANG == "ja" else en
def to(p): return "{h}" + (f"{p if LANG == 'ja' else EN_DIR[p]}/" if p else "")
def report(n): return f"{PROG}/{n}?lang={LANG}"
def watch(i): return f"{YT}watch?v={i}"
def playlist(i): return f"{YT}playlist?list={i}"
def thumb(i): return f"https://i.ytimg.com/vi/{i}/{'sddefault' if i == 'IJvvFBNiA8o' else 'maxresdefault'}.jpg"
def btn(s, h, line=False): return f'<a class="btn{" line" if line else ""}" href="{h}">{s}</a>'
def btns(*b): return f'<div class="btns">{"".join(b)}</div>'
def kick(s): return f'<p class="kick">{s}</p>'
def cols(n, items, extra=""): return f'<div class="cols c{n} {extra}">{"".join(items)}</div>'
def sec(body, cls="", gap="g40", id_=""):
    return f'<section class="{cls}"{f" id={id_}" if id_ else ""}><div class="wrap sec stack {gap}">{body}</div></section>'
def split(a, b, cls=""): return f'<div class="split {cls}"><div>{a}</div><div class="stack g20">{b}</div></div>'
def bar(a, b): return f'<div class="bar">{a}{b}</div>'
def h2(s): return f'<h2 class="t2">{s}</h2>'
def point(s, b, *ls): return f'<div class="point"><h3>{s}</h3><p>{b}</p>{links(*ls) if ls else ""}</div>'


def card(i, title, who=None):
    if who is None:
        return f'<a class="card who" href="{watch(i)}"><img loading="lazy" src="{thumb(i)}" alt=""><span>{title}</span></a>'
    return f'<a class="card" href="{watch(i)}"><img loading="lazy" src="{thumb(i)}" alt=""><b>{title}</b><span>{who}</span></a>'


def row(date, title, body="", href="", by=""):
    inner = (f'<time>{date}</time><div><b>{title}</b>' + (f"<small>{by}</small>" if by else "")
             + (f"<p>{body}</p>" if body else "") + "</div>")
    return f'<a class="row" href="{href}">{inner}</a>' if href else f'<div class="row">{inner}</div>'


def links(*items):
    return '<span class="links">' + "".join(f'<a href="{h}">{s}</a>' for s, h in items) + "</span>"


def facts(items):
    return '<dl class="facts cols c4 keep">' + "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in items) + "</dl>"


def key():
    return f'<img class="wide" src="{thumb("hilCKQAtD-U")}" alt="{t("Funding the Commons Tokyo × DeSci Tokyo 東京のキービジュアル", "Funding the Commons Tokyo × DeSci Tokyo key visual")}">'


def home():
    table = [
        (t("資金の配分は、二次の寄付やDAOなどのしくみを使って、みんなで決める。", "The public decides how funds are distributed, through mechanisms such as quadratic donations or DAOs."),
         t("少人数の閉じた集団が、資金の配分を決める。", "Small, closed, centralized groups control the distribution of funds.")),
        (t("世界中の仲間と、柔軟なチームで協力する。", "You collaborate with peers from all over the globe in dynamic teams."),
         t("資金提供機関や所属機関によって、協力の範囲が限られる。", "Funding organizations and home institutions limit your collaborations.")),
        (t("助成の決定はオンラインで透明に行われ、新しい資金のしくみも試される。", "Funding decisions are made online and transparently. New funding mechanisms are explored."),
         t("助成の決定に時間がかかり、過程が見えにくい。資金のしくみも少ない。", "Funding decisions are slow and offer limited transparency. Few funding mechanisms exist.")),
        (t("Web3の技術で、研究設備や実験サービスを共有しやすく、透明にする。", "Web3 technology makes sharing laboratory services easier and more transparent."),
         t("研究設備の共有は遅く、見えにくいことが多い。", "Sharing laboratory resources is often slow and opaque.")),
        (t("信頼性、透明性、誰でも読めることを備えた、新しい出版の形をつくれる。", "New publishing models can be built for trust, transparency and universal access."),
         t("非効率や偏りが指摘されてきた、従来の経路で出版する。", "You publish through established pathways often seen as inefficient, biased and exploitative.")),
        (t("査読の貢献に対して、トークンや評価を得られる。", "You can earn tokens and reputation for peer-reviewing work."),
         t("査読は無償で、営利の出版社の利益になる。", "Your peer-review work is unpaid, benefiting for-profit publishers.")),
        (t("自分が生んだ知的財産を自分で持ち、明確な条件のもとで広げられる。", "You own the intellectual property (IP) you generate and distribute it on transparent terms."),
         t("知的財産は所属機関が持ち、利用の条件が見えにくい。", "Your home institution owns the IP you generate, and access to it is not transparent.")),
        (t("うまくいかなかった実験のデータも含めて、研究の全過程を共有する。", "All of the research is shared, including data from unsuccessful efforts."),
         t("成功した実験ばかりが発表されやすい（出版バイアス）。", "Successful experiments are more likely to be published (publication bias).")),
    ]
    reports = [("2026.02.27", t("日本のDeSciコミュニティ37名への調査を論文として公開", "Published a paper surveying 37 members of Japan’s DeSci community"), 4907),
               ("2024.04.30", t("支援者とのオンラインミートアップを開催", "Held an online meetup with supporters"), 3654),
               ("2024.03.01", t("『情報の科学と技術』にDeSci Tokyoの役割を寄稿", "Wrote about DeSci Tokyo’s role in a Japanese information science journal"), 3518),
               ("2023.12.28", t("2023年の活動報告", "2023 activity report"), 3389), ("2023.11.25", t("DeSci Labsとのイベントを開催", "Held an event with DeSci Labs"), 3326)]
    lead = t('<p class="lead muted">DeSci Tokyoは、分散型科学（DeSci）の研究者、起業家、市民が集まる、東京発のコミュニティです。</p>',
             '<p class="lead muted">DeSci Tokyo is a Tokyo-based community of researchers, founders and citizens working on decentralized science.</p>')
    return "".join([
        f'<section><div class="wrap stack g20" style="padding-block:72px 96px"><h1 class="t1">{t("分散した科学で、<br>知を豊かにする。", "Enriching knowledge<br>through decentralized science.")}</h1>{lead}{btns(btn(t("ミッションを読む", "Read our mission"), to(MISSION)))}</div></section>',
        sec(bar(f'<div class="stack g12">{kick("YouTube")}{h2(t("最新動画", "Latest videos"))}</div>', btn(t("チャンネルを見る", "Visit the channel"), YT + "@descitokyo"))
            + (f'<p class="muted">Interviews are in Japanese.</p>' if LANG == "en" else "")
            + f'<a class="feature" href="{watch("DCXE1KDsabY")}"><img src="{thumb("DCXE1KDsabY")}" alt=""><div><span class="tag">{t("最新", "New")}</span><h3 class="t3">{t("計算資源の集中が招く研究危機", "How concentrated computing power puts research at risk")}</h3><p class="muted">{t("自然哲学者・スマートニュース創業者の鈴木健さんに聞く、巨大資本の独占と科学のこれから（前編）", "Ken Suzuki, natural philosopher and founder of SmartNews, on big capital and the future of science (part 1)")}</p></div></a>'
            + cols(4, [card("MFUoskoEvgc", t("1万台のロボットが研究を代行する時代", "When 10,000 robots do the research"), t("神田元紀（東京科学大学）前編", "Genki Kanda (Institute of Science Tokyo), part 1")),
                       card("FvyRls2B1Wg", t("AIとロボットによる「科学の自動化と民主化」", "Automating and democratizing science with AI and robots"), t("神田元紀（東京科学大学）後編", "Genki Kanda (Institute of Science Tokyo), part 2")),
                       card("XO7JcVdVwsY", t("暗号資産は日本の研究を救うか", "Can crypto save Japanese research?"), t("ブランドン・ポッシン（Merito Network CEO）", "Brandon Possin (CEO, Merito Network)")),
                       card("MGYjYOFlBqQ", t("なぜ脱毛症の研究にお金が集まらないのか", "Why hair loss research struggles to find funding"), t("濱田太陽（DeSci Tokyo）", "Hiro Taiyo Hamada (DeSci Tokyo)"))]), "soft", id_="videos"),
        sec(split(key(), kick(t("2024.07.24–25　国連大学", "July 24–25, 2024 / UN University")) + '<h2 class="e2">Funding the Commons Tokyo 2024</h2><p>'
                  + t("公共財とコモンズへの資金循環を議論する国際会議を、Funding the CommonsとDeSci Tokyoが連携して東京で開催しました。", "Funding the Commons and DeSci Tokyo joined forces to bring this international conference on funding public goods and the commons to Tokyo.") + "</p>"
                  + btns(btn(t("開催レポートを見る", "Read the report"), to(FTC)), btn(t("講演を再生リストで見る", "Watch the talks"), playlist("PLRynlpfeHuh8"), True)), "even")
            + cols(4, [card("IJvvFBNiA8o", t("よりよい未来へ、橋をかける", "Building bridges to a better future"), t("公式ムービー", "Official film")),
                       card("hDupiDLHFC8", t("4分でわかるFunding the Commons Tokyo", "Funding the Commons Tokyo in four minutes"), t("公式の振り返り動画（英語）", "Official recap")),
                       card("EH1flLLI3SU", t("サプライズゲストからの挨拶", "Greetings from a surprise guest"), t("小池百合子（東京都知事）", "Yuriko Koike (Governor of Tokyo)")),
                       card("CjwyCt9LZvI", t("Pluralityのためのデザイン", "Designing for Plurality"), t("オードリー・タン、グレン・ワイル、Hirokazu Nishio", "Audrey Tang, Glen Weyl, Hirokazu Nishio"))]), "dark", "g56"),
        sec(f'<img src="{{r}}assets/speakers.jpg" alt="{t("DeSci Tokyo Conference 2023の登壇者", "Speakers at DeSci Tokyo Conference 2023")}">'
            + bar(f'<div class="stack g12" style="max-width:640px">{kick("2023.04.16")}{h2("DeSci Tokyo Conference 2023")}<p class="muted">{t("国内外の研究者や起業家が登壇したカンファレンス。講演は日本語の説明付きで公開しています。", "A one-day conference with researchers and founders from Japan and abroad. All talks are on YouTube.")}</p></div>',
                  btns(btn(t("講演を見る", "Watch the talks"), playlist("PL3Lf0SwbaXMhX8OTiBf9HYeKngHaRa0kR")), btn(t("カンファレンスのページ", "Conference page"), to(CONF), True))), gap="g32"),
        sec('<div class="split" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,420px),1fr))"><div class="stack g20">' + kick("academist") + h2(t("114人の支援から<br>始まりました", "It started with<br>114 supporters"))
            + "<p>" + t("2023年3月、DeSci Tokyoは学術系クラウドファンディングacademistで立ち上げ資金を募り、開始から6時間弱で目標を達成しました。支援はDeSci Tokyo Conference 2023の開催と、その後の活動につながっています。",
                        "In March 2023, DeSci Tokyo raised its first funds on academist, a Japanese crowdfunding platform for research, and reached its goal in under six hours. That support made DeSci Tokyo Conference 2023 and our later work possible.") + "</p>"
            + cols(2, [f'<p class="num small muted"><b style="color:var(--ink)">234%</b>{t("達成率（目標100万円）", "of the ¥1 million goal")}</p>', f'<p class="num small muted"><b style="color:var(--ink)">{t("約235万円", "¥2.35M")}</b>{t("支援総額", "raised in total")}</p>'], "keep")
            + btns(btn(t("プロジェクトを見る", "See the project"), "https://academist-cf.com/projects/290")) + f'</div><div style="--d:104px"><h3 style="padding-bottom:12px;font-size:20px">{t("その後の活動報告", "Progress reports")}</h3>'
            + "".join(row(d, s, href=report(n)) for d, s, n in reports) + f'<p style="border-top:1px solid var(--line);padding-top:16px"><a href="{PROG}"><b>{t("すべての活動報告を見る", "See all progress reports")}</b></a></p></div></div>', "soft"),
        sec(split(f'<img loading="lazy" src="{{r}}assets/talk.jpg" alt="{t("DeSci.Berlinでの発表の様子", "DeSci Tokyo presenting at DeSci.Berlin")}">', h2(t("DeSci Tokyoの役割", "What DeSci Tokyo does")) + "<p>"
                  + t("分散型のしくみを使って、研究者と研究組織を支えます。", "We support researchers and research organizations with decentralized systems.") + "</p>"
                  + "".join(f'<div><h3>{s}</h3><ul class="bul">{"".join(f"<li>{x}</li>" for x in l)}</ul></div>' for s, l in [
                      (t("DeSciの国際的なハブ", "An international hub for DeSci"), [t("新しい研究エコシステムのための、国際的な拠点をつくる。", "Create an international hub for a new research ecosystem."), t("国境を越えた研究を後押しし、しなやかで強い研究環境を築く。", "Promote global research to build a resilient research ecosystem.")]),
                      (t("データ共有と技術移転の支援", "Support for data sharing and technology transfer"), [t("実社会のデータや知的財産を共有する団体を支える。", "Support groups and organizations that share real-world data and IP."), t("研究開発の効率を高め、イノベーションを早める。", "Accelerate innovation through efficient R&amp;D.")]),
                      (t("新しい研究エコシステムづくり", "A new research ecosystem"), [t("産業界やフィランソロピーとともに、研究を支える新しい形を提案する。", "Propose and support new ways for industry and philanthropy to back research."), t("研究者のための、新しい資金のしくみをつくる。", "Build new funding systems for researchers.")])])
                  + btns(btn(t("ミッションを読む", "Read our mission"), to(MISSION)), btn(t("解説記事を読む（note）", "Read the article (note)"), "https://note.com/descitokyo/n/n23fb4f8694d3", True)), "even")),
        sec(h2(t("分散型科学（DeSci）とは", "What is decentralized science (DeSci)?")) + cols(3, [
            point(t("科学のインフラ", "Infrastructure for science"), t("Web3の技術を使い、科学の知識に資金を出し、つくり、査読し、評価し、保存し、広めるための公共のインフラを、公平な形で築こうとする動きです。",
                  "DeSci is a movement to build public infrastructure for funding, creating, reviewing, crediting, storing and disseminating scientific knowledge fairly and equitably using the Web3 stack.")),
            point(t("開かれたエコシステム", "An open ecosystem"), t("研究を公開した科学者がきちんと評価され、誰でも研究に触れて貢献できる環境を目指します。科学の知識は誰もが使えるべきで、研究の過程は透明であるべきだという考えが土台です。",
                  "Scientists are rewarded and credited for sharing research openly, and anyone can access it and contribute. The starting point: scientific knowledge should be accessible to everyone, and the research process should be transparent.")),
            point(t("資金と組織の新しい形", "New forms of funding and organization"), t("DAO、二次の寄付、クラウドファンディングなど、資金の出どころを多様にします。データや手法を使いやすくし、再現性を高める取り組みに報います。",
                  "DeSci opens up more diverse funding, from DAOs and quadratic donations to crowdfunding, makes data and methods more accessible, and rewards reproducibility."))])
            + f'<div class="stack g20"><h3 class="t3">{t("分散型科学と従来の科学のちがい", "How decentralized science differs from traditional science")}</h3><p>{t("Ethereum Foundationの記事をもとに、科学の課題とDeSciの考え方を並べました。", "Based on an Ethereum Foundation article on key problems in science and how DeSci can help address them.")}</p>'
            + f"<table><thead><tr><th>{t('分散型科学', 'Decentralized science')}</th><th>{t('従来の科学', 'Traditional science')}</th></tr></thead><tbody>"
            + "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in table) + "</tbody></table>"
            + btns(btn(t("元の記事を読む（英語）", "Read the original article"), "https://ethereum.org/en/desci/", True), btn(t("DeSciの歩みを見る", "See the history of DeSci"), to(HIST), True)) + "</div>", "soft", "g56"),
        sec(split(f'<img loading="lazy" src="{{r}}assets/digdao.webp" alt="{t("DigDAO マッチングドネーション", "DigDAO matching donation")}">', h2(t("日本円で試す、<br>公共財への新しい寄付", "Funding public goods with quadratic funding in yen")) + "<p>"
                  + t("公共財を支える新しい資金のしくみを実験しています。DeSci Tokyoは、二次の資金配分（Quadratic Funding）を使った「DigDAOマッチングドネーション」を支援しました。",
                      "We experiment with new ways to fund public goods. DeSci Tokyo supported the DigDAO matching donation project, which works like crowdfunding for public goods using quadratic funding.") + "</p>"
                  + btns(btn(t("くわしく見る", "Details"), "https://donation.digdao.jp/", True)), "even")),
        sec(split(h2(t("読みもの", "Articles")), "<div>" + "".join(f'<p class="org"><a href="{h}">{s}</a></p>' for s, h in [
            (t("日本におけるDeSciの新しい動き（英語）", "Emerging Trends in Decentralized Science (DeSci) in Japan"), "https://mirror.xyz/hirotaiyohamada.eth/3rNTPZLm3mRIysZ8tVvYwE5uP8aPp5N4L2egEzgtJP0"),
            (t("DeSci Tokyo：新しい科学の形を探るハブ", "DeSci Tokyo as an exploratory hub for new forms of science"), "https://note.com/descitokyo/n/n23fb4f8694d3"),
            (t("DeSci（分散型サイエンス）とは何か？ DeSciを求める科学者の背景", "What is DeSci? Why scientists want it (Japanese)"), "https://note.com/hirotaiyohamada/n/n82e5c7d22c31")]) + "</div>"), "soft"),
        join(),
    ])


def join():
    return sec(cols(2, [f'<div class="stack g12"><h2 class="t3">{s}</h2><p class="muted">{b}</p>{btns(btn(l, h, True))}</div>' for s, b, l, h in [
        (t("コミュニティに参加する", "Join the community"), t("Discordで、研究者や起業家、市民と話せます。", "Talk with researchers, founders and citizens on Discord."), "Discord", DISCORD),
        (t("最新情報を受け取る", "Follow us"), t("イベントや動画のお知らせを発信しています。", "We post news about events and videos."), "X (Twitter)", X)]]), "dark")


def ftc():
    def day(d, s, items):
        return f'<div><p class="e2">{d}</p><h3 style="margin:12px 0 20px;font-size:20px;line-height:1.5">{s}</h3><ul class="list">{"".join(f"<li>{x}</li>" for x in items)}</ul></div>'
    spread = [
        row("2025.02", "Plurality Tokyo Namerakaigi", t("運営に携わった濱田太陽、守慎哉、高木俊輔が、鈴木健の司会でFunding the Commons Tokyoを振り返った。", "Organizers Hiro Taiyo Hamada, Shinya Mori and Shunsuke Takagi looked back on Funding the Commons Tokyo, moderated by Ken Suzuki."),
            "https://luma.com/la5o61jn", t("共催：Plurality Tokyo、なめら会議", "Co-hosted by Plurality Tokyo and Namerakaigi")),
        row("2025.05", t("書籍『PLURALITY』日本語版", "Japanese edition of the book Plurality"), t("著者の2人は当日の登壇者。鈴木健が解説を、濱田太陽が一節を担当した。", "Both authors spoke at the event. Ken Suzuki wrote the commentary and Hiro Taiyo Hamada contributed a section."),
            "https://cybozushiki.cybozu.co.jp/books/plurality/", t("オードリー・タン、E・グレン・ワイル著／サイボウズ式ブックス", "By Audrey Tang and E. Glen Weyl / Cybozu Shiki Books")),
        row("2025.10", "kuu village", t("奈良・月ヶ瀬で開かれた1週間のポップアップビレッジ。登壇者の林篤志、運営に携わった守慎哉、パートナーのCode for Japanの関治之の会話から始まった。",
            "A week-long pop-up village in Tsukigase, Nara. It grew out of a conversation between speaker Atsushi Hayashi, organizer Shinya Mori, and Haruyuki Seki of partner organization Code for Japan."),
            "https://greenz.jp/2025/12/01/kuuvillage/", t("主催：Local Coop大和高原", "Hosted by Local Coop Yamato Kogen")),
        row("2026.02", t("プルーラリティ・なめらかな社会研究センター（PRANCE）", "Plurality Research and Nameraka Center of Excellence (PRANCE)"),
            t("民主主義の課題に、なめらかな社会とPluralityの考え方から取り組む研究センター。登壇者の鈴木健が2026年2月から共同代表を務める。", "A research center that takes on the challenges of democracy through the ideas of the smooth society and Plurality. Speaker Ken Suzuki has been co-head since February 2026.")
            + links((t("センターのページ", "Center page"), f"https://www.keio.ac.jp/{LANG}/org/kgri/project/2025/I25-12/"), ("YouTube", YT + "@prance_official")), by=t("慶應義塾大学KGRI", "Keio University KGRI")),
        row("2026.10", t("国際シンポジウム「リバースアラインメント：多元的社会はAIを受容できるか」", "International symposium “Reverse Alignment: Can Pluralistic Societies Accept AI?”"),
            t("AIを受け入れるために、社会の側がどう変わるべきかを問う。特別講演はグレン・ワイル、ビデオメッセージはオードリー・タン。", "Asks how society itself should change in order to accept AI. Special lecture by Glen Weyl, video message from Audrey Tang.")
            + links((t("シンポジウムのページ", "Symposium page (Japanese)"), "https://www.keio.ac.jp/ja/org/kgri/event/20260918-01/"), ("Reverse Alignment", "https://reversealignment.jp/")), by=t("主催：PRANCE", "Hosted by PRANCE")),
    ]
    return "".join([
        sec(f'<div class="stack g20">{kick(t("開催レポート", "Event report"))}<h1 class="e1">Funding the Commons Tokyo × DeSci Tokyo</h1><p class="lead">{t("Funding the CommonsとDeSci Tokyoが連携し、公共財と科学の新しい支え方を東京で議論した2日間。", "Two days in Tokyo, organized together by Funding the Commons and DeSci Tokyo, on new ways to support public goods and science.")}</p>'
            + btns(btn(t("講演を再生リストで見る", "Watch the talks"), playlist("PLRynlpfeHuh8")), btn(t("公式イベントページ", "Official event page"), "https://www.fundingthecommons.io/events/tokyo-2024/", True)) + "</div>" + key()
            + facts([(t("日程", "Dates"), t("2024年7月24日・25日", "July 24–25, 2024")), (t("会場", "Venue"), t("国連大学（東京・渋谷）", "United Nations University, Shibuya, Tokyo")), (t("テーマ", "Theme"), t("Regeneration（再生）", "Regeneration")), (t("録画", "Recordings"), t("YouTubeで公開中", "On YouTube"))]), "dark"),
        sec(split(h2(t("なぜ、一緒に<br>開いたのか", "Why we did it together")),
                  "<p>" + t("Funding the Commonsは、公共財やコモンズに資金がめぐる仕組みを議論するため、2021年から世界各地で開かれてきたイベントです。DeSci Tokyoは、東京から分散型サイエンスの実践と普及に取り組んでいます。",
                            "Funding the Commons has been held around the world since 2021 to discuss how money can flow to public goods and the commons. DeSci Tokyo works from Tokyo to practice and spread decentralized science.") + "</p><p>"
                  + t("科学もまた、社会を支える公共財です。2つのコミュニティが組み、Plurality Tokyoを日本のパートナーに迎えて、東京での開催が実現しました。",
                      "Science, too, is a public good that supports society. The two communities teamed up, with Plurality Tokyo as local partner, to make the Tokyo event happen.") + "</p><p>"
                  + t("DeSci Tokyoは共同開催パートナーとして、スポンサー集めや会場の手配などの運営と、1日目を中心とした登壇者の招致を担いました。準備が始まったのは2023年6月。事前登録は304名を超えました。",
                      "As co-organizing partner, DeSci Tokyo handled operations such as sponsorship and the venue, and invited speakers, mainly for day one. Preparations began in June 2023, and more than 304 people registered in advance.") + "</p>"
                  + btns(btn(t("開催までの894日を読む（note）", "The 894 days behind the event (note, Japanese)"), NOTE, True)))
            + cols(3, [point(t("世界の取り組みを日本へ", "Bring the world’s work to Japan"), t("世界のDeSciや公共財の取り組みを、日本に紹介する。", "Introduce DeSci and public goods projects from around the world to Japan.")),
                       point(t("人と人をつなぐ", "Connect people"), t("世界で活動するプレイヤーと、日本のプレイヤーをつなぐ。", "Link people working globally with people working in Japan.")),
                       point(t("日本の思想を世界へ", "Share ideas from Japan"), t("なめらかな社会、Local Coop、社会的共通資本など、日本の実践と思想を世界に伝える。", "Share Japanese practice and thought, such as the smooth society, Local Coop and social common capital."))]), gap="g56"),
        sec(h2(t("2日間のテーマ", "Themes of the two days")) + cols(2, [
            day("7/24", t("分散型サイエンスと、新しい研究エコシステム", "Decentralized science and new research ecosystems"), ["AI × Blockchain", t("オープンサイエンス", "Open science"), t("新たなファンディング", "New forms of funding"), "Science of Science"]),
            day("7/25", t("公共財とコモンズを再生する仕組み", "Regenerating public goods and the commons"), [t("メカニズムデザイン", "Mechanism design"), t("デジタルデモクラシー", "Digital democracy"), t("地方創生", "Regional revitalization"), t("OSSへの資金援助", "Funding open source software")])]), "soft"),
        sec(bar(h2(t("講演を見る", "Watch the talks")), btn(t("ほかの講演も見る", "More talks"), playlist("PL3C6eF-zu5AYohNL1ZgOBqlwwJ29x-lTO"), True)) + cols(3, [
            card("EH1flLLI3SU", t("サプライズゲストからの挨拶", "Greetings from a surprise guest"), t("小池百合子（東京都知事）", "Yuriko Koike (Governor of Tokyo)")),
            card("CjwyCt9LZvI", t("Pluralityのためのデザイン", "Designing for Plurality"), t("オードリー・タン、グレン・ワイル、Hirokazu Nishio", "Audrey Tang, Glen Weyl, Hirokazu Nishio")),
            card("Xw69CMR2Nfw", t("実験の自動化とロボット群衆生物学", "Laboratory automation and robotic crowd biology"), t("神田元紀（登壇時：理化学研究所）", "Genki Kanda (RIKEN at the time)")),
            card("eHKE1rTPfPk", t("なめらかな社会の実現に向けた未解決問題", "Open problems toward a smooth society"), t("鈴木健（登壇時：東京大学、スマートニュース）", "Ken Suzuki (University of Tokyo and SmartNews at the time)")),
            card("kURvQJQpt8M", t("東アジアの人口減少に、Local Coopで挑む", "Local Coop: facing population decline in East Asia"), t("林篤志（Paramita）", "Atsushi Hayashi (Paramita)")),
            card("pfuFXraqphk", t("デジタル公共財アクセラレーターガイド", "Digital public goods accelerator guide"), "Cheryl Ng" + t("（UNICEF）", " (UNICEF)"))])),
        sec(f'<div class="stack g12">{h2(t("東京で聞いた、参加者の声", "Voices from Tokyo"))}<p class="muted">{t("Funding the Commonsが会期中に収録した、公式の振り返りとインタビューです。", "Official recaps and interviews recorded by Funding the Commons during the event.")}</p></div>'
            + cols(2, [card("IJvvFBNiA8o", t("よりよい未来へ、橋をかける", "Building bridges to a better future"), t("東京の街と会場の様子を伝える公式ムービー", "The official film, with scenes from Tokyo and the venue")),
                       card("hDupiDLHFC8", t("4分でわかるFunding the Commons Tokyo", "Funding the Commons Tokyo in four minutes"), t("オードリー・タン、グレン・ワイル、Aya Miyaguchiほか、参加者の言葉で振り返る", "Audrey Tang, Glen Weyl, Aya Miyaguchi and others look back"))])
            + cols(3, [card("XHsZHKcf1KI", t("公共財と資本主義を、どう両立させるか", "Can public goods and capitalism coexist?"), t("鈴木健（スマートニュース）", "Ken Suzuki (SmartNews)")),
                       card("llVQ9v9wzyA", t("多様性の力を、社会の成長につなげる", "Turning diversity into social growth"), t("グレン・ワイル（Plurality Institute）", "Glen Weyl (Plurality Institute)")),
                       card("RxU_oxT5VA0", t("イーサリアムのこれからの道", "The road ahead for Ethereum"), "Aya Miyaguchi" + t("（Ethereum Foundation）", " (Ethereum Foundation)")),
                       card("TeUo3zRSblw", t("人と場所とモノを結びつける", "Connecting people, places and things"), t("Frankie Colamarino、Will Wheeler（Nouns Cares）", "Frankie Colamarino, Will Wheeler (Nouns Cares)")),
                       card("946gtn-KaW0", t("Gitcoinとデジタル公共財、Plurality", "Gitcoin, digital public goods and Plurality"), t("Scott Moore（Gitcoin、Public Works）", "Scott Moore (Gitcoin, Public Works)")),
                       card("SLTVObKwQy4", t("人の自由を広げる公共財をつくる", "Public goods that expand human freedom"), "Chris Szymczak" + t("（UNICEF）", " (UNICEF)"))]), "dark", "g40"),
        sec(split(h2(t("その後のひろがり", "What came next")), f'<p style="font-size:17px">{t("登壇者や運営メンバーは、それぞれの場所で活動と議論を続けています。ここでは、その後に生まれた取り組みを、当日との接点とともに紹介します。", "Speakers and organizers have carried on the work and the conversation in their own places. Here is what followed, and how each connects back to the event.")}</p>'
                  + f'<div style="margin-top:12px">{"".join(spread)}</div>'), "soft"),
        sec(split(h2(t("運営とパートナー", "Organizers and partners")), f'<dl><div class="org"><dt>{t("運営", "Organizers")}</dt><dd><b>{t("Funding the Commons、DeSci Tokyo", "Funding the Commons, DeSci Tokyo")}</b></dd></div><div class="org"><dt>{t("パートナー企業・組織", "Partners")}</dt><dd>{t("ARAYA Inc.、Code for Japan、Fracton Ventures、Plurality Tokyo、QueeenB, Inc.", "ARAYA Inc., Code for Japan, Fracton Ventures, Plurality Tokyo, QueeenB, Inc.")}</dd></div></dl>')),
    ])


def conf():
    def who(name, org=""): return name + (t(f"（{org}）", f" ({org})") if org else "")
    def many(*n): return t("、", ", ").join(n)
    sessions = [
        (t("オープニング", "Opening"), [("gpxHT_3o6T0", who(t("濱田太陽", "Hiro Taiyo Hamada"), "DeSci Tokyo")), ("bjNgm-UrRZM", who("Sarah Hamburg", "University College London"))], ""),
        (t("DAOとガバナンス", "DAOs and governance"), [("ZqTslUEnXE4", who("Gavin Singh", "VitaDAO")), ("5F_2GKorytM", who("Tomonori Takeuchi", "Gftd DAO")), ("0LRJndz31qo", who("Ariella Coler-Reilly", "Web3 Women in Science"))],
         t("ほかの登壇者：Hamza Qureshi（ValleyDAO）、Luciano DeAngelo（Gitcoin）", "Also speaking: Hamza Qureshi (ValleyDAO), Luciano DeAngelo (Gitcoin)")),
        (t("分散型のインフラ", "Decentralized infrastructure"), [("SxXuIotSkGE", who("Michael Fischer", "DBDAO.xyz")), ("AbxiFWatJVg", who("Rashmi V Abbigeri", "OpSci")), ("S8Yg57oVpEg", who("Erin Magennis", "talentDAO")), ("KcMRfo-V3SA", many("Erin Magennis", "Lena Okajima", "Miho Hirashita", "Ryo Sasaki"))], ""),
        (t("制度設計とオープンサイエンス", "Institutional design and open science"), [("9IXydd37izs", who("Kensuke Ito", t("東京大学", "University of Tokyo"))), ("FhIqMsnLXE4", who("Kazuhiro Hayashi", "NISTEP"))], ""),
        (t("データとインセンティブ", "Data and incentives"), [("hmmyMZ0G19I", who("Anna Kreshchenko", "Flora")), ("1-f9bXNdz_w", who("Nao Yukawa", "DeMind")), ("L6DsbG6GBL4", who("Haruo Mizutani", t("京都工芸繊維大学", "Kyoto Institute of Technology"))), ("VvPPbdO4Wvs", who("Mark Melnykowycz", "IDUN Technologies"))], ""),
        (t("新しい研究のしくみ", "New ways of doing research"), [("V3IKOFzbiss", who("Christopher Hill", "DeSci Labs")), ("U4BipHMiYd8", who("Kumiko Harada", "A-Co-Labo")), ("BrhR3GRZW3Q", who("Shin'ichiro Matsuo", t("ジョージタウン大学", "Georgetown University")))], ""),
        (t("日本の研究DX", "Digital transformation of research in Japan"), [("etM_4Ld8v90", who("Chiaki Miura", "Giant")), ("u-sxC_tE4vI", many("Chiaki Miura", "Michiaki Kamo", "Ryosuke Shibato", "Misaki Makino"))], ""),
    ]
    def session(name, videos, note):
        return (f'<div class="stack g20" style="border-top:2px solid;padding-top:20px"><h3 class="t3">{name}</h3>' + cols(4, [card(i, w) for i, w in videos])
                + (f'<p class="small muted">{note}</p>' if note else "") + "</div>")
    return "".join([
        f'<section class="dark"><div class="wrap stack g20" style="padding-block:72px 56px">{kick(t("2023.04.16　東京・渋谷", "April 16, 2023 / Shibuya, Tokyo"))}<h1 class="e1">DeSci Tokyo<br>Conference 2023</h1><p class="lead">{t("科学を、もっと開かれたものに。国内外の研究者、起業家、DAOの実践者が東京に集まった1日。", "Making science more open: one day in Tokyo with researchers, founders and DAO practitioners from Japan and abroad.")}</p>'
        + btns(btn(t("講演を再生リストで見る", "Watch the talks"), playlist("PL3Lf0SwbaXMhX8OTiBf9HYeKngHaRa0kR")), btn(t("全編の配信を見る", "Watch the full stream"), watch("f3Bvg6abVyU"), True))
        + f'</div><img src="{{r}}assets/speakers.jpg" alt="{t("登壇者の顔写真", "Portraits of the speakers")}"><div class="wrap" style="padding-block:56px 72px">'
        + facts([(t("本編", "Main event"), t("2023年4月16日", "April 16, 2023")), (t("プレイベント", "Pre-event"), t("2023年4月15日", "April 15, 2023")), (t("参加者", "Participants"), t("150名以上", "150+")), (t("登壇者", "Speakers"), t("25名", "25"))]) + "</div></section>",
        sec(h2(t("講演を見る", "Watch the talks")) + "".join(session(*s) for s in sessions), gap="g56"),
        sec(split(f'<h2 class="t3">{t("協賛", "Sponsors")}</h2>', f'<p style="font-size:18px">{t("Gftd、中外製薬、dentsu、NOEON Research、LabBase、Lifetime Ventures、DBDAO.XYZ、IBC一番町弁理士法人、Solidity House", "Gftd, Chugai Pharmaceutical, dentsu, NOEON Research, LabBase, Lifetime Ventures, DBDAO.XYZ, IBC Ichibancho Patent Attorneys, Solidity House")}</p>'), "soft"),
        sec(split(key(), f'<p class="muted">{t("翌年は、Funding the Commonsとの連携へ", "The following year: working with Funding the Commons")}</p><h2 class="e2">Funding the Commons Tokyo 2024</h2>' + btns(btn(t("開催レポートを見る", "Read the report"), to(FTC))), "even"), "dark"),
    ])


def history():
    world = [
        ("2018", t("ベルリンでBlockchain for Science Conを開催", "Blockchain for Science Con is held in Berlin"), t("約120人が集まり、ブロックチェーンを使った出版、査読、研究データ、資金を2日間議論。DeSciにつながる早い時期の動き。", "About 120 people spent two days on blockchain for publishing, peer review, research data and funding: an early step toward DeSci."), "https://medium.com/blockchainforscience/blockchain-for-science-con-2018-aftermath-83195f0cf325"),
        ("2020", t("ResearchHubが設立される", "ResearchHub is founded"), t("Coinbaseのブライアン・アームストロングとPatrick Joyceが共同創業。論文の議論や査読への貢献に、暗号資産で報いる。", "Co-founded by Coinbase’s Brian Armstrong and Patrick Joyce. It rewards contributions such as discussion and peer review with crypto."), "https://cmr.berkeley.edu/2025/11/can-decentralized-science-be-the-next-frontier-of-scientific-research/"),
        ("2021", t("長寿研究を支援するVitaDAOが始動", "VitaDAO launches to fund longevity research"), t("研究に参加者が資金を出し、知的財産を共同で持つDAO。", "A DAO whose members fund research and share ownership of the intellectual property.")),
        ("2021", t("Funding the Commonsが始まる", "Funding the Commons begins"), t("公共財に資金がめぐる仕組みを議論する国際イベント。", "An international event series on how to fund public goods.")),
        ("2021.08", t("創薬の知的財産を、初めてNFTとして取引", "First biopharma IP is transferred as an NFT"), t("MoleculeとVitaDAOが、コペンハーゲン大学の長寿研究に25万ドルを提供。DAOが大学の研究を支える先例になった。", "Molecule and VitaDAO fund longevity research at the University of Copenhagen with $250,000, setting a precedent for DAOs backing university research."), "https://medium.com/molecule-blog/announcing-the-first-biopharma-ipnft-transaction-a1ddd4c69d56"),
        ("2021.12", t("Nature誌にDeSciへの参加を呼びかける寄稿が掲載", "Nature publishes a call to join the DeSci movement"), t("Sarah Hamburgによる寄稿。HamburgはのちにDeSci Tokyo Conference 2023にも登壇。", "Written by Sarah Hamburg, who later spoke at DeSci Tokyo Conference 2023."), "https://www.nature.com/articles/d41586-021-03642-9"),
        ("2022.05", t("DeSci.Berlinを開催", "DeSci.Berlin is held"), t("Moleculeが主催し、科学者、開発者、投資家が2日間集まった。", "Hosted by Molecule, it brings scientists, developers and investors together for two days."), "https://molecule.xyz/blog/coming-together-for-desci-berlin"),
        ("2022.09", t("Gitcoinが初のDeSci助成ラウンドを実施", "Gitcoin runs its first DeSci grants round"), t("約2,300人が、82を超えるプロジェクトに約6.8万ドルを寄付。寄付した人の数が配分に効く、二次の資金配分を使った。", "About 2,300 donors give roughly $68,000 to more than 82 projects through quadratic funding, where the number of donors shapes the match."), "https://gitcoin.co/blog/gr15-results"),
        ("2022.09", t("バイオ分野のDAOを支援するbio.xyzが発表される", "bio.xyz is announced to support biotech DAOs"), "", "https://molecule.xyz/blog/bio-xyz"),
        ("2023.01", t("VitaDAOが410万ドルを調達", "VitaDAO raises $4.1 million"), t("ファイザーのベンチャー部門なども参加。", "Investors include Pfizer’s venture arm.")),
        ("2023.02", t("DeSci LabsがDeSci Nodesのベータ版を公開", "DeSci Labs releases DeSci Nodes in beta"), t("論文、データ、コードをひとまとまりの研究として公開できるツール。同年4月、DeSci LabsはDeSci Tokyo Conference 2023にも登壇。", "A tool for publishing papers, data and code as one connected piece of research. DeSci Labs spoke at DeSci Tokyo Conference 2023 that April."), "https://descilabs.substack.com/p/nodes-beta-release-the-next-generation"),
        ("2023.06", t("ResearchHubが500万ドルを調達", "ResearchHub raises $5 million"), "", "https://sg.finance.yahoo.com/news/coinbase-ceo-brian-armstrong-researchhub-150712331.html"),
        ("2024.11", t("Binance LabsがBIO Protocolに出資", "Binance Labs invests in BIO Protocol"), t("同社にとって初のDeSci投資。当時7つのバイオDAOを束ねていた。", "Its first DeSci investment. BIO was then running seven biotech DAOs."), "https://www.theblock.co/news/deals/2024-11-08-binance-labs-desci-investment-bio-protocol-325185"),
        ("2024.12", t("Nature誌が、査読に報酬を払うResearchHubを紹介", "Nature reports on ResearchHub paying peer reviewers"), t("査読1件につき150ドル相当のトークンを支払う。換金の手間などの課題も報じられた。", "Reviewers receive tokens worth $150 per review. The report also raises issues such as the difficulty of cashing out."), "https://cointelegraph.com/news/desci-project-researchhub-featured-on-major-scientifc-journal"),
        ("2025.05", t("VitaDAOが支援した企業の新薬候補が、臨床試験に入る", "A drug candidate from a VitaDAO-backed company enters clinical trials"), t("2021年にVitaDAOが35万ドルを支援したRubedo Life Sciences。老化した細胞を標的とする塗り薬の第1相試験で、最初の患者に投与した。", "Rubedo Life Sciences, which VitaDAO backed with $350,000 in 2021, doses the first patient in a Phase 1 trial of a topical drug targeting senescent cells."), "https://www.businesswire.com/news/home/20250522955270/en/Rubedo-Life-Sciences-Announces-First-Patient-Dosed-with-Lead-Drug-Candidate-RLS-1496-the-First-GPX4-Modulator-Targeting-Pathologic-Senescent-Cells-To-Enter-Phase-1-Clinical-Trial"),
        ("2026.09", t("Bio ProtocolがOpen Science Indexを公開", "Bio Protocol launches the Open Science Index"), t("公開時点で6,720件の研究資源を収録した索引。", "An index covering 6,720 research resources at launch."), "https://www.bio.xyz/blog/bio-protocol-september-2026-open-science-and-desci-updates"),
    ]
    tokyo = [
        ("2022.02", t("日本でDeSciの紹介が始まる", "DeSci is introduced in Japan"), t("濱田太陽がSarah HamburgのDeSci入門記事を日本語で要約して発信。DeSci Tokyoの構想につながる。", "Hiro Taiyo Hamada shares a Japanese summary of Sarah Hamburg’s introduction to DeSci, which leads to the idea of DeSci Tokyo."), NOTE),
        ("2023.03", t("academistでクラウドファンディングを実施", "Crowdfunding on academist"), t("114人から2,348,999円の支援が集まる。", "114 people contribute ¥2,348,999."), "https://academist-cf.com/projects/290"),
        ("2023.04", t("DeSci Tokyo Conference 2023を開催", "DeSci Tokyo Conference 2023"), t("東京・渋谷に150名以上が参加。", "More than 150 people take part in Shibuya, Tokyo."), to(CONF)),
        ("2023", t("DeSci.Berlin 2023で発表", "Presented at DeSci.Berlin 2023")),
        ("2023.11", t("DeSci Labsとのミートアップを開催", "Meetup with DeSci Labs"), "", report(3326)),
        ("2024.02", t("DAO UTokyo Conference 2024を共催", "Co-hosted DAO UTokyo Conference 2024")),
        ("2024.03", t("『情報の科学と技術』に論文を掲載", "Article published in a Japanese information science journal"), t("「分散型科学が拓く新たなエコシステム：DeSci.Tokyoが果たす役割」", "On the new ecosystem opened up by decentralized science and the role of DeSci Tokyo (in Japanese)."), "https://doi.org/10.18919/jkg.74.3_86"),
        ("2024.07", t("Code for JapanとDigDAOの助成実験を支援", "Supported a grants experiment by Code for Japan and DigDAO"), t("市民の投票で資金を配分するしくみの実験に、資金を寄付。", "Donated funds to an experiment in which citizens’ votes decide how money is distributed."), "https://note.com/descitokyo/n/nfe8c4e162fc9"),
        ("2024.07", t("Funding the Commons Tokyo 2024を共同開催", "Co-organized Funding the Commons Tokyo 2024"), t("国連大学で2日間。準備は2023年6月から始まった。", "Two days at United Nations University, after preparations that began in June 2023."), to(FTC)),
        ("2025.02", t("BIO protocol、Merito NetworkとDeSci Tokyo dayを開催", "DeSci Tokyo day with BIO Protocol and Merito Network"), "", "https://luma.com/5y2n4ii1"),
        ("2025.09", t("noteでDeSciの解説記事の連載を始める", "Started a series of articles on DeSci on note"), "", "https://note.com/descitokyo"),
        ("2026.02", t("日本のDeSciコミュニティの調査論文を公開", "Published a survey of Japan’s DeSci community"), t("研究者・技術者37名への調査をまとめたプレプリント。", "A preprint based on a survey of 37 researchers and engineers."), "https://doi.org/10.31222/osf.io/yxj53_v1"),
    ]
    site = t("サイトを見る", "Website")
    def line(s, items): return f'<div><h2 class="t3" style="padding-bottom:16px">{s}</h2>{"".join(row(*i) for i in items)}</div>'
    return "".join([
        f'<section class="dark"><div class="wrap stack g20" style="padding-block:72px"><h1 class="t1">{t("DeSciと、<br>DeSci Tokyoの歩み", "The story of DeSci<br>and DeSci Tokyo")}</h1><p class="lead">{t("科学の資金、論文、データ、評価のしくみを、より開かれたものへ。世界で始まった分散型科学（DeSci）の流れと、東京での取り組みをたどります。", "Opening up how science is funded, published, shared and evaluated. This page follows decentralized science (DeSci) around the world and our work in Tokyo.")}</p></div></section>',
        sec(split(h2(t("DeSciとは", "What is DeSci?")), "<p>" + t("DeSci（Decentralized Science、分散型科学）は、ブロックチェーンなどWeb3の技術を使い、研究のしくみをつくり直そうとする動きです。", "DeSci (decentralized science) is a movement to rebuild how research works, using blockchain and other Web3 technologies.") + "</p><p>"
                  + t("助成金競争の激化、研究開発コストの増大、再現性の課題。こうした科学の問題に、インセンティブの再設計から取り組みます。", "Fiercer competition for grants, rising R&amp;D costs, problems with reproducibility: DeSci takes these on by redesigning incentives.") + "</p>")
            + cols(4, [point(t("資金調達", "Funding"), t("DAOや新しい寄付のしくみで、研究に資金が届く経路を増やす。", "Open more routes for money to reach research, through DAOs and new kinds of giving.")),
                       point(t("公開と査読", "Publishing and review"), t("論文を開かれた形で公開し、査読の貢献にも報いる。", "Publish openly and reward the work of peer review.")),
                       point(t("再現性", "Reproducibility"), t("データや解析の過程を記録し、誰でも確かめられるようにする。", "Record data and analysis so that anyone can check them.")),
                       point(t("知財とデータ", "IP and data"), t("研究の成果やデータの権利を、研究者や参加者も持てるようにする。", "Let researchers and participants hold rights to results and data."))]), gap="g56"),
        sec(cols(2, [line(t("世界のDeSci", "DeSci around the world"), world), line("DeSci Tokyo", tokyo)]), "soft"),
        sec(f'<div class="stack g12">{h2(t("世界の主な取り組み", "Key projects around the world"))}<p class="muted">{t("資金、出版、知財など、それぞれ違う入り口から科学のしくみに取り組んでいます。", "Each takes on the system of science from a different angle: funding, publishing, IP and more.")}</p></div>'
            + cols(3, [point("VitaDAO", t("長寿研究に特化したDAO。参加者の投票で、支援する研究や企業を決める。", "A DAO for longevity research. Members vote on which projects and companies to support."), (site, "https://www.vitadao.com/")),
                       point("Molecule", t("研究の知的財産をIP-NFTにして、研究資金を集めるしくみをつくる。DeSci.Berlinの主催者。", "Turns research IP into IP-NFTs to raise research funding. Host of DeSci.Berlin."), (site, "https://www.molecule.xyz/")),
                       point("Bio Protocol", t("分野ごとのバイオDAOの立ち上げと資金集めを支える。", "Helps launch and fund biotech DAOs, each focused on its own field."), (site, "https://www.bio.xyz/")),
                       point("DeSci Labs", t("論文、データ、コードをつないで公開する「DeSci Nodes」を開発する。", "Builds DeSci Nodes, which publishes papers, data and code together."), (site, "https://www.desci.com/")),
                       point("ResearchHub", t("論文の議論、査読、研究資金の募集を開かれた場で行い、貢献にトークンで報いる。", "An open place to discuss papers, review and raise funds, rewarding contributions with tokens."), (site, "https://www.researchhub.com/")),
                       point("Gitcoin", t("公共財への寄付を集めるプラットフォーム。2022年からDeSciの助成ラウンドも行った。", "A platform for funding public goods. It has also run DeSci grants rounds, starting in 2022."), (site, "https://gitcoin.co/"))])),
        sec(split(h2(t("いま残る課題", "Open challenges")), "<p>" + t("DeSciはまだ実験の途中です。期待だけでなく、課題も見ながら進める必要があります。", "DeSci is still an experiment. It needs a clear view of its problems as well as its promise.") + "</p>"
                  + cols(2, [point(t("トークンの価格変動", "Volatile tokens"), t("相場が下がると、研究の資金も集まりにくくなる。", "When markets fall, raising money for research gets harder too.")),
                             point(t("意思決定の偏り", "Uneven governance"), t("トークンを多く持つ人に、投票の力が集まりやすい。", "Voting power tends to gather with the largest token holders.")),
                             point(t("制度と法律", "Law and institutions"), t("DAOの法的な位置づけや、知財とトークンの扱いが定まっていない。", "The legal status of DAOs, and how to treat IP and tokens, remain unsettled.")),
                             point(t("研究成果の実証", "Proof of results"), t("規模は従来の研究資金に比べて小さく、臨床での成果はこれから問われる。", "The scale is small next to conventional funding, and clinical results are yet to be proven."))])
                  + links((t("参考：P05「Decentralized Science in Biomedicine」（英語、2025年）", "Source: P05, Decentralized Science in Biomedicine (2025)"), "https://www.p05.org/decentralized-science-in-biomedicine-trials-tokens-and-tribulations/"))), "soft"),
        sec(h2(t("DeSci Tokyoの<br>背景にある考え", "Ideas behind DeSci Tokyo")) + cols(3, [
            point(t("公共財とコモンズ", "Public goods and the commons"), t("科学の知識を社会の共有財産として捉え、支える資金がめぐり続ける仕組みを考える。Funding the Commonsとの連携の土台です。", "We see scientific knowledge as shared wealth and look for ways to keep funding it. This is the basis of our work with Funding the Commons.")),
            point(t("Plurality（多元性）", "Plurality"), t("グレン・ワイルやオードリー・タンが提唱。違いを超えて協力するために技術を使うという考え方です。", "Proposed by Glen Weyl and Audrey Tang: using technology to cooperate across difference.")),
            point(t("なめらかな社会", "The smooth society"), t("鈴木健の『なめらかな社会とその敵』による、分断をやわらげる社会の構想。Pluralityと多くの問題意識を共有しています。", "A vision of a society that softens divisions, from Ken Suzuki’s book Nameraka na shakai to sono teki. It shares many concerns with Plurality."))])
            + btns(btn(t("ミッションを読む", "Read our mission"), to(MISSION)), btn(t("noteを読む", "Read our note (Japanese)"), "https://note.com/descitokyo", True))),
        join(),
    ])


def mission():
    def value(n, title, body, items):
        return split(f'<p class="e2" style="color:var(--accent)">{n}</p><h3 class="t2" style="margin-top:8px">{title}</h3>',
                     f'<p style="font-size:17px">{body}</p><div><h4 style="font-size:14px;padding-bottom:8px" class="muted">{t("これまでの取り組み", "What we have done")}</h4>{"".join(row(*i) for i in items)}</div>')
    return "".join([
        f'<section class="dark"><div class="wrap stack g20" style="padding-block:88px">{kick(t("ミッション", "Mission"))}<h1 class="t1">{t("研究の未来を、<br>切りひらく。", "Explore the future<br>of research.")}</h1><p class="lead">{t("DeSci Tokyoは、研究の新しい組織、インフラ、エコシステムを探り、東京から実践します。", "DeSci Tokyo explores new types of organizations, infrastructure and ecosystems for research, and puts them into practice from Tokyo.")}</p></div></section>',
        sec(split(h2(t("なぜ、いま<br>変えるのか", "Why change now")), '<p style="font-size:17px">' + t("科学は、社会を支える公共の知識を生み出してきました。しかし、その科学を支えるしくみには無理が重なっています。", "Science creates the public knowledge that society rests on. But the system that supports science is under strain.") + '</p><p style="font-size:17px">'
                  + t("私たちは、研究者個人の努力だけに頼らず、しくみそのものを見直すことが必要だと考えています。", "We believe the answer is not to ask more of individual researchers, but to rethink the system itself.") + "</p>")
            + cols(3, [point(t("再現性の危機", "The replication crisis"), t("発表された結果を、ほかの研究者が確かめられないことがある。", "Published results cannot always be confirmed by other researchers.")),
                       point(t("増え続ける研究開発コスト", "Rising R&amp;D costs"), t("研究にかかる費用が増え、挑戦できる人や場所が限られていく。", "As research gets more expensive, fewer people and places can take part.")),
                       point(t("激しくなる資金の競争", "Fiercer competition for funding"), t("助成金をめぐる競争が激しくなり、研究に使う時間と自由が削られる。", "Competing for grants eats into the time and freedom to do research."))]), gap="g56"),
        sec(h2(t("研究者に届ける、<br>3つの価値", "Three things we offer researchers"))
            + value("01", t("つながる研究室", "Virtual labs"), t("多様な研究者がインターネットを通じて協力する、バーチャルラボを広げます。所属や国境を越えて、同じ問いに取り組める場をつくります。", "We promote virtual labs where diverse researchers collaborate through the internet, working on shared questions across institutions and borders."),
                    [("2023.04", t("DeSci Tokyo Conference 2023に、国内外の研究者や起業家が集まる", "Researchers and founders from Japan and abroad meet at DeSci Tokyo Conference 2023"), "", to(CONF)),
                     ("2024.07", t("Funding the Commons Tokyo 2024を共同開催", "Co-organized Funding the Commons Tokyo 2024"), "", to(FTC))])
            + value("02", t("開かれた<br>研究インフラ", "Decentralized infrastructure"), t("データの共有と知的財産のやりとりを早める、分散型のインフラを支えます。研究の過程と成果を、確かめられ、使い続けられる形で残します。", "We support decentralized infrastructure that speeds up data sharing and IP exchange, so that research can be checked and reused."),
                    [("2023.11", t("研究の公開ツールを開発するDeSci Labsとミートアップを開催", "Meetup with DeSci Labs, developer of open publishing tools"), "", report(3326)),
                     ("2024.03", t("分散型科学のエコシステムについて『情報の科学と技術』に論文を掲載", "Article on the DeSci ecosystem in a Japanese information science journal"), "", "https://doi.org/10.18919/jkg.74.3_86")])
            + value("03", t("新しい研究の<br>組織と資金", "New organizations and funding"), t("営利と非営利の両方で、研究を担う新しい組織の形をつくります。市民、企業、財団が研究を支える道を増やします。", "We create new forms of for-profit and non-profit research organizations, and open more ways for citizens, companies and foundations to support research."),
                    [("2023.03", t("114人の支援を受け、クラウドファンディングで活動を始める", "Started with crowdfunding from 114 supporters"), "", "https://academist-cf.com/projects/290"),
                     ("2024.07", t("市民の投票で資金を配分する、DigDAOの助成実験を支援", "Supported DigDAO’s experiment in citizen-directed funding"), "", "https://note.com/descitokyo/n/nfe8c4e162fc9")]), "soft", "g56"),
        sec(h2(t("これから目指すこと", "Where we are heading")) + cols(3, [
            point(t("研究者のギルドをつくる", "Build a guild of researchers"), t("海外の研究者、市民研究者、企業の研究者が集まる場を育て、支える。", "Grow and support a place for international, citizen and corporate researchers.")),
            point(t("研究と企業、資金をつなぐ", "Connect research, companies and funding"), t("ギルドと企業のマッチングや、グラントDAOの支援で機会を増やす。", "Create opportunities by matching the guild with companies and supporting grant DAOs.")),
            point(t("分散型の技術で研究を進める", "Advance research with decentralized technology"), t("新しい技術の活用を促し、国内外の研究をつなぐハブになる。", "Encourage the use of new technology and be a hub linking research in Japan and abroad."))])
            + btns(btn(t("これまでの歩みを見る", "See our history"), to(HIST)), btn(t("最新の動画を見る", "Watch our latest videos"), YT + "@descitokyo", True))),
        join(),
    ])


FONTS = "https://fonts.googleapis.com/css2?family=Anton&family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans+JP:wght@400;500;700&family=Noto+Sans+JP:wght@900&display=swap"


def page(path, title, desc, body):
    out_ja = f"{path}/" if path else ""
    out_en = "en/" + (f"{EN_DIR[path]}/" if path else "")
    here = out_ja if LANG == "ja" else out_en
    root = "../" * here.count("/") or "./"
    lang_home = "../" if path else "./"
    nav = "".join(f'<a href="{h}"{" aria-current=page" if p and p == path else ""}>{s}</a>' for s, h, p in [
        (t("ミッション", "Mission"), to(MISSION), MISSION), (t("最新動画", "Videos"), "{h}#videos", None), ("Funding the Commons Tokyo", to(FTC), FTC),
        ("Conference 2023", to(CONF), CONF), (t("DeSciの歩み", "History"), to(HIST), HIST)])
    nav += t(f'<a class="lang" lang="en" hreflang="en" href="{{r}}{out_en}">English</a>', f'<a class="lang" lang="ja" hreflang="ja" href="{{r}}{out_ja}">日本語</a>')
    foot = "".join(f'<a href="{h}">{s}</a>' for s, h in [("YouTube", YT + "@descitokyo"), ("X (Twitter)", X), ("note", "https://note.com/descitokyo"), ("Discord", DISCORD)])
    html = f"""<!doctype html>
<html lang="{LANG}">
<head>
<meta charset="utf-8">
{HTTPS_JS}
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="icon" href="{{r}}assets/favicon.png">
<link rel="canonical" href="{SITE}{here}">
<link rel="alternate" hreflang="ja" href="{SITE}{out_ja}">
<link rel="alternate" hreflang="en" href="{SITE}{out_en}">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONTS.replace('&', '&amp;')}">
<link rel="stylesheet" href="{{r}}assets/style.css">
</head>
<body>
<header><div class="wrap"><a class="logo" href="{{h}}"><img src="{{r}}assets/logo-black.svg" alt="DeSci Tokyo"></a><nav aria-label="{t('メイン', 'Main')}">{nav}</nav></div></header>
<main>
{body}
</main>
<footer class="dark"><div class="wrap"><a class="logo" href="{{h}}"><img src="{{r}}assets/logo-white.svg" alt="DeSci Tokyo"></a><nav aria-label="{t('リンク', 'Links')}">{foot}</nav></div></footer>
</body>
</html>
"""
    out = ROOT / here / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html.replace("{r}", root).replace("{h}", lang_home), encoding="utf-8")


for LANG in ("ja", "en"):
    page("", "DeSci Tokyo", t("分散した科学で、知を豊かにする。DeSci Tokyoの公式サイト。", "Enriching knowledge through decentralized science. The official site of DeSci Tokyo."), home())
    page(MISSION, t("ミッション | DeSci Tokyo", "Mission | DeSci Tokyo"), t("研究の未来を切りひらく。DeSci Tokyoのミッションと取り組み。", "Explore the future of research: the mission of DeSci Tokyo."), mission())
    page(FTC, t("Funding the Commons Tokyo 開催レポート | DeSci Tokyo", "Funding the Commons Tokyo report | DeSci Tokyo"), t("Funding the CommonsとDeSci Tokyoが共同開催した2日間の記録。", "Two days organized together by Funding the Commons and DeSci Tokyo."), ftc())
    page(CONF, "DeSci Tokyo Conference 2023 | DeSci Tokyo", t("2023年4月に東京・渋谷で開いたカンファレンスの講演動画と記録。", "Talks and records from the April 2023 conference in Shibuya, Tokyo."), conf())
    page(HIST, t("DeSciとDeSci Tokyoの歩み | DeSci Tokyo", "The story of DeSci and DeSci Tokyo | DeSci Tokyo"), t("分散型科学（DeSci）の流れと、DeSci Tokyoの取り組みの年表。", "A timeline of decentralized science and the work of DeSci Tokyo."), history())


def redirect(old, new):
    """以前の公式サイトの URL から、対応する新しいページへ送る。"""
    out = ROOT / old / "index.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(f'<!doctype html>\n<html lang="ja"><head><meta charset="utf-8">{HTTPS_JS}<title>DeSci Tokyo</title><meta name="robots" content="noindex">\n'
                   f'<meta http-equiv="refresh" content="0; url=../{new}/"></head><body><p><a href="../{new}/">DeSci Tokyo</a></p></body></html>\n', encoding="utf-8")


redirect("desci-ftc-tokyo", "en/" + EN_DIR[FTC])
redirect("descitokyo2023", CONF)

(ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
    f"<url><loc>{SITE}{u}</loc></url>\n" for p in EN_DIR for u in (f"{p}/" if p else "", "en/" + (f"{EN_DIR[p]}/" if p else ""))) + "</urlset>\n", encoding="utf-8")
(ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n", encoding="utf-8")
