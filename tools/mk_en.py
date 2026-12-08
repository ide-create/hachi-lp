# Build en.html from index.html:  python3 tools/mk_en.py index.html en.html
import re,sys,json
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
T=[
('<html lang="ja">','<html lang="en">'),
('<title>名古屋の家事代行・家政婦サービス｜Hachi Life（ハチライフ）月54,500円〜</title>','<title>Housekeeper in Nagoya for Expats &amp; Families | Hachi Life – from ¥54,500 a month</title>'),
('<link rel="canonical" href="https://hachi-lp-eta.vercel.app/">','<link rel="canonical" href="https://hachi-lp-eta.vercel.app/en.html">'),
('<meta property="og:url" content="https://hachi-lp-eta.vercel.app/">','<meta property="og:url" content="https://hachi-lp-eta.vercel.app/en.html">'),
('<meta property="og:title" content="名古屋の家事代行・家政婦｜Hachi Life（ハチライフ）月54,500円〜">','<meta property="og:title" content="Housekeeper in Nagoya | Hachi Life">'),
('<meta property="og:description" content="名古屋で一番、主婦と女性を助ける。いつも同じフィリピン人スタッフによる定期の家事代行。週1〜3回・1回4時間・入会金0円。">','<meta property="og:description" content="The same English-speaking Filipino housekeeper, every week. 1–3 visits a week, 4 hours each, no joining fee.">'),
('<meta property="og:site_name" content="Hachi Life（ハチライフ）">','<meta property="og:site_name" content="Hachi Life">'),
('"name": "HACHI LIFE（ハチライフ）", "description": "名古屋の家事代行・家政婦サービス。いつも同じフィリピン人スタッフが毎週伺う、定期の家事代行。"','"name": "Hachi Life", "description": "Regular housekeeping in Nagoya. The same English-speaking Filipino housekeeper visits your home every week."'),
('"name": "週1回", "price"','"name": "Once a week", "price"'),('"name": "週2回", "price"','"name": "Twice a week", "price"'),('"name": "週3回", "price"','"name": "Three times a week", "price"'),
# header
('<nav><a href="#service">サービス</a><a href="#price">料金</a><a href="#trust">安心</a><a href="#flow">ご利用の流れ</a><a href="#faq">よくあるご質問</a></nav>','<nav><a href="#service">Service</a><a href="#price">Prices</a><a href="#trust">Trust</a><a href="#flow">How to start</a><a href="#faq">FAQ</a></nav>'),
('<a class="btn s" href="request.html">ご相談・資料請求</a>','<a class="btn s" href="request.html">Contact us</a>'),
('aria-label="Hachi Life（ハチライフ）"','aria-label="Hachi Life"'),
# hero
('<h1 id="tw" aria-label="名古屋で一番、主婦と女性を助ける。"><span>名古屋で一番、</span><br><span>主婦と女性を</span><span>助ける。</span></h1>','<h1 id="tw" aria-label="Best in Nagoya at helping women and families."><span>Best in Nagoya</span><br><span>at helping women </span><span>and families.</span></h1>'),
("t=sm?'[名古屋で一番]、\\n主婦と女性を\\n助ける。':'[名古屋で一番]、\\n主婦と女性を助ける。'","t=sm?'[Best in Nagoya]\\nat helping women\\nand families.':'[Best in Nagoya]\\nat helping women and families.'"),
('<p class="hs">名古屋の家事代行<i></i>月54,500円〜</p>','<p class="hs">Housekeeping in Nagoya<i></i>from ¥54,500 a month</p>'),
('<a class="btn y" href="request.html">ご相談・資料請求（無料）</a><a class="btn w" href="#price">料金を見る</a>','<a class="btn y" href="request.html">Free consultation</a><a class="btn w" href="#price">See prices</a>'),
('aria-label="下へ"','aria-label="Scroll down"'),
# stage
('aria-label="名古屋の対応エリア"','aria-label="Our service area in Nagoya"'),
('<h2>名古屋の5つの区に、<br>伺います</h2><p>地域をしぼっているので、毎週決まった時間に、同じ担当が伺えます。</p><p class="wd"><span>東区</span><span>千種区</span><span>昭和区</span><span>名東区</span><span>瑞穂区</span></p>','<h2>Serving five wards<br>of Nagoya</h2><p>We keep our area small, so the same housekeeper can come at the same time every week.</p><p class="wd"><span>Higashi</span><span>Chikusa</span><span>Showa</span><span>Meito</span><span>Mizuho</span></p>'),
('<h2>干して、たたんで、<br>決まった場所へ</h2><p>たたみ方もしまう場所も、一度うかがえば、次からは何も言わなくて大丈夫です。（オプション）</p>','<h2>Hung, folded<br>and put away</h2><p>Tell us once how you fold and where things go. After that, you never need to explain again. (Option)</p>'),
('<h2>水回りを、<br>毎回きちんと</h2><p>シンクも排水口も、毎週同じ担当が整えます。基本の料金に入っています。</p>','<h2>Kitchen and bath,<br>properly, every visit</h2><p>Sinks and drains are cleaned by the same housekeeper every week. Included in the monthly price.</p>'),
('<h2>帰ってきたら、<br>家がととのっている</h2><p>掃除機とベッドメイキング。お留守のあいだに終わります。（オプション）</p>','<h2>Come home<br>to a home in order</h2><p>Vacuuming and bed making, done while you are out. (Option)</p>'),
# service
('<h2 class="rv">毎月の料金に入る、お掃除</h2>','<h2 class="rv">Cleaning included in the monthly price</h2>'),
('水回りまで、基本の料金に入っています。排水口の洗浄も、キッチンと浴室のお掃除の中で行います。','Kitchen, bathroom and toilet are all part of the standard price. Drains are cleaned as part of the kitchen and bathroom.'),
('<span><b>無料</b>担当の固定</span><span><b>無料</b>英語での会話</span><span><b>無料</b>鍵のお預かり</span><span><b>無料</b>アプリでの報告</span><span><b>無料</b>道具・洗剤・交通費</span>','<span><b>Free</b>Same housekeeper</span><span><b>Free</b>English conversation</span><span><b>Free</b>Key holding</span><span><b>Free</b>Reports in the app</span><span><b>Free</b>Tools, detergent, travel</span>'),
('>リビング<','>Living room<'),('>キッチン<','>Kitchen<'),('>浴室<','>Bathroom<'),('>トイレ<','>Toilet<'),('>洗面台<','>Washbasin<'),('>玄関<','>Entrance<'),('>窓拭き<','>Windows<'),
# price
('<h2 class="rv">料金は、月額とオプションだけ</h2>','<h2 class="rv">A monthly price, plus only the options you choose</h2>'),
('入会金は0円。年間契約・月額払いです。金額はすべて税込です。','No joining fee. One-year contract, paid monthly. All prices include tax.'),
('<h3>週1回</h3>','<h3>Once a week</h3>'),('<h3>週2回</h3>','<h3>Twice a week</h3>'),('<h3>週3回</h3>','<h3>Three times a week</h3>'),
('<small>円／月</small>','<small>yen / month</small>'),
('1回4時間・月に約4回','4 hours a visit · about 4 visits a month'),('1回4時間・月に約9回','4 hours a visit · about 9 visits a month'),('1回4時間・月に約13回','4 hours a visit · about 13 visits a month'),
('<li>基本のお掃除（水回りまで）</li>','<li>Standard cleaning (kitchen, bath and toilet included)</li>'),
('<li>担当の固定・英語・鍵・アプリ報告</li>','<li>Same housekeeper, English, key holding, app reports</li>'),
('<span class="rb">おすすめ</span>','<span class="rb">Popular</span>'),
('<li class="pl">買い物補助が無料</li>','<li class="pl">Shopping assistance free</li>'),
('<li class="pl">金曜仕上げ（週末の前にととのえる）</li>','<li class="pl">Friday finish (home ready for the weekend)</li>'),
('<li class="pl">名古屋オルクスの観戦ご招待</li>','<li class="pl">Invitation to Nagoya Orques ice hockey games</li>'),
('<h3>オプション（必要なものだけ足す）</h3>','<h3>Options (add only what you need)</h3>'),
('どの回数でも同じ金額です。「今日だけお願いしたい」時は、アプリから1回ごとにも注文できます。','The same price whichever plan you choose. For a one-off request, you can also order per visit in the app.'),
('<span>寝室<small>掃除機、ベッドメイキング</small></span><b>月1,000円</b>','<span>Bedroom<small>Vacuuming, bed making</small></span><b>¥1,000 / month</b>'),
('<span>子ども部屋の片付け<small>おもちゃや本を元の場所へ</small></span><b>月1,000円</b>','<span>Tidying the children\'s room<small>Toys and books back in place</small></span><b>¥1,000 / month</b>'),
('<span>そのほかのお部屋<small>書斎、客間など・1部屋ごと</small></span><b>月1,000円</b>','<span>Other rooms<small>Study, guest room, etc. · per room</small></span><b>¥1,000 / month</b>'),
('<span>ペットのケージの掃除<small>ケージと、まわりの床</small></span><b>月2,000円</b>','<span>Pet cage cleaning<small>The cage and the floor around it</small></span><b>¥2,000 / month</b>'),
('<span>洗濯と収納<small>干す、たたむ、しまう</small></span><b>月3,000円</b>','<span>Laundry<small>Hang, fold, put away</small></span><b>¥3,000 / month</b>'),
('<span>ご家庭のゴミ出し<small>帰る時にゴミを出す</small></span><b>月1,000円</b>','<span>Taking out the rubbish<small>On the way out</small></span><b>¥1,000 / month</b>'),
('<span>買い物補助<small>お買い物に同行して荷物を持つ</small></span><b>1回500円</b>','<span>Shopping assistance<small>We come along and carry your bags</small></span><b>¥500 / visit</b>'),
('<span>年末の大掃除<small>4時間の追加訪問</small></span><b>1回20,000円</b>','<span>Year-end deep clean<small>One extra 4-hour visit</small></span><b>¥20,000 / visit</b>'),
('※ オプションは1回4時間の中で行います。足した分だけ、基本のお掃除の時間が短くなります。<br>※ お料理、アイロンがけ、お子さまのお預かりや送り迎え、介護・医療行為はお受けしていません。','* Options are done within the 4-hour visit, so each option shortens the time for standard cleaning.<br>* We do not offer cooking, ironing, childcare, school runs, nursing care or medical care.'),
('<h3>「今日だけお願い」も、<br>スマホから</h3>','<h3>"Just for today" requests,<br>from your phone</h3>'),
('毎月のオプションに入れていない場所も、その日だけ頼めます。前の日までにアプリでチェックを入れると、金額がその場で出ます。','You can add something for a single visit, even if it is not in your monthly options. Tick it in the app by the day before and the price is shown right away.'),
('<li><span>寝室</span><b>1回400円</b></li>','<li><span>Bedroom</span><b>¥400</b></li>'),
('<li><span>子ども部屋の片付け</span><b>1回400円</b></li>','<li><span>Children\'s room</span><b>¥400</b></li>'),
('<li><span>そのほかのお部屋</span><b>1回400円</b></li>','<li><span>Other rooms</span><b>¥400</b></li>'),
('<li><span>ペットのケージ</span><b>1回700円</b></li>','<li><span>Pet cage</span><b>¥700</b></li>'),
('<li><span>洗濯と収納</span><b>1回1,000円</b></li>','<li><span>Laundry</span><b>¥1,000</b></li>'),
('<li><span>ご家庭のゴミ出し</span><b>1回400円</b></li>','<li><span>Taking out the rubbish</span><b>¥400</b></li>'),
('<li><span>買い物補助</span><b>1回500円</b></li>','<li><span>Shopping assistance</span><b>¥500</b></li>'),
('<li><span>いつもと違う場所</span><b>無料</b></li>','<li><span>A different area than usual</span><b>Free</b></li>'),
('※ 1回4時間の中で行います。画面はイメージです。','* Per visit, within the 4-hour visit. The screen is a sample image, shown in Japanese.'),
('alt="その日だけのオプションを選ぶ画面"','alt="Screen for choosing one-off options"'),
# english
('<h2 class="rv">お子さまが、<br>家で英語にふれる</h2>','<h2 class="rv">English at home,<br>every week</h2>'),
('スタッフとの会話は英語です。毎週同じ人が来るので、あいさつやちょっとした会話が、少しずつ増えていきます。英語のレッスンではありません。ふだんの暮らしの中の英語です。','Our housekeepers speak English. You can explain what you need in English, with no Japanese required. For children, greetings and small talk with the same person every week add up naturally. It is not a lesson, just everyday English.'),
('英語が苦手でも大丈夫です。ご要望は日本語で書くと、英語に翻訳されて担当に届きます。','Requests and reports are handled in the app, in English or Japanese.'),
('<small>おはよう！</small>',''),('<small>おはよう、マリアさん！</small>',''),('<small>今日は学校で何をしたの？</small>',''),('<small>サッカーしたよ！</small>',''),
# trust
('<h2 class="rv">ご家庭をお預かりする、4つの約束</h2>','<h2 class="rv">Four promises for your home</h2>'),
('<h3>いつも同じ人が伺います</h3><p>毎週同じ曜日・同じ時間に、同じ担当が伺います。ご家庭のやり方を覚えて、続けていきます。</p>','<h3>Always the same person</h3><p>The same housekeeper comes on the same day at the same time every week, and learns how your household likes things done.</p>'),
('<h3>鍵は番号で管理します</h3><p>お預かりした鍵には、お名前もご住所も書きません。お留守でも、退出の時に施錠の写真が届きます。</p>','<h3>Keys managed by number</h3><p>A key we hold carries no name and no address. Even when you are out, you receive a photo of the locked door when we leave.</p>'),
('<h3>やる場所を、契約で決めます</h3><p>どこをお掃除するかを先に決めて、毎回そのとおりに行います。終わったら、アプリに写真つきの報告が届きます。</p>','<h3>What we clean is set in the contract</h3><p>We agree in advance which areas we clean, and do exactly that every visit. Afterwards you receive a report with photos in the app.</p>'),
('<h3>お一人おひとりの声を、すぐに</h3><p>始まったばかりのサービスです。「ここをこうしてほしい」というご要望を、いつでもお聞かせください。すぐに直します。</p>','<h3>Your voice, acted on quickly</h3><p>We are a new service. Tell us any time what you would like done differently, and we will change it right away.</p>'),
('alt="鍵のお預かりの画面"','alt="Key holding screen"'),
('<figcaption><b>鍵のお預かり</b><span>鍵は番号だけで管理します。持つのは担当1名。毎月、責任者が現物を確認します。</span></figcaption>','<figcaption><b>Key holding</b><span>Keys are tracked by number only and held by one housekeeper. A manager checks the actual key every month.</span></figcaption>'),
('alt="お掃除完了と戸締まりの報告の画面"','alt="Cleaning and lock-up report screen"'),
('<figcaption><b>お掃除完了と、戸締まりの報告</b><span>終わるたびに、お掃除した場所と写真、窓と玄関のかぎの確認が届きます。</span></figcaption>','<figcaption><b>Cleaning and lock-up report</b><span>After every visit you receive the areas cleaned, photos, and confirmation that windows and the front door are locked.</span></figcaption>'),
('>※ 画面はイメージです。</p>','>* Screens are sample images, shown in Japanese.</p>'),
('<b>スタッフの身だしなみ</b><span>白のポロシャツ</span><span>黄色のエプロン</span><span>黒のズボン</span><span>手袋・マスク</span><span>髪は上で結ぶ</span><span>専用のトートバッグ</span>','<b>How our staff dress</b><span>White polo shirt</span><span>Yellow apron</span><span>Black trousers</span><span>Gloves and mask</span><span>Hair tied up</span><span>Company tote bag</span>'),
# flow
('<h2 class="rv">ご利用までの流れ</h2>','<h2 class="rv">How to start</h2>'),
('<b>ご相談・資料請求</b><span>フォームかお電話で、お気軽にどうぞ。</span>','<b>Contact us</b><span>Use the form or call us. No obligation.</span>'),
('<b>ご自宅で面談</b><span>お掃除の場所とご希望を、一緒に決めます。</span>','<b>Meeting at your home</b><span>We decide together which areas to clean and what you would like.</span>'),
('<b>ご契約</b><span>回数とオプションを選ぶと、月額がその場で分かります。</span>','<b>Contract</b><span>Choose the number of visits and options, and see your monthly price on the spot.</span>'),
('<b>訪問スタート</b><span>初回は担当と責任者が一緒に伺います。</span>','<b>Visits begin</b><span>On the first visit, your housekeeper comes with a manager.</span>'),
# faq
('<h2 class="rv">よくあるご質問</h2>','<h2 class="rv">Frequently asked questions</h2>'),
('<summary>留守中もお願いできますか。</summary><p>はい。鍵をお預かりし、お留守のあいだに作業を終えます。退出時には施錠の写真をアプリでお届けします。</p>','<summary>Can you clean while I am out?</summary><p>Yes. We hold a key and finish the work while you are away. When we leave, we send a photo of the locked door through the app.</p>'),
('<summary>英語が話せなくても大丈夫ですか。</summary><p>大丈夫です。ご要望は日本語で書いていただくと、英語に翻訳されて担当に届きます。ご報告も日本語で届きます。</p>','<summary>Do I need to speak Japanese?</summary><p>No. Our housekeepers speak English, and requests and reports in the app can be in English.</p>'),
('<summary>掃除の道具や洗剤は、用意が必要ですか。</summary><p>ご用意は不要です。ブラシ、クロス、基本の洗剤は担当が持参します。掃除機だけ、ご家庭のものをお借りします。</p>','<summary>Do I need to provide tools or detergent?</summary><p>No. Your housekeeper brings brushes, cloths and standard detergent. We only borrow your vacuum cleaner.</p>'),
('<summary>契約の期間と、やめる時の決まりは。</summary><p>年間契約で、1年ごとに更新します。お支払いは月額です。やめる場合は、1か月前までにご連絡ください。月の途中でやめる場合も、その月の料金は1か月分をいただきます。</p>','<summary>How long is the contract, and how do I cancel?</summary><p>The contract runs for one year and renews each year. You pay monthly. To cancel, please tell us at least one month ahead. If you stop partway through a month, that month is charged in full.</p>'),
('<summary>月額のほかに、費用はかかりますか。</summary><p>基本のお掃除だけなら、月額のほかにはかかりません。寝室や洗濯などを足す場合だけ、オプションの料金がかかります。</p>','<summary>Are there costs beyond the monthly price?</summary><p>Not for standard cleaning. You pay extra only if you add options such as bedrooms or laundry.</p>'),
('<summary>どの地域に来てもらえますか。</summary><p>名古屋市の東区・千種区・昭和区・名東区・瑞穂区と、その近くに伺います。</p>','<summary>Which areas do you cover?</summary><p>Higashi, Chikusa, Showa, Meito and Mizuho wards of Nagoya, and nearby.</p>'),
# heart
('<h2 class="rv">私たちの想い</h2>','<h2 class="rv">What we care about</h2>'),
('<p class="big rv">主婦と女性、そして<br><em>子どもの未来</em>を助ける。</p>','<p class="big rv">We help homemakers and women,<br>and <em>the future of children</em>.</p>'),
('<p class="sub rv">名古屋一、主婦と女性を助け、<br>子どもの未来を支える会社になります。</p>','<p class="sub rv">We aim to be the company in Nagoya that does the most for women, and for the future of their children.</p>'),
('<b>Help</b><small>助ける</small>','<b>Help</b><small>We help</small>'),('<b>Assurance</b><small>安心を守る</small>','<b>Assurance</b><small>Peace of mind</small>'),('<b>Care</b><small>思いやる</small>','<b>Care</b><small>Thoughtful</small>'),('<b>Heart</b><small>心をこめる</small>','<b>Heart</b><small>With heart</small>'),('<b>Inspire</b><small>未来を広げる</small>','<b>Inspire</b><small>A wider future</small>'),
# last
('<h2>まずは、お話を聞かせてください</h2>','<h2>Tell us about your home</h2>'),
('ご相談と資料請求は無料です。ご自宅の様子とご希望をうかがって、ぴったりの回数とオプションをご提案します。','Consultations are free. We will listen to how your home runs and what you need, then suggest the right number of visits and options.'),
('<a class="btn y" href="request.html">ご相談・資料請求（無料）</a>','<a class="btn y" href="request.html">Free consultation</a>'),
('<small>平日 9:00〜18:00</small>','<small>Weekdays 9:00–18:00</small>'),
# footer
('<div>Hachi Life（ハチライフ）<br>運営：サンエスサービス株式会社（外国人雇用30年）</div>','<div>Hachi Life<br>Operated by Sanesu Service Co., Ltd. (30 years employing foreign workers in Japan)</div>'),
('<a href="area/">対応エリア</a><a href="column/">コラム</a><a href="privacy.html">プライバシーポリシー</a><a href="en.html">English</a>','<a href="guide/hire-housekeeper-nagoya.html">Guide for expats</a><a href="privacy.html">Privacy policy (Japanese)</a><a href="./">日本語</a>'),
('当サービスは、介護・医療行為、お子さまのお預かりを行いません。写真と動画はイメージを含みます。© 2026 Hachi Life','We do not provide nursing care, medical care or childcare. Photos and videos include sample images. © 2026 Hachi Life'),
]
miss=[]
for a,b in T:
    if a not in s: miss.append(a[:70])
    s=s.replace(a,b)
# description
s=re.sub(r'<meta name="description" content="[^"]*">','<meta name="description" content="Hachi Life is a regular housekeeping service in Nagoya. The same English-speaking Filipino housekeeper visits every week. Living room, kitchen, bathroom, toilet, washbasin, entrance and windows are included. 1–3 visits a week, 4 hours each, from ¥54,500 a month (tax included, no joining fee). Higashi, Chikusa, Showa, Meito and Mizuho wards.">',s)
# FAQ structured data from the translated page
qa=re.findall(r'<details class="rv"><summary>(.*?)</summary><p>(.*?)</p></details>',s)
faq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":re.sub('<[^>]+>','',a)}} for q,a in qa]}
s=re.sub(r'<script type="application/ld\+json">\{"@context": "https://schema.org", "@type": "FAQPage".*?</script>',lambda m:'<script type="application/ld+json">'+json.dumps(faq,ensure_ascii=False)+'</script>',s,flags=re.S)
# english type tweaks
s=s.replace('</style>','html[lang=en] body{letter-spacing:0}html[lang=en] h1{letter-spacing:.02em;line-height:1.35;min-height:2.8em}html[lang=en] h2,html[lang=en] h3{letter-spacing:.01em}html[lang=en] .hs{letter-spacing:.06em}html[lang=en] .pc .nt{font-size:12.5px}html[lang=en] .og b,html[lang=en] .spot li b{white-space:nowrap}html[lang=en] .mvv .v small{white-space:normal;line-height:1.35}html[lang=en] .mvv .big{letter-spacing:.02em}html[lang=en] .mvv .sub{letter-spacing:.01em}\n@media(max-width:700px){html[lang=en] h1{font-size:8.2vw;min-height:4.2em}}\n</style>',1)
open(dst,'w',encoding='utf-8').write(s)
left=sorted(set(re.findall(r'[぀-ヿ一-鿿][^<>"\n]{0,40}',re.sub(r'<script type="application/ld.*?</script>','',s,flags=re.S))))
print('missing:',miss); print('japanese left:',left[:60])
