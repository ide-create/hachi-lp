import re,sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
T=[
('<html lang="ja">','<html lang="en">'),
('<title>名古屋の家事代行・家政婦サービス｜HACHI LIFE（ハチライフ）プライベートハウスキーピング 月54,500円〜</title>','<title>Housekeeper in Nagoya for Expats &amp; Families | HACHI LIFE – from ¥54,500/month</title>'),
('<link rel="canonical" href="https://hachi-lp-eta.vercel.app/">','<link rel="canonical" href="https://hachi-lp-eta.vercel.app/en.html">'),
('<meta property="og:url" content="https://hachi-lp-eta.vercel.app/">','<meta property="og:url" content="https://hachi-lp-eta.vercel.app/en.html">'),
('<meta property="og:title" content="名古屋の家事代行・家政婦｜HACHI LIFE（ハチライフ）月54,500円〜">','<meta property="og:title" content="Housekeeper in Nagoya | HACHI LIFE">'),
('<meta property="og:description" content="担当固定のフィリピン人ハウスキーパーによる、名古屋のプライベートハウスキーピング。週1〜3回・1回4時間・入会金0円。">','<meta property="og:description" content="One dedicated English-speaking housekeeper, same day every week. From ¥54,500/month, no joining fee. Nagoya, starting February 2027.">'),
('<meta property="og:site_name" content="Hachi Life（ハチライフ）">','<meta property="og:site_name" content="Hachi Life">'),
('aria-label="メニュー"','aria-label="Menu"'),
('<a class="inq" href="request.html"><span class="w">お問い合わせ・</span>資料請求</a>','<a class="inq" href="request.html">Inquire</a>'),
('<a class="lg" href="en.html">EN</a>','<a class="lg" href="./">JP</a>'),
('<small>サービス内容</small>','<small>What we do</small>'),('<small>付帯サービス</small>','<small>Included with every plan</small>'),
('<small>料金</small>','<small>Monthly fees</small>'),('<small>ご利用の流れ</small>','<small>How to start</small>'),
('<small>基本情報</small>','<small>Company</small>'),('<small>ご相談・資料請求</small>','<small>Contact us</small>'),
('<p>名古屋のプライベートハウスキーピング</p>','<p>Private Housekeeping in Nagoya</p>'),
('<h2 class="jp">名古屋の住まいへ、<br>毎週、同じ担当が。</h2>','<h2 class="jp">To your home in Nagoya.<br>The same housekeeper, every week.</h2>'),
('東区、千種区、昭和区、名東区、瑞穂区。家事、ゴミ出し、日用品の買い足しまで、暮らしにかかわることを一つの窓口でお引き受けします。','Higashi, Chikusa, Showa, Meito and Mizuho wards. Housekeeping, taking out the rubbish and restocking, handled through one contact.'),
('干して、たたんで、しまうまで','Hung, folded and put away'),
('洗濯物を干し、たたみ、ご家庭の決まった場所へしまいます。たたみ方もしまう場所も、一度うかがえば、次からは何も言わなくて大丈夫です。','We hang your laundry, fold it and put it back where it belongs. Tell us once how you like it done, and you never need to explain again.'),
('詳しく見る','View more'),
('水回りを、毎回きちんと','Kitchen and bath, properly, every visit'),
('シンク、蛇口、天板、コンロまわり。毎週同じ担当が、ご家庭ごとの手順書に沿って整えます。毎回の指示も、立ち会いもいりません。','Sink, taps, worktops and hob. The same housekeeper follows a handbook written for your home. No instructions each time, and no need to be there.'),
('寝室を、整えておく','A bedroom that is ready for you'),
('シーツをかけ直し、寝室を整えます。お留守のあいだに終わり、お帰りのときには、すべてが済んでいます。','Fresh sheets on the bed and the room in order. The work is done while you are out, and finished by the time you come home.'),
('空いた時間は、ご自身とご家族のために','The time you get back is yours'),
('家事にかけていた時間が、ご家族と囲む食卓や、週末の朝に変わります。お留守のあいだにすべて終わるので、毎回の指示も、立ち会いもいりません。','Hours once spent on housework become dinner with your family or a slow weekend morning. Everything is done while you are out, with no instructions each time and no need to be there.'),
('<h3 class="h">来て、掃除して、帰る。<br>そこで終わらせない。</h3>','<h3 class="h">Come, clean, leave.<br>We do not stop there.</h3>'),
('一般的な家事代行は、訪問のたびに「点」で関わります。ハチライフは、同じ担当がご家庭を知り、家事だけでなく、ゴミ出しや買い足しまでを続けてお引き受けします。','Most cleaning services start from zero on every visit. At Hachi Life, one housekeeper gets to know your home and keeps looking after it: the housework, the rubbish and the restocking.'),
('たたみ方もしまう場所も、一度うかがえば手順書に残します。','How you fold and where things go: tell us once and it stays in your handbook.'),
('洗濯物を干す・取り込む','Hanging out and bringing in laundry'),('<li>たたむ</li>','<li>Folding</li>'),('ご家庭の決まった場所へしまう','Putting everything back in its place'),
('毎週同じ担当が、同じ手順で。汚れをためません。','The same housekeeper, the same routine, every week. Nothing builds up.'),
('キッチン（シンク、天板、コンロまわり）','Kitchen (sink, worktops, hob)'),('浴室と洗面','Bathroom and washbasin'),('<li>トイレ</li>','<li>Toilets</li>'),
('寝室とお部屋を、整えておく','Bedrooms and living spaces, kept in order'),
('お帰りのときには、すべてが済んでいます。','Everything is done by the time you are home.'),
('ベッドメイキング、シーツのかけ直し','Bed making and changing sheets'),('リビングと寝室のお掃除','Cleaning the living room and bedrooms'),('1回4時間、ご家庭ごとの手順書に沿って','Four hours per visit, following your home handbook'),
('ゴミ出しも、買い足しも、任せる','Rubbish and restocking, handled'),
('「出さなければ」「買わなければ」を、暮らしからなくします。','No more "I need to take that out" or "I need to buy that".'),
('日用品の在庫の確認と補充','Checking and restocking household supplies'),('お買い物の代行','Shopping on your behalf'),('ゴミ出し（すべてのプラン）','Taking out the rubbish (every plan)'),
('ご要望は、アプリでひとこと','One line in the app is enough'),
('お客様専用のアプリから、担当と日本人の責任者に直接届きます。','Your message goes straight to your housekeeper and our Japanese manager.'),
('「洗剤がそろそろない」「今週は寝室を念入りに」','"We are low on detergent." "Extra care in the bedroom this week, please."'),('毎回の作業のご報告と、施錠の写真','A report after every visit, with a photo of the locked door'),('日本語でも、英語でも','In English or Japanese'),
('家事のない時間を、毎週つくる','Time without housework, every week'),
('お支払いいただいているのは、ご自身とご家族の時間です。','What you are paying for is time for yourself and your family.'),
('<li>お留守のあいだに、すべて終わります</li>','<li>Everything is done while you are out</li>'),('<li>毎回の指示も、立ち会いもいりません</li>','<li>No instructions each time, no need to be there</li>'),('<li>作業のご報告は、アプリに届きます</li>','<li>A report of each visit arrives in your app</li>'),
('※ ゴミ出しは、すべてのプランに含まれます。日用品の補充は、EXECUTIVE と PLATINUM に含まれます。補充で生じる品物の代金は、お客様のご負担です。アイロンがけ、お料理、お子さまの見守り、介護・医療行為は、お受けしておりません。','* Taking out the rubbish is included in every plan. Restocking is included in EXECUTIVE and PLATINUM. The cost of items bought for restocking is charged to you at cost. We do not offer ironing, cooking, childminding, nursing care or medical care.'),
('<h3 class="h">あわせて、お約束すること</h3>','<h3 class="h">Also included, and promised</h3>'),
('<p class="lead">担当固定と英語のある暮らしは、すべてのプランに。金曜仕上げは EXECUTIVE からお付けします。</p>','<p class="lead">The same housekeeper and English at home come with every plan. Friday finish is included from EXECUTIVE.</p>'),
('alt="夕方の光が入る、整ったリビング"','alt="A tidy living room in evening light"'),('alt="ベッドにシーツをかける担当"','alt="A housekeeper spreading a sheet over a bed"'),('alt="お子さまを抱いて絵本を読む時間"','alt="Reading a picture book with a child"'),
('<h4>週末を、まるごと空ける</h4>','<h4>A weekend left completely free</h4>'),
('EXECUTIVE と PLATINUM では、ご希望に応じて金曜の枠をご案内し、一週間分を仕上げます。土曜の朝は、家事がないところから始まります。','With EXECUTIVE and PLATINUM, we offer a Friday slot on request and finish the week\'s housework. Saturday morning starts with nothing left to do.'),
('<h4>毎週、同じ担当が</h4>','<h4>The same housekeeper, every week</h4>'),
('毎週同じ曜日に、同じ担当が伺います。ご家庭のやり方を覚えているので、ご説明は一度だけ。回を重ねるほど、任せられることが増えていきます。','The same housekeeper comes on the same day every week. She remembers how your household does things, so you only explain once. The more visits, the more you can hand over.'),
('<h4>英語のある暮らし</h4>','<h4>English at home</h4>'),
('担当はフィリピン出身。レッスンではなく、暮らしの中の自然な英語です。お子さまとの関わり方は、ご希望に合わせます。','Our housekeepers are from the Philippines. Not lessons, but natural English in daily life. How they interact with your children is up to you.'),
('<b>722</b>点<span>フィリピンのTOEIC平均（日本は564点）</span><small>TOEIC Listening &amp; Reading 国・地域別平均スコア 2025年／ETS公表。受験者全体の平均で、担当個人の点数ではありません。</small>','<b>722</b><span>Average TOEIC score in the Philippines (Japan: 564)</span><small>TOEIC Listening &amp; Reading mean scores by country, 2025, published by ETS. An average of all test takers, not the score of an individual housekeeper.</small>'),
('※ 金曜の枠には限りがあります。','* Friday slots are limited.'),
('<h3 class="h">料金</h3>','<h3 class="h">Monthly fees</h3>'),
('年間契約で、お支払いは月額です。入会金も、追加の費用もいただきません。1回4時間、1時間あたり約3,140円から（交通費込み・税込）。','An annual contract, paid monthly. No joining fee and no extras. Four hours per visit, from about ¥3,140 per hour (travel and tax included).'),
('<div class="who">週1回 ・ 年間契約','<div class="who">Once a week · Annual contract'),('<div class="who">週2回 ・ 年間契約','<div class="who">Twice a week · Annual contract'),('<div class="who">週3回 ・ 年間契約','<div class="who">Three times a week · Annual contract'),
('<small>円／月</small>','<small>yen / month</small>'),('<span class="rc">おすすめ</span>','<span class="rc">Recommended</span>'),
('毎週1回 ・ 4時間','1 visit a week, 4 hours'),('毎週2回 ・ 各4時間','2 visits a week, 4 hours each'),('毎週3回 ・ 各4時間','3 visits a week, 4 hours each'),
('家事をお任せする、はじめの一歩','A first step in handing over the housework'),('時間を取り戻すための一式','Everything you need to get your time back'),('平日の家事を、ほぼすべて','Nearly all your weekday housework'),
('<li>担当固定のハウスキーパー</li>','<li>The same housekeeper every visit</li>'),('<li>洗濯、水回り、寝室とお部屋</li>','<li>Laundry, kitchen and bath, bedrooms and living spaces</li>'),
('<li>訪問日の振替（月2回まで）</li>','<li>Rescheduling, up to twice a month</li>'),('<li>年末の大掃除（年1回）</li>','<li>A year-end deep clean, once a year</li>'),('<li>名古屋オルクス観戦ご招待（年2回）</li>','<li>Nagoya Orques ice hockey invitations, twice a year</li>'),('<li>英語での会話</li>','<li>Conversation in English</li>'),('<li>ゴミ出し</li>','<li>Taking out the rubbish</li>'),('<li>日用品の補充</li>','<li>Restocking household supplies</li>'),('<li>宅配、修理、点検の立ち会い</li>','<li>Waiting in for deliveries, repairs and inspections</li>'),('<li>金曜仕上げ（週末をまるごと空ける）</li>','<li>Friday finish, for a free weekend</li>'),('<li>アプリでのご要望とご報告</li>','<li>Requests and reports in the app</li>'),

('※ すべて税込。ご契約は年間契約で、1年ごとに更新します。お買い物の代金は、実費を翌月にご精算します。訪問日の振替は、3日前までにアプリでお知らせください。空き状況により、ご希望に添えない場合があります。名古屋オルクスは、運営会社サンエスサービスが運営するアイスホッケーチームです。ホームゲームに、年2回・ご家族4名さままでご招待します。試合は、シーズンの日程からお選びいただきます。','* All prices include tax. Contracts run for one year and are renewed annually. Shopping is billed at cost the following month. Please request rescheduling in the app at least three days ahead; it is subject to availability. Nagoya Orques is an ice hockey team run by our operating company, Sanesu Service. We invite up to four family members to home games twice a year; you choose the games from the season schedule.'),
('<h3 class="h">ご家庭をお預かりするということ</h3>','<h3 class="h">What it means to be trusted with your home</h3>'),
('安心は、人柄ではなく仕組みでお約束します。','We promise safety through systems, not just good character.'),
('<b>鍵のお預かり</b>','<b>Your keys</b>'),('鍵には管理番号だけを付け、ご住所やお名前は記しません。月に一度、鍵の現物を確認します。万一紛失した場合は、鍵の交換費用を当社が負担します。','Keys carry a control number only, never your name or address. We check every key once a month. If a key is ever lost, we pay for the lock to be replaced.'),
('<b>毎回のご報告</b>','<b>A report every visit</b>'),('作業の内容と時間が、お客様専用のアプリに届きます。ご要望もアプリからいつでも。','What was done and how long it took arrives in your app. Send requests from the app at any time.'),
('<b>お一人おひとりの声を、すぐに</b>','<b>Your voice, acted on quickly</b>'),('始まったばかりのサービスです。だからこそ、お一人おひとりの声をすぐに反映し、より良いサービスにしていきます。「ここをこうしてほしい」というご意見・ご要望を、いつでもお聞かせください。','We are a new service. That is exactly why we listen to each family and act on what you tell us right away. Please tell us anything you would like done differently, at any time.'),
('<b>保険と日本語の窓口</b>','<b>Insured, with a local office</b>'),('賠償責任保険に加入したうえでサービスを始めます。ご契約とご相談は、日本語でお受けします。','Liability insurance will be in place before service begins. Contracts and enquiries are handled by our office in Nagoya.'),
('<h3 class="h">ご利用までの流れ</h3>','<h3 class="h">How to start</h3>'),
('<b>ご相談・資料請求</b>','<b>Get in touch</b>'),('フォームまたはお電話で。1営業日以内に担当よりご連絡します。','By form or phone. We reply within one business day.'),
('<b>ご自宅でのお打ち合わせ</b>','<b>A visit to your home</b>'),('お住まいとご要望を伺い、プランと曜日を決めます。','We see your home, hear what you need, and agree a plan and a day.'),
('<b>手順書の作成</b>','<b>Your home handbook</b>'),('ご家庭のやり方を一冊にまとめます。すべての作業は、ここから始まります。','We write down how your household does things. All our work starts from this.'),
('<b>ご利用開始</b>','<b>Service begins</b>'),('初回は、責任者が同行します。2027年2月より。','Our manager accompanies the first visit. From February 2027.'),
('<h3 class="h">ご利用をお考えの方へ</h3>','<h3 class="h">Thinking of joining us?</h3>'),
('2027年2月の開始に向けて、先行でお受けしています。お伺いできる曜日と時間には限りがあります。まずはご相談ください。','We are taking early enquiries ahead of our February 2027 start. Available days and times are limited, so please get in touch first.'),
('>ご相談・資料請求</a>','>Contact us</a>'),
('平日 9:00 – 18:00','Weekdays 9:00 – 18:00'),
('<h3 class="h">基本情報</h3>','<h3 class="h">Company</h3>'),
('<dt>運営会社</dt><dd>サンエスサービス株式会社（外国人雇用30年）</dd>','<dt>Operated by</dt><dd>Sanesu Service Co., Ltd. (30 years of employing international staff)</dd>'),
('<dt>対応エリア</dt><dd>名古屋市 東区・千種区・昭和区・名東区・瑞穂区とその近郊</dd>','<dt>Area</dt><dd>Nagoya: Higashi, Chikusa, Showa, Meito and Mizuho wards, and nearby</dd>'),
('<dt>受付時間</dt>','<dt>Hours</dt>'),('<dt>お電話</dt>','<dt>Phone</dt>'),
('<dt>担当</dt><dd>当社が直接雇用し、研修と同行訪問を経て伺います</dd>','<dt>Staff</dt><dd>Employed directly by us, trained and accompanied before working alone</dd>'),
('<h3 class="h">よくあるご質問</h3>','<h3 class="h">Questions</h3>'),
('留守中もお願いできますか。','Can you work while I am out?'),('はい。鍵をお預かりし、お留守のあいだに作業を終えます。退出時には施錠の写真をアプリでお届けします。','Yes. We hold your key and finish while you are away. A photo of the locked door is sent to your app when we leave.'),
('英語が話せなくても大丈夫ですか。','Which languages can I use?'),('大丈夫です。ご要望は日本語で書いていただくと、英語に翻訳されて担当に届きます。ご報告も日本語で届きます。','English or Japanese. Your housekeeper speaks English, so you can write to her directly in the app. Requests written in Japanese are translated for her.'),
('掃除の道具や洗剤は、用意が必要ですか。','Do I need to provide cleaning tools or detergent?'),('ご用意は不要です。ブラシ、クロス、基本の洗剤は担当が持参します。掃除機だけ、ご家庭のものをお借りします。','No. Your housekeeper brings brushes, cloths and basic detergents. We only ask to borrow your vacuum cleaner.'),('契約の期間は、どのくらいですか。','How long is the contract?'),('すべてのプランが年間契約です。1年ごとに更新し、お支払いは月額です。','All plans are annual contracts, renewed each year and paid monthly.'),('月額のほかに、費用はかかりますか。','Are there costs beyond the monthly fee?'),('かかりません。日用品の補充などお買い物で生じた品物の代金のみ、実費をご精算します。','No. Only items bought on your behalf, such as restocked supplies, are billed at cost.'),
('名古屋のプライベートハウスキーピング<br>運営：サンエスサービス株式会社','Private Housekeeping in Nagoya<br>Operated by Sanesu Service Co., Ltd.'),
('<a href="#services">サービス内容</a>','<a href="#services">What we do</a>'),('<a href="#ancillary">付帯サービス</a>','<a href="#ancillary">Included</a>'),('<a href="#plan">料金</a>','<a href="#plan">Monthly fees</a>'),
('<a href="#process">ご利用までの流れ</a>','<a href="#process">How to start</a>'),('<a href="request.html">ご相談・資料請求</a>','<a href="request.html">Contact us</a>'),
('<a href="area/">対応エリア</a>','<a href="area/">Service area (Japanese)</a>'),('<a href="column/">コラム</a>','<a href="column/">Journal (Japanese)</a>'),
('<a href="#about">基本情報</a>','<a href="#about">Company</a>'),('<a href="privacy.html">プライバシーポリシー</a>','<a href="privacy.html">Privacy policy (Japanese)</a>'),
('<a href="en.html">English</a>','<a href="./">日本語</a>'),
('当サービスは、介護・医療行為、お子さまのお預かりを行いません。写真と動画はイメージを含みます。<br>© 2026 HACHI LIFE（ハチライフ）','We do not provide nursing care, medical care or childminding. Photos and videos include illustrative images.<br>© 2026 HACHI LIFE'),
('<a class="mark" href="./">','<a class="mark" href="en.html">'),
]
for a,b in T:
    if a not in s: print('MISSING:',a[:50])
    s=s.replace(a,b)
import json as _j
_d='Housekeeping service in Nagoya with one dedicated English-speaking Filipino housekeeper. Same person, same day, every week: laundry, kitchen and bath, bedrooms, rubbish and restocking. 4 hours a visit, from ¥54,500 per month, no joining fee. Starting February 2027.'
_m=re.search(r'<meta name="description" content="[^"]*">',s); s=s[:_m.start()]+'<meta name="description" content="'+_d+'">'+s[_m.end():]
s=re.sub(r'<script type="application/ld\+json">.*?</script>\n?','',s,flags=re.S)
_f=re.findall(r'<details class="q"><summary>(.*?)</summary><p>(.*?)</p></details>',s)
_ld={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in _f]}
s=s.replace('<meta name="twitter:card" content="summary_large_image">','<meta name="twitter:card" content="summary_large_image">\n<script type="application/ld+json">'+_j.dumps(_ld,ensure_ascii=False)+'</script>',1)
body=s[s.index('<body'):]
left=sorted(set(re.findall(r'[぀-ヿ一-鿿][^<>"]*',body)))
print('LEFT:',[x for x in left if x!='日本語</a></li><li><a href="https://www.instagram.com/hachilife_nagoya/' and x!='日本語'])
# English text tuning
s=s.replace('.sl h2.jp{font-family:var(--serif);font-size:clamp(22px,2.5vw,30px);letter-spacing:.14em;','.sl h2.jp{font-family:var(--en);font-size:clamp(24px,2.7vw,34px);letter-spacing:.06em;')
s=s.replace('</style>','body{letter-spacing:.02em;line-height:1.9}h3.h{font-family:var(--en);letter-spacing:.04em;line-height:1.4;font-size:clamp(26px,3.6vw,38px)}.sl .ct,.sv h4,.ac h4,.sf b,.pg .fq{letter-spacing:.04em}.sl .bd{line-height:1.85;font-size:14px}.hero p{letter-spacing:.24em}\n</style>',1)
open(dst,'w',encoding='utf-8').write(s)
