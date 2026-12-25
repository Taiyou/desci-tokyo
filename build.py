"""DeSci Tokyo のサイトを HTML に書き出す。使い方: python3 build.py"""
from pathlib import Path

ROOT = Path(__file__).parent
YT = "https://www.youtube.com/"
FTC, CONF, HIST = "desci-ftc-tokyo-ja", "descitokyo-conference-2023", "desci-history"
NOTE = "https://note.com/hirotaiyohamada/n/nc81587ae258c"


def watch(i): return f"{YT}watch?v={i}"
def playlist(i): return f"{YT}playlist?list={i}"
def thumb(i): return f"https://i.ytimg.com/vi/{i}/{'sddefault' if i == 'IJvvFBNiA8o' else 'maxresdefault'}.jpg"
def btn(t, h, line=False): return f'<a class="btn{" line" if line else ""}" href="{h}">{t}</a>'
def btns(*b): return f'<div class="btns">{"".join(b)}</div>'
def kick(t): return f'<p class="kick">{t}</p>'
def cols(n, items, extra=""): return f'<div class="cols c{n} {extra}">{"".join(items)}</div>'
def sec(body, cls="", gap="g40", id_=""):
    return f'<section class="{cls}"{f" id={id_}" if id_ else ""}><div class="wrap sec stack {gap}">{body}</div></section>'
def split(a, b, cls=""): return f'<div class="split {cls}"><div>{a}</div><div class="stack g20">{b}</div></div>'
def bar(a, b): return f'<div class="bar">{a}{b}</div>'
def h2(t): return f'<h2 class="t2">{t}</h2>'
def point(t, b): return f'<div class="point"><h3>{t}</h3><p>{b}</p></div>'


def card(i, title, who=None):
    if who is None:
        return f'<a class="card who" href="{watch(i)}"><img loading="lazy" src="{thumb(i)}" alt=""><span>{title}</span></a>'
    return f'<a class="card" href="{watch(i)}"><img loading="lazy" src="{thumb(i)}" alt=""><b>{title}</b><span>{who}</span></a>'


def row(date, title, body="", href="", by=""):
    inner = (f'<time>{date}</time><div><b>{title}</b>' + (f"<small>{by}</small>" if by else "")
             + (f"<p>{body}</p>" if body else "") + "</div>")
    return f'<a class="row" href="{href}">{inner}</a>' if href else f'<div class="row">{inner}</div>'


def links(*items):
    return '<span class="links">' + "".join(f'<a href="{h}">{t}</a>' for t, h in items) + "</span>"


def facts(items):
    return '<dl class="facts cols c4 keep">' + "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in items) + "</dl>"


KEY = f'<img class="wide" src="{thumb("hilCKQAtD-U")}" alt="Funding the Commons Tokyo × DeSci Tokyo 東京のキービジュアル">'


def home():
    old_table = [
        ("Distribution of funds is determined by the public using mechanisms such as quadratic donations or DAOs", "Small, closed, centralized groups control the distribution of funds."),
        ("You collaborate with peers from all over the globe in dynamic teams", "Funding organizations and home institutions limit your collaborations"),
        ("Funding decisions are made online and transparently. New funding mechanisms are explored.", "Funding decisions are made with a long turnaround time and limited transparency. Few funding mechanisms exist"),
        ("Sharing laboratory services is made easier and more transparent using Web3 technology", "Sharing laboratory resources is often slow and opaque."),
        ("New models for publishing can be developed that use Web3 primitives for trust, transparency and universal access", "You publish through established pathways frequently acknowledged as inefficient, biased and exploitative"),
        ("You can earn tokens and reputation for peer-reviewing work", "Your peer-review work is unpaid, benefiting for-profit publishers."),
        ("You own the intellectual property (IP) you generate and distribute it according to transparent terms", "Your home institution owns the IP you generate. Access to the IP is not transparent"),
        ("Sharing all of the research, including the data from unsuccessful efforts, by having all steps on-chain.", "Your home institution owns the IP you generate. Access to the IP is not transparent"),
    ]
    prog = "https://academist-cf.com/projects/290/progresses"
    reports = [("2026.02.27", "日本のDeSciコミュニティ37名への調査を論文として公開", 4907), ("2024.04.30", "支援者とのオンラインミートアップを開催", 3654),
               ("2024.03.01", "『情報の科学と技術』にDeSci Tokyoの役割を寄稿", 3518), ("2023.12.28", "2023年の活動報告", 3389), ("2023.11.25", "DeSci Labsとのイベントを開催", 3326)]
    return "".join([
        '<section><div class="wrap stack g20" style="padding-block:72px 96px"><h1 class="t1">科学を分散化し、<br>人類の知を広げる。</h1><p class="lead muted" lang="en">DeSci Tokyo pushes the boundaries of human knowledge by decentralizing science.</p></div></section>',
        sec(bar(f'<div class="stack g12">{kick("YouTube")}{h2("最新動画")}</div>', btn("チャンネルを見る", YT + "@descitokyo"))
            + f'<a class="feature" href="{watch("DCXE1KDsabY")}"><img src="{thumb("DCXE1KDsabY")}" alt=""><div><span class="tag">最新</span><h3 class="t3">計算資源の集中が招く研究危機</h3><p class="muted">自然哲学者・スマートニュース創業者の鈴木健さんに聞く、巨大資本の独占と科学のこれから（前編）</p></div></a>'
            + cols(4, [card("MFUoskoEvgc", "1万台のロボットが研究を代行する時代", "神田元紀（東京科学大学）前編"), card("FvyRls2B1Wg", "AIとロボットによる「科学の自動化と民主化」", "神田元紀（東京科学大学）後編"),
                       card("XO7JcVdVwsY", "暗号資産は日本の研究を救うか", "ブランドン・ポッシン（Merito Network CEO）"), card("MGYjYOFlBqQ", "なぜ脱毛症の研究にお金が集まらないのか", "濱田太陽（DeSci Tokyo）")]), "soft", id_="videos"),
        sec(split(KEY, kick("2024.07.24–25　国連大学") + '<h2 class="e2">Funding the Commons Tokyo 2024</h2><p>公共財とコモンズへの資金循環を議論する国際会議を、Funding the CommonsとDeSci Tokyoが連携して東京で開催しました。</p>'
                  + btns(btn("開催レポートを見る", f"{{r}}{FTC}/"), btn("講演を再生リストで見る", playlist("PLRynlpfeHuh8"), True)), "even")
            + cols(4, [card("IJvvFBNiA8o", "よりよい未来へ、橋をかける", "公式ムービー"), card("hDupiDLHFC8", "4分でわかるFunding the Commons Tokyo", "公式の振り返り動画（英語）"),
                       card("EH1flLLI3SU", "サプライズゲストからの挨拶", "小池百合子（東京都知事）"), card("CjwyCt9LZvI", "Pluralityのためのデザイン", "オードリー・タン、グレン・ワイル、Hirokazu Nishio")]), "dark", "g56"),
        sec('<img src="{r}assets/speakers.jpg" alt="DeSci Tokyo Conference 2023の登壇者">'
            + bar(f'<div class="stack g12" style="max-width:640px">{kick("2023.04.16")}{h2("DeSci Tokyo Conference 2023")}<p class="muted">国内外の研究者や起業家が登壇したカンファレンス。講演は日本語の説明付きで公開しています。</p></div>',
                  btns(btn("講演を見る", playlist("PL3Lf0SwbaXMhX8OTiBf9HYeKngHaRa0kR")), btn("カンファレンスのページ", f"{{r}}{CONF}/", True))), gap="g32"),
        sec('<div class="split" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,420px),1fr))"><div class="stack g20">' + kick("academist") + h2("114人の支援から<br>始まりました")
            + "<p>2023年3月、DeSci Tokyoは学術系クラウドファンディングacademistで立ち上げ資金を募り、開始から6時間弱で目標を達成しました。支援はDeSci Tokyo Conference 2023の開催と、その後の活動につながっています。</p>"
            + cols(2, ['<p class="num small muted"><b style="color:var(--ink)">234%</b>達成率（目標100万円）</p>', '<p class="num small muted"><b style="color:var(--ink)">約235万円</b>支援総額</p>'], "keep")
            + btns(btn("プロジェクトを見る", "https://academist-cf.com/projects/290")) + '</div><div style="--d:104px"><h3 style="padding-bottom:12px;font-size:20px">その後の活動報告</h3>'
            + "".join(row(d, t, href=f"{prog}/{n}?lang=ja") for d, t, n in reports) + f'<p style="border-top:1px solid var(--line);padding-top:16px"><a href="{prog}"><b>すべての活動報告を見る</b></a></p></div></div>', "soft"),
        '<div lang="en">',
        sec(split('<img loading="lazy" src="{r}assets/talk.jpg" alt="DeSci.Berlinでの発表の様子">', h2("Roles of DeSci Tokyo") + "<p>The role of DeSci Tokyo is to support researchers and research organizations with decentralized systems. The mission of DeSci Tokyo is to invent the future of research.</p>"
                  + "".join(f'<div><h3>{t}</h3><ul class="bul">{"".join(f"<li>{x}</li>" for x in l)}</ul></div>' for t, l in [
                      ("An international hub for DeSci", ["Create an international hub for new research ecosystem", "Aim to construct a resilient research ecosystem by promoting global research."]),
                      ("Support for data sharing and technological transfer", ["Support groups and organizations for real world data and IP sharing.", "Accelerate innovations by efficient R&amp;Ds"]),
                      ("Build a new form of research ecosystem", ["Propose and support a new form of supporting research with industry and philanthropy.", "New funding system for researchers"])])
                  + btns(btn("Read Article", "https://note.com/descitokyo/n/n23fb4f8694d3", True)), "even")
            + cols(2, [point("Community", "DeSci Tokyo is the community hub for scientists, companies, and institutions. We provide cutting-of-edge knowledge and collaboration beyond area."),
                       point("Research &amp; Developing", "we aim for a more effective trade of information and money. we are now, experimenting with some projects: funding for public goods, and data sharing for researchers.")]), gap="g56"),
        sec(split(h2("Curated Article"), "<div>" + "".join(f'<p class="org"><a href="{h}">{t}</a></p>' for t, h in [
            ("Emerging Trends in Decentralized Science (DeSci) in Japan", "https://mirror.xyz/hirotaiyohamada.eth/3rNTPZLm3mRIysZ8tVvYwE5uP8aPp5N4L2egEzgtJP0"),
            ("DeSci Tokyo as an exploratory hub for new forms of science", "https://note.com/descitokyo/n/n23fb4f8694d3"),
            ("DeSci (分散型サイエンス)とは何か? DeSciを求める科学者の背景 ver 1.0", "https://note.com/hirotaiyohamada/n/n82e5c7d22c31")]) + "</div>"), "soft"),
        sec(h2("What is decentralized science (DeSci)?") + cols(3, [
            point("Infrastructure of Science", "Decentralized science (DeSci) is a movement that aims to build public infrastructure for funding, creating, reviewing, crediting, storing, and disseminating scientific knowledge fairly and equitably using the Web3 stack."),
            point("Open Ecosystem", "DeSci aims to create an ecosystem where scientists are incentivized to openly share their research and receive credit for their work while allowing anyone to access and contribute to the research easily. DeSci works off the idea that scientific knowledge should be accessible to everyone and that the process of scientific research should be transparent."),
            point("New form of funding, organization", "Decentralized science allows for more diverse funding sources (from DAOs, quadratic donations to crowdfunding and more), more accessible data and methods, and by providing incentives for reproducibility")])
            + '<div class="stack g20">' + '<h3 class="t3">Difference Between Decentralized Science and Traditional Science</h3><p>An article from Ethereum Foundation summarizes a list of key problems in science and how decentralized science can help to address these issues.</p>'
            + btns(btn("Read Original Article", "https://ethereum.org/en/desci/", True)) + "<table><thead><tr><th>Decentralized Science</th><th>Traditional Science</th></tr></thead><tbody>"
            + "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in old_table) + "</tbody></table></div>", gap="g56"),
        sec(split('<img loading="lazy" src="{r}assets/digdao.webp" alt="DigDAO マッチングドネーション">', h2("Public Goods funding via Quadratic Funding on fiat currency") + "<p>We're experimenting with new forms of funding for public goods. DeSci Tokyo supports the \"DigDAO Matching donation project\" which is kind of like crowdfunding for public goods via Quadratic Funding.</p>"
                  + btns(btn("details", "https://donation.digdao.jp/", True)), "even"), "soft"),
        sec(cols(2, [f'<div class="stack g12"><h2 class="t3">{t}</h2><p class="muted">{b}</p>{btns(btn(l, h, True))}</div>' for t, b, l, h in [
            ("Join the community", "Here is our Discord community. Please Join in us!", "Discord", "https://discord.com/invite/E9NgFuzee4"),
            ("Follow us", "We update information here.", "X (Twitter)", "https://twitter.com/descitokyo")]]), "dark"),
        "</div>",
    ])


def ftc():
    def day(d, t, items):
        return f'<div><p class="e2">{d}</p><h3 style="margin:12px 0 20px;font-size:20px;line-height:1.5">{t}</h3><ul class="list">{"".join(f"<li>{x}</li>" for x in items)}</ul></div>'
    spread = [
        row("2025.02", "Plurality Tokyo Namerakaigi", "運営に携わった濱田太陽、守慎哉、高木俊輔が、鈴木健の司会でFunding the Commons Tokyoを振り返った。", "https://luma.com/la5o61jn", "共催：Plurality Tokyo、なめら会議"),
        row("2025.05", "書籍『PLURALITY』日本語版", "著者の2人は当日の登壇者。鈴木健が解説を、濱田太陽が一節を担当した。", "https://cybozushiki.cybozu.co.jp/books/plurality/", "オードリー・タン、E・グレン・ワイル著／サイボウズ式ブックス"),
        row("2025.10", "kuu village", "奈良・月ヶ瀬で開かれた1週間のポップアップビレッジ。登壇者の林篤志、運営に携わった守慎哉、パートナーのCode for Japanの関治之の会話から始まった。", "https://greenz.jp/2025/12/01/kuuvillage/", "主催：Local Coop大和高原"),
        row("2026.02", "プルーラリティ・なめらかな社会研究センター（PRANCE）", "民主主義の課題に、なめらかな社会とPluralityの考え方から取り組む研究センター。登壇者の鈴木健が2026年2月から共同代表を務める。"
            + links(("センターのページ", "https://www.keio.ac.jp/ja/org/kgri/project/2025/I25-12/"), ("YouTube", YT + "@prance_official")), by="慶應義塾大学KGRI"),
        row("2026.10", "国際シンポジウム「リバースアラインメント：多元的社会はAIを受容できるか」", "AIを受け入れるために、社会の側がどう変わるべきかを問う。特別講演はグレン・ワイル、ビデオメッセージはオードリー・タン。"
            + links(("シンポジウムのページ", "https://www.keio.ac.jp/ja/org/kgri/event/20260918-01/"), ("Reverse Alignment", "https://reversealignment.jp/")), by="主催：PRANCE"),
    ]
    return "".join([
        sec(f'<div class="stack g20">{kick("開催レポート")}<h1 class="e1">Funding the Commons Tokyo × DeSci Tokyo</h1><p class="lead">Funding the CommonsとDeSci Tokyoが連携し、公共財と科学の新しい支え方を東京で議論した2日間。</p>'
            + btns(btn("講演を再生リストで見る", playlist("PLRynlpfeHuh8")), btn("公式イベントページ", "https://www.fundingthecommons.io/events/tokyo-2024/", True)) + "</div>" + KEY
            + facts([("日程", "2024年7月24日・25日"), ("会場", "国連大学（東京・渋谷）"), ("テーマ", "Regeneration（再生）"), ("録画", "YouTubeで公開中")]), "dark"),
        sec(split(h2("なぜ、一緒に<br>開いたのか"),
                  "<p>Funding the Commonsは、公共財やコモンズに資金がめぐる仕組みを議論するため、2021年から世界各地で開かれてきたイベントです。DeSci Tokyoは、東京から分散型サイエンスの実践と普及に取り組んでいます。</p>"
                  "<p>科学もまた、社会を支える公共財です。2つのコミュニティが組み、Plurality Tokyoを日本のパートナーに迎えて、東京での開催が実現しました。</p>"
                  "<p>DeSci Tokyoは共同開催パートナーとして、スポンサー集めや会場の手配などの運営と、1日目を中心とした登壇者の招致を担いました。準備が始まったのは2023年6月。事前登録は304名を超えました。</p>"
                  + btns(btn("開催までの894日を読む（note）", NOTE, True)))
            + cols(3, [point("世界の取り組みを日本へ", "世界のDeSciや公共財の取り組みを、日本に紹介する。"), point("人と人をつなぐ", "世界で活動するプレイヤーと、日本のプレイヤーをつなぐ。"),
                       point("日本の思想を世界へ", "なめらかな社会、Local Coop、社会的共通資本など、日本の実践と思想を世界に伝える。")]), gap="g56"),
        sec(h2("2日間のテーマ") + cols(2, [day("7/24", "分散型サイエンスと、新しい研究エコシステム", ["AI × Blockchain", "オープンサイエンス", "新たなファンディング", "Science of Science"]),
                                     day("7/25", "公共財とコモンズを再生する仕組み", ["メカニズムデザイン", "デジタルデモクラシー", "地方創生", "OSSへの資金援助"])]), "soft"),
        sec(bar(h2("講演を見る"), btn("ほかの講演も見る", playlist("PL3C6eF-zu5AYohNL1ZgOBqlwwJ29x-lTO"), True)) + cols(3, [
            card("EH1flLLI3SU", "サプライズゲストからの挨拶", "小池百合子（東京都知事）"), card("CjwyCt9LZvI", "Pluralityのためのデザイン", "オードリー・タン、グレン・ワイル、Hirokazu Nishio"),
            card("Xw69CMR2Nfw", "実験の自動化とロボット群衆生物学", "神田元紀（登壇時：理化学研究所）"), card("eHKE1rTPfPk", "なめらかな社会の実現に向けた未解決問題", "鈴木健（登壇時：東京大学、スマートニュース）"),
            card("kURvQJQpt8M", "東アジアの人口減少に、Local Coopで挑む", "林篤志（Paramita）"), card("pfuFXraqphk", "デジタル公共財アクセラレーターガイド", "Cheryl Ng（UNICEF）")])),
        sec(f'<div class="stack g12">{h2("東京で聞いた、参加者の声")}<p class="muted">Funding the Commonsが会期中に収録した、公式の振り返りとインタビューです。</p></div>'
            + cols(2, [card("IJvvFBNiA8o", "よりよい未来へ、橋をかける", "東京の街と会場の様子を伝える公式ムービー"), card("hDupiDLHFC8", "4分でわかるFunding the Commons Tokyo", "オードリー・タン、グレン・ワイル、Aya Miyaguchiほか、参加者の言葉で振り返る")])
            + cols(3, [card("XHsZHKcf1KI", "公共財と資本主義を、どう両立させるか", "鈴木健（スマートニュース）"), card("llVQ9v9wzyA", "多様性の力を、社会の成長につなげる", "グレン・ワイル（Plurality Institute）"),
                       card("RxU_oxT5VA0", "イーサリアムのこれからの道", "Aya Miyaguchi（Ethereum Foundation）"), card("TeUo3zRSblw", "人と場所とモノを結びつける", "Frankie Colamarino、Will Wheeler（Nouns Cares）"),
                       card("946gtn-KaW0", "Gitcoinとデジタル公共財、Plurality", "Scott Moore（Gitcoin、Public Works）"), card("SLTVObKwQy4", "人の自由を広げる公共財をつくる", "Chris Szymczak（UNICEF）")]), "dark", "g40"),
        sec(split(h2("その後のひろがり"), '<p style="font-size:17px">登壇者や運営メンバーは、それぞれの場所で活動と議論を続けています。ここでは、その後に生まれた取り組みを、当日との接点とともに紹介します。</p>'
                  + f'<div style="margin-top:12px">{"".join(spread)}</div>'), "soft"),
        sec(split(h2("運営とパートナー"), '<dl><div class="org"><dt>運営</dt><dd><b>Funding the Commons、DeSci Tokyo</b></dd></div><div class="org"><dt>パートナー企業・組織</dt><dd>ARAYA Inc.、Code for Japan、Fracton Ventures、Plurality Tokyo、QueeenB, Inc.</dd></div></dl>')),
    ])


SESSIONS = [
    ("オープニング", [("gpxHT_3o6T0", "濱田太陽（DeSci Tokyo）"), ("bjNgm-UrRZM", "Sarah Hamburg（University College London）")], ""),
    ("DAOとガバナンス", [("ZqTslUEnXE4", "Gavin Singh（VitaDAO）"), ("5F_2GKorytM", "Tomonori Takeuchi（Gftd DAO）"), ("0LRJndz31qo", "Ariella Coler-Reilly（Web3 Women in Science）")], "ほかの登壇者：Hamza Qureshi（ValleyDAO）、Luciano DeAngelo（Gitcoin）"),
    ("分散型のインフラ", [("SxXuIotSkGE", "Michael Fischer（DBDAO.xyz）"), ("AbxiFWatJVg", "Rashmi V Abbigeri（OpSci）"), ("S8Yg57oVpEg", "Erin Magennis（talentDAO）"), ("KcMRfo-V3SA", "Erin Magennis、Lena Okajima、Miho Hirashita、Ryo Sasaki")], ""),
    ("制度設計とオープンサイエンス", [("9IXydd37izs", "Kensuke Ito（東京大学）"), ("FhIqMsnLXE4", "Kazuhiro Hayashi（NISTEP）")], ""),
    ("データとインセンティブ", [("hmmyMZ0G19I", "Anna Kreshchenko（Flora）"), ("1-f9bXNdz_w", "Nao Yukawa（DeMind）"), ("L6DsbG6GBL4", "Haruo Mizutani（京都工芸繊維大学）"), ("VvPPbdO4Wvs", "Mark Melnykowycz（IDUN Technologies）")], ""),
    ("新しい研究のしくみ", [("V3IKOFzbiss", "Christopher Hill（DeSci Labs）"), ("U4BipHMiYd8", "Kumiko Harada（A-Co-Labo）"), ("BrhR3GRZW3Q", "Shin'ichiro Matsuo（ジョージタウン大学）")], ""),
    ("日本の研究DX", [("etM_4Ld8v90", "Chiaki Miura（Giant）"), ("u-sxC_tE4vI", "Chiaki Miura、Michiaki Kamo、Ryosuke Shibato、Misaki Makino")], ""),
]


def conf():
    def session(name, videos, note):
        return (f'<div class="stack g20" style="border-top:2px solid;padding-top:20px"><h3 class="t3">{name}</h3>' + cols(4, [card(i, w) for i, w in videos])
                + (f'<p class="small muted">{note}</p>' if note else "") + "</div>")
    return "".join([
        f'<section class="dark"><div class="wrap stack g20" style="padding-block:72px 56px">{kick("2023.04.16　東京・渋谷")}<h1 class="e1">DeSci Tokyo<br>Conference 2023</h1><p class="lead">科学を、もっと開かれたものに。国内外の研究者、起業家、DAOの実践者が東京に集まった1日。</p>'
        + btns(btn("講演を再生リストで見る", playlist("PL3Lf0SwbaXMhX8OTiBf9HYeKngHaRa0kR")), btn("全編の配信を見る", watch("f3Bvg6abVyU"), True))
        + '</div><img src="{r}assets/speakers.jpg" alt="登壇者の顔写真"><div class="wrap" style="padding-block:56px 72px">'
        + facts([("本編", "2023年4月16日"), ("プレイベント", "2023年4月15日"), ("参加者", "150名以上"), ("登壇者", "25名")]) + "</div></section>",
        sec(h2("講演を見る") + "".join(session(*s) for s in SESSIONS), gap="g56"),
        sec(split('<h2 class="t3">協賛</h2>', '<p style="font-size:18px">Gftd、中外製薬、dentsu、NOEON Research、LabBase、Lifetime Ventures、DBDAO.XYZ、IBC一番町弁理士法人、Solidity House</p>'), "soft"),
        sec(split(KEY, '<p class="muted">翌年は、Funding the Commonsとの連携へ</p><h2 class="e2">Funding the Commons Tokyo 2024</h2>' + btns(btn("開催レポートを見る", f"{{r}}{FTC}/")), "even"), "dark"),
    ])


def history():
    world = [("2018", "ブロックチェーンで科学の課題に取り組む動きが始まる"), ("2021", "長寿研究を支援するVitaDAOが始動", "研究に参加者が資金を出し、知的財産を共同で持つDAO。"),
             ("2021", "Funding the Commonsが始まる", "公共財に資金がめぐる仕組みを議論する国際イベント。"),
             ("2021.12", "Nature誌にDeSciへの参加を呼びかける寄稿が掲載", "Sarah Hamburgによる寄稿。HamburgはのちにDeSci Tokyo Conference 2023にも登壇。", "https://www.nature.com/articles/d41586-021-03642-9"),
             ("2022.05", "DeSci.Berlinがイベントを開催"), ("2022.09", "バイオ分野のDAOを支援するbio.xyzが発表される", "", "https://molecule.xyz/blog/bio-xyz"),
             ("2023.01", "VitaDAOが410万ドルを調達", "ファイザーのベンチャー部門なども参加。")]
    tokyo = [("2022.02", "日本でDeSciの紹介が始まる", "濱田太陽がSarah HamburgのDeSci入門記事を日本語で要約して発信。DeSci Tokyoの構想につながる。", NOTE),
             ("2023.03", "academistでクラウドファンディングを実施", "114人から2,348,999円の支援が集まる。", "https://academist-cf.com/projects/290"),
             ("2023.04", "DeSci Tokyo Conference 2023を開催", "東京・渋谷に150名以上が参加。", f"{{r}}{CONF}/"), ("2023", "DeSci.Berlin 2023で発表"),
             ("2023.11", "DeSci Labsとのミートアップを開催", "", "https://academist-cf.com/projects/290/progresses/3326?lang=ja"), ("2024.02", "DAO UTokyo Conference 2024を共催"),
             ("2024.03", "『情報の科学と技術』に論文を掲載", "「分散型科学が拓く新たなエコシステム：DeSci.Tokyoが果たす役割」", "https://doi.org/10.18919/jkg.74.3_86"),
             ("2024.07", "Code for JapanとDigDAOの助成実験を支援", "市民の投票で資金を配分するしくみの実験に、資金を寄付。", "https://note.com/descitokyo/n/nfe8c4e162fc9"),
             ("2024.07", "Funding the Commons Tokyo 2024を共同開催", "国連大学で2日間。準備は2023年6月から始まった。", f"{{r}}{FTC}/"),
             ("2025.02", "BIO protocol、Merito NetworkとDeSci Tokyo dayを開催", "", "https://luma.com/5y2n4ii1"), ("2025.09", "noteでDeSciの解説記事の連載を始める", "", "https://note.com/descitokyo"),
             ("2026.02", "日本のDeSciコミュニティの調査論文を公開", "研究者・技術者37名への調査をまとめたプレプリント。", "https://doi.org/10.31222/osf.io/yxj53_v1")]
    def line(t, items): return f'<div><h2 class="t3" style="padding-bottom:16px">{t}</h2>{"".join(row(*i) for i in items)}</div>'
    return "".join([
        '<section class="dark"><div class="wrap stack g20" style="padding-block:72px"><h1 class="t1">DeSciと、<br>DeSci Tokyoの歩み</h1><p class="lead">科学の資金、論文、データ、評価のしくみを、より開かれたものへ。世界で始まった分散型科学（DeSci）の流れと、東京での取り組みをたどります。</p></div></section>',
        sec(split(h2("DeSciとは"), "<p>DeSci（Decentralized Science、分散型科学）は、ブロックチェーンなどWeb3の技術を使い、研究のしくみをつくり直そうとする動きです。</p><p>助成金競争の激化、研究開発コストの増大、再現性の課題。こうした科学の問題に、インセンティブの再設計から取り組みます。</p>")
            + cols(4, [point("資金調達", "DAOや新しい寄付のしくみで、研究に資金が届く経路を増やす。"), point("公開と査読", "論文を開かれた形で公開し、査読の貢献にも報いる。"),
                       point("再現性", "データや解析の過程を記録し、誰でも確かめられるようにする。"), point("知財とデータ", "研究の成果やデータの権利を、研究者や参加者も持てるようにする。")]), gap="g56"),
        sec(cols(2, [line("世界のDeSci", world), line("DeSci Tokyo", tokyo)]), "soft"),
        sec(h2("背景にある考え") + cols(3, [point("公共財とコモンズ", "科学の知識を社会の共有財産として捉え、支える資金がめぐり続ける仕組みを考える。Funding the Commonsとの連携の土台です。"),
                                      point("Plurality（多元性）", "グレン・ワイルやオードリー・タンが提唱。違いを超えて協力するために技術を使うという考え方です。"),
                                      point("なめらかな社会", "鈴木健の『なめらかな社会とその敵』による、分断をやわらげる社会の構想。Pluralityと多くの問題意識を共有しています。")])
            + '<div style="height:16px"></div>' + h2("DeSci Tokyoが目指すこと") + cols(3, [point("研究者のギルドをつくる", "海外の研究者、市民研究者、企業の研究者が集まる場を育て、支える。"),
                                                                            point("研究と企業、資金をつなぐ", "ギルドと企業のマッチングや、グラントDAOの支援で機会を増やす。"), point("分散型の技術で研究を進める", "新しい技術の活用を促し、国内外の研究をつなぐハブになる。")])
            + btns(btn("最新の動画を見る", YT + "@descitokyo"), btn("noteを読む", "https://note.com/descitokyo", True), btn("コミュニティに参加する", "https://discord.com/invite/E9NgFuzee4", True))),
    ])


NAV = [("最新動画", "{r}#videos", None), ("Funding the Commons Tokyo", f"{{r}}{FTC}/", FTC), ("Conference 2023", f"{{r}}{CONF}/", CONF),
       ("DeSciの歩み", f"{{r}}{HIST}/", HIST), ("ミッション", "https://desci-tokyo.jp/mission", None)]
FONTS = "https://fonts.googleapis.com/css2?family=Anton&family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans+JP:wght@400;500;700&family=Noto+Sans+JP:wght@900&display=swap"


def page(path, title, desc, body):
    root = "../" if path else "./"
    nav = "".join(f'<a href="{h}"{" aria-current=page" if p and p == path else ""}>{t}</a>' for t, h, p in NAV)
    foot = "".join(f'<a href="{h}">{t}</a>' for t, h in [("YouTube", YT + "@descitokyo"), ("X (Twitter)", "https://twitter.com/descitokyo"), ("note", "https://note.com/descitokyo"), ("Discord", "https://discord.com/invite/E9NgFuzee4")])
    html = f"""<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="icon" href="{{r}}assets/favicon.png">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONTS.replace('&', '&amp;')}">
<link rel="stylesheet" href="{{r}}assets/style.css">
</head>
<body>
<header><div class="wrap"><a class="logo" href="{{r}}"><img src="{{r}}assets/logo-black.svg" alt="DeSci Tokyo"></a><nav aria-label="メイン">{nav}</nav></div></header>
<main>
{body}
</main>
<footer class="dark"><div class="wrap"><a class="logo" href="{{r}}"><img src="{{r}}assets/logo-white.svg" alt="DeSci Tokyo"></a><nav aria-label="リンク">{foot}</nav></div></footer>
</body>
</html>
"""
    out = ROOT / path / "index.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(html.replace("{r}", root), encoding="utf-8")


page("", "DeSci Tokyo", "科学を分散化し、人類の知を広げる。DeSci Tokyoの公式サイト。", home())
page(FTC, "Funding the Commons Tokyo 開催レポート | DeSci Tokyo", "Funding the CommonsとDeSci Tokyoが共同開催した2日間の記録。", ftc())
page(CONF, "DeSci Tokyo Conference 2023 | DeSci Tokyo", "2023年4月に東京・渋谷で開いたカンファレンスの講演動画と記録。", conf())
page(HIST, "DeSciとDeSci Tokyoの歩み | DeSci Tokyo", "分散型科学（DeSci）の流れと、DeSci Tokyoの取り組みの年表。", history())
