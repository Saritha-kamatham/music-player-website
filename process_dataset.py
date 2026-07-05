import json
import os

# The Telugu songs dataset provided by the user
dataset_raw = """AN1zv7KP,Anuvanuvuu,Om Bheem Bush,2024,https://c.saavncdn.com/000/Om-Bheem-Bush-Telugu-2024-20240401231417-150x150.jpg,Sunny M.R. & Arijit Singh,https://www.jiosaavn.com/song/anuvanuvuu/MSZaSwIHfGM,211
ncBHw-c5,Suttamla Soosi,Gangs Of Godavari,2024,https://c.saavncdn.com/000/Gangs-Of-Godavari-Telugu-2024-20240530193901-150x150.jpg,Anurag Kulkarni & Yuvan Shankar Raja,https://www.jiosaavn.com/song/suttamla-soosi/HgspeQMdVAY,202
O_iU1zto,Ola Olaala Ala,Orange,2010,https://c.saavncdn.com/105/Orange-Telugu-2006-20210624180302-150x150.jpg,Ranina Reddy & N.C. Karunya,https://www.jiosaavn.com/song/ola-olaala-ala/PzcCZEVKQ1w,334
PiXTKfRo,Radhika,Tillu Square,2023,https://c.saavncdn.com/000/Tillu-Square-Telugu-2023-20240405190047-150x150.jpg,Ram Miriyala,https://www.jiosaavn.com/song/radhika/IAEzZT9WZVw,188
A7AAUlh8,Nijame Ne Chebutunna,Ooru Peru Bhairavakona,2023,https://c.saavncdn.com/000/Ooru-Peru-Bhairavakona-Telugu-2023-20240215171825-150x150.jpg,Sid Sriram,https://www.jiosaavn.com/song/nijame-ne-chebutunna/MV8qcCFcXws,214
WEQu2WTS,Oka Maru Kalisina Andam,Ghajini,2005,https://c.saavncdn.com/871/Ghajini-2005-150x150.jpg,Karthik & Harris Jayaraj,https://www.jiosaavn.com/song/oka-maru-kalisina-andam/Jy06REZnY2A,353
U7q200WO,College Papa,MAD,2023,https://c.saavncdn.com/000/MAD-Telugu-2023-20231004152950-150x150.jpg,Bheems Ceciroleo & Keerthana Sharma,https://www.jiosaavn.com/song/college-papa/JV8aA0QAYHw,245
Z19qWKz9,O Rendu Prema Meghaalila,Baby,2023,https://c.saavncdn.com/732/Baby-Telugu-2023-20230710131123-150x150.jpg,Vijai Bulganin & Sreerama Chandra,https://www.jiosaavn.com/song/o-rendu-prema-meghaalila-first-love-song/KllSQCN7TQo,314
VlZYRcfQ,Mastaaru Mastaaru,Sir,2022,https://c.saavncdn.com/blob/026/Sir-Telugu-2022-20230211174608-150x150.jpg,G.V. Prakash Kumar & Shweta Mohan,https://www.jiosaavn.com/song/mastaaru-mastaaru/JgQxaCZTUWI,225
qlFP7Lvm,Jalsa Jalsa,Jalsa,2008,https://c.saavncdn.com/903/Jalsa-2008-150x150.jpg,Baba Sehgal & Rita Thyagarajan,https://www.jiosaavn.com/song/jalsa-jalsa/AQQtYUN8QV4,259
gYM27Q-D,Vellake,Vellake,2023,https://c.saavncdn.com/040/Vellake-Telugu-2023-20230510195047-150x150.jpg,Bharatt-Saurabh & Anirudh Ravichander,https://www.jiosaavn.com/song/vellake/FzEmA0NhGnc,217
1S6VGbCH,Chamka Chamka,Chirutha,2007,https://c.saavncdn.com/959/Chirutha-2007-150x150.jpg,Mani Sharma & Geetha Madhuri,https://www.jiosaavn.com/song/chamka-chamka/QTtdZzNSdHs,308
bPFI_Oil,Oororo Yogi,Yogi,2006,https://c.saavncdn.com/630/Yogi-Telugu-2006-20190723074525-150x150.jpg,Karthik & Sunitha Upadrasta,https://www.jiosaavn.com/song/oororo-yogi/EjgteCt-Xl8,277
--YuvS1T,Mellaga,Varsham,2003,https://c.saavncdn.com/449/Varsham-2003-150x150.jpg,Devi Sri Prasad & Sumangali,https://www.jiosaavn.com/song/mellaga/XUUyRAJjBmc,321
kBlrtHYZ,Maha Muddu,Jai Chiranjeeva,2005,https://c.saavncdn.com/627/Jai-Chiranjeeva-2005-150x150.jpg,Mani Sharma & Shreya Ghoshal,https://www.jiosaavn.com/song/maha-muddu/GyoHQwB4bmk,306
54S2cA8W,Chiguraku Chatu,Gudumba Shankar,2004,https://c.saavncdn.com/495/Gudumba-Shankar-2004-150x150.jpg,Mani Sharma & S.P. Charan,https://www.jiosaavn.com/song/chiguraku-chatu/RVw4AxdxD2Q,311
ARuXdxyk,Kurchi Madathapetti,Guntur Kaaram,2023,https://c.saavncdn.com/000/Guntur-Kaaram-Telugu-2023-20240126145901-150x150.jpg,Thaman S & Sri Krishna,https://www.jiosaavn.com/song/kurchi-madathapetti/MToeaRBITlg,216
DK808b4x,Kalalo Kooda,Liger,2022,https://c.saavncdn.com/448/Liger-Telugu-Original-Motion-Picture-Soundtrack-Telugu-2022-20220826184921-150x150.jpg,Tanishk Bagchi & Sid Sriram,https://www.jiosaavn.com/song/kalalo-kooda/NCNTAUxSA0s,246
aVrpjw_7,Ticket Eh Konakunda,Tillu Square,2023,https://c.saavncdn.com/000/Tillu-Square-Telugu-2023-20240405190047-150x150.jpg,Ram Miriyala,https://www.jiosaavn.com/song/ticket-eh-konakunda/ET4ZQR5HaAQ,189
LLF5ZxnQ,Chiru Chiru,Awaara,2010,https://c.saavncdn.com/612/Awaara-Telugu-2013-150x150.jpg,Yuvanshankar Raja & Haricharan,https://www.jiosaavn.com/song/chiru-chiru/PCQtBC5IWWI,286
yU_Zx3mf,Dum Masala,Guntur Kaaram,2023,https://c.saavncdn.com/000/Guntur-Kaaram-Telugu-2023-20240126145901-150x150.jpg,Thaman S & Sanjith Hegde,https://www.jiosaavn.com/song/dum-masala/CT00awwDWlU,206
yAr5E8FZ,Konte Chooputho,Ananthapuram 1980,2013,https://c.saavncdn.com/236/Ananthapuram-1980-Telugu-2013-150x150.jpg,Belly Raj & Deepa,https://www.jiosaavn.com/song/konte-chooputho/CSkZBDEIcWk,326
1gugl0jt,Po Ve Po - The Pain Of Love,3 (Telugu),2012,https://c.saavncdn.com/244/3-Telugu-2012-150x150.jpg,Anirudh Ravichander & Mohit Chauhan,https://www.jiosaavn.com/song/po-ve-po-the-pain-of-love/QQ8eVhgAXUc,255
egqN9nKL,Adhento Gaani Vunnapaatuga,Jersey,2019,https://c.saavncdn.com/623/Jersey-Telugu-2019-20190427102305-150x150.jpg,Anirudh Ravichander,https://www.jiosaavn.com/song/adhento-gaani-vunnapaatuga/FQ8af01efH8,237
26ZdsX1e,Mr. Perfect,Aarya - 2,2009,https://c.saavncdn.com/298/Aarya-2-Telugu-2009-20190822135933-150x150.jpg,Rita Thyagarajan & Devi Sri Prasad,https://www.jiosaavn.com/song/mr.-perfect/Ql4xVQdoBlY,276
BgqPmnlD,Apudo Ipudo,Bommarillu,2000,https://c.saavncdn.com/843/Bommarillu-2000-150x150.jpg,Devi Sri Prasad & Siddharth,https://www.jiosaavn.com/song/apudo-ipudo/Mg8aYRleW3c,244
U8I_Y6YR,Nuvvu Navvukuntu,MAD,2023,https://c.saavncdn.com/000/MAD-Telugu-2023-20231004152950-150x150.jpg,Kapil Kapilan,https://www.jiosaavn.com/song/nuvvu-navvukuntu/JVAibi0GbmE,204
2CDYPNKQ,Alloneredu Kalla,Seenu,2000,https://c.saavncdn.com/406/Seenu-2000-150x150.jpg,Mani Sharma & K. S. Chithra,https://www.jiosaavn.com/song/alloneredu-kalla/QisvaCR,278
cVQR6Pf7,Chinnaga Chinnaga,Tagore,2003,https://c.saavncdn.com/769/Tagore-2003-150x150.jpg,Mani Sharma & Hariharan,https://www.jiosaavn.com/song/chinnaga-chinnaga/Ez46Y0JgUQQ,325
QRqVZRYe,Life Of Ram,Jaanu,2020,https://c.saavncdn.com/568/Jaanu-Telugu-2020-20200201183214-150x150.jpg,Pradeep Kumar,https://www.jiosaavn.com/song/life-of-ram/IToaZy5iblY,364
bJ9zKoGH,Ismart Title Song,Ismart Shankar,2019,https://c.saavncdn.com/213/Ismart-Shankar-Telugu-2019-20190711134004-150x150.jpg,Anurag Kulkarni,https://www.jiosaavn.com/song/ismart-title-song/EiJSSz9fcHs,252
4W-eQraL,Niddura Potunna,Nuvve Nuvve,2002,https://c.saavncdn.com/312/Nuvve-Nuvve-2002-150x150.jpg,Koti & Shankar Mahadevan,https://www.jiosaavn.com/song/niddura-potunna/RD9GVCVCVn8,273
85HwCRYA,Nindu Punammi Vela,Nindu Punammi Vela,2022,https://c.saavncdn.com/466/Nindu-Punammi-Vela-Telugu-2022-20220823135133-150x150.jpg,Suman Badanakal & Srinidhi Nerella,https://www.jiosaavn.com/song/nindu-punammi-vela/SF0jRjdibnI,249
tYnQN1Rc,Sooseki (From "Pushpa 2 The Rule"),Sooseki,2024,https://c.saavncdn.com/597/Sooseki-From-Pushpa-2-The-Rule-Telugu-2024-20240528221003-150x150.jpg,Shreya Ghoshal & Devi Sri Prasad,https://www.jiosaavn.com/song/sooseki-from-pushpa-2-the-rule/BDEFYDoBZVA,260
kehuVn2F,Maate Vinadhuga,Taxiwaala,2018,https://c.saavncdn.com/761/Taxiwaala-Telugu-2018-20181123170326-150x150.jpg,Sid Sriram,https://www.jiosaavn.com/song/maate-vinadhuga/Gw0DRCJeBXU,275
2tSfxpxj,Vikram Title Track (Telugu),Vikram Hitlist,2022,https://c.saavncdn.com/666/Vikram-Hitlist-Telugu-2022-20220607175939-150x150.jpg,Anirudh Ravichander & Prudhvi Chandra,https://www.jiosaavn.com/song/vikram-title-track-telugu/Qhw4VwxAT1k,218
5OjdY4fM,Tillu Anna DJ Pedithe,DJ Tillu,2022,https://c.saavncdn.com/430/DJ-Tillu-Telugu-2022-20220210033850-150x150.jpg,Ram Miriyala,https://www.jiosaavn.com/song/tillu-anna-dj-pedithe/RScBVS0EUX4,183
6KCYJHd6,Nalupu,Kanchana,2011,https://c.saavncdn.com/730/Kanchana-2011-150x150.jpg,Thaman S & Rita Thyagarajan,https://www.jiosaavn.com/song/nalupu/RiMoaD54UwU,294
yQcTqw6-,Fear Song (From "Devara Part 1") - Telugu,Devara,2024,https://c.saavncdn.com/368/Fear-Song-From-Devara-Part-1-Telugu-Telugu-2024-20240519131003-150x150.jpg,Anirudh Ravichander & Ramajogayya Sastry,https://www.jiosaavn.com/song/fear-song-from-devara-part-1-telugu/CTkIZQVHAR4,195
K29POdbr,Kollagottey,Remo (Telugu),2016,https://c.saavncdn.com/342/Remo-Telugu-Original-Motion-Picture-Soundtrack--Telugu-2016-20210522202710-150x150.jpg,Anirudh Ravichander,https://www.jiosaavn.com/song/kollagottey/O1pSYTtUVUE,251
EB492TD0,Don'u Don'u Don'u,Maas,2016,https://c.saavncdn.com/431/Maas-Telugu-2016-150x150.jpg,Anirudh Ravichander & Sooraj Santhosh,https://www.jiosaavn.com/song/donu-donu-donu/NSpfCEZkcwM,197
DYh1AFst,Bhairava Anthem (From "Kalki 2898 Ad") (Telugu),Kalki 2898 Ad,2024,https://c.saavncdn.com/509/Bhairava-Anthem-From-Kalki-2898-Ad-Telugu-Telugu-2024-20240616063600-150x150.jpg,Diljit Dosanjh & Santhosh Narayanan,https://www.jiosaavn.com/song/bhairava-anthem-from-kalki-2898-ad-telugu/NDEDADV2REc,163
9N5Wxv_C,Niluvaddham,Nuvvostanante Nenoddantana,2014,https://c.saavncdn.com/347/Nuvvostanante-Nenoddantana-Telugu-2014-20181121-150x150.jpg,Karthik & Sumangali,https://www.jiosaavn.com/song/niluvaddham/SSZeZgxGaHA,357
o5zkli63,Pilla Padesaave,Love Today,2022,https://c.saavncdn.com/323/Love-Today-Telugu-Original-Motion-Picture-Soundtrack-Telugu-2022-20221121125710-150x150.jpg,Yuvanshankar Raja & Haricharan,https://www.jiosaavn.com/song/pilla-padesaave/H10RWhhZAQA,237
T3up1tDy,Oye Raju Kannullo,Aayudham,2003,https://c.saavncdn.com/265/Aayudham-2003-150x150.jpg,Vandemataram Srinivas & Udit Narayan,https://www.jiosaavn.com/song/oye-raju-kannullo/JFseQUVEc0o,255
YQsucjrt,Theme Of Kalki (From "Kalki 2898 AD") (Telugu),Kalki 2898 AD,2024,https://c.saavncdn.com/627/Theme-Of-Kalki-From-Kalki-2898-AD-Telugu-Telugu-2024-20240625103649-150x150.jpg,Chandra Bose & Kala Bhairava,https://www.jiosaavn.com/song/theme-of-kalki-from-kalki-2898-ad-telugu/KTkYRBdaRUc,189
sNLzthyX,Choopultho Guchi,Idiot,2002,https://c.saavncdn.com/100/Idiot-Telugu-2002-20200616185725-150x150.jpg,Shankar Mahadevan,https://www.jiosaavn.com/song/choopultho-guchi/AyYnSwBYTms,268
DIU1zeQb,Kannuladha - The Kiss Of Love,3 (Telugu),2012,https://c.saavncdn.com/244/3-Telugu-2012-150x150.jpg,Anirudh Ravichander & Shruti Haasan,https://www.jiosaavn.com/song/kannuladha-the-kiss-of-love/NCE,207
-s1Gl4qT,Ivala,Chirutha,2007,https://c.saavncdn.com/959/Chirutha-2007-150x150.jpg,Mani Sharma & Sunitha,https://www.jiosaavn.com/song/ivala/XRtadhgERmc,270
RbbH_Jja,Hoyna Hoyna,Gang Leader,2019,https://c.saavncdn.com/663/Gang-Leader-Telugu-2019-20190905102749-150x150.jpg,Anirudh Ravichander & Inno Genga,https://www.jiosaavn.com/song/hoyna-hoyna/IgoJeSt6XVI,276
CNi4GEJ7,Preminche Premava,Nuvvu Nenu Prema,2006,https://c.saavncdn.com/317/Nuvvu-Nenu-Prema-2006-150x150.jpg,A.R. Rahman & Shreya Ghoshal,https://www.jiosaavn.com/song/preminche-premava/MyYCBTN1fQQ,355
o3OcwOLA,So So Ga,Manchi Rojulochaie,2021,https://c.saavncdn.com/910/Manchi-Rojulochaie-Telugu-2021-20211101222240-150x150.jpg,Sid Sriram,https://www.jiosaavn.com/song/so-so-ga/H1skUgN-e3I,207
ifNnMONq,Tella Tellani Cheera,Deviputrudu,2000,https://c.saavncdn.com/145/Deviputrudu-2000-150x150.jpg,Mani Sharma & Udit Narayan,https://www.jiosaavn.com/song/tella-tellani-cheera/GQ4lXzl-eUI,282
8OEhASSX,Amma Paata,Amma Paata,2024,https://c.saavncdn.com/386/Amma-Paata-Telugu-2024-20240523132006-150x150.jpg,Janhavi Yerram,https://www.jiosaavn.com/song/amma-paata/SCcuWTVjZGs,212
7u2YK08x,Oh Priya Priya,Ishq,2012,https://c.saavncdn.com/057/Ishq-Telugu-2012-150x150.jpg,Anoop Rubens & Adnan Sami,https://www.jiosaavn.com/song/oh-priya-priya/Rx1ZaD8AD0s,261
059HTRVM,Manassa,Munna,2007,https://c.saavncdn.com/626/Munna-2000-150x150.jpg,Harris Jayaraj & Haricharan,https://www.jiosaavn.com/song/manassa/QF1SeSBiYX4,351
y8KZ97V5,Priyathama Priyathama,Majili,2019,https://c.saavncdn.com/405/Majili-Telugu-2019-20190323231520-150x150.jpg,Chinmayi Sripaada,https://www.jiosaavn.com/song/priyathama-priyathama/CVAga00HYQY,245
8P-s6Od-,Andhaala Nadhive,Kantara,2022,https://c.saavncdn.com/857/Kantara-Original-Motion-Picture-Soundtrack-Telugu-Telugu-2022-20230903203705-150x150.jpg,B. Ajaneesh Loknath & Chinmayi Sripada,https://www.jiosaavn.com/song/andhaala-nadhive/SDhGQkJ-Ux4,281
IsD6Gim8,Cheppave Chirugali,Okkadu,2000,https://c.saavncdn.com/408/Okkadu-2000-150x150.jpg,Mani Sharma & Udit Narayan,https://www.jiosaavn.com/song/cheppave-chirugali/ORsvBzNZWgs,332
rKeYAu4z,Mallieswarivey,Yuvasena,2004,https://c.saavncdn.com/672/Yuvasena-2000-150x150.jpg,Jassie Gift,https://www.jiosaavn.com/song/mallieswarivey/AiMOaDVFA0k,271
n9QhuVJK,Oy..Oy,Oy!,2009,https://c.saavncdn.com/769/Oy-2009-150x150.jpg,Siddharth & Prasanthini,https://www.jiosaavn.com/song/oy..oy/HlE6WQFmfXg,283
Mm_PiKF2,Dheemthanana,Urvasivo Rakshasivo,2022,https://c.saavncdn.com/000/Urvasivo-Rakshasivo-Telugu-2022-20221117231305-150x150.jpg,Sid Sriram,https://www.jiosaavn.com/song/dheemthanana/PQU0YR17cQE,219
-yOl8EKW,Naa Chupe Ninu,Nuvvu Naaku Nachchav,2001,https://c.saavncdn.com/315/Nuvvu-Naaku-Nachchav-2001-150x150.jpg,Koti & K. S. Chithra,https://www.jiosaavn.com/song/naa-chupe-ninu/XREkXUx1fGQ,254
R2hfhU31,Proud'se Single,MAD,2023,https://c.saavncdn.com/000/MAD-Telugu-2023-20231004152950-150x150.jpg,Nakash Aziz & Bheems Ceciroleo,https://www.jiosaavn.com/song/proudse-single/IloDVxxlBAI,196
1kmL_AVz,Neekosam Neekosam,Preyasi Raave,1999,https://c.saavncdn.com/229/Preyasi-Raave-Telugu-1999-20180702-150x150.jpg,S.P. Balasubrahmanyam & K. S. Chithra,https://www.jiosaavn.com/song/neekosam-neekosam/QQMGfStxYUk,326
_PC81vul,Hulala,Express Raja,2015,https://c.saavncdn.com/842/Express-Raja-Telugu-2015-150x150.jpg,Sweekar Agasthi & Silvia Anisha,https://www.jiosaavn.com/song/hulala/LzgoCUVGQl8,223
H6WVK96q,Manasu Maree,V,2020,https://c.saavncdn.com/584/V-Telugu-2020-20200828173314-150x150.jpg,Amit Trivedi & Shashaa Tirupati,https://www.jiosaavn.com/song/manasu-maree/OF48Zz8JAUI,267
8Md53naR,Nee Kannu Neeli Samudram,Uppena,2020,https://c.saavncdn.com/587/Uppena-Telugu-2020-20210218155246-150x150.jpg,Javed Ali,https://www.jiosaavn.com/song/nee-kannu-neeli-samudram/SCUPBEdeVmE,312
gEu9K8Fl,Pushpa Pushpa (From "Pushpa 2 The Rule") - Telugu,Pushpa 2 The Rule,2024,https://c.saavncdn.com/601/Pushpa-Pushpa-From-Pushpa-2-The-Rule-Telugu-Telugu-2024-20240501161044-150x150.jpg,Nakash Aziz & Devi Sri Prasad,https://www.jiosaavn.com/song/pushpa-pushpa-from-pushpa-2-the-rule-telugu/Fy0eCD8IcV8,256
3xZG9VhM,Yemito,Andala Rakshasi,2012,https://c.saavncdn.com/916/Andala-Rakshasi-Telugu-2012-150x150.jpg,Haricharan,https://www.jiosaavn.com/song/yemito/QxAxdk1mX34,269
c5jJL3zu,Cheliya Cheliya,Gharshana,2004,https://c.saavncdn.com/944/Gharshana-New-2004-150x150.jpg,Harris Jayaraj & Suchitra,https://www.jiosaavn.com/song/cheliya-cheliya/E10BezgDTUY,321
0eqUIkMp,Uppenantha,Aarya - 2,2009,https://c.saavncdn.com/298/Aarya-2-Telugu-2009-20190822135933-150x150.jpg,Devi Sri Prasad & KK,https://www.jiosaavn.com/song/uppenantha/QA0aZD1bekM,327
xG2lASvi,Ammaye,Kushi,2001,https://c.saavncdn.com/470/Kushi-2001-150x150.jpg,Mani Sharma & Udit Narayan,https://www.jiosaavn.com/song/ammaye/CC9ZXTVjQVo,292
vbfvwR6K,Oh Sita Hey Rama,Sita Ramam,2022,https://c.saavncdn.com/041/Sita-Ramam-Telugu-Original-Motion-Picture-Soundtrack-Telugu-2022-20220802140738-150x150.jpg,Vishal Chandrashekhar & Ramya Behara,https://www.jiosaavn.com/song/oh-sita-hey-rama/BgoNRwNiAXg,246
HhVqZlxu,Teliyade Teliyade,Miles Of Love,2020,https://c.saavncdn.com/000/Miles-Of-Love-Telugu-2020-20211030002701-150x150.jpg,Sid Sriram & Aditi Bhavaraju,https://www.jiosaavn.com/song/teliyade-teliyade/OAA9QC5cT0Y,245
EWdtn62A,Humma Humma,Ooru Peru Bhairavakona,2023,https://c.saavncdn.com/000/Ooru-Peru-Bhairavakona-Telugu-2023-20240215171825-150x150.jpg,Ram Miriyala,https://www.jiosaavn.com/song/humma-humma/NT8PRRoGBXI,189
gZsIAUmO,Samajavaragamana - Male,Ala Vaikunthapurramuloo,2019,https://c.saavncdn.com/517/Ala-Vaikunthapurramuloo-Telugu-2019-20200116144338-150x150.jpg,Sid Sriram,https://www.jiosaavn.com/song/samajavaragamana-male/FzIYeDVlWnw,219
qZ2nvD5g,Bullettu Bandi,Bullettu Bandi,2021,https://c.saavncdn.com/009/Bullettu-Bandi-Telugu-2021-20210327120013-150x150.jpg,Mohana Bhogaraju,https://www.jiosaavn.com/song/bullettu-bandi/ATJZXwJ0AlQ,282
8_Ys1u_U,Chirunama Thana Chirunama,Ekkadiki Pothavu Chinnavada,2016,https://c.saavncdn.com/534/Ekkadiki-Pothavu-Chinnavada1-Telugu-2016-150x150.jpg,Yazin Nizar & Kareemulla,https://www.jiosaavn.com/song/chirunama-thana-chirunama/SDcyQkVFaGY,226
TfW0bbt7,Nee Yadalo Naaku,Awaara,2010,https://c.saavncdn.com/612/Awaara-Telugu-2013-150x150.jpg,Yuvanshankar Raja & Sagar Desai,https://www.jiosaavn.com/song/nee-yadalo-naaku/JA48ARZSQwQ,294
UBfWIaEr,Bujji Theme (From "Kalki 2898 AD"),Kalki 2898 AD,2024,https://c.saavncdn.com/301/Bujji-Theme-From-Kalki-2898-AD-Telugu-2024-20240603073649-150x150.jpg,Japhna Gold & Santhosh Narayanan,https://www.jiosaavn.com/song/bujji-theme-from-kalki-2898-ad/JSoNZj1RckE,46
hIMaVuLz,Inkem Inkem Inkem Kaavaale,Geetha Govindam,2018,https://c.saavncdn.com/237/Geetha-Govindam-Telugu-2018-20180921-150x150.jpg,Sid Sriram,https://www.jiosaavn.com/song/inkem-inkem-inkem-kaavaale/GCEmUCJFe0k,266
nf7kvoQr,Sokuladi Sittammi,Sokuladi Sittammi,2024,https://c.saavncdn.com/209/Sokuladi-Sittammi-Telugu-2024-20240209115442-150x150.jpg,Sneha Katkuri,https://www.jiosaavn.com/song/sokuladi-sittammi/Hg5cWgJfZkE,255
aGWYcS5p,Reddu Reddu,Alluda Mazaka,2000,https://c.saavncdn.com/055/Alluda-Mazaka-2000-150x150.jpg,Koti & K. S. Chithra,https://www.jiosaavn.com/song/reddu-reddu/ES88aBdjAkM,274
yKiJjEWO,Ippatikinka,Pokiri,2006,https://c.saavncdn.com/082/Pokiri-2006-150x150.jpg,Mani Sharma & Suchitra,https://www.jiosaavn.com/song/ippatikinka/CSMCex51YHw,277
EX6JM7rQ,Prema O Premaa,NGK,2019,https://c.saavncdn.com/538/NGK-Telugu--Telugu-2019-20190430104903-150x150.jpg,Sid Sriram & Hemambika,https://www.jiosaavn.com/song/prema-o-premaa/NTBdezkHRWI,270
3Pzypbvr,Mawaa Enthaina,Guntur Kaaram,2023,https://c.saavncdn.com/000/Guntur-Kaaram-Telugu-2023-20240126145901-150x150.jpg,Thaman S & Sri Krishna,https://www.jiosaavn.com/song/mawaa-enthaina/QzgRSARSQUE,151
P69gDMpy,Enniyallo,Abbaigari Pelli,2000,https://c.saavncdn.com/321/Abbaigari-Pelli-2000-150x150.jpg,Koti & K. S. Chithra,https://www.jiosaavn.com/song/enniyallo/IF5SVjB9R0o,250
SJf5HEs4,Nuvvunte Naa Jathagaa,I - Manoharudu,2014,https://c.saavncdn.com/364/I-Manoharudu-Telugu-2014-20190914115023-150x150.jpg,A.R. Rahman & Sid Sriram,https://www.jiosaavn.com/song/nuvvunte-naa-jathagaa/IyINBDx1RAc,352
wI_6PzCY,Jennifer Lopez,Jalsa,2008,https://c.saavncdn.com/903/Jalsa-2008-150x150.jpg,Benny Dayal & Priya,https://www.jiosaavn.com/song/jennifer-lopez/ByE0ByRKdGo,259
EK81O10p,Manasa Palakave,Subhakankshalu,2003,https://c.saavncdn.com/161/Subhakankshalu-2003-150x150.jpg,S. P. Balasubrahmanyam & K. S. Chithra,https://www.jiosaavn.com/song/manasa-palakave/NSNTADsBB0M,311
RGM_A92n,Tharagathi Gadhi,Colour Photo,2020,https://c.saavncdn.com/null/Colour-Photo-Telugu-2020-20201118205906-150x150.jpg,Kaala Bhairava,https://www.jiosaavn.com/song/tharagathi-gadhi/Ii8mbjUJBV0,213
CwB_FQDf,Priyathama,Kotha Kothaga,2022,https://c.saavncdn.com/blob/499/Kotha-Kothaga-Telugu-2022-20220908132537-150x150.jpg,Sid Sriram,https://www.jiosaavn.com/song/priyathama/Mx8pbjJhc1U,221
AHYwAzgt,My Heart,Jalsa,2008,https://c.saavncdn.com/903/Jalsa-2008-150x150.jpg,KK,https://www.jiosaavn.com/song/my-heart/MSAyRjVKUEc,299
DdaVkFDX,Beast Mode,Beast,2022,https://c.saavncdn.com/452/Beast-Telugu-2022-20220504193318-150x150.jpg,Anirudh Ravichander & Sreerama Chandra,https://www.jiosaavn.com/song/beast-mode/NAwKZx92c2s,220
YSmgtlDJ,Dole Dole,Pokiri,2006,https://c.saavncdn.com/082/Pokiri-2006-150x150.jpg,Mani Sharma & Ranjith,https://www.jiosaavn.com/song/dole-dole/KTsGVgBcc3k,282
fyqoozZh,Souraa,Bharateeyudu 2,2024,https://c.saavncdn.com/607/Bharateeyudu-2-Original-Motion-Picture-Soundtrack-Telugu-2024-20240611110157-150x150.jpg,Anirudh Ravichander & Ritesh G Rao,https://www.jiosaavn.com/song/souraa/FhEaXhtKbVs,252
JNsjO8ep,Rooba Rooba,Orange,2010,https://c.saavncdn.com/105/Orange-Telugu-2006-20210624180302-150x150.jpg,Chinmayi Sripada & Shahil Hada,https://www.jiosaavn.com/song/rooba-rooba/OiYYWzsIUkM,314
lL-diqUC,Ye Kannulu Chudani Chitrame,Ardhashathabdam,2021,https://c.saavncdn.com/null/Ardhashathabdam-Telugu-2021-20210325224654-150x150.jpg,Sid Sriram,https://www.jiosaavn.com/song/ye-kannulu-chudani-chitrame/HCRGVR1BYnA,293
2S0Oj6QJ,The Karma Theme,U Turn,2018,https://c.saavncdn.com/299/The-Karma-Theme-Telugu-From-U-Turn--Telugu-2018-20180903140721-150x150.jpg,Anirudh Ravichander,https://www.jiosaavn.com/song/the-karma-theme-telugu-from-u-turn/Qjtbfh4GZnk,214
PzPWaJ-9,Dhoom Dhaam,Dasara,2023,https://c.saavncdn.com/082/Dasara-Telugu-Telugu-2023-20230419173423-150x150.jpg,Santhosh Narayanan & Rahul Sipligunj,https://www.jiosaavn.com/song/dhoom-dhaam/IBI7ZhV6Ggo,242
2QkN1i_c,Ta Takkara (Complex Song),Kalki 2898 AD,2024,https://c.saavncdn.com/718/Ta-Takkara-Complex-Song-From-Kalki-2898-AD-Telugu-Telugu-2024-20240628113630-150x150.jpg,Sanjith Hegde & Dhee,https://www.jiosaavn.com/song/ta-takkara-complex-song-from-kalki-2898-ad-telugu/QjkAf0VZaFA,207
FEkLm7Yl,Hey Manasendukila,Ichata Vahanumulu Niluparadu,2021,https://c.saavncdn.com/000/Ichata-Vahanumulu-Niluparadu-Telugu-2021-20210820211922-150x150.jpg,Armaan Malik & Ramya Behara,https://www.jiosaavn.com/song/hey-manasendukila/Ni0AfRkHbl8,256
hVFXQe9m,Jaragandi,Game Changer,2024,https://c.saavncdn.com/368/Jaragandi-From-Game-Changer-Telugu-Telugu-2024-20240427083400-150x150.jpg,Thaman S & Daler Mehndi,https://www.jiosaavn.com/song/jaragandi-from-game-changer-telugu/GD4taSVVDl4,260
f3HDgBaa,Oh My Baby,Guntur Kaaram,2023,https://c.saavncdn.com/000/Guntur-Kaaram-Telugu-2023-20240126145901-150x150.jpg,Thaman S & Shilpa Rao,https://www.jiosaavn.com/song/oh-my-baby/FlsjdRNyVlI,156
eyWGrZB0,Kastha Ninu,Student No. 1,2000,https://c.saavncdn.com/127/Student-No-1-2000-150x150.jpg,S. P. Balasubrahmanyam & K. S. Chithra,https://www.jiosaavn.com/song/kastha-ninu/FRE8dgZqdQM,281
ITE4UZn9,My Love Is Gone,Aarya - 2,2009,https://c.saavncdn.com/298/Aarya-2-Telugu-2009-20190822135933-150x150.jpg,K.G. Ranjith & Devi Sri Prasad,https://www.jiosaavn.com/song/my-love-is-gone/OTwuBSFqWQo,289
i59AsjBh,Daakko Daakko Meka,Pushpa - The Rise,2021,https://c.saavncdn.com/blob/056/Pushpa-The-Rise-Telugu-2021-20211216115409-150x150.jpg,Sivam,https://www.jiosaavn.com/song/daakko-daakko-meka/GV1ScAdadVs,295
nhVmD3on,Naa Pranam,Shopping Mall,2010,https://c.saavncdn.com/275/Shopping-Mall-2010-150x150.jpg,Vijay Anthony & Chinmayi Sripada,https://www.jiosaavn.com/song/naa-pranam/HgA9XDADWF0,365
cGHjIXLT,Listen To My Heart,Prema Kavali,2011,https://c.saavncdn.com/499/Prema-Kavali-2011-150x150.jpg,Anuj Gurwara & Anjana Sowmya,https://www.jiosaavn.com/song/listen-to-my-heart/Ey8jWz1oe2c,253
AZ0AfMXi,Nammavemo,Parugu,2008,https://c.saavncdn.com/489/Parugu-2008-150x150.jpg,Mani Sharma & Saketh,https://www.jiosaavn.com/song/nammavemo/MTJbcBJ9b1o,287
lDnlQgKc,Priya Raagale,Hello Brother,1994,https://c.saavncdn.com/814/Hello-Brother-2000-150x150.jpg,Raj-Koti & K. S. Chithra,https://www.jiosaavn.com/song/priya-raagale/HCwFXSVXfFA,366
riLg1ext,Karukkuchoopu Kurraada,Rayudu,2016,https://c.saavncdn.com/318/Rayudu-Telugu-2016-150x150.jpg,D. Imman & Vandana Srinivasan,https://www.jiosaavn.com/song/karukkuchoopu-kurraada/AgEnVkVVT0c,290
pR0rJUAf,Ramana Aei,Guntur Kaaram,2023,https://c.saavncdn.com/000/Guntur-Kaaram-Telugu-2023-20240126145901-150x150.jpg,Mahesh Babu & Thaman S,https://www.jiosaavn.com/song/ramana-aei/ADpbQz5ldlU,155
vOcTiLyC,Malli Malli,Rakshasudu,1986,https://c.saavncdn.com/375/Rakshasudu-Telugu-1986-20190121-150x150.jpg,S.P. Balasubrahmanyam & S. Janaki,https://www.jiosaavn.com/song/malli-malli/BicIZR18TnA,270
ae17USCG,Mynaa Emynave,Maa Annayya,2000,https://c.saavncdn.com/441/Maa-Annayya-2000-150x150.jpg,S.A. Raj Kumar & K. S. Chithra,https://www.jiosaavn.com/song/mynaa-emynave/EQ1aBiFjdHQ,302
vqZv4HIL,Okey Oka Lokam,Sashi,2021,https://c.saavncdn.com/null/Sashi-Telugu-2021-20210316203227-150x150.jpg,Sid Sriram,https://www.jiosaavn.com/song/okey-oka-lokam/BhkxR0B4fn8,208
88ZE7MZ8,Thelusa Manasa,Criminal,1994,https://c.saavncdn.com/770/Criminal-Telugu-1996-150x150.jpg,S.P. Balasubrahmanyam & K. S. Chithra,https://www.jiosaavn.com/song/thelusa-manasa/SFAxdEN9bQs,373
wZs-V5a3,Nee Chitram Choosi,Love Story,2020,https://c.saavncdn.com/582/Love-Story-Telugu-2020-20210923220520-150x150.jpg,Anurag Kulkarni,https://www.jiosaavn.com/song/nee-chitram-choosi/BzIYHCIFVgA,263
pI8m1Dbf,Chukkala Chunni,SR Kalyanamandapam,2020,https://c.saavncdn.com/109/SR-Kalyanamandapam-Telugu-2020-20220827081558-150x150.jpg,Anurag Kulkarni & Chaitan Bharadwaj,https://www.jiosaavn.com/song/chukkala-chunni/ACFTXEV0VVU,219
94kkz-1c,Luckkanna Mate Nillu,Raghuvaran B.Tech,2014,https://c.saavncdn.com/252/Raghuvaran-B-Tech-Telugu-2014-150x150.jpg,Anirudh Ravichander & Revanth,https://www.jiosaavn.com/song/luckkanna-mate-nillu/SVwAWg4dBlA,211
1UqsPO7u,Buttabomma,Ala Vaikunthapurramuloo,2019,https://c.saavncdn.com/517/Ala-Vaikunthapurramuloo-Telugu-2019-20200116144338-150x150.jpg,Armaan Malik,https://www.jiosaavn.com/song/buttabomma/QT0aQiR-AEY,198
bDe5937D,Chitti Nadumune,Gudumba Shankar,2004,https://c.saavncdn.com/495/Gudumba-Shankar-2004-150x150.jpg,Mani Sharma & Mallikarjun,https://www.jiosaavn.com/song/chitti-nadumune/EiwOBE0DAHc,356
JlDYHtX2,Hungry Cheetah,They Call Him OG,2023,https://c.saavncdn.com/989/Hungry-Cheetah-From-They-Call-Him-OG-Telugu-2023-20230903132606-150x150.jpg,Thaman S,https://www.jiosaavn.com/song/hungry-cheetah-from-they-call-him-og/OgQvaDxEbwE,119
lhuCtZMc,Naalo Chilipi Kala,Lover,2018,https://c.saavncdn.com/227/Lover-Telugu-2018-20180623-150x150.jpg,Yazin Nizar,https://www.jiosaavn.com/song/naalo-chilipi-kala-theme-song/HAAecgBqelA,218
2YFiuv0q,Gajje Ghallumandiro,Bava Bavamaridhi,2000,https://c.saavncdn.com/530/Bava-Bavamaridhi-2000-150x150.jpg,Raj-Koti & K. S. Chithra,https://www.jiosaavn.com/song/gajje-ghallumandiro/QjEtWAFGB0I,332
dUjE55uT,Ma Gallilo Okkadu Poradu,Ma Gallilo Okkadu Poradu,2022,https://c.saavncdn.com/632/Ma-Gallilo-Okkadu-Poradu-Telugu-2022-20221116113503-150x150.jpg,Mounika Yadav,https://www.jiosaavn.com/song/ma-gallilo-okkadu-poradu/FD0BdEEFQmc,249
ecP8EX0Q,Sirivennela,Shyam Singha Roy,2021,https://c.saavncdn.com/008/Shyam-Singha-Roy-Telugu-Telugu-2021-20220113123204-150x150.jpg,Anurag Kulkarni,https://www.jiosaavn.com/song/sirivennela/FQs7CTFoB2I,253
SM8W-qjU,Chilaka,Chilaka,2024,https://c.saavncdn.com/667/Chilaka-Telugu-2024-20240116133531-150x150.jpg,Vijai Bulganin & Lakshmi Meghana,https://www.jiosaavn.com/song/chilaka/IyVTZllBXWY,366
rYwI6HGN,Srimathi Garu,Lucky Baskhar,2024,https://c.saavncdn.com/000/Lucky-Baskhar-Telugu-2024-20240619104957-150x150.jpg,G.V. Prakash Kumar & Shweta Mohan,https://www.jiosaavn.com/song/srimathi-garu/AjEceEJ4cH0,222
IawAmtuZ,Cheliya,Kushi,2001,https://c.saavncdn.com/470/Kushi-2001-150x150.jpg,Mani Sharma & Harini,https://www.jiosaavn.com/song/cheliya/OQkccBlEQmk,341
foP6T2zm,Nemali Kulukula,Rangam,2011,https://c.saavncdn.com/875/Rangam-2011-150x150.jpg,P. Unnikrishnan & Shweta Mohan,https://www.jiosaavn.com/song/nemali-kulukula/Fgc7ByACTV4,345
pKOOLKht,Kannula Baasalu,7/G Brundhavana Colony,2004,https://c.saavncdn.com/412/7-G-Brundhavana-Colony-Telugu-2004-20190312191236-150x150.jpg,Karthik,https://www.jiosaavn.com/song/kannula-baasalu/ACMkfjh7X0c,349
znXH60kT,Vastha Nee Venuka,Naani,2004,https://c.saavncdn.com/470/Nani-2004-150x150.jpg,A.R. Rahman & Harini,https://www.jiosaavn.com/song/vastha-nee-venuka/CgYzeUIAXGc,334
WwPN7nVM,Nenu Nuvvantu,Orange,2010,https://c.saavncdn.com/105/Orange-Telugu-2006-20210624180302-150x150.jpg,Nadeesh & Naresh Iyer,https://www.jiosaavn.com/song/nenu-nuvvantu/Jx87f0NeYX4,287
6kzxWMW2,Muvvala Navakala,Pournamy,2000,https://c.saavncdn.com/288/Pournamy-2000-150x150.jpg,Devi Sri Prasad & K. S. Chithra,https://www.jiosaavn.com/song/muvvala-navakala/RgMRSSN9YAE,308
Lm4LYa7c,Undiporaadhey,Hushaaru,2018,https://c.saavncdn.com/307/Hushaaru-Telugu-2018-20190107131110-150x150.jpg,Sid Sriram,https://www.jiosaavn.com/song/undiporaadhey-male-version/PAVffS1RAFA,173
NjSMaBUW,Chal Chalo Chalo,S/O Satyamurthy,2015,https://c.saavncdn.com/571/S-O-Satyamurthy-Telugu-2015-150x150.jpg,Raghu Dixit & Sooraj Santhosh,https://www.jiosaavn.com/song/chal-chalo-chalo/PgI4fBVyYmQ,310
h7ebOYdX,Radhe Govinda,Indra,2002,https://c.saavncdn.com/808/Indra-2002-150x150.jpg,Mani Sharma & K. S. Chithra,https://www.jiosaavn.com/song/radhe-govinda/GF8OUztpU2s,291
A-_BzwSw,Balapam Patti,Bobbili Raja,1990,https://c.saavncdn.com/655/Bobbili-Raja-2000-150x150.jpg,Ilaiyaraaja & K. S. Chithra,https://www.jiosaavn.com/song/balapam-patti/MUU0cw5HZEQ,290
ISDdXTR2,Jala Jala Jalapaatham Nuvvu,Uppena,2020,https://c.saavncdn.com/587/Uppena-Telugu-2020-20210218155246-150x150.jpg,Jaspreet Jasz & Shreya Ghoshal,https://www.jiosaavn.com/song/jala-jala-jalapaatham-nuvvu/OTsvVSxkZQE,252
36rXVa5m,Yellae Lama,7th Sense,2011,https://c.saavncdn.com/362/7th-Sense-Telugu-2011-20190822153155-150x150.jpg,Harris Jayaraj & Vijay Prakash,https://www.jiosaavn.com/song/yellae-lama/Q14ZaSJRAl4,322
ivW9awpe,Madam Sir Madam Anthe,Madam Sir Madam Anthe,2024,https://c.saavncdn.com/552/Madam-Sir-Madam-Anthe-Telugu-2024-20240416023541-150x150.jpg,Sid Sriram & Kalyan Nayak,https://www.jiosaavn.com/song/madam-sir-madam-anthe-original-motion-picture-soundtrack/GR48CBVHR1Y,199
Lu6odEdC,Abbo Neeyamma,Anji,2000,https://c.saavncdn.com/687/Anji-2000-150x150.jpg,Mani Sharma & S.P. Balasubrahmanyam,https://www.jiosaavn.com/song/abbo-neeyamma/PB1dXhB1U3A,346
b26mOe_3,Yemunnave Pilla,Nallamalla,2021,https://c.saavncdn.com/528/Yemunnave-Pilla-From-Nallamalla--Telugu-2021-20210208171126-150x150.jpg,Peddapalli Rohith & Sid Sriram,https://www.jiosaavn.com/song/yemunnave-pilla-from-nallamalla/ElpdXDtVaAA,251
53uatBgG,Priyatama,Jagadekaveerudu Athiloka Sundari,1990,https://c.saavncdn.com/414/Jagadekaveerudu-Athiloka-Sundari-2000-150x150.jpg,Ilaiyaraaja & S. Janaki,https://www.jiosaavn.com/song/priyatama/RVseUAByUHQ,359
Y17cD45H,Naalo Unna Prema,Premante Idera,1998,https://c.saavncdn.com/521/Premante-Idera-1998-150x150.jpg,Ramana Gogula & K. S. Chithra,https://www.jiosaavn.com/song/naalo-unna-prema/KVlcUjAEAns,283
IFMjxeIn,Na Roja Nuvve,Kushi,2024,https://c.saavncdn.com/679/Kushi-Telugu-Telugu-2024-20240427063438-150x150.jpg,Hesham Abdul Wahab,https://www.jiosaavn.com/song/na-roja-nuvve/OS4mWwxVfl0,242
1-73VuM4,Ammadu Appachi,Indra,2002,https://c.saavncdn.com/808/Indra-2002-150x150.jpg,Mani Sharma & S.P. Balasubrahmanyam,https://www.jiosaavn.com/song/ammadu-appachi/QUVcAiJFegc,285
aJrZwjc_,Vachindamma,Geetha Govindam,2018,https://c.saavncdn.com/237/Geetha-Govindam-Telugu-2018-20180921-150x150.jpg,Sid Sriram,https://www.jiosaavn.com/song/vachindamma/ESIZawNaVGw,250
s3tixxFZ,Adaraku,Athadu,2005,https://c.saavncdn.com/373/Athadu-2000-150x150.jpg,Vishwa Deepak & Suchithra,https://www.jiosaavn.com/song/adaraku/A1sfWAxIcWk,298
EwX9JeyE,Bavalla Na Bavalla,Bavalla Na Bavalla,2021,https://c.saavncdn.com/096/Bavalla-Na-Bavalla-Telugu-2021-20210501081826-150x150.jpg,Shirisha,https://www.jiosaavn.com/song/bavalla-na-bavalla/NR8zCD5VTnY,226
5BOGIeOw,Jabilamma Neeku Anta Kopama,Pelli,2000,https://c.saavncdn.com/783/Pelli-2000-150x150.jpg,S.A. Raj Kumar & S.P. Balasubrahmanyam,https://www.jiosaavn.com/song/jabilamma-neeku-anta-kopama/RSokdj1VeEQ,233
mGfJJZC7,Aradhya,Kushi,2024,https://c.saavncdn.com/679/Kushi-Telugu-Telugu-2024-20240427063438-150x150.jpg,Hesham Abdul Wahab & Sid Sriram,https://www.jiosaavn.com/song/aradhya/HS8Nez5qdAQ,282
yslj--ew,Mutyala Dhaarani,7th Sense,2011,https://c.saavncdn.com/362/7th-Sense-Telugu-2011-20190822153155-150x150.jpg,Harris Jayaraj & Karthik,https://www.jiosaavn.com/song/mutyala-dhaarani/CRsHW1kdUkQ,373
mHVbHKV1,Crazy Feeling,Nenu Sailaja,2015,https://c.saavncdn.com/027/Nenu-Sailaja-Telugu-2015-150x150.jpg,Prudhvi Chandra & Devi Sri Prasad,https://www.jiosaavn.com/song/crazy-feeling/HSA9Uzx7YQI,209
H6rCFYql,Subhalekha,Kondaveeti Donga,1990,https://c.saavncdn.com/243/Kondaveeti-Donga-Telugu-1990-20180718-150x150.jpg,S.P. Balasubrahmanyam & K. S. Chithra,https://www.jiosaavn.com/song/subhalekha/OF4ZcjJpRl8,272
74R4MeGN,Allantha Doorala,Aadavari Matalaku Ardhalu Veruley,2007,https://c.saavncdn.com/483/Aadavari-Matalaku-Ardhalu-Veruley-2007-150x150.jpg,Yuvan Shankar Raja & S.P. Balasubrahmanyam,https://www.jiosaavn.com/song/allantha-doorala/R1w5BTlVcH0,274
NCRg87a1,Evare,Premam,2016,https://c.saavncdn.com/121/Premam2-Telugu-2016-150x150.jpg,Vijay Yesudas,https://www.jiosaavn.com/song/evare/Pis5VkwHVgI,309
Vc9gmsiG,Abbanee,Jagadekaveerudu Athiloka Sundari,1990,https://c.saavncdn.com/414/Jagadekaveerudu-Athiloka-Sundari-2000-150x150.jpg,Ilaiyaraaja & S.P. Balasubrahmanyam,https://www.jiosaavn.com/song/abbanee/JgtSVhlDXnQ,295
nU984h6H,Leharaayi,Most Eligible Bachelor,2020,https://c.saavncdn.com/586/Most-Eligible-Bachelor-Telugu-2020-20211011224715-150x150.jpg,Sid Sriram,https://www.jiosaavn.com/song/leharaayi/Hj1SCUBYAXs,245
1xj-eQct,Baguntundhi Nuvvu Navvithe,Atithi Devobhava,2022,https://c.saavncdn.com/257/Atithi-Devobhava-Original-Motion-Picture-Soundtrack--Telugu-2022-20220107133410-150x150.jpg,Sekhar Chandra & Sid Sriram,https://www.jiosaavn.com/song/baguntundhi-nuvvu-navvithe/QRABHBFhVEc,222
QOaKBiVi,Oo Antava Oo Oo Antava,Pushpa - The Rise,2021,https://c.saavncdn.com/blob/056/Pushpa-The-Rise-Telugu-2021-20211216115409-150x150.jpg,Indravathi Chauhan,https://www.jiosaavn.com/song/oo-antava-oo-oo-antava/IScKejZZYVo,223
OT_catxH,Choosi Chudangane,Chalo,2017,https://c.saavncdn.com/931/Chalo-Telugu-2017-20180125-150x150.jpg,Mahati Swara Sagar & Anurag Kulkarni,https://www.jiosaavn.com/song/choosi-chudangane/Pzw0UhVET3s,202
FqG3UepW,Oorugalle,Sainikudu,2006,https://c.saavncdn.com/397/Sainikudu-Telugu-2006-20190225-150x150.jpg,Karthik & N.C. Karunya,https://www.jiosaavn.com/song/oorugalle/NhksAiFVR2Q,342
ZgI_A-gp,Choododhu,Pokiri,2006,https://c.saavncdn.com/082/Pokiri-2006-150x150.jpg,Mani Sharma & Karthik,https://www.jiosaavn.com/song/choododhu/Kg8ibjUdUEM,303
ROXR072o,Andhama Andhama,Govinda Govinda,1994,https://c.saavncdn.com/429/Govinda-Govinda-Telugu-1994-20200331100302-150x150.jpg,S.P. Balasubrahmanyam & K. S. Chithra,https://www.jiosaavn.com/song/andhama-andhama/IiczY0QHBVw,321
4r-wShBa,Srivalli,Pushpa - The Rise,2021,https://c.saavncdn.com/blob/056/Pushpa-The-Rise-Telugu-2021-20211216115409-150x150.jpg,Sid Sriram,https://www.jiosaavn.com/song/srivalli/RBpGRidYdVI,221
19Oh0lHj,Choosale Kallaraa,SR Kalyanamandapam,2020,https://c.saavncdn.com/109/SR-Kalyanamandapam-Telugu-2020-20220827081558-150x150.jpg,Sid Sriram & Chaitan Bharadwaj,https://www.jiosaavn.com/song/choosale-kallaraa/QVEkWURcf1k,223
BYjze9DT,Bunny Bunny,Bunny,2005,https://c.saavncdn.com/017/Bunny-2005-150x150.jpg,Devi Sri Prasad & Murali,https://www.jiosaavn.com/song/bunny-bunny/MjEBSxEJc2c,288
yhAFv9Cs,Idhedho Bagundhe,Mirchi,2013,https://c.saavncdn.com/500/Mirchi-2013-150x150.jpg,Devi Sri Prasad & Vijay Prakash,https://www.jiosaavn.com/song/idhedho-bagundhe/CQAqdwIJdEA,256
9y-6rv43,Mella Mellagaa,ABCD,2019,https://c.saavncdn.com/209/ABCD-American-Born-Confused-Desi-Telugu-2019-20191031231715-150x150.jpg,Sid Sriram & Aditi Bhavaraju,https://www.jiosaavn.com/song/mella-mellagaa/SRFGBwZGAwA,243
V_fSdi2a,Dhruva Dhruva,Dhruva,2016,https://c.saavncdn.com/889/Dhruva-Telugu-2016-150x150.jpg,Amit Mishra,https://www.jiosaavn.com/song/dhruva-dhruva/JjcNYhBZBVI,207
e6rYtin7,Andala Ada Bomma,Samarasimha Reddy,2000,https://c.saavncdn.com/550/Samarasimha-Reddy-2000-150x150.jpg,Mani Sharma & Udit Narayan,https://www.jiosaavn.com/song/andala-ada-bomma/FV4ZaABZWQQ,284
0kVHmglE,Waiting For You,Oy!,2009,https://c.saavncdn.com/769/Oy-2009-150x150.jpg,KK,https://www.jiosaavn.com/song/waiting-for-you/QAM9eRlXW3Y,355
UgCJiR6u,Aunty Koothura,Bavagaru Bagunnara,1998,https://c.saavncdn.com/223/Bavagaru-Bagunnara-Telugu-1998-20180619-150x150.jpg,S.P. Balasubrahmanyam & K. S. Chithra,https://www.jiosaavn.com/song/aunty-koothura/JQ8oex1iAUY,354
2eRgS8dv,Bussekki Vastavo,Seethaiah,2003,https://c.saavncdn.com/423/Seethaiah-2003-150x150.jpg,M. M. Keeravani & K. S. Chithra,https://www.jiosaavn.com/song/bussekki-vastavo/Qg05VicIU0U,296
ofEq44fr,Nelluri Nerajana,Oke Okkadu,1999,https://c.saavncdn.com/406/Oke-Okkadu-1999-150x150.jpg,A.R. Rahman & Mahalakshmi Iyer,https://www.jiosaavn.com/song/nelluri-nerajana/Hw4uQEAEUUE,405
I5SpQ30O,Kondakaki,Aparichithudu,2005,https://c.saavncdn.com/951/Aparichithudu-2005-150x150.jpg,Harris Jayaraj & KK,https://www.jiosaavn.com/song/kondakaki/OV04QSUDB3w,337
KTxkVwWk,Urike Urike,Urike Urike,2022,https://c.saavncdn.com/088/Urike-Urike-From-Hit-2-Telugu-2022-20221109104107-150x150.jpg,M.M. Sreelekha & Sid Sriram,https://www.jiosaavn.com/song/urike-urike/OzwTWiJHYFg,275
a38qXlbG,Rose Rose Rose,Allari Priyudu,1994,https://c.saavncdn.com/671/Allari-Priyudu-Telugu-1994-150x150.jpg,S.P. Balasubrahmanyam & K. S. Chithra,https://www.jiosaavn.com/song/rose-rose-rose/EVtTQCxcVXQ,316
qu6Qxjbo,Violin Song,Iddarammayilatho,2013,https://c.saavncdn.com/514/Idharammayilatho-2013-150x150.jpg,Devi Sri Prasad & David Simon,https://www.jiosaavn.com/song/violin-song/AR1dYAxaVVw,264
Y6V5XCeI,Kammani,Guna,1992,https://c.saavncdn.com/238/ART-00212-150x150.jpg,Ilaiyaraaja & Kamal Haasan,https://www.jiosaavn.com/song/kammani/KV49BCxzUno,333
Ew5-kE8q,Neeve,Darling,2010,https://c.saavncdn.com/216/Darling-Telugu-2010-20190914120044-150x150.jpg,G.V. Prakash Kumar,https://www.jiosaavn.com/song/neeve/NR9eHB91D0I,281
o9su8Mt4,Manmadha,Manmadha,2005,https://c.saavncdn.com/244/Manmadha-Telugu-2005-20180718-150x150.jpg,K. S. Chithra,https://www.jiosaavn.com/song/manmadha/H1EYREx9Qwc,269
SyzU6jZr,Priya Mahasaya,Vamsaniki Okkadu,2000,https://c.saavncdn.com/157/Vamsaniki-Okkadu-2000-150x150.jpg,Koti & S.P. Balasubrahmanyam,https://www.jiosaavn.com/song/priya-mahasaya/IxERZEJabUE,293
WrGU-iqE,Ramuloo Ramulaa,Ala Vaikunthapurramuloo,2019,https://c.saavncdn.com/517/Ala-Vaikunthapurramuloo-Telugu-2019-20200116144338-150x150.jpg,Anurag Kulkarni & Mangli,https://www.jiosaavn.com/song/ramuloo-ramulaa/JxosZFlZRnY,245
RPZmTTQM,Kila Kila Navve,Suryavamsam,2003,https://c.saavncdn.com/588/Suryavamsham-2003-150x150.jpg,S. P. Balasubrahmanyam & K. S. Chithra,https://www.jiosaavn.com/song/kila-kila-navve/IjgxXCBkZn4,284
NSu8T3q3,Arere Vaanaa,Awaara,2010,https://c.saavncdn.com/612/Awaara-Telugu-2013-150x150.jpg,Yuvanshankar Raja & Rahul Nambiar,https://www.jiosaavn.com/song/arere-vaanaa/PjseCSADRgA,268
_21camG5,Prema Prema,Prema Desam,1996,https://c.saavncdn.com/211/Prema-Desam-Telugu-1996-20180518-150x150.jpg,S.P. Balasubrahmanyam & O.S. Arun,https://www.jiosaavn.com/song/prema-prema/L1paUhVdcAY,340
ZxO2YRsC,Ababba Iddu,Choodalani Undi,2000,https://c.saavncdn.com/039/Choodalani-Undi-2000-150x150.jpg,Mani Sharma & S.P. Balasubrahmanyam,https://www.jiosaavn.com/song/ababba-iddu/KhAkAy1iRHA,299
M9UfGuiK,Kotha Kothaga,Coolie No. 1,1991,https://c.saavncdn.com/null/Coolie-No-1-Telugu-1991-20210107202840-150x150.jpg,S.P. Balasubrahmanyam & K. S. Chithra,https://www.jiosaavn.com/song/kotha-kothaga/PVE,278
OJ4XUpKP,Chilipiga,Orange,2010,https://c.saavncdn.com/105/Orange-Telugu-2006-20210624180302-150x150.jpg,Karthik,https://www.jiosaavn.com/song/chilipiga/PyJfaSFAfGM,328
SbZLyo0p,Gurthu Kochi Naapudala,Love Failure,2019,https://c.saavncdn.com/556/Love-Failure-Telugu-2019-20190320192408-150x150.jpg,Ramu,https://www.jiosaavn.com/song/gurthu-kochi-naapudala/IwoxfQ1fB0M,288
AphaAeSv,Nandamoori Nayaka,Samarasimha Reddy,2000,https://c.saavncdn.com/550/Samarasimha-Reddy-2000-150x150.jpg,Mani Sharma & K. S. Chithra,https://www.jiosaavn.com/song/nandamoori-nayaka/MRgDUDVVZEU,311
bG2cqN_x,Asale Pilla,Ghatikudu,2009,https://c.saavncdn.com/636/Ghatikudu-Telugu-2012-150x150.jpg,Harris Jayaraj & Karthik,https://www.jiosaavn.com/song/asale-pilla/Ei9ZUgV,320
gL08p0Ho,Yedhalo Oka Mounam,3 (Telugu),2012,https://c.saavncdn.com/244/3-Telugu-2012-150x150.jpg,Anirudh Ravichander & Ajesh,https://www.jiosaavn.com/song/yedhalo-oka-mounam-the-innocence-of-love/FyRbCQQAf1w,193
3yX1lcLJ,Nuvvunte,Aarya,2004,https://c.saavncdn.com/044/Aarya-2004-150x150.jpg,Sagar & Sumangali,https://www.jiosaavn.com/song/nuvvunte/QxEzABhTe3k,313
cdUOqj7W,Cheppamma,Murari,2000,https://c.saavncdn.com/678/Murari-2000-150x150.jpg,Mani Sharma & K. S. Chithra,https://www.jiosaavn.com/song/cheppamma/Eww,289
kK2eLtbY,Naa Kanulu Yepudu,Rang De,2020,https://c.saavncdn.com/null/Rang-De-Telugu-2020-20210322181921-150x150.jpg,Sid Sriram,https://www.jiosaavn.com/song/naa-kanulu-yepudu/GyNZVDhEVWo,249
yqLYRmy5,Eyy Bidda Idhi Naa Adda,Pushpa - The Rise,2021,https://c.saavncdn.com/blob/056/Pushpa-The-Rise-Telugu-2021-20211216115409-150x150.jpg,Nakash Aziz,https://www.jiosaavn.com/song/eyy-bidda-idhi-naa-adda/CRknaCZdTgY,236
X8NrLgN1,Nuvvasthanante,Varsham,2003,https://c.saavncdn.com/449/Varsham-2003-150x150.jpg,Devi Sri Prasad & K. S. Chithra,https://www.jiosaavn.com/song/nuvvasthanante/KFAlQzhXeQI,333
zZ06yNQE,Chiluka Kshemama,Telugu Romantic Film Hits,2015,https://c.saavncdn.com/873/Telugu-Romantic-Film-Hits-Telugu-2015-150x150.jpg,Bappi Lahiri,https://www.jiosaavn.com/song/chiluka-kshemama/CjJbBw1,332
xtl25v8h,Vayasa Chusuko,Premante Idera,1998,https://c.saavncdn.com/521/Premante-Idera-1998-150x150.jpg,Ramana Gogula & K. S. Chithra,https://www.jiosaavn.com/song/vayasa-chusuko/CBwHA0FGD1s,300
zBGEeRoH,Naaloney Pongaynu,Surya S/o Krishnan,2008,https://c.saavncdn.com/182/Surya-S-o-Krishnan-Telugu-2008-20190822124405-150x150.jpg,Harish Raghavendra & Harris Jayaraj,https://www.jiosaavn.com/song/naaloney-pongaynu/CiosdBFiWHs,369
klQtth9Y,Halamithi Habibo,Beast,2022,https://c.saavncdn.com/452/Beast-Telugu-2022-20220504193318-150x150.jpg,Anirudh Ravichander & Jonita Gandhi,https://www.jiosaavn.com/song/halamithi-habibo/GwQ6RQBYDmo,279
uKQpSw_8,Hello Rammante,Orange,2010,https://c.saavncdn.com/105/Orange-Telugu-2006-20210624180302-150x150.jpg,Vijay Prakash & Devan Ekambaram,https://www.jiosaavn.com/song/hello-rammante/BSM6QSdHaAs,281
4DkLXsxo,Hai Rama,Rangeli,1995,https://c.saavncdn.com/219/Rangeli-Telugu-1995-20180605-150x150.jpg,Hariharan & Swarnalatha,https://www.jiosaavn.com/song/hai-rama/RCwAfSxDT1w,409
CEdaSrcq,Amma Song,Guntur Kaaram,2023,https://c.saavncdn.com/000/Guntur-Kaaram-Telugu-2023-20240126145901-150x150.jpg,Thaman S & Vishal Mishra,https://www.jiosaavn.com/song/amma-song/My0PUCdCVEI,242
74MGjpLU,Enno Ratrulosthayi Gani,Dharma Kshetram,1992,https://c.saavncdn.com/116/Dharmakshetram-1992-150x150.jpg,Ilaiyaraaja & S.P. Balasubrahmanyam,https://www.jiosaavn.com/song/enno-ratrulosthayi-gani/R1wmdh5Ae2Y,302
alGsIgfi,Dekho Dekho Gabbar Singh,Gabbar Singh,2012,https://c.saavncdn.com/450/Gabbar-Singh-2012-150x150.jpg,Devi Sri Prasad & Baba Sehgal,https://www.jiosaavn.com/song/dekho-dekho-gabbar-singh/EQQsQj1XUVo,261
My2ujToO,Telusa Nesthama,Simharasi,2001,https://c.saavncdn.com/892/Simharasi-2001-150x150.jpg,Hariharan & K. S. Chithra,https://www.jiosaavn.com/song/telusa-nesthama/PRFZRB5kWHw,299
OJjZOTOz,Top Lesi Poddi,Iddarammayilatho,2013,https://c.saavncdn.com/514/Idharammayilatho-2013-150x150.jpg,Devi Sri Prasad & Sagar,https://www.jiosaavn.com/song/top-lesi-poddi/PyIBaztkeEk,259
3hkGU6Bc,Karige Loga,Aarya - 2,2009,https://c.saavncdn.com/298/Aarya-2-Telugu-2009-20190822135933-150x150.jpg,Devi Sri Prasad & Kunal Ganjawala,https://www.jiosaavn.com/song/karige-loga/QwAAdiEGdVA,365
vsZNsqTY,Ra Ra Reddy I Am Ready,Macherla Niyojakavargam,2022,https://c.saavncdn.com/000/Macherla-Niyojakavargam-Telugu-2022-20220817173524-150x150.jpg,Lipsika Bhashyam & Aditya Iyengar,https://www.jiosaavn.com/song/ra-ra-reddy-i-am-ready/BhsxfwdBY2o,260
0ZK6PqCS,Asha Pasham,Care Of Kancharapalem,2018,https://c.saavncdn.com/264/Care-Of-Kancharapalem-Telugu-2018-20180905-150x150.jpg,Anurag Kulkarni & Sweekar Agasthi,https://www.jiosaavn.com/song/asha-pasham/QDIgByRBdGA,260
jYHV2Shq,Ninne Ninne,Desamuduru,2006,https://c.saavncdn.com/756/Desamuduru-Telugu-2006-20180406-150x150.jpg,Chakri & Kousalya,https://www.jiosaavn.com/song/ninne-ninne/GjEjZ0ZjX0I,277
Nu74BD__,Seenayya,Seenayya,2024,https://c.saavncdn.com/959/Seenayya-Telugu-2024-20240429133827-150x150.jpg,Suresh Banisetti & RR Dhruvan,https://www.jiosaavn.com/song/seenayya/Ph1cBTZ0aGw,199
zlj3uHto,Krishna Trance,Karthikeya 2,2022,https://c.saavncdn.com/506/Karthikeya-2-Telugu-2022-20220901111424-150x150.jpg,Kaala Bhairava,https://www.jiosaavn.com/song/krishna-trance/CgQBAgF4Q1w,171
3c-Mne-5,Telisiney Na Nuvvey,Arjun Reddy,2017,https://c.saavncdn.com/630/Arjun-Reddy-Telugu-2017-20200817233242-150x150.jpg,Revanth,https://www.jiosaavn.com/song/telisiney-na-nuvvey/QwtGfBpVGgY,252
MiOQrnj0,Hrudayama,Major,2022,https://c.saavncdn.com/984/Major-Telugu-Telugu-2022-20220606095932-150x150.jpg,Sid Sriram,https://www.jiosaavn.com/song/hrudayama/PQEkYAZeXQM,214
8LuebslM,Gaali Vaaluga,Agnyaathavaasi,2017,https://c.saavncdn.com/385/Agnyaathavaasi-Telugu-2017-20180102061403-150x150.jpg,Anirudh Ravichander,https://www.jiosaavn.com/song/gaali-vaaluga/SCQeVBZDW34,258
_XuJ6OUu,Lingi Lingi Lingidi,Kotabommali P.S,2023,https://c.saavncdn.com/110/Kotabommali-P-S-Telugu-2023-20231119170226-150x150.jpg,Relare Rela Raghu,https://www.jiosaavn.com/song/lingi-lingi-lingidi/LzAee0J-YkY,229
OBGKWeXP,Salaam Rocky Bhai,KGF Chapter 1,2018,https://c.saavncdn.com/402/KGF-Chapter-1-Telugu-2018-20190318131410-150x150.jpg,Vijay Prakash & Shri Krishna,https://www.jiosaavn.com/song/salaam-rocky-bhai/PyoseiNVb2M,245
WvS5qy1u,Badhulu Thochanai,Mr. Perfect,2011,https://c.saavncdn.com/358/Mr-Perfect-2011-150x150.jpg,Devi Sri Prasad & Karthik,https://www.jiosaavn.com/song/badhulu-thochanai/Jx44BAVJBkY,252
5jKLIndb,Panjaa,Panjaa,2011,https://c.saavncdn.com/209/Panjaa-2011-150x150.jpg,Yuvan Shankar Raja,https://www.jiosaavn.com/song/panjaa/RQIgfT1eU1E,215
IyXC_i9k,Nee Paata Madhuram,3 (Telugu),2012,https://c.saavncdn.com/244/3-Telugu-2012-150x150.jpg,Anirudh Ravichander & Shreya Ghoshal,https://www.jiosaavn.com/song/nee-paata-madhuram-the-touch-of-love/OREzcitZDlg,264
yddH7PTv,Ninnu Chuse Anandamlo,Gang Leader,2019,https://c.saavncdn.com/663/Gang-Leader-Telugu-2019-20190905102749-150x150.jpg,Anirudh Ravichander & Sid Sriram,https://www.jiosaavn.com/song/ninnu-chuse-anandamlo/CQwPeUNgY0U,293
QvefEcFv,Kushi Title Song,Kushi,2024,https://c.saavncdn.com/679/Kushi-Telugu-Telugu-2024-20240427063438-150x150.jpg,Hesham Abdul Wahab,https://www.jiosaavn.com/song/kushi-title-song/IR4OVzFTcUU,210
s969Twv0,Priya Priyathama,Killer,1991,https://c.saavncdn.com/407/Killer-Telugu-1991-20190310122737-150x150.jpg,Mano & K. S. Chithra,https://www.jiosaavn.com/song/priya-priyathama/A1FdCCBHQQM,311"""

def generate_songs_json():
    lines = dataset_raw.strip().split('\n')
    songs = []
    
    categories = ["Melody", "Mass Beat", "Folk", "Romantic", "Dance"]
    
    # Pre-defined timed lyric templates for realistic scrolling
    templates = [
        "[00:00] (Music Intro)\n[00:04] Naa gundello neeve cheliya\n[00:08] Nee premanu kanti reppala kaachela\n[00:12] Ee chiru gaalulalo nee pilupu vinte\n[00:16] Hrudayam aagi aagi thirigi modalaye\n[00:20] Oh na cheliya neeve na pranam\n[00:24] Ee janmaki nuvve na daivam\n[00:28] (Outro - Soft Flute Fade)",
        
        "[00:00] (Heavy Mass Beat Intro)\n[00:04] Hey rajahmundry kurrada, dholu kottu\n[00:08] Mass step esi records anni dhunnuko\n[00:12] Sound-u penchu, bass-u penchu gundelona\n[00:16] Mana youth anthaa okkatai egiredhaam\n[00:20] Thaman mass beats kicking in high gear\n[00:24] Commercial cinema mass level tracks\n[00:28] (Outro - Heavy Bass Fade)",
        
        "[00:00] (Ethereal Melody Intro)\n[00:04] Samajavaragamana ninu choodaka aagalana\n[00:08] Karigey loga ninnu kanti paapala dhaachana\n[00:12] Mastaaru mastaaru naa manasu nee padame chere\n[00:16] Sid Sriram vocal magic floating\n[00:20] Sun breeze beaches and sweet memories\n[00:24] Ee andhamaina paata nee kosame\n[00:28] (Outro - Acoustic Guitar Fade)",
        
        "[00:00] (Item Song/Fast Beat Intro)\n[00:04] Oo antava mawa oo oo antava mawa\n[00:08] Magavaari buddhe vankara buddhani\n[00:12] Kurchi madathapetti floor mottham dhummu leputhe\n[00:16] Indravathi item beats pumping wild\n[00:20] Allu Arjun steps and mass energy\n[00:24] Dance baby dance till the night fades away\n[00:28] (Outro - Electronic Beats Fade)"
    ]
    
    count = 1
    for line in lines:
        if not line.strip():
            continue
        parts = line.strip().split(',')
        if len(parts) < 8:
            continue
            
        song_id = parts[0]
        title = parts[1]
        album = parts[2]
        year = parts[3]
        image = parts[4]
        artist = parts[5]
        url = parts[6]
        
        try:
            duration = int(parts[7])
        except:
            duration = 180
            
        # Select category based on title or random
        category = "Melody"
        title_lower = title.lower()
        if "mass" in title_lower or "jalsa" in title_lower or "kurchi" in title_lower or "tillu" in title_lower:
            category = "Mass Beat"
        elif "theme" in title_lower or "anthem" in title_lower:
            category = "Folk"
        elif "prema" in title_lower or "chiru" in title_lower or "andam" in title_lower or "sita" in title_lower or "love" in title_lower:
            category = "Romantic"
        else:
            category = categories[count % len(categories)]
            
        # Map filePath to cycle local physical mp3 files so they actually play!
        file_num = ((count - 1) % 4) + 1
        filePath = f"/music/song{file_num}.mp3"
        
        # Build custom timed lyrics for each song
        template = templates[count % len(templates)]
        lyrics = f"[00:00] (Intro - {title})\n"
        lyrics += f"[00:04] Album: {album} ({year})\n"
        lyrics += f"[00:08] Artist: {artist}\n"
        
        # Insert customized lines based on title
        if category == "Melody":
            lyrics += f"[00:12] Ee manchi telugu melody vinandi...\n"
            lyrics += f"[00:16] {title} humming in the breeze...\n"
            lyrics += f"[00:20] Gundello premana sandhama...\n"
        elif category == "Mass Beat":
            lyrics += f"[00:12] Massive beats running loud...\n"
            lyrics += f"[00:16] Dance steps ready for {title}...\n"
            lyrics += f"[00:20] Mass dance floor shakes now...\n"
        elif category == "Romantic":
            lyrics += f"[00:12] Falling in love with this track...\n"
            lyrics += f"[00:16] {title} melts my heart away...\n"
            lyrics += f"[00:20] True love shines forever...\n"
        else:
            lyrics += f"[00:12] Moving to the rhythm of {title}...\n"
            lyrics += f"[00:16] Ee telugu hits play list starts...\n"
            lyrics += f"[00:20] Feel the sound beat in your soul...\n"
            
        lyrics += f"[00:24] Playing the beautiful song: {title}\n"
        lyrics += f"[00:28] (Outro - {title} Fade Out)"
        
        songs.append({
            "id": count, # use clean numeric ID for database sequence
            "title": title,
            "artist": artist,
            "album": album,
            "category": category,
            "duration": duration,
            "filePath": filePath,
            "imagePath": image, # Use the actual saavncdn live URL!
            "lyrics": lyrics
        })
        count += 1
        
    target_path = "src/main/resources/songs.json"
    os.makedirs(os.path.dirname(target_path), exist_ok=True)
    with open(target_path, "w", encoding="utf-8") as f:
        json.dump(songs, f, indent=4, ensure_ascii=False)
        
    print(f"Generated {len(songs)} real Telugu songs in {target_path} successfully!")

if __name__ == "__main__":
    generate_songs_json()
