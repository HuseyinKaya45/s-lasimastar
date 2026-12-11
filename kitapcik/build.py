# -*- coding: utf-8 -*-
import html
S = [
("Mehdi: Kimlik, Nitelikler ve Biat", [
 ("Mehdi'nin Kimliği ve Nitelikleri", [
  (75,"“Mehdî” kelimesinin anlamı","Yazar, kelimeyi doğru rüyalara dayanarak “kalben göklerle bağlantılı, aklen isabetli karar veren, yanında melek desteği olan zat” şeklinde yorumlar; imamın neden konuşmadığına dair kesin bilgisi olmadığını söyler."),
  (76,"Sahih bilgi ile zayıf rivayetin sınırı","Mehdi'nin şekli, yaşı ve rengi hakkında sahih hadis olmadığını; kesin bilinenlerin Fatıma soyundan olması, geniş alın, Kudüs'teki 7-9 yıllık dönem, Rükn–Makam arasında biat gibi birkaç maddeyle sınırlı olduğunu özetler."),
  (62,"Ad, yaş ve ten rengi soruları","Ten rengi ve yaşla ilgili sahih rivayet bulunmadığını, “muvafakat” hadisinin de farklı anlaşılabileceğini; adının büyük bir gizem olduğunu anlatır."),
  (61,"Mehdi'nin yeri ve adı bir sırdır","Peygamber'i gördüğü bir rüyayı aktarır; Mehdi'nin yaygın isimlerden birini taşımadığını ve kendi kanaatince Batı'da yaşadığını belirtir."),
  (25,"Mehdi Kâbe'ye sığınan tek kişidir","Mehdi'nin Hasan soyundan Arap olduğunu; ordusu, yardımcısı ve koruyucusu bulunmadan Kâbe'ye sığındığını, kendini “Mehdi” diye sunan her grup ve cemaatin dışında olduğunu vurgular."),
  (67,"Mehdi masum değildir","Mehdi'nin peygamber olmadığını, masumiyet sıfatı taşımadığını; ona verilen farkın “mülk” olduğunu, herkesin gayretle onun mertebesine yaklaşabileceğini anlatır."),
  (39,"Mehdi kanal sahibi değildir; ensar ve rüyalar","Mehdi'nin kimse tarafından tanınmadığını, ensarın rüyalarının sık yanlış yorumlandığını ve güçlü rüyaların kişiyi Mehdi yapmayacağını açıklar; kendi rüyalarını örnek verir."),
  (108,"Mehdi insanlara muhtaç mıdır?","“İhtiyaç” kavramının türlerini ayırır; Mehdi'nin görevinin tamamlanacağına yakîn sahibi olması nedeniyle gelene sevinmediğini, gidene üzülmediğini anlatır."),
  (110,"Mehdi devletinin yönetim biçimi","Eyaletlere geniş yetki veren federal bir model iddiasını reddeder; hadisteki “görevlilere sert olma” ifadesinin sıkı merkezî denetimi gösterdiğini savunur."),
  (17,"İmam Mehdi neden hitap etmiyor?","Üç ihtimal sıralar: kim olduğunun bilinmemesi, fiilî işlerle meşgul olması ve diğer insanlardan farklı tercihleri olması."),
 ]),
 ("Biat ve Ortaya Çıkış", [
  (26,"Biat hadisi (Ümmü Seleme)","Hadisin kaynaklarını ve tam metnini verir: ihtilaf, Mekke'ye kaçış, Rükn–Makam arasında biat, Beyda'da batırılan ordu, Kelb seferi."),
  (81,"Kendini bildiği halde zorla biat nasıl olur?","İnşaat mühendisliği örneğiyle, bir görevi bilmekle ondan hoşlanmamanın çelişmediğini anlatır."),
  (130,"Hoşnutsuzluk anlıktır, genel değildir","İlacı reddeden hasta benzetmesiyle Mehdi'nin hoşnutsuzluğunun anlık ve insani bir tepki olduğunu savunur."),
  (132,"“Zorla / istemeyerek” lafzının hadis derecesi","Bu lafızların Peygamber'e sahih senetle ulaşmadığını ancak genel anlamın (makamı istemeyen, savaşarak biat aldırmayan kişi) doğru olduğunu; Mursî örneğiyle “ortaklık” psikolojisini tartışır."),
  (133,"Arafat–Mina rivayeti hakkında açıklama","Rivayetin zayıf olduğunu, uydurma dememekle birlikte senedin sorunlu bulunduğunu açıklar."),
  (134,"Aynı rivayetin sened tahlili","Rivayetin mevkuf ve çok zayıf (Muhammed b. Ubeydullah el-Fezârî) olduğunu, tam metni ile birlikte aktarır."),
  (135,"Medine'den Mekke'ye kaçış hadisi","Kaçış hadisinin zayıf kabul edildiğini, bu yüzden kimsenin zorlu yolculuklara girişmemesi gerektiğini söyler."),
  (136,"“Allah'ın halifesi” ifadesinin doğru anlamı","İfadenin “Allah'ın vekili” değil, Allah'ın seçip görevlendirdiği, şeriatı eksiksiz uygulayan halife anlamına geldiğini savunur; bir kardeşin ifadesini düzeltir."),
 ]),
 ("Nuaym b. Hammâd ve Diğer Mehdi Rivayetleri", [
  (111,"Ali'den: “O bizdendir”","Mehdi'nin dini tamamlayacağını, fitne sapıklığından insanları kurtaracağını bildiren rivayet."),
  (112,"İbn Sîrîn'in Mehdi hakkındaki görüşü","İbn Sîrîn'in sözünün delil değil, görüş olduğunu belirtir; ilgili rivayetleri aktarır."),
  (113,"Ka'b'dan: Mehdi'nin kumandanları","Yardımcıların Kûfe, Yemen ve Şam abdallarından olduğunu bildiren rivayet; “beş kadın hacca gider” ifadesini modern ulaşım bağlamında yorumlar."),
  (116,"Mekke'de ortaya çıkış, üç yüz on üç kişi","Ebû Ca'fer'den uzun bir rivayet: Mehdi'nin yatsıda Mekke'de çıkışı, ilk hitabı, yardımcıları ve fetihler."),
  (117,"Süfyânî ordusundan kaçan üç Kureyşli","Mekke'ye kaçan üç kişi ve hasf haberi sonrası biat anlatılır."),
  (118,"“Yönetim ona evinde otururken gelir”","Siyah sancaklar ve Mehdi'nin Mekke'den çıkışı hakkında iki rivayet."),
  (119,"Büyük fitne ve Kâbe'ye sırtını vermiş genç","Abdullah b. Amr'a nispet edilen fitne ve Mehdi anlatımı."),
  (120,"Seferî namaz ve yardımcıların sayısı","İbn Abbas'tan: Mehdi'nin Safâ yakınındaki evden çıkarılışı ve seferî namaz."),
  (121,"Mina'da fitne, Akabe'nin kanla dolması","İmamsız hac, kabile savaşı ve “insanların en hayırlısı”na gidilmesi."),
  (122,"“Mehdi'nin: Yazık size, kaç kan döktünüz!” sözü","Mina'daki “semerler ordusu” savaşı ve Bedir ehli kadar kişinin kalması."),
  (123,"Fitneler ve Ehl-i Beyt'ten bir kişi","Ehl-i Beyt'ten birinin etrafında toplanan, değeri olmayan topluluk ve ardından Mehdi."),
 ]),
 ("Mehdilik İddiaları ve Sahte İddiacılar", [
  (9,"Ensari ol, Mehdi değil","Mehdilik iddiasındakilere seslenir: makamın ağır yükünü, cennetin herkese açık olduğunu hatırlatır."),
  (60,"Mehdi iddiacılarıyla aşırı alay edilmemeli","İddiacıların çoğunun psikolojik sorunları olduğunu, merhametle yaklaşılması gerektiğini ve Kudüs'ün kurtuluşunun nitelikli insanlara ait bir şeref olduğunu söyler."),
  (70,"“Mehdi seninle konuşuyor!” iddiası","Böyle iddia edenleri sert bir dille uyarır; Mehdi'nin yükünün anlaşılamayacağını belirtir."),
  (74,"Rüyaları yanlış yorumlayanlar","Özel mesajlarda gördüğü, kendini Mehdi sanan kişilerin hatalarını ve “Peygamber esmerdi” gibi iddiaları değerlendirir."),
  (103,"Peygamber heykeli iddiası","Mehdilik iddia eden bir kişinin tasvirinin Peygamber'in yüzüyle ilgisi olmadığını açıklar."),
  (107,"“Ebû Abdurrahman” adlı iddiacı","Bir kanal sahibinin rüya yorumlarında kendi özelliklerini Mehdi'ye yükleyişini eleştirir."),
  (57,"“Sigara içen Mehdi” iftirası","Mehdi hakkında sigara içtiği söylentisinin kaynağını ve yayılmasını eleştirir."),
  (58,"Bir ismin Mehdi olmadığı hakkında","Fiziksel özelliklerin belirleyici olduğunu, rüyaların kişi hakkındaki hükmü kesinleştirmediğini söyler."),
  (40,"YouTube ve Mehdi'nin imajı","Mehdi'nin “sevimli, yumuşak” bir kişilik olarak tanıtılmasını eleştirir."),
  (86,"Sahte iddiacıya inananlara örnek","Kıble değişimi ve Mescid-i Aksâ iddialarını savunan bir iddiacının takipçisine yöneltilmiş sert bir cevap."),
 ]),
 ("Tarihten Bir Örnek: Nefsü'z-Zekiyye", [
  (31,"Muhammed b. Abdullah ve Mehdi meselesindeki karışıklık","Nefsü'z-Zekiyye'nin vasıflarının zamanla Mehdi rivayetlerine karıştığını anlatır."),
  (79,"1300 yıl önce “Mehdi” ilan edilen kişi","Muhammed b. Abdullah'ın hayatı, biatı, isyanı ve öldürülmesi; vasıflarının nasıl yayıldığı."),
 ]),
]),
("Mehdi Devleti ve İzzet Dönemi", [
 ("Devletin Niteliği, Bolluk ve Kudüs", [
  (18,"Adalet ve disiplin devletinin vatandaşlığı","Şeriat hükümlerinin getireceği sorumluluklara hazırlanma çağrısı."),
  (21,"Hilafet neden Kudüs'e iner?","Kudüs'ün 76 yıllık tanınmama ve aşağılanmasından sonra itibarının iadesi olarak yorumlanır."),
  (7,"“Yarın” saraylar yoksulların olacak","Adalet ve refah dönemine dair müjde: yoksulluğun ve sınırların sona ermesi."),
  (51,"Cennet ve rıza herkes içindir","Mehdi'ye aşırı büyüklük atfedenlere karşı, Allah'ın vaadinin tüm müminlere olduğunu hatırlatır."),
  (52,"Mehdi dönemi bolluğu (Ebû Saîd hadisi)","Hadisin metni ve bolluğun savaş öncesi/sonrası aşamaları."),
  (73,"Yağmur ve ümmetin büyümesi","“Ümmet büyür” ifadesini bol yağmur, yeşil topraklar ve büyük demografik değişim bağlamında yorumlar."),
  (87,"Yağmurun inişi: iki yorum","Yağmurun küresel mi, yalnızca Arap toprakları için mi olduğunu iki ihtimalle tartışır."),
  (94,"Hasen hadis ile duman ayeti arasındaki uyum","Dokuz yıllık güçlü devlet ile duman ayetinin tam yıkımı arasındaki ilişkiyi sorgular."),
  (101,"Eşit dağıtım ve avuç avuç mal","İki lafzı iki ayrı aşama olarak yorumlar: önce eşit dağıtım, sonra bolluktan dolayı avuç avuç verme."),
  (124,"Malın avuç avuç dağıtılması ne zaman?","Aynı yorumun hadis metinleriyle gerekçelendirilmiş uzun anlatımı."),
  (125,"“Birden çok halife” iddiası ve iki dönem","Hadislerin tek kişiden söz ettiğini, iki dönemin aynı kişiye ait olduğunu savunur."),
  (126,"Hadisin bazı kısımlarının açıklaması","“Ğays”, “yeryüzü bitkisini çıkarır” ifadeleri ve çöllerin yeşillenmesi."),
  (128,"Melhame ve İstanbul'un fethinin zamanı","Melhame'nin Kudüs'teki 7-9 yıldan önce olamayacağını hadis üzerinden savunur."),
  (131,"“Muhammed ümmetinin en açgözlüsü bendim”","Adamın mala ihtiyacı olmadığı için pişman olduğunu ve dönemin refahını açıklar."),
  (114,"Mehdi zamanında nimet","Ümmetin daha önce görmediği nimeti anlatan Ebû Saîd rivayeti."),
  (42,"Mehdi savaşlarda yenilir mi?","Bir hocanın “bazı savaşlarda yenilir” sözünü eleştirir; güçlü delil bulunmadığını söyler."),
  (22,"Mehdi dönemi ve internet","İyi yönetimin internet teknolojisini kabul etmeyeceği görüşü."),
  (4,"Evlerin ahşap yapılması","Nuaym'ın rivayetlerine dayanarak depremlere karşı hafif ve ahşap yapı tavsiyesi."),
  (127,"“Kıyamet” kelimesi ve mansur topluluk","Hadisteki “kıyamet”in alametler anlamına geldiğini, son topluluğun Mehdi ve İsa ile birlikte olduğunu açıklar."),
 ]),
]),
("Süfyânî, Hasf Ordusu ve Kelb Seferi", [
 ("Süfyânî ve Şam", [
  (2,"Dünya savaşı sonrası Şam ve Süfyânî'nin rolü","Batı'nın Süfyânî'yi destekleyeceğini ve Mehdi'ye alternatif olacağını ileri sürer."),
  (20,"Hasf ordusunun sahibi","Ordunun komutanının kim olduğundan çok olayın önemine dikkat çeker."),
  (33,"Es-Seffâh'ı bekleyenler","Es-Seffâh'ın dönüşünü bekleyenlerin hasf ordusuna katılabileceği uyarısı."),
  (34,"Bir kanal sahibinin takipçilerine uyarı","Ürdün'ün kapı olduğunu, Mehdi'yi uzak görenlerin hasf ordusuna katılma tehlikesini anlatır."),
  (37,"Mehdi'nin zuhuru dünya savaşının ortasındadır","Zuhur ile hasf ordusunun hareketi arasındaki zaman farkını tartışır."),
  (50,"“Şam tarafından” gelen ordu","İfadenin yönü gösterdiğini; çöküş ve Düheyma fitnesi sürecini anlatır."),
  (68,"Şam'da güçlü kral ve Kelb'in Ba'sı","Şam kralı, batırılan ordu ve Kelb savaşı."),
  (115,"Süfyânî Müslüman değil midir?","Bir rivayeti Müslüman kadınların ganimet olarak satılamayacağı gerekçesiyle sorgular."),
 ]),
 ("Kelb Seferi", [
  (55,"Kelb seferi hadisi","Hadisi hasen bulur; Kelb'in Nusayrîlerle ilişkisini ve 2026 ihtimalini yorumlar."),
  (69,"Kelb kabilesi ve Nusayrîler","Nusayrîlerin kökeni ve “Kelb'in ganimeti” hakkında bir yorum."),
 ]),
]),
("Duhan (Duman) Alameti", [
 ("Duhan Alameti ve Zamanı", [
  (32,"Deccal'in Duhan'ı kullanma planı","Duhan'ın ölülerin dirilişi sanılmasına yönelik bir oyuna dönüştürülebileceğini anlatır."),
  (35,"Duhan Mehdi'den önce olamaz","Duhan'ın medeniyeti yıkacağını, bu yüzden Mehdi'nin küresel devleti ile çelişeceğini savunur."),
  (64,"Duhan, Mehdi döneminin sonunu haber verir","Duhan'ın tarım, hayvan ve teknolojiyi bitirerek dünyayı hazırlayacağını anlatır."),
  (95,"İki Duhan farkı ve yorumlardaki yanlış sorular","Mehdi devletinin sıradan bir devlet olmadığını, yüz milyonların Mekke-Medine'de toplanacağını söyler."),
  (96,"Duhan Mehdi'ye azap mıdır?","Duhan'ın kâfirlere ve münafıklara ceza olduğunu, mümin Mehdi'ye azap olmadığını savunur."),
  (106,"Duhan'ın yakınlığına yapılan istidlale itiraz","Tarihte fesadın göksel ayetle sonuçlanmadığını, “tedafü'” kanunu ile “azap” kanununu ayırır."),
 ]),
]),
("Deccal, İsa, Yecüc-Mecüc ve Kıyamet", [
 ("Deccal ve Zamanı", [
  (10,"Deccal'in zemin hazırlığı","Deccal'in son yüz yıldır dünyayı hazırladığını anlatır."),
  (30,"Deccal rüyaları ve aldanma tehlikesi","Rüyada Deccal'i kandırmaya çalışmanın ciddi bir uyarı olduğunu söyler."),
  (36,"Deccal sofralarımızdadır","Deccal'in telefon, medya ve ahlaki çöküşte yaşadığı görüşünü anlatır."),
  (129,"Deccal öncesi üç kıtlık yılı","Hadis âlimlerinin tenkitlerini aktarır; metindeki sorunları sıralar."),
  (90,"Gıda bolken Deccal çıkmaz","Bol gıda varken Deccal'in çıkamayacağını, kıtlığın onun öncesinde olacağını söyler."),
  (97,"“Zincirli şeytanlar” ve ekranlar","Din ve âhir zaman konuşan bazı yüzlerin hakikatini görmeye çağırır."),
 ]),
 ("İsa (a.s.), Yecüc-Mecüc ve Kıyamet", [
  (91,"İsa'nın iniş sahnesine dair rüya","Kudüs'ün boşalmış modern hâli, dul kadınlar ve elektriksiz hayat."),
  (66,"İsa'nın yeryüzünde kalış süresi","Kırk yıl ve yedi yıl rivayetlerini uzlaştırmaya çalışır."),
  (82,"Yecüc-Mecüc ve Moğollar","Hadisteki “Arapların şerri”ni Moğollar'a yorumlar."),
  (92,"“İlk ayet güneşin batıdan doğması mıdır?”","Hadisin sıralamasını ve âlimlerin açıklamalarını aktarır."),
  (98,"Şeybe rüyası ve Mehdi'den sonraki hayat","“Ondan sonra hayatta hayır yok”un nedenini kayıpların büyüklüğüyle açıklar."),
  (138,"İsa ile rüyası olanın aklanmış sayılmaması","Rüyanın kişiyi temize çıkarmadığını, nifakın Dâbbe ile açığa çıkabileceğini anlatır."),
 ]),
 ("Kahtânî", [
  (99,"Kahtânî kimdir?","Mehdi'den sonra, İsa zamanında çıkacağı görüşünü özetler."),
  (100,"Bir Kahtânî rüyasının tabiri","Üç sembolü bugüne değil gelecek bir döneme bağlar; rüya sahibini uyarır."),
  (105,"Kahtânî hadisinin derecesi ve zamanı","Zayıf hadisi ve sahih rivayeti ayırır; çıkış vaktini yalnızca Allah'ın bildiğini söyler."),
  (104,"“Araplar azdır”: azlık yok oluş değildir","Ümmü Şerik hadisini Deccal zamanına bağlar; Arapların azlığını yorumlar."),
 ]),
]),
("Küresel Siyaset, Savaşlar ve Bölge", [
 ("Dünya Savaşı ve Orta Doğu", [
  (3,"Çok sahneli küresel siyaset","İkinci Dünya Savaşı sonrası gizli güçlerin arttığını, bunun analizi zorlaştırdığını söyler."),
  (5,"Pers–Roma ittifakı ve Orta Doğu","İran, Batı, Rusya, Çin dengelerini ve Ürdün-Mısır'daki ayaklanma beklentisini yorumlar."),
  (13,"Haremeyn halkına mesaj","Sınırların çökeceğini, Suudi devletinin iç çatışmaya gireceğini öngörür."),
  (14,"Sınırlar kalktığında Yarımada'ya ulaşım","Savaşta sınır görevlilerinin çekileceğini ve bölgenin birbirine karışacağını anlatır."),
  (45,"İran bir kıskaçta","İran'ın iç durumuna ve olası iki senaryoya dair yorum."),
  (56,"Suriye'den sonra İran Irak'ı da satacak","Nuaym rivayetlerine dayalı bir analiz."),
  (59,"Aynı analiz","56. yazının daha kısa bir versiyonu."),
  (63,"Sirdab Mehdisi","İran'ın varoluş tehdidi karşısında “gizli Mehdi”yi çıkarabileceği iddiası."),
  (109,"“Yok oluş geliyor”","Dünya savaşıyla başlayacak nüfus azalışı ve sürgün aşamalarını anlatır."),
  (15,"Hristiyanların birleşmesi","Batı'nın kiliseye döndürülmesi ve Roma'nın merkez olması."),
  (11,"Hristiyan eskatolojisinde Büyük Sıkıntı","Pastörlerin yedi yıllık tribülasyon anlayışını Mehdi ile ilişkilendirir."),
  (19,"Vatan sevgisi ve ümmet","Ümmete bağlılığın vatan sevgisinin önünde olması gerektiğini söyler."),
  (28,"Arap Yarımadası'nın fethi Mekke'den olur","Doğulu–Batılı ayrımını reddeder."),
  (27,"Mağrib ehline hitap","Fas'tan gelen bir “mehdi ordusu” iddiasını reddeder."),
 ]),
 ("Gazze, Hindistan ve Pakistan", [
  (23,"Gazze'deki mukâvemet ne zamana kadar?","“Allah'ın emri” ifadesini Mehdi olarak yorumlar."),
  (24,"“Mehdi Rafah'ta” iddiası","Bu iddianın tehlikeli olduğunu söyler."),
  (71,"Gazze ve ribat","İsrailoğulları, Firavun benzetmesi ve Nefs-i Zekiyye rivayeti."),
  (77,"Hindistan'ın yok oluşu ve Sind'in harap edilişi","Rivayetleri aktarır ve bir yorum yapar."),
  (78,"Sind (Pakistan) ve Hindistan","Zayıf senetli rivayet ve Kurtubî'nin Tezkire'sinden yıkım sıralaması."),
 ]),
 ("Şii Kaynaklar ve İran", [
  (1,"Şii Mehdi ve intikam","Şii mehdi anlatısı hakkında eleştirel yorum."),
  (72,"Şii kaynaklarından gaybet delili","Bihar'ul-Envar ve Kemalüddin rivayetlerinden çıkarım."),
  (80,"Doğudan ateş alameti","İmam Bâkır ve Sâdık'a nispet edilen rivayetler."),
  (137,"Şii kaynaklarında çelişkili haberler","Kāim hakkında şiddet içeren rivayetleri aktarır."),
 ]),
 ("Alametler ve Fitne Rivayetleri", [
  (54,"Büyük Savaş rivayetleri","Sahih kitaplarda yer almayan rivayetlerin metni ve notları."),
  (89,"Kuyruklu yıldız rivayetleri","Büyük alametlerle ilgisiz, senedi sahih olmayan rivayetlerdir."),
 ]),
 ("Fitne Dönemi ve Uyarılar", [
  (46,"“Baqiya ve tenmaddüd” iddiası","Bağdâdî'nin “halife” ilan edilişine ve takipçilerinin tutumuna eleştiri."),
  (47,"Horoz dövüşü ve fitne tellalları","Fitneye çağıranlara karşı uyarıdır."),
  (48,"Şeyh el-Cevherî'nin çağrısı","Bir çağrıyı niyet açısından değerlendirir."),
 ]),
]),
("Rüyalar ve Tabirleri", [
 ("Rüya Anlatımları ve Yorumlar", [
  (6,"Mehdi rüyasında peygamberlerin sembolizmi","Süleyman, Şuayb, İbrahim, İsmail, Musa, İdris ve Davud sembolleri."),
  (12,"Kudüs'te Netanyahu rüyası","Rüyanın devamını Yeni Ahit'ten bir ifadeyle yorumlar."),
  (38,"Ensar rüyası ve Peygamber'in dileği","Kâbe etrafında beyaz giyen ensar rüyası."),
  (53,"“Hilafet 27” rüyası","Ocak 2025'te görülen bir rüya."),
  (65,"Ebû İshak el-Huveynî rüyası","Mısır'da geçen bir rüya."),
  (88,"Rüya tabircisi ve anakonda rüyası","Ümmetin durumunu sembolize eden rüyanın yorumu."),
  (102,"Gazze üzerinde yağmur ve ay rüyası","Receb ayının ortasında görülen bir rüya."),
 ]),
]),
("Yöntem, Hadis Tenkidi ve Eleştiriler", [
 ("Hadis ve Senet", [
  (41,"“Atik” kelimesi","Arapların ve Romalıların atiki hadisinin anlamını yorumlar."),
  (85,"Ali'ye nispet edilen üçte bir hadisi","Kaysân el-Kassâr ve Yezîd b. Bilâl'in zayıflığını gösterir."),
  (93,"Bilgi ve cehalet","Mehdi hakkındaki ilminin sınırlarını anlatır."),
  (139,"Zayıf rivayetlerle ilgili son hatırlatma","Zayıf senetli rivayetlerin peşine düşmemeyi, Nuaym'ın kitabına eleştirel yaklaşmayı öğütler."),
 ]),
 ("Kanallar ve Tartışmalar", [
  (8,"Mehdi 40 yıl sonra gelecek yalanı","Bazı âlimleri ve grupları eleştirir."),
  (16,"İstihbarat çocuklarına","Mehdi'nin zamanı konusunda korkuya dair bir yorum."),
  (29,"Kanal sahibine cevap","Müslümanlara müjde vermeye devam edeceğini söyler."),
  (43,"Ebû Abdullah el-Mikdâdî kanalı","50 yıl sonra tezine itiraz eder."),
  (44,"Dünya Sonu ve Fitneler kanalı","Kanalın iki ana sorununu sıralar."),
  (49,"Kanallar ve takipçiler için öz eleştiri","Haber kanallarının tuhaf olay peşinde olmasını eleştirir."),
  (83,"Rifâî ve imamı inkâr","Rifâî'nin söylemini eleştirir."),
  (84,"Peygamber'in dünyaya dönüşü iddiası","Kasas 85 ayetinin tefsirini tartışır."),
 ]),
]),
]

css = """
@page{size:A5;margin:16mm 14mm}
body{font-family:'Noto Serif','Times New Roman',serif;color:#1c1c1c;line-height:1.5;font-size:10.5pt}
.cover{box-sizing:border-box;height:165mm;display:flex;flex-direction:column;justify-content:center;text-align:center;border:3px double #7a5c2e;padding:10mm;page-break-after:always}
.cover h1{font-size:26pt;color:#4a3515;margin:0 0 8mm}.cover h2{font-size:13pt;font-weight:normal;color:#7a5c2e}
.cover p{font-size:10pt;margin-top:14mm;color:#555}
h2.ch{font-size:17pt;color:#4a3515;border-bottom:2px solid #7a5c2e;padding-bottom:3px;page-break-before:always}
h3{font-size:12pt;color:#7a5c2e;margin:14px 0 4px}
.e{margin:6px 0 8px;page-break-inside:avoid}.e b{color:#4a3515}.n{color:#999;font-size:8.5pt}
.toc li{margin:2px 0}.toc{list-style:none;padding:0}.toc ul{list-style:none;padding-left:12px;font-size:9pt;color:#555}
.note{background:#f6f0e2;padding:8px 10px;border-left:3px solid #7a5c2e;font-size:9.5pt}
"""
import re
T={};cur=None
for blk in open('/home/user/s-lasimastar/kitapcik/metin/tum.txt',encoding='utf-8').read().split('@@ ')[1:]:
    a,_,b=blk.partition('\n'); T[int(a)]=[x.strip() for x in b.strip().split('\n\n') if x.strip()]
assert sorted(T)==list(range(1,140))
css+=".a{margin:0 0 14px}.a h4{font-size:11.5pt;color:#4a3515;margin:12px 0 4px;page-break-after:avoid}.a p{margin:0 0 6px;text-align:justify}.a p.hd{font-style:italic;color:#7a5c2e}"
o = ['<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><title>Mehdi, Melâhim ve Kıyamet Alametleri — Tematik Kitapçık (Tam Metin)</title><style>'+css+'</style></head><body>']
o.append('<div class="cover"><h1>Mehdi, Melâhim ve<br>Kıyamet Alametleri</h1><h2>Ferec b. Muhammed el-Hasenî Yazılarından<br>Tematik Derleme · Tam Metin</h2><p>139 yazı · 8 bölüm<br>Orijinal numaralar parantez içinde korunmuştur</p></div>')
o.append('<h2 class="ch" style="page-break-before:avoid">Önsöz ve Kullanım Notu</h2><p>Bu kitapçık, aynı yazara ait 139 kısa yazıyı konu birliğine göre sekiz bölümde toplar. Yazıların tam metni, özetlenmeden ve kısaltılmadan aktarılmıştır; yalnızca konu başlıkları ve sıralama eklenmiştir. Orijinal sıra numarası her yazıda korunmuştur.</p><div class="note">Dikkat: Metinlerdeki tarih tahminleri, rüya yorumları, siyasi çıkarımlar ve diğer kişi/kanallara yönelik eleştiriler yazarın kendi kanaatleridir. Metinler yazarın görüşünü aktarır; bu görüşlerin doğruluğunu onaylamaz. Zayıf rivayetlerin değerlendirmesi de yazarın kendi tasnifine dayanır.</div>')
o.append('<h2 class="ch">İçindekiler</h2><ul class="toc">')
for i,(c,subs) in enumerate(S,1):
    o.append(f'<li><b>{i}. {html.escape(c)}</b><ul>'+''.join(f'<li>{html.escape(s)} ({len(e)})</li>' for s,e in subs)+'</ul></li>')
o.append('</ul>')
tot=0
for i,(c,subs) in enumerate(S,1):
    o.append(f'<h2 class="ch">{i}. {html.escape(c)}</h2>')
    for j,(s,es) in enumerate(subs,1):
        o.append(f'<h3>{i}.{j} {html.escape(s)}</h3>')
        for n,t,d in es:
            tot+=1
            ps=T[n]
            body=''.join((f'<p class="hd">{html.escape(q[5:])}</p>' if q.startswith('[[h]]') else f'<p>{html.escape(q)}</p>') for q in ps)
            o.append(f'<div class="a"><h4>{html.escape(t)} <span class="n">(No: {n})</span></h4>{body}</div>')
o.append('</body></html>')
assert tot==139, tot
nums=sorted(n for c,subs in S for s,es in subs for n,_,_ in es)
assert nums==list(range(1,140)), set(range(1,140))-set(nums)
open('/home/user/s-lasimastar/kitapcik/kitapcik.html','w',encoding='utf-8').write(''.join(o))
print('ok',tot)
