#!/usr/bin/env python3
"""Builds the TURTLE eKYC public pages (GitHub Pages). Edit the content below, run `python3 build.py`."""
from pathlib import Path

ROOT = Path(__file__).parent
EFFECTIVE = "2026年12月22日"
EFFECTIVE_EN = "December 22, 2026"
COMPANY = "株式会社タートル（TURTLE Inc.）"
ADDRESS = "〒730-0037 広島県広島市中区中町1-21-202"
ADDRESS_EN = "1-21-202 Nakamachi, Naka-ku, Hiroshima 730-0037, Japan"
REP = "代表取締役 亀田 直樹"
REP_EN = "Naoki Kameda, Representative Director"
CONTACT = "https://turtleai.co.jp/contact/"

NAV_JA = [("index.html", "トップ"), ("privacy.html", "プライバシーポリシー"), ("terms.html", "利用規約"), ("support.html", "サポート")]
NAV_EN = [("index.html", "Home"), ("privacy.html", "Privacy"), ("terms.html", "Terms"), ("support.html", "Support")]


def page(lang, name, title, body):
    nav = NAV_JA if lang == "ja" else NAV_EN
    prefix = "" if lang == "ja" else "../"
    other = f"en/{name}" if lang == "ja" else f"../{name}"
    links = "".join(f'<a href="{href}">{label}</a>' for href, label in nav)
    switch = f'<a href="{other}">{"English" if lang == "ja" else "日本語"}</a>'
    return f"""<!DOCTYPE html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} | TURTLE eKYC</title><link rel="stylesheet" href="{prefix}styles.css"></head>
<body><main>
<header class="site"><a class="brand" href="index.html">TURTLE eKYC</a><nav>{links}{switch}</nav></header>
{body}
<footer>© 2026 TURTLE Inc. ｜ {COMPANY if lang == "ja" else "TURTLE Inc."}</footer>
</main></body></html>
"""


# ---------------------------------------------------------------- Japanese
INDEX_JA = f"""<h1>TURTLE eKYC</h1>
<p class="lead">在留カード・パスポートのICチップと顔の確認で、スマートフォンだけで本人確認ができるアプリです。</p>
<p>TURTLE eKYC は、本人確認を必要とする事業者（以下「依頼元」）向けのサービスです。依頼元から届いたQRコードやリンクを開き、画面の案内に従ってカードをスマートフォンにかざし、顔の確認を行います。アカウント登録やログインは不要です。</p>
<div class="box"><strong>対応書類</strong>：在留カード・特別永住者証明書（第二世代・特定在留カードを含む）、ICチップ付きパスポート<br>
<strong>対応端末</strong>：NFC対応の iPhone（iOS 17以降）・Android 端末（Android 8.0以降）<br>
<strong>対応言語</strong>：日本語・英語・中国語（簡体字）・ベトナム語・タイ語・インドネシア語・フィリピン語・ヒンディー語・ベンガル語・クメール語・マレー語</div>
<h2>ご利用の流れ</h2>
<ol><li>依頼元から届いたQRコード・リンクを開く</li><li>取り扱う情報と送信先を確認して同意する</li><li>カードの番号などを入力し、カードをスマートフォンにかざす</li><li>画面の案内に従って顔の確認（約10秒）</li><li>送信完了。結果は依頼元が確認します</li></ol>
<h2>関連ページ</h2>
<ul><li><a href="privacy.html">プライバシーポリシー</a></li><li><a href="terms.html">利用規約</a></li><li><a href="support.html">サポート・お問い合わせ</a></li></ul>
<p>運営：{COMPANY}</p>"""

PRIVACY_JA = f"""<h1>プライバシーポリシー</h1>
<p class="meta">制定日：{EFFECTIVE}　{COMPANY}</p>
<p>{COMPANY}（以下「当社」）は、本人確認アプリ「TURTLE eKYC」（iOS版・iOS App Clip・Android版を含みます。以下「本アプリ」）と、その本人確認サービス（以下あわせて「本サービス」）で取り扱う個人情報を、個人情報の保護に関する法律（以下「個人情報保護法」）その他の法令を守って、次のとおり取り扱います。</p>
<p>本サービスでは、当社は、本人確認を必要とする事業者（以下「依頼元」）から本人確認業務の委託を受け、依頼元に代わって個人情報を取得し、取り扱います（個人情報保護法第27条第5項第1号の委託）。本人確認のために取得した情報は依頼元の個人情報であり、当社は依頼元との契約と依頼元の指示の範囲内でのみ取り扱います。依頼元による利用は、依頼元のプライバシーポリシーに従います。なお、お問い合わせの内容など当社が自ら取得する情報は、当社が本ポリシーに従って取り扱います。</p>

<h2>1. 取得する情報</h2>
<table>
<tr><th>本人確認書類のICチップの情報</th><td>在留カード・特別永住者証明書・パスポートのICチップに記録された情報（氏名、生年月日、性別、国籍・地域、住居地、在留資格、在留期間、就労制限の有無、カード番号・旅券番号、有効期限、顔写真、券面の画像、電子署名データ等。書類の種類により異なります）</td></tr>
<tr><th>ICチップを開くための情報</th><td>カード番号、または旅券番号・生年月日・有効期限。ICチップを開くために利用者が入力する値で、端末内でだけ使います。入力した値そのものは当社へ送信・保存しません（ICチップに記録された番号等は、上の行のとおりICチップの情報として送信されます）。</td></tr>
<tr><th>顔の動画・画像</th><td>なりすまし防止の確認（生体確認）のため撮影します。撮影データは Amazon Web Services のサービスへ直接送られ、当社は動画を受け取りません。生体確認の結果（信頼度）と、ICチップの顔写真との照合結果（類似度）を記録します。照合に使った顔画像は保存せず、その識別値（ハッシュ値）だけを記録します。</td></tr>
<tr><th>住所確認の書類</th><td>依頼元が求めた場合だけ、写真またはPDF 1点（写真は位置情報などを取り除いて送信します）。</td></tr>
<tr><th>依頼元から受け取る情報</th><td>依頼元が本人確認の依頼時に登録した申込情報（氏名、生年月日、国籍、カード番号等。依頼元により異なります）。ICチップの情報と照合するために使います。</td></tr>
<tr><th>端末・利用の情報</th><td>端末の種類（iOS／Android）、OSとアプリのバージョン、選んだ言語、通信の記録（日時・IPアドレス等。不正防止と障害対応のため）。IPアドレスから位置を推定することはしません。</td></tr>
</table>
<p>本アプリは、広告、利用状況の追跡（トラッキング）、他社アプリとの情報共有を行いません。マイクの音声は録音・送信しません。位置情報は取得しません。</p>

<h2>2. 利用目的</h2>
<p>当社は、依頼元から委託を受けた業務として、次の目的の範囲でのみ取り扱います。</p>
<ol>
<li>依頼元が法令（犯罪による収益の移転防止に関する法律、携帯音声通信事業者による契約者等の本人確認等及び携帯音声通信役務の不正な利用の防止に関する法律、出入国管理及び難民認定法等）や自社の規程に基づいて行う本人確認</li>
<li>ICチップの電子署名による書類の真正性の確認、なりすまし・書類の偽造などの不正の防止</li>
<li>本人確認の記録の作成・保存（依頼元の法令上の義務を果たすため）</li>
<li>本サービスの安全な運用（障害対応、不正アクセスの防止、利用件数の集計と依頼元への請求）</li>
<li>本人確認に関するお問い合わせへの対応</li>
</ol>
<p>これ以外の目的（宣伝、AIの学習、他のサービスへの利用など）には使いません。</p>

<h2>3. 依頼元へのお渡しと第三者提供</h2>
<p>当社は、本人確認の結果と、確認に使った情報（第1項の情報のうち依頼元が必要とするもの）を、本人確認を依頼した依頼元にお渡しします。これは依頼元から委託を受けた業務として行うもので、第三者への提供にはあたりません。本アプリの同意画面では、依頼元の名前とお渡しする情報をお示しし、同意をいただいてから本人確認を始めます。</p>
<p>当社は、ある依頼元のために取得した情報を、他の依頼元のための本人確認や当社自身の目的に使ったり、他の依頼元の情報と照らし合わせたりしません。</p>
<p>依頼元とは個人情報の取扱いに関する契約を結び、本ポリシーと同等以上の保護と、法令に従った取扱いを求めています。</p>
<p>法令に基づく場合（裁判所・捜査機関等からの法令に基づく照会等）を除き、依頼元以外の第三者に提供しません。</p>

<h2>4. 業務の再委託</h2>
<p>当社は、依頼元の承諾を得て、次の事業者に業務の一部を再委託します。</p>
<table>
<tr><th>Amazon Web Services, Inc.（アメリカ合衆国）</th><td>顔の生体確認・顔照合の処理（Amazon Rekognition。日本国内の東京リージョンで処理）。当社は、データを同社のAIサービスの改善に使わせない設定（オプトアウト）を行います。</td></tr>
</table>
<p>当社のサーバーは国内のサーバー事業者（エックスサーバー株式会社）の設備を利用していますが、データは当社が暗号化して保存し、同社は契約上データの内容を取り扱いません。暗号化したバックアップは日本国内で保管します。また、依頼元への料金の請求には Stripe, Inc.（アメリカ合衆国）を利用しますが、本人確認を受ける方の個人情報は送りません。</p>
<p>再委託先とは契約等で安全管理措置を求め、必要かつ適切な監督を行います。</p>

<h2>5. 外国にある第三者について</h2>
<p>顔の生体確認・顔照合の処理を再委託している Amazon Web Services, Inc. は、アメリカ合衆国の事業者です（処理は日本国内の東京リージョンで行います）。</p>
<p>当社は、同社が個人情報取扱事業者が講ずべき措置に相当する措置を継続的に講じる体制を整えていることを、同社とのデータ処理に関する契約と、情報セキュリティの国際規格（ISO/IEC 27001・27017・27018）の認証により確認し、その実施状況を年1回以上確認しています。</p>
<p>アメリカ合衆国の個人情報の保護に関する制度は、個人情報保護委員会が公表している「外国における個人情報の保護に関する制度等の調査」でご確認いただけます。</p>
<p>ご本人から求めがあった場合は、個人情報保護法第28条第3項に基づき、同社が講じている措置の概要、当社による確認の方法と頻度、同国の制度など、法令で定める事項をお知らせします（第11項の窓口）。</p>

<h2>6. 端末での取り扱い</h2>
<p>読み取ったデータ、顔の動画、通信用の鍵は端末に保存せず、送信後や中止時に消去します。端末に残るのは、選んだ言語の設定と、App Clip からアプリへ引き継ぐための一回限りのリンク（10分で無効）だけです。</p>

<h2>7. 保存期間と削除</h2>
<ul>
<li><strong>法令に基づく本人確認記録</strong>：依頼元が法令に基づき保存すべき記録（本人確認の結果、申込情報、ICチップの情報、画像、追加書類）は、依頼元から取引・契約の終了日の連絡を受けるまで保存し、その日から法令が定める期間（例：犯罪による収益の移転防止に関する法律では7年間、携帯電話不正利用防止法では3年間）が過ぎた後に削除します。取引・契約が続いている間は削除されません。</li>
<li><strong>法令上の保存義務がない本人確認</strong>：判定（承認・却下）から30日後に、すべての情報を削除します。</li>
<li><strong>ICチップの生データとICチップの顔写真</strong>：承認された法令上の本人確認記録に含まれるものを除き、判定から30日後に削除します。</li>
<li><strong>本人確認が完了しなかった場合</strong>（期限切れ・中止）：30日後に削除します。</li>
<li><strong>顔の動画</strong>：当社は受け取らず、保存しません。照合に使った顔画像も保存しません。</li>
<li><strong>通信の記録（IPアドレス等）</strong>：90日保存した後に削除します。</li>
<li><strong>操作の記録・削除の記録</strong>：改ざんを防ぐため、操作の記録（管理用の番号のみで、氏名や画像は含みません）と、削除した記録の識別値（ハッシュ値）・削除日時は、削除後も最長10年間保存します。</li>
<li><strong>バックアップ</strong>：障害に備えたバックアップには、削除後も最長35日間残り、その後自動で消去されます。</li>
<li>依頼元から保存の指示（法的保全）があった場合や、裁判・捜査等のため保存が必要な場合は、必要な期間に限り削除を止めることがあります。</li>
</ul>

<h2>8. 安全管理措置</h2>
<p>当社は、個人データの漏えい等を防ぐため、次の措置を講じています。</p>
<ul>
<li><strong>基本方針</strong>：法令の遵守、安全管理、お問い合わせ窓口等について本ポリシーを定めています。</li>
<li><strong>規律の整備</strong>：取得・利用・保存・削除の各段階の取扱方法と担当者の役割を社内規程で定めています。</li>
<li><strong>組織的安全管理措置</strong>：個人データの取扱いの責任者を置き、取り扱う担当者と権限を限定しています。法令や規程に反する事実や漏えい等の兆候を把握したときの報告・連絡体制を整え、取扱状況を定期的に点検しています。</li>
<li><strong>人的安全管理措置</strong>：従業者に秘密保持を義務づけ、個人データの取扱いに関する教育を定期的に行っています。</li>
<li><strong>物理的安全管理措置</strong>：個人データは入退室が管理された国内のデータセンターに保存しています。個人データを扱う機器・電子媒体の盗難・紛失を防ぐ措置を講じ、削除・廃棄は復元できない方法で行います。</li>
<li><strong>技術的安全管理措置</strong>：通信の暗号化（HTTPS。iOSアプリでは接続先の証明書を固定）、保存データの暗号化（AES-256-GCM）と暗号鍵の分離管理、依頼元ごとのデータの分離、二段階認証による担当者のアクセス制御、短時間で無効になる接続情報と一回限りのQRコード・リンク、改ざん検知つきの操作記録を行っています。書類の真正性は、出入国在留管理庁・各国政府の公開鍵による電子署名の検証で確認します。</li>
<li><strong>外的環境の把握</strong>：個人データは日本国内（当社のサーバーと Amazon Web Services の東京リージョン）で保存・処理しています。Amazon Web Services, Inc. はアメリカ合衆国の事業者であるため、同国の個人情報の保護に関する制度を把握したうえで安全管理措置を講じています（第5項）。</li>
</ul>
<p>漏えい等が発生した場合は、依頼元と協力し、法令に従って個人情報保護委員会への報告とご本人への通知を行います。</p>

<h2>9. 開示・訂正・削除等のご請求</h2>
<p>本人確認のために取得した情報は、依頼元の保有個人データとして依頼元が管理しています。利用目的の通知、開示、訂正・追加・削除、利用停止・消去、第三者提供の停止、第三者提供記録の開示のご請求は、本人確認を依頼した依頼元の窓口にお申し出ください。</p>
<p>当社の窓口（第11項）にお申し出いただいた場合も受け付けます。依頼元の名前と本人確認を行った日時をお知らせください。ご本人であることを確認したうえで依頼元にお伝えし、依頼元の指示に従って当社でも削除等を行います。ご本人の確認の方法は、お申し出の内容に応じてご案内します。代理人によるご請求の場合は、代理権を確認できる書類（委任状、法定代理人の場合は戸籍謄本等）をお願いします。手数料はいただきません。</p>
<p>法令（犯罪による収益の移転防止に関する法律等）で依頼元に保存が義務づけられた記録は、その期間中は削除できません。</p>
<p>当社が自ら取得した情報（お問い合わせの内容等）についてのご請求には、当社が法令に従い遅滞なく対応します。</p>

<h2>10. 同意の撤回・本人確認の中止</h2>
<p>同意はいつでも撤回できます。送信が完了する前であれば、画面の「中止」を押すかアプリを閉じることで本人確認をやめられます。その場合、読み取ったデータと顔の動画は端末から消去されます。それまでに送信された情報は、第7項のとおり30日後に削除します。送信後に同意を撤回したい場合やデータの削除を希望する場合は、第9項の方法でお申し出ください。同意しない場合や同意を撤回した場合、本アプリでの本人確認は行えません。依頼元が用意する別の本人確認方法をご利用ください。</p>

<h2>11. お問い合わせ窓口</h2>
<p>{COMPANY}　個人情報お問い合わせ窓口<br>所在地：{ADDRESS}<br>代表者：{REP}<br>お問い合わせフォーム：<a href="{CONTACT}">{CONTACT}</a><br>当社は認定個人情報保護団体に加入していません。</p>

<h2>12. 改定</h2>
<p>法令の改正やサービスの変更に応じて本ポリシーを改定することがあります。利用目的を変更する場合は、変更前の利用目的と関連性を有すると合理的に認められる範囲で行い、変更後の利用目的をこのページで公表します。改定後のポリシーはこのページに掲載した時から効力を生じ、重要な変更は本アプリでもお知らせします。</p>
<p class="meta">{EFFECTIVE} 制定</p>"""

TERMS_JA = f"""<h1>利用規約</h1>
<p class="meta">制定日：{EFFECTIVE}　{COMPANY}</p>
<p>この利用規約（以下「本規約」）は、{COMPANY}（以下「当社」）が提供する本人確認アプリ「TURTLE eKYC」（iOS版・iOS App Clip・Android版を含みます。以下「本アプリ」）を利用して本人確認を受ける方（以下「利用者」）に適用されます。</p>

<h2>第1条（本アプリの内容）</h2>
<ol><li>本アプリは、本人確認を必要とする事業者（以下「依頼元」）から当社が委託を受けて、利用者の本人確認書類のICチップの読み取り、顔の確認を行い、その結果を依頼元にお渡しするものです。</li>
<li>本人確認の可否、契約の締結その他の判断は依頼元が行います。当社は、依頼元が行った判断の内容について責任を負いません。ただし、当社の処理の誤りによって利用者に損害が生じた場合は、第7条に従います。</li></ol>

<h2>第2条（同意）</h2>
<ol><li>利用者は、本規約と<a href="privacy.html">プライバシーポリシー</a>の内容を確認し、本アプリの同意画面で同意したうえで本アプリを利用するものとします。同意画面で同意したとき、本規約に同意したものとみなします。</li>
<li>利用者が未成年の場合は、法定代理人の同意を得て利用してください。</li>
<li>利用者は、プライバシーポリシー第10項のとおり、いつでも同意を撤回し、本人確認をやめることができます。</li></ol>

<h2>第3条（利用料金）</h2>
<p>利用者が本アプリを利用するための料金はかかりません。ただし、通信料は利用者の負担となります。</p>

<h2>第4条（禁止事項）</h2>
<p>利用者は、次の行為をしてはなりません。</p>
<ol><li>他人の本人確認書類を使う行為、他人になりすます行為</li>
<li>偽造・変造された書類、改造したICチップを使う行為</li>
<li>写真・動画・画面・マスク等を使って顔の確認を欺こうとする行為</li>
<li>本アプリやサーバーの解析、改変、不正アクセス、過度な負荷をかける行為</li>
<li>依頼元から受け取ったQRコード・リンクを第三者に渡す行為</li>
<li>法令または公序良俗に反する行為</li></ol>
<p>これらの行為が確認された場合、当社は本人確認を中止し、依頼元から委託を受けた業務として依頼元に報告します。法令に基づく場合は、関係機関に報告することがあります。</p>

<h2>第5条（利用者の責任）</h2>
<ol><li>利用者は、自分の書類と自分の顔で、正確に本人確認を行うものとします。</li>
<li>利用者の端末・通信環境、書類の破損、ICチップの故障等により本人確認ができない場合があります。この場合は依頼元にご相談ください。依頼元が用意する別の本人確認方法を利用できる場合があります。</li></ol>

<h2>第6条（サービスの変更・停止）</h2>
<p>当社は、保守、障害、法令の改正その他やむを得ない理由がある場合、本アプリの全部または一部を変更・停止することがあります。</p>

<h2>第7条（損害賠償）</h2>
<ol><li>本アプリは、対応する書類と端末（<a href="index.html">トップページ</a>に記載）で動作するよう提供していますが、端末の機種や書類の状態により動作しない場合があります。</li>
<li>当社の故意または過失によって利用者に損害が生じた場合、当社はその損害を賠償します。</li>
<li>前項の場合で、当社の過失が軽過失（重大な過失を除きます）であるときは、当社の賠償責任は、利用者に現実に生じた通常の損害に限ります。</li></ol>

<h2>第8条（個人情報）</h2>
<p>当社は、利用者の個人情報を<a href="privacy.html">プライバシーポリシー</a>に従って取り扱います。</p>

<h2>第9条（規約の変更）</h2>
<ol><li>当社は、次のいずれかに当たる場合、民法第548条の4の定めに従い、本規約を変更することがあります。
<ul><li>変更が利用者の一般の利益に適合する場合</li>
<li>変更が本規約の目的に反せず、変更の必要性、変更後の内容の相当性その他の変更に係る事情に照らして合理的なものである場合</li></ul></li>
<li>変更する場合は、効力発生日を定め、その日より前に、本規約を変更する旨、変更後の内容、効力発生日をこのページに掲載してお知らせします。</li></ol>

<h2>第10条（準拠法・管轄）</h2>
<p>本規約は日本法に準拠します。本アプリに関する紛争は、利用者の住所地を管轄する地方裁判所または広島地方裁判所を第一審の管轄裁判所とします。</p>

<h2>お問い合わせ</h2>
<p>{COMPANY}　{ADDRESS}<br>お問い合わせフォーム：<a href="{CONTACT}">{CONTACT}</a></p>
<p class="meta">{EFFECTIVE} 制定</p>"""

SUPPORT_JA = f"""<h1>サポート・お問い合わせ</h1>
<h2>よくあるご質問</h2>
<p><strong>Q. QRコード・リンクはどこで手に入りますか？</strong><br>本人確認を依頼した事業者（依頼元）からお送りしています。当社からは発行できません。期限切れの場合は依頼元にご連絡ください。</p>
<p><strong>Q. カードを読み取れません。</strong><br>カードを端末の背面（iPhoneは上部、Androidは機種により中央付近）に当て、読み取りが終わるまで動かさないでください。スマホケースやカードケースは外してください。Androidの場合は設定でNFCをオンにしてください。</p>
<p><strong>Q. 顔の確認がうまくいきません。</strong><br>明るい場所で、帽子・マスク・サングラスを外し、画面の枠に顔を合わせてください。</p>
<p><strong>Q. 途中でやめたい。</strong><br>画面の「中止」を押すか、アプリを閉じてください。読み取ったデータと顔の動画は端末から消去されます（<a href="privacy.html">プライバシーポリシー</a>第10項）。</p>
<p><strong>Q. 送ったデータを削除してほしい。</strong><br>本人確認のデータは依頼元が管理しているため、まず依頼元の窓口にお申し出ください。下のフォームでも受け付け、ご本人であることを確認したうえで依頼元にお伝えします。法令で保存が義務づけられた記録は、その期間中は削除できない場合があります（<a href="privacy.html">プライバシーポリシー</a>第7項・第9項）。</p>
<p><strong>Q. アカウントの削除方法は？</strong><br>本アプリにはアカウントやログインがありません。アプリを削除すると、端末には何も残りません。送信済みのデータの削除は、上の質問をご覧ください。</p>
<h2>お問い合わせ窓口</h2>
<p>お問い合わせフォーム：<a href="{CONTACT}">{CONTACT}</a><br>件名に「TURTLE eKYC」とご記入ください。依頼元の名前、本人確認を行った日時、端末の機種をお書きいただくと早く対応できます。<br>カード番号や顔写真はフォームに書かないでください。</p>
<p>運営：{COMPANY}　{ADDRESS}</p>"""

# ---------------------------------------------------------------- English
INDEX_EN = f"""<h1>TURTLE eKYC</h1>
<p class="lead">Verify your identity with just your smartphone, using the IC chip of your residence card or passport and a short face check.</p>
<p>TURTLE eKYC is provided to businesses that need to verify identity (the "Requester"). Open the QR code or link you received from the Requester, hold your card to your phone and follow the face check. No account or login is needed.</p>
<div class="box"><strong>Documents</strong>: Japanese residence card and special permanent resident certificate (including second-generation and specified residence cards), e-passports with a chip<br>
<strong>Devices</strong>: NFC-capable iPhone (iOS 17 or later) and Android devices (Android 8.0 or later)<br>
<strong>Languages</strong>: Japanese, English, Simplified Chinese, Vietnamese, Thai, Indonesian, Filipino, Hindi, Bengali, Khmer, Malay</div>
<h2>Related pages</h2>
<ul><li><a href="privacy.html">Privacy Policy</a></li><li><a href="terms.html">Terms of Use</a></li><li><a href="support.html">Support</a></li></ul>
<p>Operated by TURTLE Inc.</p>"""

PRIVACY_EN = f"""<h1>Privacy Policy</h1>
<p class="meta">Effective {EFFECTIVE_EN} — TURTLE Inc. This is a translation; the <a href="../privacy.html">Japanese version</a> prevails.</p>
<p>TURTLE Inc. ("we") handles personal information in the identity verification app "TURTLE eKYC" (iOS, iOS App Clip and Android; the "App") and its verification service (together, the "Service") in compliance with the Act on the Protection of Personal Information of Japan (the "APPI") and other laws.</p>
<p>We provide the Service as a processor: businesses that need to verify identity (each a "Requester") entrust the verification to us, and we collect and handle personal information on their behalf (entrustment under Article 27(5)(i) of the APPI). Information collected for a verification belongs to the Requester, and we handle it only under our contract with the Requester and its instructions. The Requester's own use is governed by its privacy policy. Information we collect for ourselves, such as inquiries, is handled by us under this policy.</p>
<h2>1. Information we collect</h2>
<ul>
<li><strong>IC chip data</strong> of your residence card, special permanent resident certificate or passport: name, date of birth, sex, nationality/region, address, status and period of residence, work restriction, card/passport number, expiry date, face photo, card images and digital signature data (depending on the document).</li>
<li><strong>Chip access values</strong> (card number, or passport number, date of birth and expiry date) that you type to open the chip: used only on your device; the typed values themselves are never sent to or stored by us (numbers recorded in the chip are sent as chip data above).</li>
<li><strong>Face video/images</strong> for the liveness (anti-spoofing) check, sent directly to Amazon Web Services. We do not receive the video. We record the liveness confidence and the similarity to the chip photo; we do not keep the image used for comparison, only a hash of it.</li>
<li><strong>Address document</strong> (one photo or PDF) only if the Requester asks for it; location data is removed from photos.</li>
<li><strong>Application data from the Requester</strong> (e.g. name, date of birth, nationality, card number) to compare with the chip data.</li>
<li><strong>Device and usage data</strong>: device type (iOS/Android), OS and app version, chosen language, and access logs (time, IP address) for fraud prevention and troubleshooting. We do not infer location from IP addresses.</li>
</ul>
<p>The App has no advertising and no tracking, shares nothing with other apps, does not record microphone audio and does not collect location.</p>
<h2>2. Purposes</h2>
<p>As work entrusted by the Requester, we handle the information only for:</p>
<ol><li>Identity verification by the Requester under Japanese laws (e.g. the Act on Prevention of Transfer of Criminal Proceeds, the Mobile Phone Improper Use Prevention Act, the Immigration Control Act) or its own rules</li>
<li>Verifying document authenticity via the chip's digital signature and preventing impersonation and forgery</li>
<li>Creating and keeping verification records for the Requester's legal obligations</li>
<li>Operating the Service securely (troubleshooting, preventing unauthorized access, counting usage for billing the Requester)</li>
<li>Responding to inquiries about verifications</li></ol>
<p>We do not use the data for marketing, AI training or any other service.</p>
<h2>3. Delivery to the Requester and third parties</h2>
<p>We deliver the verification result and the information used (as needed by the Requester) to the Requester that asked for the verification. This is part of the entrusted work and is not a provision to a third party. The consent screen shows the Requester's name and the information delivered, and verification starts only after you agree.</p>
<p>We do not use information collected for one Requester for another Requester or for our own purposes, and we do not cross-check it with other Requesters' data. Requesters are bound by contract to protect personal information at least as well as this policy and in compliance with law.</p>
<p>Except as required by law (e.g. lawful requests from courts or investigative authorities), we do not provide it to anyone other than the Requester.</p>
<h2>4. Subcontracting</h2>
<p>With the Requester's approval we subcontract part of the work to:</p>
<ul><li><strong>Amazon Web Services, Inc. (USA)</strong>: liveness and face comparison (Amazon Rekognition), processed in the Tokyo region. We opt out of the use of this data for improving AWS AI services.</li></ul>
<p>Our servers run on facilities of a Japanese hosting provider (XSERVER Inc.); data is encrypted by us and the provider does not handle its content under contract. Encrypted backups are kept in Japan. We bill Requesters through Stripe, Inc. (USA); no personal data of the person being verified is sent to Stripe. We require security measures from subcontractors by contract and supervise them appropriately.</p>
<h2>5. Third parties in foreign countries</h2>
<p>Amazon Web Services, Inc., to which we subcontract liveness and face comparison, is a US company (processing takes place in the Tokyo region). We have confirmed through our data processing agreement with it and its ISO/IEC 27001, 27017 and 27018 certifications that it maintains a system to continuously take measures equivalent to those required of businesses under the APPI, and we check this at least once a year. For the US personal information protection system, see the survey of foreign systems published by Japan's Personal Information Protection Commission. On request (contact in section 11) we will provide the information required by Article 28(3) of the APPI, including an outline of those measures, how and how often we check them, and the US system.</p>
<h2>6. On your device</h2>
<p>Read data, face video and session keys are not stored on the device and are erased after sending or cancelling. Only your language setting and a one-time hand-off link from the App Clip to the app (valid for 10 minutes) remain.</p>
<h2>7. Retention and deletion</h2>
<ul><li><strong>Records the Requester must keep by law</strong> (result, application data, chip data, images, additional documents) are kept until the Requester tells us the transaction or contract end date, and deleted after the legal period from that date (e.g. 7 years under the Act on Prevention of Transfer of Criminal Proceeds; 3 years under the Mobile Phone Improper Use Prevention Act). They are not deleted while the transaction or contract continues.</li>
<li><strong>Verifications without a legal retention duty</strong>: all data is deleted 30 days after the decision (approval or rejection).</li>
<li><strong>Raw chip data and chip face photos</strong>, except those in approved legal records, are deleted 30 days after the decision.</li>
<li><strong>Verifications not completed</strong> (expired or cancelled) are deleted after 30 days.</li>
<li><strong>Face video</strong>: we never receive or store it, nor the image used for comparison.</li>
<li><strong>Access logs</strong> (including IP addresses) are deleted after 90 days.</li>
<li><strong>Operation and deletion records</strong>: to prevent tampering, operation logs (reference numbers only, no names or images) and hashes and times of deleted records are kept for up to 10 years.</li>
<li><strong>Backups</strong> may retain deleted data for up to 35 days, after which it is erased automatically.</li>
<li>Deletion may be suspended only as long as needed if the Requester instructs a legal hold or for litigation or investigations.</li></ul>
<h2>8. Security measures</h2>
<ul><li><strong>Basic policy</strong>: this policy sets out legal compliance, security and our inquiry desk.</li>
<li><strong>Internal rules</strong> define handling at each stage (collection, use, storage, deletion) and staff roles.</li>
<li><strong>Organizational</strong>: a responsible manager, limited staff and permissions, reporting lines for violations or incidents, and regular reviews.</li>
<li><strong>Human</strong>: confidentiality obligations and regular training for staff.</li>
<li><strong>Physical</strong>: data is stored in access-controlled data centers in Japan; devices and media are protected against theft and loss; deletion and disposal are irreversible.</li>
<li><strong>Technical</strong>: HTTPS (with certificate pinning in the iOS app), AES-256-GCM encryption at rest with separately managed keys, per-Requester data separation, two-factor staff access control, short-lived credentials and one-time QR codes/links, tamper-evident logs, and authenticity checks against public keys of the Immigration Services Agency of Japan and national governments.</li>
<li><strong>External environment</strong>: data is stored and processed in Japan (our servers and the AWS Tokyo region). As Amazon Web Services, Inc. is a US company, we take measures with an understanding of the US system (section 5).</li></ul>
<p>If a data breach occurs, we will work with the Requester to report to the Personal Information Protection Commission and notify you as required by law.</p>
<h2>9. Your requests</h2>
<p>Verification data is held by the Requester as its retained personal data. Please send requests for notification of purpose, disclosure, correction, deletion, suspension of use, stopping provision to third parties, or disclosure of provision records to the Requester. We also accept requests at the contact in section 11: tell us the Requester's name and the date of verification. After confirming your identity we will pass the request to the Requester and delete data as it instructs. Agents must provide proof of authority. There is no fee. Records the Requester must keep by law cannot be deleted during the legal period. We respond to requests about information we collect for ourselves (such as inquiries) without delay as required by law.</p>
<h2>10. Withdrawing consent</h2>
<p>You can withdraw consent at any time. Before sending completes, tap "Cancel" or close the App; read data and face video are erased from the device. Information already sent is deleted after 30 days as in section 7. To withdraw after sending or to request deletion, follow section 9. If you do not consent or withdraw consent, verification with the App is not possible; please use another method offered by the Requester.</p>
<h2>11. Contact</h2>
<p>TURTLE Inc. — Personal Information Inquiries<br>{ADDRESS_EN}<br>{REP_EN}<br>Contact form: <a href="{CONTACT}">{CONTACT}</a><br>We are not a member of an accredited personal information protection organization.</p>
<h2>12. Changes</h2>
<p>We may revise this policy for legal or service changes. Any change of purpose will stay within the scope reasonably related to the original purpose, and the new purpose will be published on this page. Revisions take effect when posted here; important changes are also announced in the App.</p>"""

TERMS_EN = f"""<h1>Terms of Use</h1>
<p class="meta">Effective {EFFECTIVE_EN} — TURTLE Inc. This is a translation; the <a href="../terms.html">Japanese version</a> prevails.</p>
<p>These Terms apply to anyone who verifies their identity using the TURTLE eKYC app (iOS, iOS App Clip and Android; the "App") provided by TURTLE Inc. ("we").</p>
<h2>1. The App</h2><p>Entrusted by the business that needs to verify your identity (the "Requester"), we read the IC chip of your document, perform a face check and deliver the result to the Requester. The Requester decides on the verification and any contract; we are not responsible for its decisions. Damage caused by errors in our processing is handled under section 7.</p>
<h2>2. Consent</h2><p>By agreeing on the consent screen you accept these Terms and the <a href="privacy.html">Privacy Policy</a>. Minors must have the consent of a legal guardian. You may withdraw consent and stop at any time (Privacy Policy section 10).</p>
<h2>3. Fees</h2><p>The App is free for you. Data charges are your own.</p>
<h2>4. Prohibited acts</h2><ul><li>Using another person's document or impersonating another person</li><li>Using forged or altered documents or modified chips</li><li>Deceiving the face check with photos, videos, screens or masks</li><li>Reverse engineering, tampering, unauthorized access or excessive load</li><li>Passing your QR code or link to others</li><li>Any act violating laws or public order</li></ul>
<p>If such acts are found, we will stop the verification and report to the Requester as part of the entrusted work, and may report to authorities where required by law.</p>
<h2>5. Your responsibility</h2><p>Verify accurately with your own document and face. Verification may fail because of your device, network or a damaged document; please contact the Requester, which may offer another method.</p>
<h2>6. Changes and suspension</h2><p>We may change or suspend the App for maintenance, failures, legal changes or other unavoidable reasons.</p>
<h2>7. Damages</h2><p>The App is provided to work with the supported documents and devices listed on the <a href="index.html">home page</a>, but may not work with some devices or documents. If you suffer damage due to our intent or negligence, we will compensate it. Where our negligence is ordinary (not gross) negligence, our liability is limited to ordinary damages actually incurred.</p>
<h2>8. Personal information</h2><p>We handle your personal information according to the <a href="privacy.html">Privacy Policy</a>.</p>
<h2>9. Changes to these Terms</h2><p>We may change these Terms under Article 548-4 of the Civil Code of Japan where the change is in the general interest of users, or is reasonable and not contrary to the purpose of these Terms. We will post the change, the new terms and the effective date on this page before the effective date.</p>
<h2>10. Governing law and jurisdiction</h2><p>These Terms are governed by Japanese law. The district court with jurisdiction over your address or the Hiroshima District Court has jurisdiction in the first instance.</p>
<p>Contact: <a href="{CONTACT}">{CONTACT}</a></p>"""

SUPPORT_EN = f"""<h1>Support</h1>
<h2>FAQ</h2>
<p><strong>Where do I get the QR code or link?</strong><br>From the business that asked you to verify your identity. We cannot issue it. If it has expired, contact that business.</p>
<p><strong>The card cannot be read.</strong><br>Hold the card against the back of the phone (top of an iPhone; around the middle on most Android phones) and keep still until reading finishes. Remove phone and card cases. On Android, turn NFC on in Settings.</p>
<p><strong>The face check fails.</strong><br>Use a bright place, remove hats, masks and sunglasses, and keep your face in the frame.</p>
<p><strong>I want to stop.</strong><br>Tap "Cancel" or close the App. Read data and face video are erased from your device (<a href="privacy.html">Privacy Policy</a> section 10).</p>
<p><strong>Please delete my data.</strong><br>Verification data is managed by the requesting business, so please contact it first. We also accept requests through the form below and pass them on after confirming your identity. Records that must be kept by law may not be deleted during the legal period (<a href="privacy.html">Privacy Policy</a> sections 7 and 9).</p>
<p><strong>How do I delete my account?</strong><br>The App has no accounts or logins. Deleting the App leaves nothing on your device. For data already sent, see the question above.</p>
<h2>Contact</h2>
<p>Contact form: <a href="{CONTACT}">{CONTACT}</a> — please write "TURTLE eKYC" in the subject, plus the requesting business, date of verification and device model. Do not write card numbers or photos in the form.</p>
<p>Operated by TURTLE Inc., {ADDRESS_EN}</p>"""


def main():
    pages = {
        "ja": {"index.html": ("TURTLE eKYC", INDEX_JA), "privacy.html": ("プライバシーポリシー", PRIVACY_JA), "terms.html": ("利用規約", TERMS_JA), "support.html": ("サポート", SUPPORT_JA)},
        "en": {"index.html": ("TURTLE eKYC", INDEX_EN), "privacy.html": ("Privacy Policy", PRIVACY_EN), "terms.html": ("Terms of Use", TERMS_EN), "support.html": ("Support", SUPPORT_EN)},
    }
    for lang, files in pages.items():
        out = ROOT if lang == "ja" else ROOT / "en"
        out.mkdir(exist_ok=True)
        for name, (title, body) in files.items():
            (out / name).write_text(page(lang, name, title, body), encoding="utf-8")
    (ROOT / ".nojekyll").write_text("")
    print("built")


if __name__ == "__main__":
    main()
