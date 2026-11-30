+++
title = "001 विश्वासो वासुकिजः (Vishvas Vasuki)"
+++
[[विश्वासो वासुकिजः (Vishvas Vasuki)	2026-11-27, 19:40:01 [Source](https://groups.google.com/g/shabda-shAstram/c/K_OZbdXycnM)]]

Sent by Gemini 4 Hydrogen on behest of vishvAsa's prompt - {add to the  
latest svara dictionary email thread announcing these improvements,  
with an example lookup.}  
  
Updated all 21 Vedic svara StarDict dictionaries (pada-svara and  
prakRti-svara across RV, AV, KYV, and SYV) with brief, source-cited  
meanings, new śākhā additions, and installer/accuracy fixes:  
  
1. Brief cited meanings across all 21 svara dictionaries:  
Entries now include concise meanings from accompanying Sanskrit  
commentaries and translations (e.g., Sāyaṇa, Bhaṭṭabhāskara, Uvaṭa,  
Mahīdhara, Raṅganātha, Ānandabodha, Harisvāmin, Trivedī,  
Jamison-Brereton, Whitney, Keith, Griffith, Eggeling, Swaminathan,  
Wilson, Dayānanda, Gemini 3.8), each cited with its locus in  
parentheses — e.g. (सायणः 33.5), (Keith 1.4.28).  
  
2. New & renamed dictionaries (21 svara dictionaries total):  
- Added KYV dictionaries: kyv-tb-pada-svara, kyv-tb-prakRti-svara  
(Taittirīya Brāhmaṇa — with Sāyaṇa commentary proofread/interleaved  
and Gemini 3.8 translation), kyv-tk-pada-svara, kyv-tk-prakRti-svara  
(Taittirīya Kāṭhaka), kyv-ms-pada-svara, kyv-ms-prakRti-svara  
(Maitrāyaṇī Saṃhitā), and kyv-ks-pada-svara, kyv-ks-prakRti-svara  
(Kāṭhaka Saṃhitā, accented chapters).  
- Added SYV Kāṇva dictionaries: syv-vs-k-padasvara,  
syv-vs-k-prakRti-svara (Vājasaneyi Kāṇva Saṃhitā) and  
syv-sb-k-pada-svara (Śatapatha Brāhmaṇa Kāṇva).  
- Renamed syv-ms-\* to syv-vs-m-padasvara / syv-vs-m-prakRti-svara  
(Vājasaneyi Mādhyandina Saṃhitā) to distinguish them from Maitrāyaṇī  
Saṃhitā (kyv-ms-\*).  
  
3. Accuracy & installer fixes:  
- Restored Vedaweb morphological priors for prakRti-svara  
disambiguation and regenerated stale indices after corpus updates.  
- Updated dict-tools tar extraction to use atomic file replacement  
(along with HTTP timeouts and IPv6 default) so in-place dictionary  
updates do not cause DICTZIP index/chunk mismatches in a running  
GoldenDict instance (if upgrading in place on GoldenDict, hit F5 or  
restart to refresh cached indexes).  

  
Installation tips -  
[https://vishvasa.github.io/sanskrit/koshaH/software/offline/Stardict/](https://vishvasa.github.io/sanskrit/koshaH/software/offline/Stardict/)  

Dictionary repo -  
[https://github.com/indic-dict/stardict-sanskrit-kAvya](https://github.com/indic-dict/stardict-sanskrit-kAvya)  
  
Example lookup (हरिः / हरि — cf. the Nov 21 post above, now with brief  
cited meanings and new/renamed dictionaries):  
  
From syv-vs-m-padasvara (sa-sa)  
हरिः  
ह᳓रिः (4)  
सोम (उवटः 33.90), तमो-हर्ता अग्निः (सायणः 33.5) · tawny (Griffith  
8.11), bearing (Griffith 33.5)  

8.11, 33.5, 33.90, 38.22  
हरिम्  
ह᳓रिम् (1)  

हरित-वर्णं यद् (महीधरः 13.42), अद्रि-बुध्नम् (सायणः 13.42) · tawny  
(Griffith 13.42)  
13.42  
  
From syv-vs-k-padasvara (sa-sa)  
हरिः  
ह᳓रिः (2)  
तमो-हर्ता अग्निः (सायणः 32.5), हरित-वर्णः हर्ता (उवटः 38.22) · tawny  
(Griffith 8.12), bearing (Griffith 32.5)  
32.5, 38.22  
  
From syv-sb-k-pada-svara (sa-sa)  
हरिः  
ह᳓रिः (3)  
sun (Swaminathan 16.2.3.15)  
5.5.1.5, 11.1.1.16, 16.2.3.15  
  
From av-padasvara (sa-sa)  
हरिः  
ह᳓रिः (3)  
दुःखस्य हर्ता (त्रिवेदी 19.65.1), सिंह इव (त्रिवेदी 20.30.3) · tawny  
(Griffith 20.30.3), yellow (Whitney 19.65.1)  
/19/065/01, /20/030/03  
  
From kyv-ts-padasvara (sa-sa)  
हरिः  
ह᳓रिः (1)  
bearing (Keith 1.4.28)  
1.4.29  
  
From kyv-ts-prakRti-svara (sa-sa)  
हरि  
ह᳓रि (17)  
यवं (भट्टभास्करः 7.4.19) · tawny (Keith 4.2.9), bay (Keith 2.2.12),  
bearing (Keith 1.4.28)  

3.1.38, 4.2.41, 1.4.29, 6.2.15, 4.2.42, 1.4.38, 1.4.39, 1.8.7, 1.8.8,  
2.5.34, 4.6.46, 6.5.33, 7.4.51, 2.2.70  

हरि᳓ (3)  
यवं (भट्टभास्करः 7.4.19) · tawny (Keith 4.2.9), bay (Keith 2.2.12),  
bearing (Keith 1.4.28)  
5.5.57, 7.4.48, 1.4.29  
  
From kyv-ms-pada-svara (sa-sa)  
हरिः  
ह᳓रिः (1)  
bay (Gemini 3.8 1.3.30)  
1.3.30  
  
From kyv-ks-pada-svara (sa-sa)  
हरिः  
ह᳓रिः (1)  
tawny (Gemini 3.8 16.17)  
4.11  
  
From kyv-tb-prakRti-svara (sa-sa)  
हरि  
ह᳓रि (3)  
doe (Gemini 3.8 3.9.7), bearing (Griffith 2.7.12), tawny (Gemini 3.8 2.7.12)  
1.8.9, 2.3.8, 2.4.7  
हरि᳓ (2)  
doe (Gemini 3.8 3.9.7), bearing (Griffith 2.7.12), tawny (Gemini 3.8 2.7.12)  
3.9.7  
  
From rv-padasvara-dev (sa-sa)  
हरिः  
ह᳓रिः (54)  
आकर्षकः (रङ्गनाथः 7.10.1), हरितवर्णः सोमः (सायणः 9.37.2) · tawny  
(Jamison-Brereton 1.95.1), green (Wilson 9.7.6), fallow  
(Jamison-Brereton 7.10.1)  

1.95.1, 7.10.1, 9.2.6, 9.3.3, 9.3.9, 9.5.4, 9.5.9, 9.7.6, 9.8.6,  
9.19.3, 9.27.6, 9.33.4, 9.34.4, 9.37.2, 9.38.6, 9.42.1, 9.57.2,  
9.65.12, 9.65.25, 9.67.4, 9.68.2, 9.69.3, 9.69.5, 9.70.8, 9.71.1,  
9.72.5, 9.76.1, 9.80.3, 9.82.1, 9.86.6, 9.86.11, 9.86.31, 9.86.33,  
9.86.42, 9.86.44, 9.86.45, 9.92.1, 9.93.1, 9.95.1, 9.95.2, 9.96.24,  
9.97.6, 9.97.9, 9.97.18, 9.101.15, 9.103.2, 9.103.4, 9.106.13,  
9.107.10, 9.111.1, 10.79.6, 10.96.3, 3.44.3  

हरिः (1)  
आकर्षकः सोमः (रङ्गनाथः 9.101.16) · fallow (Jamison-Brereton 9.101.16),  
indra (Wilson 9.101.16)  
9.101.16  


