/* tinfo-v1：各國時區、緊急電話、機場（旅遊小幫手 v37 抽出，兩個 App 共用；不要改壞格式，要大改請做 v2） */
(function(){
const EN_SAY='Please take me to this address.';
const CTRY=[
  {c:'TW',n:'台灣',re:'台灣|臺灣|台北|臺北|新北|基隆|桃園|新竹|台中|臺中|彰化|南投|嘉義|台南|臺南|高雄|屏東|墾丁|宜蘭|花蓮|台東|臺東|澎湖|金門|馬祖|綠島|蘭嶼|小琉球|九份|日月潭|阿里山',tz:'Asia/Taipei',pol:'110',amb:'119',home:1},
  {c:'JP',n:'日本',re:'日本|東京|京都|大阪|北海道|札幌|函館|沖繩|那霸|福岡|名古屋|奈良|神戶|橫濱|箱根|輕井澤|金澤|廣島|仙台|鎌倉|富士|岐阜|高山|四國|九州|熊本|鹿兒島|小樽|富良野|別府|由布院',tz:'Asia/Tokyo',pol:'110',amb:'119',lang:'日文',say:'この住所までお願いします。'},
  {c:'KR',n:'韓國',re:'韓國|首爾|釜山|濟州|大邱|仁川|江陵|慶州',tz:'Asia/Seoul',pol:'112',amb:'119',lang:'韓文',say:'이 주소로 가 주세요.'},
  {c:'TH',n:'泰國',re:'泰國|曼谷|清邁|普吉|芭達雅|華欣|蘇美|喀比',tz:'Asia/Bangkok',pol:'191',amb:'1669',ext:'觀光警察 1155（有英文）',lang:'泰文',say:'ช่วยไปส่งที่อยู่นี้ด้วย'},
  {c:'HK',n:'香港',re:'香港',tz:'Asia/Hong_Kong',pol:'999',amb:'999',lang:'廣東話',say:'唔該，去呢個地址。'},
  {c:'MO',n:'澳門',re:'澳門',tz:'Asia/Macau',pol:'999',amb:'999',lang:'廣東話',say:'唔該，去呢個地址。'},
  {c:'CN',n:'中國',re:'中國|上海|北京|廣州|深圳|成都|杭州|廈門|西安|重慶|蘇州|桂林|張家界',tz:'Asia/Shanghai',pol:'110',amb:'120',lang:'簡體字',say:'师傅，请送我到这个地址。'},
  {c:'SG',n:'新加坡',re:'新加坡',tz:'Asia/Singapore',pol:'999',amb:'995',lang:'英文',say:EN_SAY},
  {c:'MY',n:'馬來西亞',re:'馬來西亞|吉隆坡|檳城|沙巴|亞庇|蘭卡威|馬六甲',tz:'Asia/Kuala_Lumpur',pol:'999',amb:'999',lang:'馬來文',say:'Tolong hantar saya ke alamat ini.'},
  {c:'VN',n:'越南',re:'越南|河內|胡志明|峴港|富國島|會安|芽莊|下龍灣',tz:'Asia/Ho_Chi_Minh',pol:'113',amb:'115',lang:'越南文',say:'Vui lòng chở tôi đến địa chỉ này.'},
  {c:'PH',n:'菲律賓',re:'菲律賓|馬尼拉|宿霧|長灘島|薄荷島|巴拉望',tz:'Asia/Manila',pol:'911',amb:'911',lang:'英文',say:EN_SAY},
  {c:'ID',n:'印尼',re:'印尼|峇里島|巴里島|雅加達|日惹',tz:'Asia/Jakarta',city:[['峇里|巴里','Asia/Makassar']],pol:'110',amb:'118',lang:'印尼文',say:'Tolong antar saya ke alamat ini.'},
  {c:'US',n:'美國',re:'美國|紐約|洛杉磯|舊金山|西雅圖|夏威夷|檀香山|關島|拉斯維加斯|波士頓|芝加哥|聖地牙哥|華盛頓',tz:'America/New_York',city:[['洛杉磯|舊金山|西雅圖|拉斯維加斯|聖地牙哥','America/Los_Angeles'],['夏威夷|檀香山','Pacific/Honolulu'],['關島','Pacific/Guam'],['芝加哥','America/Chicago']],pol:'911',amb:'911',lang:'英文',say:EN_SAY},
  {c:'CA',n:'加拿大',re:'加拿大|溫哥華|多倫多|蒙特婁|班夫|卡加利',tz:'America/Toronto',city:[['溫哥華','America/Vancouver'],['班夫|卡加利','America/Edmonton']],pol:'911',amb:'911',lang:'英文',say:EN_SAY},
  {c:'GB',n:'英國',re:'英國|倫敦|愛丁堡|曼徹斯特|牛津|劍橋',tz:'Europe/London',pol:'999',amb:'999',lang:'英文',say:EN_SAY},
  {c:'FR',n:'法國',re:'法國|巴黎|尼斯|里昂|普羅旺斯|馬賽',tz:'Europe/Paris',pol:'17',amb:'15',eu:1,lang:'法文',say:'Emmenez-moi à cette adresse, s’il vous plaît.'},
  {c:'DE',n:'德國',re:'德國|柏林|慕尼黑|法蘭克福|漢堡|科隆|海德堡',tz:'Europe/Berlin',pol:'110',amb:'112',eu:1,lang:'德文',say:'Bitte bringen Sie mich zu dieser Adresse.'},
  {c:'AT',n:'奧地利',re:'奧地利|維也納|薩爾斯堡|哈修塔特|因斯布魯克|格拉茲',tz:'Europe/Vienna',pol:'133',amb:'144',eu:1,lang:'德文',say:'Bitte bringen Sie mich zu dieser Adresse.'},
  {c:'CH',n:'瑞士',re:'瑞士|蘇黎世|日內瓦|少女峰|琉森|策馬特|因特拉肯',tz:'Europe/Zurich',pol:'117',amb:'144',eu:1,lang:'德文',say:'Bitte bringen Sie mich zu dieser Adresse.'},
  {c:'IT',n:'義大利',re:'義大利|羅馬|米蘭|威尼斯|佛羅倫斯|拿坡里|五漁村',tz:'Europe/Rome',pol:'112',amb:'112',eu:1,lang:'義大利文',say:'Mi porti a questo indirizzo, per favore.'},
  {c:'ES',n:'西班牙',re:'西班牙|巴塞隆納|馬德里|塞維亞|格拉納達',tz:'Europe/Madrid',pol:'112',amb:'112',eu:1,lang:'西班牙文',say:'Lléveme a esta dirección, por favor.'},
  {c:'PT',n:'葡萄牙',re:'葡萄牙|里斯本|波多',tz:'Europe/Lisbon',pol:'112',amb:'112',eu:1,lang:'葡萄牙文',say:'Leve-me a este endereço, por favor.'},
  {c:'NL',n:'荷蘭',re:'荷蘭|阿姆斯特丹|鹿特丹',tz:'Europe/Amsterdam',pol:'112',amb:'112',eu:1,lang:'英文',say:EN_SAY},
  {c:'BE',n:'比利時',re:'比利時|布魯塞爾|布魯日',tz:'Europe/Brussels',pol:'112',amb:'112',eu:1,lang:'法文',say:'Emmenez-moi à cette adresse, s’il vous plaît.'},
  {c:'CZ',n:'捷克',re:'捷克|布拉格|庫倫洛夫',tz:'Europe/Prague',pol:'158',amb:'155',eu:1,lang:'英文',say:EN_SAY},
  {c:'HU',n:'匈牙利',re:'匈牙利|布達佩斯',tz:'Europe/Budapest',pol:'112',amb:'112',eu:1,lang:'英文',say:EN_SAY},
  {c:'GR',n:'希臘',re:'希臘|雅典|聖托里尼',tz:'Europe/Athens',pol:'100',amb:'166',eu:1,lang:'英文',say:EN_SAY},
  {c:'TR',n:'土耳其',re:'土耳其|伊斯坦堡|卡帕多奇亞',tz:'Europe/Istanbul',pol:'112',amb:'112',lang:'英文',say:EN_SAY},
  {c:'AE',n:'阿聯',re:'杜拜|阿布達比|阿聯',tz:'Asia/Dubai',pol:'999',amb:'998',lang:'英文',say:EN_SAY},
  {c:'AU',n:'澳洲',re:'澳洲|雪梨|墨爾本|布里斯本|黃金海岸|伯斯|凱恩斯',tz:'Australia/Sydney',city:[['布里斯本|黃金海岸|凱恩斯','Australia/Brisbane'],['伯斯','Australia/Perth']],pol:'000',amb:'000',lang:'英文',say:EN_SAY},
  {c:'NZ',n:'紐西蘭',re:'紐西蘭|奧克蘭|皇后鎮|基督城',tz:'Pacific/Auckland',pol:'111',amb:'111',lang:'英文',say:EN_SAY}
];
const CTRY_CCY={JPY:'JP',KRW:'KR',THB:'TH',HKD:'HK',CNY:'CN',SGD:'SG',MYR:'MY',VND:'VN',PHP:'PH',IDR:'ID',USD:'US',CAD:'CA',GBP:'GB',CHF:'CH',CZK:'CZ',HUF:'HU',TRY:'TR',AED:'AE',AUD:'AU',NZD:'NZ',MOP:'MO'};
const TZ_NAMES={'Asia/Taipei':'台灣','Asia/Tokyo':'日本','Asia/Seoul':'韓國','Asia/Bangkok':'泰國','Asia/Hong_Kong':'香港','Asia/Macau':'澳門','Asia/Shanghai':'中國','Asia/Singapore':'新加坡','Asia/Kuala_Lumpur':'馬來西亞','Asia/Ho_Chi_Minh':'越南','Asia/Manila':'菲律賓','Asia/Jakarta':'雅加達','Asia/Makassar':'峇里島','America/New_York':'美東（紐約）','America/Chicago':'美中（芝加哥）','America/Los_Angeles':'美西（洛杉磯、舊金山）','Pacific/Honolulu':'夏威夷','Pacific/Guam':'關島','America/Toronto':'多倫多','America/Vancouver':'溫哥華','America/Edmonton':'班夫、卡加利','Europe/London':'英國','Europe/Paris':'法國','Europe/Berlin':'德國','Europe/Vienna':'奧地利','Europe/Zurich':'瑞士','Europe/Rome':'義大利','Europe/Madrid':'西班牙','Europe/Lisbon':'葡萄牙','Europe/Amsterdam':'荷蘭','Europe/Brussels':'比利時','Europe/Prague':'捷克','Europe/Budapest':'匈牙利','Europe/Athens':'希臘','Europe/Istanbul':'土耳其','Asia/Dubai':'杜拜','Australia/Sydney':'雪梨、墨爾本','Australia/Brisbane':'布里斯本','Australia/Perth':'伯斯','Pacific/Auckland':'紐西蘭'};
const APT={TPE:['桃園','Asia/Taipei'],TSA:['松山','Asia/Taipei'],KHH:['高雄','Asia/Taipei'],RMQ:['台中','Asia/Taipei'],NRT:['成田','Asia/Tokyo'],HND:['羽田','Asia/Tokyo'],KIX:['關西','Asia/Tokyo'],ITM:['伊丹','Asia/Tokyo'],NGO:['名古屋','Asia/Tokyo'],FUK:['福岡','Asia/Tokyo'],CTS:['札幌新千歲','Asia/Tokyo'],OKA:['沖繩那霸','Asia/Tokyo'],HKD:['函館','Asia/Tokyo'],SDJ:['仙台','Asia/Tokyo'],KMJ:['熊本','Asia/Tokyo'],KOJ:['鹿兒島','Asia/Tokyo'],TAK:['高松','Asia/Tokyo'],ICN:['首爾仁川','Asia/Seoul'],GMP:['首爾金浦','Asia/Seoul'],PUS:['釜山','Asia/Seoul'],CJU:['濟州','Asia/Seoul'],BKK:['曼谷蘇凡納布','Asia/Bangkok'],DMK:['曼谷廊曼','Asia/Bangkok'],CNX:['清邁','Asia/Bangkok'],HKT:['普吉','Asia/Bangkok'],HKG:['香港','Asia/Hong_Kong'],MFM:['澳門','Asia/Macau'],SIN:['新加坡','Asia/Singapore'],KUL:['吉隆坡','Asia/Kuala_Lumpur'],PEN:['檳城','Asia/Kuala_Lumpur'],SGN:['胡志明','Asia/Ho_Chi_Minh'],HAN:['河內','Asia/Ho_Chi_Minh'],DAD:['峴港','Asia/Ho_Chi_Minh'],MNL:['馬尼拉','Asia/Manila'],CEB:['宿霧','Asia/Manila'],DPS:['峇里島','Asia/Makassar'],CGK:['雅加達','Asia/Jakarta'],PVG:['上海浦東','Asia/Shanghai'],SHA:['上海虹橋','Asia/Shanghai'],PEK:['北京','Asia/Shanghai'],DXB:['杜拜','Asia/Dubai'],IST:['伊斯坦堡','Europe/Istanbul'],VIE:['維也納','Europe/Vienna'],CDG:['巴黎','Europe/Paris'],LHR:['倫敦','Europe/London'],FRA:['法蘭克福','Europe/Berlin'],MUC:['慕尼黑','Europe/Berlin'],AMS:['阿姆斯特丹','Europe/Amsterdam'],FCO:['羅馬','Europe/Rome'],MXP:['米蘭','Europe/Rome'],BCN:['巴塞隆納','Europe/Madrid'],MAD:['馬德里','Europe/Madrid'],LIS:['里斯本','Europe/Lisbon'],ZRH:['蘇黎世','Europe/Zurich'],PRG:['布拉格','Europe/Prague'],BUD:['布達佩斯','Europe/Budapest'],ATH:['雅典','Europe/Athens'],LAX:['洛杉磯','America/Los_Angeles'],SFO:['舊金山','America/Los_Angeles'],SEA:['西雅圖','America/Los_Angeles'],JFK:['紐約','America/New_York'],EWR:['紐約紐華克','America/New_York'],ORD:['芝加哥','America/Chicago'],YVR:['溫哥華','America/Vancouver'],YYZ:['多倫多','America/Toronto'],HNL:['檀香山','Pacific/Honolulu'],GUM:['關島','Pacific/Guam'],SYD:['雪梨','Australia/Sydney'],MEL:['墨爾本','Australia/Melbourne'],BNE:['布里斯本','Australia/Brisbane'],PER:['伯斯','Australia/Perth'],AKL:['奧克蘭','Pacific/Auckland']};
window.TInfo={CTRY,CTRY_CCY,TZ_NAMES,APT};
})();
