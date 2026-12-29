# Duplicate people to fix

Generated from `.github/scripts/check_duplicate_people.py` duplicate identity rule: within a state, two person files are duplicates when normalized `given_name` and `family_name` match.

- States with duplicates: `7`
- Duplicate name groups: `9`
- Files involved: `18`

Resolution convention: when a duplicate group is fixed, move the whole group under a `## Resolved` section at the bottom with the resolving PR number. This keeps unresolved groups easy to scan while preserving cleanup history for coordination.

## co

- `michael` `johnston`
  - `data/co/municipalities/Mike-Johnston-3b5c8213-a8a7-474b-903f-f5d67e75c4bc.yml`
  - `data/co/retired/Michael-Johnston-e34bdf69-f45e-4fcd-8ece-f3e942b7b40b.yml`

## fl

- `mike` `beltran`
  - `data/fl/retired/Mike-Beltran-4f45bda8-a133-43a3-aa11-6c80833a7521.yml`
  - `data/fl/retired/Mike-Beltran-5cd475cc-449f-481e-9e65-97f3a2352556.yml`
- `randy` `fine`
  - `data/fl/retired/Randy-Fine-24414448-9244-4c72-bf3f-1930103b746d.yml`
  - `data/fl/retired/Randy-Fine-4f34e436-9669-41ba-8469-eff589b84943.yml`

## me

- `troy` `jackson`
  - `data/me/retired/Troy-D-Jackson-78ccbb5e-2908-43c7-b609-5ed18f8ff685.yml`
  - `data/me/retired/Troy-Dale-Jackson-af7f267b-60b4-4e6f-8e33-7ad4e70e0979.yml`

## mi

- `andy` `schor`
  - `data/mi/retired/Andy-Schor-2d8a99e3-3864-48eb-8352-5d3a64184b8d.yml`
  - `data/mi/retired/Andy-Schor-537630fb-30fc-4bc1-93be-97e465625184.yml`
- `sheldon` `neeley`
  - `data/mi/retired/Sheldon-Neeley-98ce9311-8f46-4572-9866-80a7eceeb746.yml`
  - `data/mi/retired/Sheldon-Neeley-ce87d244-de67-4e85-8358-5a791543743a.yml`

## ny

- `sean` `ryan`
  - `data/ny/retired/Sean-M-Ryan-6913e7e0-3ad5-4593-a2b0-dc31e974cdf6.yml`
  - `data/ny/retired/Sean-Ryan-3bcad7b1-387d-42bf-8233-ce88bd671b50.yml`

## sd

- `dan` `ahlers`
  - `data/sd/retired/Dan-Ahlers-62f2fade-5ca5-461b-ad1f-e08d01af65d0.yml`
  - `data/sd/retired/Dan-P-Ahlers-ddba83be-9a8b-4d24-a1db-62c7301d1c71.yml`

## tx

- `ron` `nirenberg`
  - `data/tx/municipalities/Ron-Nirenberg--1dedd1e4-bd05-4fde-b688-2145b7070bee.yml`
  - `data/tx/retired/Ron-Nirenberg-4ba1ad17-03f6-4b23-86b0-d270700b077b.yml`

## Kept apart

- `al` `jack` `williams`: Two members of the House at the same time: Jack D. Williams of Vestavia Hills and Jack W. Williams of Wilmer https://www.alreporter.com/2018/04/05/feds-may-be-least-of-bad-jacks-worries; Jack W. Williams: House 102 2014-2018, then Senate 34 https://en.wikipedia.org/wiki/Jack_W._Williams_(politician)
- `il` `thaddeus` `jones`: The same person holds both offices: state representative for District 29 and, since 2021-05-01, mayor of Calumet City: https://capitolnewsillinois.com/news/state-lawmaker-faces-renewed-challenges-over-calumet-city-mayoral-election/
- `in` `earl` `harris`: Father and son. Earl L. Harris (born 1941-11-08) held House district 2 until he died on 2015-03-23: https://en.wikipedia.org/wiki/Earl_Harris_(politician); Earl L. Harris Jr. is his son and took the seat on 2016-11-09, after his mother Donna Harris held it from 2015-04-18: https://en.wikipedia.org/wiki/Earl_Harris_Jr. and https://en.wikipedia.org/wiki/Donna_Harris_(politician)
- `ks` `mike` `thompson`: The report on the House member's 2025 resignation says "not the state senator from Shawnee". https://sunflowerstatejournal.com/lawmaker-announces-resignation-from-house/; The 2023 directory lists both at once: Senate District 10 (spouse LeAnne) and House District 33 (spouse Deborah). https://www.sos.ks.gov/publications/legislative-directory/2023-Online-Legislative-Directory.pdf
- `ks` `ron` `ryckman`: Father and son. The senator, born 1948, was the House member for District 115; his son, born 1971, was Speaker and held District 78. https://en.wikipedia.org/wiki/Ron_Ryckman_Sr. and https://en.wikipedia.org/wiki/Ron_Ryckman_Jr.; The 2015 directory lists Ron Ryckman Jr. (78) and Ronald W. Ryckman Sr. (115) at the same time. https://www.sos.ks.gov/elections/15elec/2015_Legislative_Directory.pdf
- `la` `mike` `johnson`: The House membership list has Mike Johnson, District 8 (Feb. 3, 2015 to Jan. 3, 2017), who resigned on election to the U.S. Congress, and Michael T. "Mike" Johnson of Rapides Parish, District 27 (from March 7, 2019), a member while the first was in Congress: https://www.legis.la.gov/legisdocs/members/h1812-2028.pdf ; Wikipedia keeps them apart too: https://en.wikipedia.org/wiki/Michael_T._Johnson
- `la` `troy` `hebert`: Troy Michael Hebert, House District 49 (1996-2008) and Senate District 22 (2008-2010), of Jeanerette, is not Troy Jude Hebert, House District 31 since 2024: https://en.wikipedia.org/wiki/Troy_Hebert (its hatnote says so) ; the House membership list has them in different districts and parties: https://www.legis.la.gov/legisdocs/members/h1812-2028.pdf
- `ma` `john` `keenan`: Two people in the same General Court: John D. Keenan of Salem (House, 7th Essex, code JDK1, born 1965-04-04, later president of Salem State University) https://en.wikipedia.org/wiki/John_D._Keenan; John F. Keenan of Quincy (Senate, Norfolk and Plymouth since 2011, code JFK0, born 1964) https://en.wikipedia.org/wiki/John_F._Keenan_(politician)
- `me` `david` `burns`: Maine Law Library's legislator database has two people: David C. Burns of Whiting (House 32 in the 124th-125th, Senate 29 in the 126th, Senate 6 in the 127th) and David R. Burns of Alfred (House 138 in the 125th, resigned 1/31/2012). Both sat in the 125th House. https://history.mainelegislature.org/Presto/content/Detail.aspx?ctID=ODgyNDUwY2YtMzg1Ny00OWNhLWJhOTItYzE5YTYxNzIwZjdh&rID=MTYyNA== and https://history.mainelegislature.org/Presto/content/Detail.aspx?ctID=ODgyNDUwY2YtMzg1Ny00OWNhLWJhOTItYzE5YTYxNzIwZjdh&rID=MTYyNQ==
- `mn` `paul` `anderson`: Paul H. Anderson, born 6/15/1951, of Starbuck, House since 2009 https://www.lrl.mn.gov/legdb/fulldetail?ID=15301; Paul T. Anderson, born 9/18/1973, of Plymouth, Senate 44, 2017-2020 https://www.lrl.mn.gov/legdb/fulldetail?ID=15477
- `mo` `tommie` `pierson`: Father and son. Tommie Pierson Jr. is the son of Tommie Pierson Sr. and followed him in district 66: https://en.wikipedia.org/wiki/Tommie_Pierson_Jr.; House archive has separate member ids: Sr. 497 (https://archive.house.mo.gov/MemberDetails.aspx?year=2015&code=R&district=066), Jr. 1922 (https://archive.house.mo.gov/MemberDetails.aspx?year=2017&code=R&district=066)
- `sc` `luke` `rankin`: Two people. Senator Luke A. Rankin, attorney, born April 9, 1962 in Horry County, son of O. A. and Dorothy Rankin: https://www.scstatehouse.gov/member.php?code=1511363455; Representative Luke S. (Samuel) Rankin, born Aug. 16, 1997 in Greenville, son of Gregory Rankin and Kari Joy, Laurens County: https://www.scstatehouse.gov/member.php?code=1510227092
- `tx` `eddie` `lucio`: Father and son. The Legislative Reference Library lists Eduardo A. "Eddie" Lucio, Jr. (Senate 27, 1991-2023) https://lrl.texas.gov/legeLeaders/members/memberDisplay.cfm?memberID=49 and Eduardo "Eddie" Lucio III (House 38, 2007-2022) https://lrl.texas.gov/legeLeaders/members/memberDisplay.cfm?memberID=5628 separately, with overlapping terms.; Lucio III's biography names Eddie Lucio Jr. as his father. https://en.wikipedia.org/wiki/Eddie_Lucio_III

## Resolved

### PR #4177

- `ar` `bryan` `king`: consolidated retired (a89e0832) into legislature (ac9a90a0), deleted retired file
- `ar` `clarke` `tucker`: consolidated retired (27859771) into legislature (cdb599f1), deleted retired file
- `me` `pinny` `beebe-center`: consolidated retired (283a0d7c) into legislature (db11e611), deleted retired file
- `pr` `josé` `pérez cordero`: consolidated retired (49054128) into legislature (65f91ca5), deleted retired file

### PR #4001

- `ct` `aundré` `bumgardner`: consolidated retired (1af3c171) into legislature (32ad6577), deleted retired file
- `ne` `danielle` `conrad`: consolidated retired (950eb956) into legislature (bf280e36), deleted retired file
- `nh` `katherine` `prudhomme-o'brien`: consolidated retired (92c01f02) into legislature (a0a8c9d8), deleted retired file
- `oh` `kyle` `koehler`: consolidated retired (9578948b) into legislature (f2e79c7c), deleted retired file
- `ca` `chris` `rogers`: same person (Santa Rosa mayor 2020-2022 -> CA Assembly District 2 since 2024); mayor role/office/sources already consolidated into legislature file; corrected given_name back to `Chris` (was mistakenly set to `Christopher`)

### auto-merge-2026-08-27

- `az` `catherine` `miranda`: consolidated retired (cab32a4c) into legislature (6241112b), deleted retired file
- `az` `david` `gowan`: consolidated retired (96ec9994) into legislature (51520de4), deleted retired file
- `az` `justin` `olson`: consolidated retired (7eb206d9) into legislature (448cb969), deleted retired file
- `az` `rosanna` `gabaldón`: consolidated both retired records (4a1331fe, 6910a81f) into legislature (6de57177), deleted retired files
- `az` `shawnna` `bolick`: consolidated retired (33c76d31) into legislature (355be281), deleted retired file
- `az` `t.j.` `shope`: consolidated both retired records (ac99bf33, dbab135f) into legislature (bde26535), deleted retired files

### PR #4037

- `az` `anthony` `kern`: consolidated 2 retired dupes into `82385dc6`
- `az` `jerry` `weiers`: consolidated 2 retired dupes into `5d724fe6`
- `az` `john` `giles`: consolidated retired dupe into `5c1097a1`
- `az` `katie` `hobbs`: consolidated 2 retired dupes into executive `6e522a2a`
- `az` `kevin` `hartke`: consolidated retired dupe into municipalities `2f98bb5d`
- `az` `lela` `alston`: consolidated retired dupe into legislature `030638cb`
- `az` `martin` `quezada`: consolidated retired dupe into `705bec87`
- `az` `regina` `cobb`: consolidated retired dupe into `55cdd789`
- `az` `reginald` `bolding`: consolidated retired dupe into `97d71f2f`
- `az` `sarah` `liguori`: consolidated retired dupe into legislature `99f91f84`

### PR #4045

- `al` `john` `merrill`: consolidated executive (6a69be8a) into retired (5c06e1c9), deleted executive file
- `ca` `shirley` `weber`: consolidated retired (71cfb6c2) into executive (c8e67d27), deleted retired file
- `ct` `stephanie` `thomas`: consolidated retired (ea5497d0) into executive (e54205b6), deleted retired file
- `ga` `brad` `raffensperger`: consolidated retired (1e5d1b04) into executive (02e75ac0), deleted retired file

### PR #4089

- `tn` `joe` `pitts`: same person (TN House District 67 2007-2018 -> Clarksville mayor since 2019); consolidated retired mayor record (273de6b0) into the legislature record (5ad978f9), moved to municipalities, deleted the mayor file

### PR #4176

- `nh` `fred` `doucette`: consolidated retired (b544733a) into retired (db4ec0a8), deleted the other retired file
- `nh` `susan` `delemus`: consolidated both retired records (0d0e2536, 0e3a4612) into legislature `Sue-DeLemus` (62edd52b), deleted retired files
- `nh` `victoria` `sullivan`: consolidated retired `Victoria-L-Sullivan` (0b69a6f5) into legislature (dbf39ca6), deleted retired file (not flagged: given names differed)

### PR #4454

- `wv` `steve` `williams`: same person (Huntington mayor until 2024 -> WV House District 24 since 2026-12-01, https://en.wikipedia.org/wiki/Stephen_T._Williams); consolidated the new legislature record (ddce4490) into the mayor record (0487814b), moved to legislature

### PR #4466

Returning NH members added as new people; consolidated into their existing retired records, moved to legislature:

- `nh` `brian` `chirichiello`: 2f908e80 into c5e0ac90 (https://ballotpedia.org/Brian_Chirichiello)
- `nh` `timothy` `egan`: 2a5e4fc7 into 09523f28 (https://ballotpedia.org/Timothy_Egan)

### PR #4467

- `me` `mike` `perkins`: consolidated the new legislature record (6eec16eb) into retired `Michael-D-Perkins` (03f4ca7f), moved to legislature (not flagged: given names differed)
- `me` `doug` `thomas`: consolidated the new legislature record (63bad23d) into retired `Douglas-A-Thomas` (4467a002), moved to legislature (not flagged: given names differed)
- `nv` `c.h.` `miller`: consolidated the new legislature record (53cb6c67) into retired `Cameron-CH-Miller` (d268d408), moved to legislature (not flagged: given names differed)

### PR #4469

- `fl` `daphne` `campbell`: consolidated retired (4197ba56) into legislature (d344349d), deleted retired file (https://en.wikipedia.org/wiki/Daphne_Campbell)

### Follow-up to #4467

Redistricting and chamber changes had left one record per seat; merged into the record with the latest service, older seats kept as past terms:

- `fl` `jason` `brodeur`: cd669d62, c82b28f1 into b1525f57
- `fl` `tina` `polsky`: f0abfae1 into 8c728fd0
- `fl` `bobby` `powell`: efe6dfff into 1f25e279
- `fl` `jason` `pizzo`: 882dc3ef into 42278250
- `fl` `michele` `rayner`: fa91b661 into 9b6f17f5
- `fl` `ana maria` `rodriguez`: c4c4b831 into afd55a58
- `fl` `geraldine` `thompson`: a26db915, 996f4f51 into 86161c8c
- `fl` `kelly` `skidmore`: 232b7507 into 8eff1a19
- `fl` `tracie` `davis`: f98f9fd7 into 03362949
- `fl` `jay` `trumbull`: 423a0d95 into 29c38853
- `fl` `thad` `altman`: 8ae6fdaf into 24c94be4
- `fl` `kristen` `arrington`: 1fbfb34c into e4a84025
- `fl` `jennifer` `bradley`: 4fa3d065 into 68e0a17f
- `fl` `melony` `bell`: 7ff2475d into 90758296
- `fl` `tom` `leek`: 7d2d4694 into 04066eef
- `me` `gregory` `swallow`: 24e3b62c into 90989c27
- `me` `nathan` `wadsworth`: b1501164 into bed16528
- `me` `robert` `foley`: f505499c into 8292a538
- `me` `anne-marie` `mastraccio`: d432631f into 56960ccd
- `me` `susan` `bernard`: a88e5460 into 2c0651f3

### HI executive update, December 2026

- `hi` `derek` `kawakami`: consolidated the municipalities record (ff3fcb8b) into the retired House record (4cb3ef3c), moved to executive (not flagged: given names differed)
- `hi` `josh` `green`: consolidated the retired Senate record (342ddd0b) into executive (c7e5e0d4), deleted retired file
- `va` `ralph` `northam`: consolidated the retired Senate record (8214605b) into the retired governor record (dd95825c)
- `wa` `steve` `hobbs`: consolidated the retired Senate record (14816361) into executive (4a203502), deleted retired file

### AK merge, December 2026

- `ak` `kevin` `meyer`: ef900e86 into d3a387fa (One biography covers the House, the Senate and lieutenant governor: https://en.wikipedia.org/wiki/Kevin_Meyer_(politician))

### AR merge, December 2026

- `ar` `ashley` `hudson`: 1099474b into 0e0e799b (The official member page uses the same photo number (597) for this person in the old and new districts: https://www.arkleg.state.ar.us/Legislators/Detail?member=Hudson&ddBienniumSession=2021%2F2021R and https://www.arkleg.state.ar.us/Legislators/Detail?member=Hudson&ddBienniumSession=2023%2F2023R; The kept file's image (566) is Andrew Collins's photo; her official page shows 597. House page: 93rd, 94th and 95th General Assemblies: https://www.arkansashouse.org/district/75)
- `ar` `brian` `evans`: 844b8ab2 into a1614a7c (The official member page uses the same photo number (568) for this person in the old and new districts: https://www.arkleg.state.ar.us/Legislators/Detail?member=Evans&ddBienniumSession=2021%2F2021R and https://www.arkleg.state.ar.us/Legislators/Detail?member=Evans&ddBienniumSession=2023%2F2023R)
- `ar` `carol` `dalby`: 495926c5 into 247b430e (The official member page uses the same photo number (525) for this person in the old and new districts: https://www.arkleg.state.ar.us/Legislators/Detail?member=Dalby&ddBienniumSession=2021%2F2021R and https://www.arkleg.state.ar.us/Legislators/Detail?member=Dalby&ddBienniumSession=2023%2F2023R)
- `ar` `clint` `penzo`: 73f7d9f8 into 6c773215 (Senate biography: elected to the Senate in 2022, served in the Arkansas House from 2017 through 2022: https://www.arkleg.state.ar.us/Home/FTPDocument?path=%2FAssembly%2F2027%2FMember%20Profiles%2FSenator+Penzo+-+Senator+Bio.pdf)
- `ar` `danny` `watson`: 4e317d99 into 6dbac93f (The official member page uses the same photo number (536) for this person in the old and new districts: https://www.arkleg.state.ar.us/Legislators/Detail?member=Watson&ddBienniumSession=2021%2F2021R and https://www.arkleg.state.ar.us/Legislators/Detail?member=Watson&ddBienniumSession=2023%2F2023R)
- `ar` `dave` `wallace`: 01055e2b into f009d442 (The official member page uses the same photo number (518) for this person in the old and new districts: https://www.arkleg.state.ar.us/Legislators/Detail?member=D.+Wallace&ddBienniumSession=2021%2F2021R and https://www.arkleg.state.ar.us/Legislators/Detail?member=D.+Wallace&ddBienniumSession=2023%2F2023R; The official page lists both offices: House 2015, Senate 2017, 2019, 2021, 2023, 2025: https://www.arkleg.state.ar.us/Legislators/Detail?member=D.+Wallace&ddBienniumSession=2025%2F2025R)
- `ar` `gary` `stubblefield`: 616dd7e2 into b4087806 (The official member page uses the same photo number (406) for this person in the old and new districts: https://www.arkleg.state.ar.us/Legislators/Detail?member=G.+Stubblefield&ddBienniumSession=2021%2F2021R and https://www.arkleg.state.ar.us/Legislators/Detail?member=G.+Stubblefield&ddBienniumSession=2023%2F2023R)
- `ar` `george b.` `mcgill`: b9437b92 into 3e9324f3 (Mayor since January 2019 after three terms in the Arkansas House: https://talkbusiness.net/2026/03/fort-smith-mayor-mcgill-will-not-seek-a-third-term-notes-challenges-opportunities/)
- `ar` `grant` `hodges`: 62260ac2 into fffc4c69 (One biography covers both seats, District 96 (2015-2020) and District 14 (2023-2025): https://en.wikipedia.org/wiki/Grant_Hodges)
- `ar` `greg` `hines`: 913ca0fb into 4a61afcc (The city lists one Mayor Greg Hines since January 1, 2011, now through December 31, 2028: https://www.rogersar.gov/738/Mayors-Office)
- `ar` `jay` `richardson`: 2e8688ce into 65961429 (The official member page uses the same photo number (562) for this person in the old and new districts: https://www.arkleg.state.ar.us/Legislators/Detail?member=Richardson&ddBienniumSession=2021%2F2021R and https://www.arkleg.state.ar.us/Legislators/Detail?member=J.+Richardson&ddBienniumSession=2023%2F2023R)
- `ar` `jimmy` `hickey`: 58934086 into c083823a (The official member page uses the same photo number (409) for this person in the old and new districts: https://www.arkleg.state.ar.us/Legislators/Detail?member=Hickey&ddBienniumSession=2021%2F2021R and https://www.arkleg.state.ar.us/Legislators/Detail?member=Hickey&ddBienniumSession=2023%2F2023R)
- `ar` `jon` `eubanks`: d6eb5613 into 3220c1b9 (The official member page uses the same photo number (357) for this person in the old and new districts: https://www.arkleg.state.ar.us/Legislators/Detail?member=Eubanks&ddBienniumSession=2021%2F2021R and https://www.arkleg.state.ar.us/Legislators/Detail?member=Eubanks&ddBienniumSession=2023%2F2023R)
- `ar` `josh` `miller`: c3c73d2f into ad87b082 (The official member page uses the same photo number (432) for this person in the old and new districts: https://www.arkleg.state.ar.us/Legislators/Detail?member=Miller&ddBienniumSession=2021%2F2021R and https://www.arkleg.state.ar.us/Legislators/Detail?member=Miller&ddBienniumSession=2023%2F2023R)
- `ar` `justin` `gonzales`: 71773db4 into 96dbbbb4 (The official member page uses the same photo number (481) for this person in the old and new districts: https://www.arkleg.state.ar.us/Legislators/Detail?member=Gonzales&ddBienniumSession=2021%2F2021R and https://www.arkleg.state.ar.us/Legislators/Detail?member=Gonzales&ddBienniumSession=2023%2F2023R)
- `ar` `keith` `brooks`: 421c662e into d4c881c3 (The official member page uses the same photo number (588) for this person in the old and new districts: https://www.arkleg.state.ar.us/Legislators/Detail?member=Brooks&ddBienniumSession=2021%2F2021R and https://www.arkleg.state.ar.us/Legislators/Detail?member=Brooks&ddBienniumSession=2023%2F2023R)
- `ar` `lane` `jean`: b68672f5 into e04b2e49 (The official member page uses the same photo number (364) for this person in the old and new districts: https://www.arkleg.state.ar.us/Legislators/Detail?member=Jean&ddBienniumSession=2021%2F2021R and https://www.arkleg.state.ar.us/Legislators/Detail?member=Jean&ddBienniumSession=2023%2F2023R)
- `ar` `lee` `johnson`: 3e79119d into 4a794d08 (The official member page uses the same photo number (556) for this person in the old and new districts: https://www.arkleg.state.ar.us/Legislators/Detail?member=L.+Johnson&ddBienniumSession=2021%2F2021R and https://www.arkleg.state.ar.us/Legislators/Detail?member=L.+Johnson&ddBienniumSession=2023%2F2023R)
- `ar` `les` `eaves`: e0974602 into 7d85c10d (The official member page uses the same photo number (476) for this person in the old and new districts: https://www.arkleg.state.ar.us/Legislators/Detail?member=Eaves&ddBienniumSession=2021%2F2021R and https://www.arkleg.state.ar.us/Legislators/Detail?member=Eaves&ddBienniumSession=2023%2F2023R)
- `ar` `rick` `mcclure`: bcd154e4 into 9b76655d (The official member page uses the same photo number (586) for this person in the old and new districts: https://www.arkleg.state.ar.us/Legislators/Detail?member=McClure&ddBienniumSession=2021%2F2021R and https://www.arkleg.state.ar.us/Legislators/Detail?member=McClure&ddBienniumSession=2023%2F2023R)
- `ar` `ricky` `hill`: 24a31239 into faf89935 (The official member page uses the same photo number (545) for this person in the old and new districts: https://www.arkleg.state.ar.us/Legislators/Detail?member=Hill&ddBienniumSession=2021%2F2021R and https://www.arkleg.state.ar.us/Legislators/Detail?member=Hill&ddBienniumSession=2023%2F2023R)
- `ar` `ron` `mcnair`: dd44b7ab into c45493e9 (The official member page uses the same photo number (492) for this person in the old and new districts: https://www.arkleg.state.ar.us/Legislators/Detail?member=McNair&ddBienniumSession=2021%2F2021R and https://www.arkleg.state.ar.us/Legislators/Detail?member=McNair&ddBienniumSession=2023%2F2023R)
- `ar` `sonia` `barker`: ca6b1551 into bd3c22f6 (The official member page uses the same photo number (520) for this person in the old and new districts: https://www.arkleg.state.ar.us/Legislators/Detail?member=Barker&ddBienniumSession=2021%2F2021R and https://www.arkleg.state.ar.us/Legislators/Detail?member=Barker&ddBienniumSession=2023%2F2023R)
- `ar` `stephanie` `flowers`: 8d8f904b into 536c6536 (The official member page uses the same photo number (339) for this person in the old and new districts: https://www.arkleg.state.ar.us/Legislators/Detail?member=S.+Flowers&ddBienniumSession=2021%2F2021R and https://www.arkleg.state.ar.us/Legislators/Detail?member=S.+Flowers&ddBienniumSession=2023%2F2023R)
- `ar` `tony` `furman`: 29f5644d into 55779b79 (The official member page uses the same photo number (587) for this person in the old and new districts: https://www.arkleg.state.ar.us/Legislators/Detail?member=Furman&ddBienniumSession=2021%2F2021R and https://www.arkleg.state.ar.us/Legislators/Detail?member=Furman&ddBienniumSession=2023%2F2023R)

### CA merge, December 2026

- `ca` `aja` `brown`: 7451e00b into 2bb63001 (Both files are the mayor of Compton with the same name and city hall address; the city had one mayor of that name. https://en.wikipedia.org/wiki/Aja_Brown)
- `ca` `bill` `zimmerman`: bb6e1e33 into 3990341b (Both files are the mayor of Menifee with the same name and city hall address; the city had one mayor of that name. His farewell covers 2018 to 2024: https://menifee247news.blogspot.com/2024/12/mayor-zimmermans-farewell-message-to-menifee-residents.html)
- `ca` `blanca` `pacheco`: 5af955d4 into f2ba8154 (Assembly biography says she was twice Mayor of Downey: https://a64.asmdc.org/biography)
- `ca` `cameron` `smyth`: 882872bc, 0cc78336 into 16e1cf9c (One biography covers the Assembly and the Santa Clarita council and mayoralty: https://www.joincalifornia.com/candidate/6495 and https://scvhistory.com/scvhistory/sc0010.htm)
- `ca` `carol` `dutra-vernaci`: 40737603 into 611c6cfe (Both files are the mayor of Union City with the same name and city hall address; the city had one mayor of that name. She was mayor from 2012 to 2024: https://tricityvoice.com/?p=39988)
- `ca` `darrell` `steinberg`: 9a11af5e into b16c60c3 (One biography covers the Senate and the Sacramento mayoralty: https://www.joincalifornia.com/candidate/6057)
- `ca` `ellen` `kamei`: 452427e0 into 6650db22 (The 2025 article says it was her second time as mayor after 2021: https://www.mv-voice.com/news/2025/01/15/kamei-picked-as-mountain-views-new-mayor-ramos-as-vice-mayor/)
- `ca` `fred` `smith`: a84ec045 into bd739820 (Both files are the mayor of Buena Park with the same name and city hall address; the city had one mayor of that name. Same email and phone too. Listed as mayor in Nov 2020: https://cob.oc.gov/sites/cob/files/2020-11/11-12-20%20minutes.pdf)
- `ca` `heidi` `harmon`: 3d7703c6 into 7b4b7067 (Both files are the mayor of San Luis Obispo with the same name and city hall address; the city had one mayor of that name. https://en.wikipedia.org/wiki/Heidi_Harmon)
- `ca` `joe` `vinatieri`: 3ab695b7 into a21dba70 (Both files are the mayor of Whittier with the same name and city hall address; the city had one mayor of that name. He was mayor from 2016 to 2026: https://wavepublication.com/?p=26440)
- `ca` `keith l.` `mashburn`: 620b158c into 30a05a33 (Both files are the mayor of Simi Valley with the same name and city hall address; the city had one mayor of that name. The city biography says he was elected in 2018 and 2020: https://simivalley.org/home/showdocument?id=21629)
- `ca` `kevin` `mccarty`: 723bd312 into 8b3e796b (One biography covers the Assembly and the Sacramento mayoralty: https://www.joincalifornia.com/candidate/14030)
- `ca` `l. dennis` `michael`: 41e4c4fa into f2d123d9 (Both files are the mayor of Rancho Cucamonga with the same name and city hall address; the city had one mayor of that name. Same email and phone; elected mayor in 2010, 2014, 2018 and 2022: https://www.cityofrc.us/directory/l-dennis-michael)
- `ca` `larry` `klein`: 39f44874 into a1f5352b (Both files are the mayor of Sunnyvale with the same name and city hall address; the city had one mayor of that name. Same email and phone. Mayor since 2019: https://sirinc2.org/branch62/Photos/MayorKlein-SIR-2022-Apr.pdf)
- `ca` `mary` `salas`: d9305e9b into eae08829 (One biography covers the Assembly and the Chula Vista mayoralty: https://www.joincalifornia.com/candidate/6423 and https://en.wikipedia.org/wiki/Mary_Salas)
- `ca` `maryann` `edwards`: 08de737a into 0fed44d2 (Both files are the mayor of Temecula with the same name and city hall address; the city had one mayor of that name. Same email and phone. https://patch.com/california/temecula/temecula-says-goodbye-long-time-councilman-mike-naggar)
- `ca` `roger` `niello`: 917e90ed into ee85bc79 (One biography covers the Assembly and the Senate: https://www.joincalifornia.com/candidate/6154)
- `ca` `susan m.` `landry`: f7853ff4 into 1c4e63bd (Both files are the mayor of Campbell with the same name and city hall address; the city had one mayor of that name. Same email. https://campbellca.gov/AgendaCenter/ViewFile/Minutes/_12172024-3018)
- `ca` `tim` `mcgallian`: 8838356e into cc2b6524 (Both files are the mayor of Concord with the same name and city hall address; the city had one mayor of that name. He was mayor for 2020 and kept for 2021: https://localnewsmatters.org/?p=44327)

### CO merge, December 2026

- `co` `dafna` `michaelson jenet`: a37712a4 into 3818c80e (One biography covers both offices: House District 32, then appointed to Senate District 21. https://www.senatedems.co/newsroom/president-fenberg-welcomes-michaelson-jenet-to-senate)
- `co` `jeni` `arndt`: e058cefb into a5d3543a (Fort Collins news on her last meeting: before being elected mayor in 2021 she was the House District 53 representative. https://groups.google.com/a/co.larimer.co.us/g/commissioner_kefalas_public/c/F1Cf1USa-RE)
- `co` `joseph` `salazar`: 2a7df723 into 47348619 (Same seat (House District 31), and one biography covers 2013 to 2019: elected in 2012, served until 2019. https://en.wikipedia.org/wiki/Joe_Salazar; The official roster lists one "SALAZAR, Joseph A", District 31, civil rights attorney. https://content.leg.colorado.gov/sites/default/files/2017-membership-of-the-senate-and-house-accessible.pdf)
- `co` `leroy` `garcia`: ce857cd8 into 6aa0113f (One article covers both: one term in the House in the 2013-14 sessions, elected to the Senate in 2014, resigned February 2022. https://www.coloradopolitics.com/2022/02/22/colorado-senate-bids-farewell-to-leroy-garcia-elects-new-leader-unanimously-005c1228-940a-11ec-a26d-9f4092dcf45d)
- `co` `perry` `will`: 221d86f6 into c4686ac9 (The report on his Senate oath says he was the House District 57 representative before. https://www.kiowacountypress.net/content/perry-will-sworn-colorado-senate-filling-former-sen-bob-rankins-seat)
- `co` `tom` `sullivan`: 7a09a2fa into dc9056b8 (His Senate biography: elected to House District 37 in 2018, two terms, then to the Senate in 2022. https://www.senatedems.co/tom-sullivan)
- `co` `tony` `exum`: a7c5f656 into 473bd095 (His Senate biography: House District 17, elected in 2012, 2016, 2018 and 2020, then to the Senate in 2022. https://www.senatedems.co/tony-exum)

### CT merge, December 2026

- `ct` `brenda l.` `kupchick`: d9f16dc8 into d799c3ad (CT Mirror, 22 Nov 2019: state representative resigned that day, takes office Monday (25 Nov) as Fairfield chief elected official https://ctmirror.org/2019/11/22/first-selectwoman-elect-kupchick-resigns-house-seat/; Secretary of the State: House resignation effective 1:00pm 22 Nov 2019 https://portal.ct.gov/sots/press-releases/previous-years/2019-press-releases/secretary-merrill-receives-the-resignation-of-state-representative-brenda-kupchick)
- `ct` `james` `maroney`: 71aa6702 into f37ce303 (Wikipedia: one biography covers House 119 (2013-2015) and Senate 14 (since January 9, 2019) https://en.wikipedia.org/wiki/James_Maroney; Senate bio: first elected to the 14th District in 2018 https://senatedems.ct.gov/senator/james-maroney/bio)
- `ct` `len` `suzio`: f07d1ea1 into dfa7d6da (Wikipedia: one biography covers Senate 13 in 2011-2013 and 2017-2019 https://en.wikipedia.org/wiki/Len_Suzio; CT Mirror, Monday 28 Feb 2011: Suzio sworn in that day; two other special-election winners took their oaths Friday https://ctmirror.org/2011/02/28/tom-scott-90s-tax-protester-notches-win-meriden/)
- `ct` `marilyn` `moore`: 8d113751 into 41d83b98 (Both files put Marilyn Moore in Senate 22 from January 2015; one person held that seat 2015-2025 https://en.wikipedia.org/wiki/Marilyn_Moore_(politician))

### DC merge, December 2026

- `dc` `robert` `white`: 039d6153 into 07b9c384 (One Robert C. White Jr. has held the at-large seat since September 16, 2016, and both files link to the council page for Robert C. White, Jr.: https://en.wikipedia.org/wiki/Robert_White_(Washington,_D.C.,_politician))

### DE merge, December 2026

- `de` `earl g.` `jaques`: 5ed571c2 into 107bd04c (One Earl G. Jaques Jr. represented District 27 from 2008 to 2020. That page cites the same legis.delaware.gov record (ae7620e710b22100852569d800535e07) that the older file links to: https://en.wikipedia.org/wiki/Earl_Jaques_Jr.)

### FL merge, December 2026

- `fl` `bruce` `antone`: 46ab1d9a into 617888c1 (myfloridahouse.gov memberid=4269; one biography covers districts 39, 46 and 41: https://en.wikipedia.org/wiki/Bruce_Antone)
- `fl` `bryan` `nelson`: 98d5c583 into c9b86ba5 (one biography covers the House and the mayoralty: https://en.wikipedia.org/wiki/Bryan_Nelson)
- `fl` `cord` `byrd`: 52b678b9 into bf19e4db (one biography covers the House and Secretary of State: https://en.wikipedia.org/wiki/Cord_Byrd)
- `fl` `heather` `fitzenhagen`: 86feda61 into 737bedf7 (both files link flhouse.gov member 4574; one biography covers 2012-2020: https://en.wikipedia.org/wiki/Heather_Fitzenhagen)
- `fl` `holly` `raschein`: 5e7307f2 into 788fd221 (both files link flhouse.gov member 4562; one biography covers 2012-2020: https://en.wikipedia.org/wiki/Holly_Merrill_Raschein)
- `fl` `jeff` `clemens`: 89b85b1c into a5324bcf (both photos carry Florida Senate member number 5097; the Senate lists his service 2012-2018 on one page: https://www.flsenate.gov/Senators/2014-2016/s27)
- `fl` `joe` `negron`: 826d9906 into 401f6e59 (both photos carry Florida Senate member number 4688; the Senate lists his service 2008-2018 on one page: https://www.flsenate.gov/Senators/2016-2018/s25)
- `fl` `john` `rees`: b72eb120 into 9425b1d1 (one John Rees has been mayor since 2008: https://www.orangeobserver.com/news/2026/nov/20/winter-garden-mayor-john-rees-will-seek-reelection/)
- `fl` `kathleen` `passidomo`: d360a7bc into ae123d54 (one biography covers the House and Senate: https://en.wikipedia.org/wiki/Kathleen_Passidomo)
- `fl` `rick` `kriseman`: 19812604 into 18a7fdec (one biography covers the House and the mayoralty: https://en.wikipedia.org/wiki/Rick_Kriseman)
- `fl` `shelly` `petrolia`: a1f473a5 into b488f0f6 (one Shelly Petrolia was mayor 2018-2024: https://thecoastalstar.com/profiles/blogs/delray-beach-mayor-shelly-petrolia-farewell)
- `fl` `tim` `pospichal`: 1eb9840d into b1f95762 (the commission elected the same Timothy J. Pospichal mayor every year from 2015 to 2020: city minutes, https://weblink.auburndalefl.com/WebLink/DocView.aspx?id=295859&dbid=0&repo=CityOfAuburndale)
- `fl` `tracy` `upchurch`: 3cc073f5 into 6e94b96d (one Tracy Upchurch was mayor 1990-1992 and from 2019: https://gargoyle.flagler.edu/struck-by-lightning-twice-upchurch-returns-to-mayors-seat-27-years-later/)

### GA merge, December 2026

- `ga` `derrick` `jackson`: 9c6d1032 into 9046fcb2 (Both files carry georgia_id 4891 and the legis.ga.gov page members/house/4891; The Citizen: sworn in June 29, 2023, start of his fourth term https://thecitizen.com/2023/07/03/rep-derrick-jackson-sworn-in-for-2023-2024-legislative-term-2/)
- `ga` `doug` `stoner`: 1bb829c7 into 52457c0b (Both files carry the General Assembly member number 45 (georgia_id 45; senate.ga.gov Member=45); Wikipedia: one biography covers House 34, Senate 6 and House 40 https://en.wikipedia.org/wiki/Doug_Stoner)
- `ga` `hardie` `davis`: 37cb3792 into 659265e0 (His resume: Mayor 2015-, Senator 22nd 2010-2015, Representative 122nd 2007-2010 https://media.theaugustapress.com/uploads/2021/09/H.-Davis-Resume_Redacted.pdf; Wikipedia: Senate from February 8, 2010; mayor from January 1, 2015 https://en.wikipedia.org/wiki/Hardie_Davis)
- `ga` `van` `johnson`: 7037800c into 31ddbce1 (One mayor for both terms: city minutes of the 2 Jan 2024 inauguration, Mayor Van R. Johnson II https://agenda.savannahga.gov/content/files/draft-minutes_january2-2024_special-called-meeting_inauguration_1.pdf; First oath at a New Year church event, ceremony 2 Jan 2020 https://www.connectsavannah.com/community-2/come-on-up-to-the-table-mayor-johnson-stresses-themes-of-inclusiveness-at-inauguration-13809636/)

### HI merge, December 2026

- `hi` `james kunane` `tokioka`: d9351eed into c2096cdc (One biography covers District 15 (2006-2022) and District 16 (2022-2023): https://en.wikipedia.org/wiki/James_Tokioka; the state election results use the same ballot name, James Kunane Tokioka, in both districts: https://files.hawaii.gov/elections/files/results/2020/general/histatewide.pdf https://files.hawaii.gov/elections/files/results/2022/general/histatewide.pdf)
- `hi` `linda` `ichiyama`: f263427a into 546ef7bf (One biography covers District 31 (elected 2010), District 32 (from 2012) and the later terms: https://en.wikipedia.org/wiki/Linda_Ichiyama; the state results list Linda E. Ichiyama in 31 (2010) and 32 (2012, 2014): https://files.hawaii.gov/elections/files/results/2010/general/histatewide.pdf https://files.hawaii.gov/elections/files/results/2012/general/histatewide.pdf)
- `hi` `mike` `gabbard`: 926b2548 into 9f87e7d6 (One biography covers Districts 19, 20 and 21: https://en.wikipedia.org/wiki/Mike_Gabbard; the state results list Mike Gabbard in 19 (2006, 2010), 20 (2012, 2020) and 21 (2022): https://files.hawaii.gov/elections/files/results/2012/general/histatewide.pdf https://files.hawaii.gov/elections/files/results/2022/general/histatewide.pdf)
- `hi` `richard` `creagan`: 0e1a9a28 into b8877741 (Only one Richard P. Creagan held House District 5, from his January 2014 appointment to 2020: https://en.wikipedia.org/wiki/Richard_Creagan and https://www.hawaiitribune-herald.com/2014/01/11/hawaii-news/abercrombie-appoints-creagan/)
- `hi` `sam` `kong`: ba497986 into cbf4fe33 (Sam Kong and Sam Satoru Kong are one candidate in House District 33: Kong, Sam in the 2014 results and Kong, Sam Satoru in 2020, with one biography: https://en.wikipedia.org/wiki/Sam_Satoru_Kong https://files.hawaii.gov/elections/files/results/2014/general/histatewide.pdf https://files.hawaii.gov/elections/files/results/2020/general/histatewide.pdf)

### IA merge, December 2026

- `ia` `amy` `nielsen`: 14aced68 into 0ed1d7f1 (legis.iowa.gov personid=18050; legis.iowa.gov pid=18050)
- `ia` `anne` `osmundson`: f7c967d7 into 5afd80c1 (legis.iowa.gov personid=27029; legis.iowa.gov pid=27029)
- `ia` `bob` `kressig`: 5f79b082 into bdd055a7 (legis.iowa.gov personid=781; legis.iowa.gov pid=781)
- `ia` `bobby` `kaufmann`: 96b02859 into 657c7d2d (legis.iowa.gov id=10756; legis.iowa.gov personid=10756)
- `ia` `brian` `lohse`: 076d9aaa into e0d66082 (legis.iowa.gov personid=27022; legis.iowa.gov pid=27022)
- `ia` `cherielynn` `westrich`: 5ef366c0 into f4803b48 (legis.iowa.gov personid=30654; legis.iowa.gov pid=30654)
- `ia` `cindy` `winckler`: 70a12248 into 84279bc7 (legis.iowa.gov personid=44; legis.iowa.gov pid=44)
- `ia` `dave` `jacoby`: 4c535bc4 into 55c46119 (legis.iowa.gov personid=320; legis.iowa.gov pid=320)
- `ia` `dawn` `driscoll`: 20af7fbf into fe90f2b2 (legis.iowa.gov personid=30548; legis.iowa.gov pid=30548)
- `ia` `dennis` `guth`: 306bac58 into 1e11235a (legis.iowa.gov personid=10726; legis.iowa.gov pid=10726)
- `ia` `eddie` `andrews`: 93b7c1cc into 258e0f31 (legis.iowa.gov personid=30650; legis.iowa.gov pid=30650)
- `ia` `eric` `giddens`: 5d41736d into 83a23151 (legis.iowa.gov personid=28254; legis.iowa.gov pid=28254)
- `ia` `eric` `gjerde`: bcc8455f into 8e424b53 (legis.iowa.gov personid=30659; legis.iowa.gov pid=30659)
- `ia` `heather` `matson`: 79d03429 into ba713234 (legis.iowa.gov personid=27023; legis.iowa.gov pid=27023)
- `ia` `herman` `quirmbach`: f1658c80 into d3b3bc8e (legis.iowa.gov personid=161; legis.iowa.gov pid=161)
- `ia` `jennifer` `konfrst`: f8a5dfc0 into 522b14b8 (legis.iowa.gov personid=27026; legis.iowa.gov pid=27026)
- `ia` `john` `forbes`: 2f46318a into 0695ec27 (legis.iowa.gov personid=10739; legis.iowa.gov pid=10739)
- `ia` `jon` `dunwell`: 273104f3 into 7a97018b (legis.iowa.gov personid=32165; legis.iowa.gov pid=32165)
- `ia` `lindsay` `james`: 5d24f3bc into 2f43be90 (legis.iowa.gov personid=27039; legis.iowa.gov pid=27039)
- `ia` `ross` `wilburn`: 4c300623 into 068a7290 (legis.iowa.gov personid=28701; legis.iowa.gov pid=28701)
- `ia` `shannon` `latham`: 15a5304e into 90ea16da (lathamforiowa.us7.list-manage.com id=80ffe32ef8; legis.iowa.gov personid=30651)

### ID merge, December 2026

- `id` `christy` `perry`: 7d210a5b into 4eb7f9b3 (Same birth date (6/4/1968) and Nampa address in the Blue Books for District 13 (2011-12) and District 11 (2013-14) https://archive.sos.idaho.gov/blue_book/bluebook-11-12.pdf https://archive.sos.idaho.gov/blue_book/bluebook-13-14.pdf; Blue Book 2017-18 roster: Perry, Christy, House 2010-2018 https://archive.sos.idaho.gov/blue_book/bluebook-17-18.pdf)
- `id` `daniel` `johnson`: 50aa3753 into 97b7bc48 (City biography of the mayor: served District 6 in the Idaho Legislature from 2011 until he became mayor https://www.cityoflewiston.org/372/Daniel-Johnson)
- `id` `jeff` `thompson`: 7e518268 into 06d76e92 (Same birth date (9/16/1963) and Idaho Falls address in the Blue Books for District 33 (2011-12) and District 30 (2013-14) https://archive.sos.idaho.gov/blue_book/bluebook-11-12.pdf https://archive.sos.idaho.gov/blue_book/bluebook-13-14.pdf; Blue Book 2017-18: Jeff Thompson, District 30, 5 terms, 2008-2018 https://archive.sos.idaho.gov/blue_book/bluebook-17-18.pdf)
- `id` `jim` `patrick`: eee10503 into 54d254b5 (Blue Book 2021-22: Jim L. Patrick, Senate District 25, 2012-2022, served 3 terms in the House 2006-2012 https://archive.sos.idaho.gov/blue_book/bluebook-21-22.pdf)
- `id` `lawerence` `denney`: 66ed85af into 5704ac44 (Secretary of State biography: elected to the House from District 13 in 1990, then represented District 9 from 1996 https://archive.sos.idaho.gov/blue_book/bluebook-17-18.pdf; Blue Book roster: Denney, Lawerence, House 1991-1992, 1997-2014; Secretary of State from 01/05/2015 https://archive.sos.idaho.gov/blue_book/bluebook-21-22.pdf)
- `id` `mathew` `erpelding`: 6979490b into 1903ff33 (Blue Book 2017-18: Mathew W. "Mat" Erpelding (D), District 19, 3 terms, 2012-2018; one roster entry, 2012-2019, in https://archive.sos.idaho.gov/blue_book/bluebook-21-22.pdf)
- `id` `phil` `hart`: 013a5528 into 202344ed (Senator Hart's legislature page: 3rd term, served 4 terms in the House 2004-2012 https://legislature.idaho.gov/legislators/membership/2027/id26/)

### IL merge, December 2026

- `il` `daniel` `biss`: 800445ad into c15bcf05 (The city biography of the mayor says he served in the Illinois House and Senate for eight years before becoming mayor: https://www.cityofevanston.org/government/city_council/mayor.php)
- `il` `george` `van dusen`: 132f9cc6 into 7ef9fe40 (One man was mayor of Skokie without a break from 1999 to 2025, covering both old roles: https://nadignewspapers.com/skokie-changing-with-election-of-new-mayor-tennes/; Inferred dates: 2001-04-16 is the Monday before the April 19, 2001 report of the oath, 2009-05-04 the Monday before the May 7, 2009 report, and 2005-04-18 the third Monday in April. He was named mayor by January 7, 1999: https://skokienewspaperindex.com/tag/van-dusen-george/)
- `il` `kevin` `burns`: d7d6036e into 5e9eff58 (One man has been mayor of Geneva since May 7, 2001; in May 2025 he began his 25th year in the office: https://www.dailyherald.com/2025/05/07/geneva-mayor-council-members-take-oaths-of-office/; Inferred dates: the ends in 2005, 2009, 2013 and 2017 are the first Monday in May, the day of the known oaths in 2001, 2019, 2021 and 2025)
- `il` `mary` `alexander-basta`: 4220ba19 into c35566d3 (One woman has been mayor of Bolingbrook since August 1, 2020, and was elected in 2021 and 2025, covering both old roles: https://www.bolingbrook.gov/executive and https://www.cbsnews.com/chicago/news/bolingbrook-mayor-mary-alexander-basta-arab-american-heritage-month/; Inferred dates: 2021-05-11 and 2029-05-08 are the second Tuesday in May, the day of the May 13, 2025 oath and the May 14, 2019 one. No source found for the 2021 oath)
- `il` `wayne` `rosenthal`: 002fb74d into 5a23473f (The official member page gives his service as January 2011-January 2015 and January 2023-Present, covering both files: https://www.ilga.gov/House/Members/Details/3434)

### IN merge, December 2026

- `in` `connie` `lawson`: 8382a68a into 81fd1ddd (Governor appointed "longtime District 24 state senator" Connie Lawson as secretary of state on 2012-03-16; she resigned from the Senate and was sworn in that day: https://www.bannergraphic.com/story/1826992.html; Her Senate web page, quoted at the appointment: elected to the Indiana State Senate in 1996: https://www.wbaa.org/post/state-senator-becomes-new-secretary-state)

### KS merge, December 2026

- `ks` `brandon` `whipple`: a3bc67f4 into 99d17def (He resigned from House District 96 on January 13, 2020 to become mayor of Wichita. https://news.ballotpedia.org/2020/01/15/whipple-resigns-from-kansas-house-of-representatives-to-become-mayor-of-wichita/)
- `ks` `brandon` `woodard`: 7e82e21f into c56cf970 (The legislature uses one member page (rep_woodard_brandon_1) for District 30 and District 108; both files cite it. https://www.kslegislature.gov/li/b2025_26/members/rep_woodard_brandon_1/; One biography covers his House service since 2019. https://en.wikipedia.org/wiki/Brandon_Woodard)
- `ks` `dan` `goddard`: 804bbf3c into 2d7cf122 (One biography covers both: Senate District 15 from 2017 to 2021, House District 7 from 2023 until his death on October 29, 2026. https://en.wikipedia.org/wiki/Dan_Goddard)
- `ks` `laura` `kelly`: 2a1eea1d into 2654d836 (One biography covers both: state senator for the 18th District from 2005 until her 2019 inauguration as governor. https://en.wikipedia.org/wiki/Laura_Kelly)
- `ks` `scott` `schwab`: 6a7ea31f into 5ef16835 (His official biography: elected to the Kansas House in 2002, later Speaker Pro Tempore, now Secretary of State. https://sos.ks.gov/about/schwab-biography.html)
- `ks` `usha` `reddi`: 0db9f5c4 into 5f39e157 (The report on her Senate oath says she was mayor in 2016 and again in 2020. https://americanbazaaronline.com/2023/01/12/usha-reddi-sworn-in-as-kansas-state-senator-452094/)

### LA merge, December 2026

- `la` `cameron` `henry`: 7ab1d262 into 684d1cc7 (One biography covers House District 82 (2008-2020) and Senate District 9 (from 2020): https://en.wikipedia.org/wiki/Cameron_Henry)
- `la` `john bel` `edwards`: 52134ed5 into 149f1e2a (One biography covers House District 72 and the governorship: https://en.wikipedia.org/wiki/John_Bel_Edwards; WBRZ reports the governor-elect resigning the House District 72 seat: https://www.wbrz.com/news/edwards-resigns-house-seat-during-governor-s-transition)
- `la` `sharon weston` `broome`: 6ff6d27f into 1526d628 (One biography covers the House, the Senate and the mayor-president office: https://en.wikipedia.org/wiki/Sharon_Weston_Broome)

### MA merge, December 2026

- `ma` `aaron` `michlewitz`: 9d25e0a4 into 4183f327 (Both files link the same General Court member code, AMM1, whose profile is Aaron Michlewitz: https://malegislature.gov/Legislators/Profile/AMM1; Every election, all in 3rd Suffolk: https://electionstats.state.ma.us/candidates/view/Aaron-M-Michlewitz)
- `ma` `adrian` `madaro`: cf3448cf into f8772f1e (Both files link the same General Court member code, ACM1, whose profile is Adrian C. Madaro: https://malegislature.gov/Legislators/Profile/ACM1; Every election, all in 1st Suffolk: https://electionstats.state.ma.us/candidates/view/Adrian-C-Madaro)
- `ma` `angelo` `puppolo`: 53918ad0 into 8302648f (Both files link the same General Court member code, AJP1, whose profile is Angelo J. Puppolo, Jr.: https://malegislature.gov/Legislators/Profile/AJP1; Every election, all in 12th Hampden: https://electionstats.state.ma.us/candidates/view/Angelo-J-Puppolo-Jr)
- `ma` `barbara` `l'italien`: 330d78ce into 44d678cb (Both files link the same General Court member code, BAL0, whose profile is Barbara A. L'Italien: https://malegislature.gov/Legislators/Profile/BAL0; One biography covers her House (2003-2011) and Senate (2015-2019) service: https://en.wikipedia.org/wiki/Barbara_L%27Italien)
- `ma` `daniel` `cullinane`: 2247ed2c into 2c809d40 (Both files link the same General Court member code, D_C1, whose profile is Daniel R. Cullinane: https://malegislature.gov/Legislators/Profile/D_C1; Took the oath 2013-09-25: https://malegislature.gov/Journal/House/188/hj09252013.pdf)
- `ma` `david j.` `narkewicz`: 3b9c87d8 into 1602c8e0 (Same name and same office (Mayor of Northampton); one person held it from 2011 to January 2022: https://gazettenet.com/?p=141525; Terms: elected November 2011 for two years, then to four-year terms in 2013 and 2017 (same article))
- `ma` `harold` `naughton`: 9a42cd75 into 33017dde (Both files link the same General Court member code, HPN1, whose profile is Harold P. Naughton, Jr.: https://malegislature.gov/Legislators/Profile/HPN1; Every election from 1994 to 2018, all in 12th Worcester: https://electionstats.state.ma.us/candidates/view/Harold-P-Naughton-Jr)
- `ma` `james` `lyons`: 0991e0b6 into c86cc627 (Both files link the same General Court member code, JJL1, whose profile is James J. Lyons, Jr.: https://malegislature.gov/Legislators/Profile/JJL1; Elections 2010-2018, all in 18th Essex: https://electionstats.state.ma.us/candidates/view/James-J-Lyons-Jr)
- `ma` `john` `lawn`: 4d955a7b into 1ea6937d (Both files link the same General Court member code, JJL2, whose profile is John J. Lawn, Jr.: https://malegislature.gov/Legislators/Profile/JJL2; Every election, all in 10th Middlesex: https://electionstats.state.ma.us/candidates/view/John-J-Lawn-Jr)
- `ma` `leonard` `mirra`: a7f48a11 into 06d8e7f7 (Both files link the same General Court member code, L_M1, whose profile is Leonard Mirra: https://malegislature.gov/Legislators/Profile/L_M1; Won in 2nd Essex 2012-2020, lost 2022: https://electionstats.state.ma.us/candidates/view/Leonard-Mirra)
- `ma` `martin` `walsh`: c4aff440 into c5d2b098 (One biography covers the House seat (13th Suffolk) and the mayoralty: https://en.wikipedia.org/wiki/Marty_Walsh; Elections 1997 (special) to 2012, all in 13th Suffolk: https://electionstats.state.ma.us/candidates/view/Martin-J-Walsh)
- `ma` `paul` `brodeur`: dc686187 into 771bc657 (Both files link the same General Court member code, P_B1, whose profile is Paul Brodeur: https://malegislature.gov/Legislators/Profile/P_B1; Elections 2010-2018, all in 32nd Middlesex: https://electionstats.state.ma.us/candidates/view/Paul-A-Brodeur)
- `ma` `paul` `schmid`: 4029179a into 51c2533b (Both files link the same General Court member code, PAS1, whose profile is Paul A. Schmid, III: https://malegislature.gov/Legislators/Profile/PAS1; In 8th Bristol in every General Court from the 187th to the 193rd: https://malegislature.gov/api/GeneralCourts/187/LegislativeMembers/PAS1 to https://malegislature.gov/api/GeneralCourts/193/LegislativeMembers/PAS1)
- `ma` `paul` `tucker`: 3bd33dbb into 4246ee2e (Both files link the same General Court member code, PFT1, whose profile is Paul F. Tucker: https://malegislature.gov/Legislators/Profile/PFT1; House elections 2014-2020, all in 7th Essex: https://electionstats.state.ma.us/candidates/view/Paul-F-Tucker)
- `ma` `thomas` `golden`: bfc246c3 into c51da7d7 (Both files link the same General Court member code, TAG1, whose profile is Thomas A. Golden, Jr.: https://malegislature.gov/Legislators/Profile/TAG1; Elections: 17th Middlesex 1994-2000, 16th Middlesex 2002-2020: https://electionstats.state.ma.us/candidates/view/Thomas-A-Golden-Jr)

### MD merge, December 2026

- `md` `barbara` `robinson`: cf149010 into 0728c86e (The official Senate biography lists her House service, 2007-2016, then her appointment to the Senate: https://mgaleg.maryland.gov/mgawebsite/Members/Details/robinson01?ys=2018RS)
- `md` `jill` `carter`: ec8f0c98 into d2a4d2c5 (The official Senate biography lists her House service, 2003-2017, and her birth date, June 18, 1964, matches the one on her House biography: https://mgaleg.maryland.gov/mgawebsite/Members/Details/carter01?ys=2024RS and https://mgaleg.maryland.gov/mgawebsite/Members/Details/carter?ys=2016RS)
- `md` `jon` `cardin`: 7ffd25b4 into 13771198 (The official member page lists both spells in the House, 2003-2015 and since 2019, and its birth date, January 12, 1970, matches the older biography: https://mgaleg.maryland.gov/mgawebsite/Members/Details/cardin01?ys=2026RS and https://mgaleg.maryland.gov/mgawebsite/Members/Details/cardin?ys=2014RS)
- `md` `joseph` `boteler`: cd091ba3 into 849b2ad5 (The official member page lists both spells in the House, 2003-2015 and since 2019, and its birth date, June 30, 1949, matches the older biography: https://mgaleg.maryland.gov/mgawebsite/Members/Details/boteler01?ys=2022RS and https://mgaleg.maryland.gov/mgawebsite/Members/Details/boteler?ys=2014RS)
- `md` `melony` `griffith`: ab4ed24e into e79608fa (The official Senate biography lists her House service, 1999 to 2015, and its birth date, June 5, 1963, matches her House biography: https://mgaleg.maryland.gov/mgawebsite/Members/Details/griffith01?ys=2023RS and https://mgaleg.maryland.gov/mgawebsite/Members/Details/griffith?ys=2014RS)
- `md` `veronica` `turner`: ce1f293b into b982cab0 (The official member page lists both spells in the House, 2003 to 2015 and since 2019, and its birth date, February 7, 1950, matches the older biography: https://mgaleg.maryland.gov/mgawebsite/Members/Details/turner01?ys=2026RS and https://mgaleg.maryland.gov/mgawebsite/Members/Details/turner%20v?ys=2014RS)

### ME merge, December 2026

- `me` `eric` `brakey`: ce76aa12 into d24ac656 (Maine Law Library's legislator database has one profile, Eric L. Brakey, for all these terms: Senate 20 in the 127th, 128th and 131st Legislatures; resigned 11/5/2024. https://history.mainelegislature.org/Presto/content/Detail.aspx?ctID=ODgyNDUwY2YtMzg1Ny00OWNhLWJhOTItYzE5YTYxNzIwZjdh&rID=MTE5Mw==)
- `me` `larry` `dunphy`: 80e659b4 into 62fbaabc (Maine Law Library's legislator database has one profile, Larry C. Dunphy, for all these terms: House 88 (125th, 126th), 118 (127th, unenrolled) and 72 (131st, Republican). https://history.mainelegislature.org/Presto/content/Detail.aspx?ctID=ODgyNDUwY2YtMzg1Ny00OWNhLWJhOTItYzE5YTYxNzIwZjdh&rID=MzI2OA==; He left the Republican Party on 2015-07-22 (https://bangordailynews.com/2015/07/22/politics/maine-lawmaker-leaves-gop-citing-undue-influence-of-parties/) and sat as a Republican again in the 131st. The day he rejoined is not known: the end of Independent is the start of that term.)
- `me` `linda` `sanborn`: 83638647 into ad8f214d (Maine Law Library's legislator database has one profile, Linda F. Sanborn, for all these terms: House 130 (124th-126th), House 26 (127th), Senate 30 (129th). https://history.mainelegislature.org/Presto/content/Detail.aspx?ctID=ODgyNDUwY2YtMzg1Ny00OWNhLWJhOTItYzE5YTYxNzIwZjdh&rID=MTAwMzE=)
- `me` `lydia` `blume`: 7b64ca81 into 9fc89f91 (Maine Law Library's legislator database has one profile, Lydia C. Blume, for all these terms: House 3 in the 127th-130th. https://history.mainelegislature.org/Presto/content/Detail.aspx?ctID=ODgyNDUwY2YtMzg1Ny00OWNhLWJhOTItYzE5YTYxNzIwZjdh&rID=OTM4)
- `me` `margaret` `craven`: f9f8dc08 into 0b6d7994 (Maine Law Library's legislator database has one profile, Margaret M. Craven, for all these terms: House 88 (121st), House 74 (122nd, 123rd), Senate 16 (124th-126th), House 59 (129th, 130th), House 93 (131st). https://history.mainelegislature.org/Presto/content/Detail.aspx?ctID=ODgyNDUwY2YtMzg1Ny00OWNhLWJhOTItYzE5YTYxNzIwZjdh&rID=MjY3OQ==)
- `me` `michael` `willette`: 076750df into beb61c7f (Maine Law Library's legislator database has one profile, Michael J. Willette, for all these terms: House 5 (124th as a Democrat, 125th as a Republican), Senate 2 (127th). https://history.mainelegislature.org/Presto/content/Detail.aspx?ctID=ODgyNDUwY2YtMzg1Ny00OWNhLWJhOTItYzE5YTYxNzIwZjdh&rID=MTI3MTU=)
- `me` `paul` `davis`: 0dd8bc2b into bd258c94 (Maine Law Library's legislator database has one profile, Paul T. Davis, Sr., for all these terms: Senate 8 (119th-121st), Senate 27 (122nd), House 26 (124th-126th), Senate 4 (127th-130th). https://history.mainelegislature.org/Presto/content/Detail.aspx?ctID=ODgyNDUwY2YtMzg1Ny00OWNhLWJhOTItYzE5YTYxNzIwZjdh&rID=MTMwMzE=)
- `me` `shenna` `bellows`: 57f42a08 into a641743d (Maine Law Library's legislator database has one profile, Shenna L. Bellows, for all these terms: Senate 14 in the 128th and 129th, with the note "Secretary of State 2020-" and for the 130th "Declined to receive the oath of office. Elected Secretary of State on 12/2/2020". https://history.mainelegislature.org/Presto/content/Detail.aspx?ctID=ODgyNDUwY2YtMzg1Ny00OWNhLWJhOTItYzE5YTYxNzIwZjdh&rID=Njcy; Sworn in 2021-01-04 (mainepublic.org) and for a third term 2025-01-08 (maine.gov/sos release).)

### MI merge, December 2026

- `mi` `david` `anderson`: df15c153 into 29fb6f78 (Both files are the mayor of Kalamazoo with the same email and office. One David Anderson has been mayor since 2019: elected 2019 and won a second term 2021-11-02 https://www.wmuk.org/wmuk-news/2021-11-03/voters-pick-faces-that-are-new-and-familiar; Oath 2019-11-11 https://woodradio.iheart.com/content/2019-11-11-kalamazoo-swears-in-new-mayor-commissioners)
- `mi` `david` `knezek`: 457cee8a into bc665a6c (Michigan Manual 2015-2016: Senator David Knezek, 5th District, elected to the House 2012 and the Senate 2014 https://www.legislature.mi.gov/documents/2015-2016/michiganmanual/2015-MM-P0154-p0154.pdf; House district 11, Senate 2015 to 2018 https://en.wikipedia.org/wiki/David_Knezek)
- `mi` `gretchen` `whitmer`: 28c5d139 into 9b425a88 (Governor since 2019, state senator for the 23rd District to 2015: one biography https://en.wikipedia.org/wiki/Gretchen_Whitmer; Elected to the House 2000, 2002, 2004; Senate special election March 2006, then November 2006 and 2010 https://www.legislature.mi.gov/documents/2011-2012/michiganmanual/2011-MM-P0176-p0176.pdf)
- `mi` `jim` `runestad`: 15eed21e into e0a8928d (Michigan Manual 2023-2024: Senator Jim Runestad, 23rd District, elected to the House 2014 and 2016 and the Senate 2018 and 2022 https://www.legislature.mi.gov/documents/2023-2024/michiganmanual/2023-MM-Chapter3.pdf; House district 44 https://www.legislature.mi.gov/documents/2017-2018/michiganmanual/2017-MM-P0218-p0218.pdf ; Senate district 15 in 2019 to 2022 https://www.legislature.mi.gov/documents/2021-2022/michiganmanual/2021-MM-Chapter3.pdf (page 172))
- `mi` `john` `bizon`: 1278c5a5 into 3c1b73ef (Michigan Manual 2021-2022: Senator John Bizon, M.D., 19th District, elected to the House 2014 and 2016 and the Senate 2018 https://www.legislature.mi.gov/documents/2021-2022/michiganmanual/2021-MM-Chapter3.pdf; House district 62 https://www.legislature.mi.gov/documents/2017-2018/michiganmanual/2017-MM-P0179-p0179.pdf)
- `mi` `mark s.` `meadows`: bf6037c3 into aad0fad7 (Michigan Manual 2011-2012: Rep. Mark S. Meadows, 69th District, East Lansing mayor 1997 to 2005, elected to the House in the November 2006 special election and to full terms 2006, 2008, 2010 https://www.legislature.mi.gov/documents/2011-2012/michiganmanual/2011-MM-P0251-p0251.pdf; House oath 2006-11-16 for the seat Whitmer left https://statenews.com/article/2006/12/meadows_transitions_in_new_job)
- `mi` `michael` `webber`: 80e3da2e into be2c96ad (His Senate page: elected to the 9th Senate District in 2022, in the House for the 45th District from 2015 to 2020 https://www.senatormichaelwebber.com/meet-your-senator; Elected to the House 2014, 2016, 2018 and the Senate 2022 https://www.legislature.mi.gov/documents/2023-2024/michiganmanual/2023-MM-Chapter3.pdf)
- `mi` `michele` `hoitenga`: a228a84e into 0c9a2c44 (Representative for the 102nd District from 2017 to 2022, senator for the 36th since 2023: one biography https://en.wikipedia.org/wiki/Michele_Hoitenga; Elected to the House 2016, 2018, 2020 https://www.legislature.mi.gov/documents/2021-2022/michiganmanual/2021-MM-Chapter3.pdf)
- `mi` `mike` `harris`: 73f715f3 into a93eaebe (Michigan Manual 2023-2024: Rep. Mike Harris, 52nd District, elected May 2022 and November 2022 https://www.legislature.mi.gov/documents/2023-2024/michiganmanual/2023-MM-Chapter3.pdf; Oath 2022-05-09 for the 43rd District https://www.legislature.mi.gov/documents/2021-2022/Journal/House/pdf/2022-HJ-05-10-041.pdf)
- `mi` `mike` `mueller`: 02fd81f5 into bdbada04 (Same biography (Linden, born 1974-09-30, sheriff deputy) for the 51st District in 2021 https://www.legislature.mi.gov/documents/2021-2022/michiganmanual/2021-MM-Chapter3.pdf and the 72nd in 2023 https://www.legislature.mi.gov/documents/2023-2024/michiganmanual/2023-MM-Chapter3.pdf; Elected 2018, 2020, 2022 https://www.legislature.mi.gov/documents/2023-2024/michiganmanual/2023-MM-Chapter3.pdf and 2024 https://en.wikipedia.org/wiki/Mike_Mueller)
- `mi` `mike` `shirkey`: 422664f9 into e0135597 (Michigan Manual 2021-2022: Senator Mike Shirkey, 16th District, elected to the House November 2010 (special and general) and 2012 and the Senate 2014 and 2018 https://www.legislature.mi.gov/documents/2021-2022/michiganmanual/2021-MM-Chapter3.pdf; Oath 2010-11-30 for the partial term in the 65th District ending 2011-01-01 https://www.legislature.mi.gov/documents/2009-2010/Journal/House/pdf/2010-HJ-11-30-094.pdf)
- `mi` `nate` `shannon`: 47409ebc into af52f259 (Same biography (Sterling Heights, born 1974-12-10, teacher) for the 25th District in 2021 https://www.legislature.mi.gov/documents/2021-2022/michiganmanual/2021-MM-Chapter3.pdf and the 58th in 2023 https://www.legislature.mi.gov/documents/2023-2024/michiganmanual/2023-MM-Chapter3.pdf; Elected 2018, 2020, 2022 https://www.legislature.mi.gov/documents/2023-2024/michiganmanual/2023-MM-Chapter3.pdf)
- `mi` `pauline` `wendzel`: 262428ec into f749bf7e (Same biography (Watervliet, born 1989-12-18) for the 79th District in 2021 https://www.legislature.mi.gov/documents/2021-2022/michiganmanual/2021-MM-Chapter3.pdf and the 39th in 2023 https://www.legislature.mi.gov/documents/2023-2024/michiganmanual/2023-MM-Chapter3.pdf; Elected 2018, 2020, 2022 https://www.legislature.mi.gov/documents/2023-2024/michiganmanual/2023-MM-Chapter3.pdf)
- `mi` `vicki` `barnett`: b96080c0 into 4f9a6234 (Michigan Manual 2013-2014: Rep. Vicki Barnett, 37th District, Farmington Hills mayor 2003 to 2007, elected to the House 2008, 2010, 2012 https://www.legislature.mi.gov/documents/2013-2014/michiganmanual/2013-MM-P0178-p0178.pdf; The same person was mayor from 2003 to 2007 and from 2019 to 2023 https://en.wikipedia.org/wiki/Vicki_Barnett)
- `mi` `william e.` `hosler`: b5e7a6b4 into 1d022505 (Both files have the same work email at his law firm and the same street address, 45 E Long Lake Road, which is Bloomfield Hills city hall https://bloomfieldhillsmi.net/AgendaCenter; His firm biography: mayor, 2019 to 2020 https://wwrplaw.com/ourteam-William-Hosler.html)

### MN merge, December 2026

- `mn` `alice` `mann`: 00ac39dc into c5f2a744 (One library record: House 2019-2020 (56B), Senate 2023-2026 (50) https://www.lrl.mn.gov/legdb/fulldetail?ID=15525)
- `mn` `brad` `tabke`: 769f1153 into 05f634e6 (One library record: House 2019-2020 (55A), 2023-present (54A) https://www.lrl.mn.gov/legdb/fulldetail?ID=15523)
- `mn` `jeff` `brand`: 9bf2790e into 6864cbde (One library record: House 2019-2020 (19A), 2023-2024 (18A) https://www.lrl.mn.gov/legdb/fulldetail?ID=15501)
- `mn` `kaohly` `her`: 92da7ead into 79caa971 (The mayor-elect of St. Paul resigned her House seat https://kstp.com/kstp-news/local-news/st-paul-mayor-elect-her-resigns-from-her-minnesota-house-seat/)
- `mn` `steve` `simon`: 622a885e into 029aa632 (One biography covers the House 2005-2015 and Secretary of State since 2015 https://en.wikipedia.org/wiki/Steve_Simon)
- `mn` `torrey` `westrom`: af972763 into 1c19414e (One library record: House 1997-2002 (13A), 2003-2012 (11A), Senate from 2013 (12) https://www.lrl.mn.gov/legdb/fulldetail?ID=10709)

### MO merge, December 2026

- `mo` `adam` `schwadron`: c9efc84d into 0035304c (house.mo.gov id=2226)
- `mo` `bennie` `cook`: 5effdbcd into 9c485ac1 (house.mo.gov id=2235)
- `mo` `bill` `hardwick`: b71be68e into 6b7c5c9c (house.mo.gov id=2253)
- `mo` `curtis` `trent`: a4977829 into c5e38dee (Senate biography says he served six years in the House before the Senate: https://www.senate.mo.gov/Senators/Member?id=275)
- `mo` `david` `smith`: c8f4ccf3 into c509449e (ballotpedia.org/david_t._smith_(missouri); house.mo.gov id=2290)
- `mo` `deb` `lavender`: c92b2810 into 3135abbd (House archive uses the same member id 1786 on both district pages: https://archive.house.mo.gov/MemberDetails.aspx?year=2015&code=R&district=090 and https://archive.house.mo.gov/MemberDetails.aspx?year=2023&code=R&district=098; One biography covers both districts: https://en.wikipedia.org/wiki/Deb_Lavender)
- `mo` `josh` `hurlbert`: 08e6cc95 into 1da3a25b (house.mo.gov id=2242)
- `mo` `ken` `mcclure`: 13389263 into 081663c7 (Springfield had one mayor Ken McClure, 2017-2025, and both files have the same city email: https://en.wikipedia.org/wiki/List_of_mayors_of_Springfield,_Missouri)
- `mo` `mark` `matthiesen`: f7a7b094 into 661f49f4 (House archive uses the same member id 1937 on both district pages: https://archive.house.mo.gov/MemberDetails.aspx?year=2017&code=R&district=070 and https://archive.house.mo.gov/MemberDetails.aspx?year=2025&code=R&district=107; House biography says first elected 2016 and again in 2022)
- `mo` `mary elizabeth` `coleman`: 54d1ac92 into f1d83642 (One biography covers House district 97 and Senate district 22: https://en.wikipedia.org/wiki/Mary_Elizabeth_Coleman)
- `mo` `rusty` `black`: c46e8275 into bb98b6a0 (Senate biography says he was first elected to the House in 2016 and to the Senate in 2022: https://www.senate.mo.gov/Senators/Member?id=270)
- `mo` `stephen` `webber`: 385fd852 into 63dea1c8 (House archive uses the same member id 389 on both district pages: https://archive.house.mo.gov/MemberDetails.aspx?year=2009&code=R&district=023 and https://archive.house.mo.gov/MemberDetails.aspx?year=2013&code=R&district=046; One biography covers the House and Senate: https://en.wikipedia.org/wiki/Stephen_Webber)
- `mo` `tim` `pogue`: 833d2dfd into 5864121e (Tim Pogue was elected mayor of Ballwin at every two-year election from 2009 to 2023 and both files have the same city email: https://extcontent.stlouisco.com/BOE/eResults/el090407/RESULTS.pdf to https://extcontent.stlouisco.com/BOE/eResults/el230404/RESULTS.pdf; Successor sworn in 28 April 2025: https://ballwin-mo.municodemeetings.com/sites/ballwin-mo.municodemeetings.com/files/fileattachments/board_of_aldermen/meeting/4567/board_meeting_minutes_4.28.25.pdf)
- `mo` `tracy` `mccreery`: 704c5c98 into 802c155f (Senate biography lists prior House service in 2012 and 2015-2022: https://www.senate.mo.gov/Senators/Member?id=277; House archive uses the same member id 623 on both district pages: https://archive.house.mo.gov/MemberDetails.aspx?year=2012&code=R&district=083 and https://archive.house.mo.gov/MemberDetails.aspx?year=2015&code=R&district=088)

### MS merge, December 2026

- `ms` `billy` `hewes`: d93e26a4 into b11cb160 (One biography covers Senate District 49 (1992-2012) and Gulfport mayor (2013-2025): https://en.wikipedia.org/wiki/Billy_Hewes)
- `ms` `kelvin` `butler`: 20df1611 into 02de97f6 (The Senate page of Kelvin E. Butler lists both spells, 2004-2016 and 2021 on: https://billstatus.ls.state.ms.us/members/senate/butler_(38th).xml)
- `ms` `michael` `watson`: d7615aed into a9b2b93d (One biography covers Senate District 51 (2008-2020) and Secretary of State (from 2020): https://en.wikipedia.org/wiki/Michael_Watson_(Mississippi_politician))
- `ms` `toby` `barker`: d786f79d into 87b6da5a (The city biography says the mayor was elected to the Mississippi House from District 102 at age 25: https://www.hattiesburgms.com/tobybarker/bio-press-photos/)
- `ms` `walter` `michel`: f4aa52fd into 61c65e25 (His Senate page lists all the service: Senate 1999-2011 and 2016 on, House 1992: https://billstatus.ls.state.ms.us/members/senate/michel.xml ; one biography: https://en.wikipedia.org/wiki/J._Walter_Michel)

### MT merge, December 2026

- `mt` `daniel` `zolnikov`: 8d10ea79 into afffd4a2 (One legislature record: House 2013, 2015, 2017, 2019; Senate 2023 https://archive.legmt.gov/legislator-information/roster/individual/7652.html)
- `mt` `kelly` `mccarthy`: 2b168dc8 into 5b97f82c (One legislature record: Kelly McCarthy (D), House 2013, 2015, 2017 https://archive.legmt.gov/legislator-information/roster/individual/4791.html)

### NC merge, December 2026

- `nc` `ben` `moss`: cd5c9c5e into fdc7d25a (Both files use NC House member number 784: https://www.ncleg.gov/Members/Biography/H/784; One biography covers both seats, 66th 2021-2023 and 52nd since 2023: https://en.wikipedia.org/wiki/Ben_Moss_(politician))
- `nc` `gale` `adcock`: bf4bb2bf into 1ba9c7a6 (Senate page: 2 terms in Senate, 4 in House: https://www.ncleg.gov/Members/Biography/S/436; One biography covers House 41 (2015-2023) and Senate 16: https://en.wikipedia.org/wiki/Gale_Adcock)
- `nc` `graig` `meyer`: 730906aa into dea063a9 (Senate page: 2 terms in Senate, 4+ in House: https://www.ncleg.gov/Members/Biography/S/437; One biography covers House 50 and Senate 23: https://en.wikipedia.org/wiki/Graig_R._Meyer)
- `nc` `kandie` `smith`: 84982a59 into 5afbb4dc (Both files use NC Senate member number 447; page shows 2 terms in Senate, 2 in House: https://www.ncleg.gov/Members/Biography/S/447; One biography covers House 8 and Senate 5: https://en.wikipedia.org/wiki/Kandie_Smith)
- `nc` `tricia` `cotham`: ed627d49 into 6045737f (One biography covers House 100 (2007-2017), 112 and 105, and her 2023 change of party: https://en.wikipedia.org/wiki/Tricia_Cotham; House page counts 6.5 House terms, which needs the 2007-2017 service: https://www.ncleg.gov/Members/Biography/H/817)

### ND merge, December 2026

- `nd` `george j.` `keiser`: 9894fad1 into 5db91a7e (One legislature biography covers both: George Keiser, House 1993-2021, District 47, died 2021-12-22 https://ndlegis.gov/node/260; The 2003 House journal lists Keiser, George (47), sessions 1993-95-97-99-01 https://www.ndlegis.gov/assembly/58-2003/regular/journals/HO01.pdf; odd districts had 4-year House terms from the 1998 election https://ndlegis.gov/assembly/55-1997/ranch/SL7STATG.pdf)
- `nd` `jim` `roers`: abe021f1 into 22f8f645 (One legislature biography covers both: Jim P. Roers, Senate 2012, 2017-24, District 46 https://ndlegis.gov/biography/jim-p-roers)

### NH merge, December 2026

- `nh` `benjamin` `baroody`: 7e50ab19 into 018987e5 (Both files link the same General Court member page, member=374801: http://www.gencourt.state.nh.us/house/members/member.aspx?member=374801)
- `nh` `chuck` `grassie`: 8ee07d33 into 152fbcf7 (One biography covers both seats (Strafford 11, then Strafford 8) and names Rep. Chuck Grassie of Rochester: https://en.wikipedia.org/wiki/Chuck_Grassie ; member number 408725 is in the image of both files)
- `nh` `chuck` `morse`: f1987686 into 72b8f708 (One biography covers Senate district 22 from 2002 to 2006 and 2010 to 2022: https://en.wikipedia.org/wiki/Chuck_Morse)
- `nh` `dan` `mcguire`: cf5aa19f into f67d5fcc (Both files link the same General Court member page, member=376984: http://www.gencourt.state.nh.us/house/members/member.aspx?member=376984)
- `nh` `daniel` `eaton`: 58818151 into 566f423e (Both files link the same General Court member page, member=364729: http://www.gencourt.state.nh.us/house/members/member.aspx?member=364729)
- `nh` `david` `welch`: 718467b7 into b8201b25 (Both files link the same General Court member page, member=330795: http://www.gencourt.state.nh.us/house/members/member.aspx?member=330795)
- `nh` `donovan` `fenton`: 34b5aacc into 8e013e93 (One biography covers House Cheshire 8 (2016-2022) and Senate district 10 (since 2022): https://en.wikipedia.org/wiki/Donovan_Fenton)
- `nh` `fenton` `groen`: 9a5bfca1 into 1396a02f (One biography covers Senate district 6 (2010-2012) and House Strafford 23 (2020-2022): https://en.wikipedia.org/wiki/Fenton_Groen)
- `nh` `john` `graham`: f8c301d4 into 05a586d8 (Both files link the same General Court member page, member=376343: http://www.gencourt.state.nh.us/house/members/member.aspx?member=376343)
- `nh` `john` `reagan`: 6fae3b68 into f516d40a (One biography covers House Rockingham 1 (2006-2012) and Senate district 17 (2012-2022): https://en.wikipedia.org/wiki/John_Reagan_(New_Hampshire_politician))
- `nh` `keith` `murphy`: f5a60d8c into 7ec573c3 (One biography covers his House service for Bedford (2010-2018) and Senate district 16 (since 2022): https://en.wikipedia.org/wiki/Keith_Murphy)
- `nh` `latha` `mangipudi`: 1a33f5ef into 4f71f9e1 (Both files link the same General Court member page, member=377200: http://www.gencourt.state.nh.us/house/members/member.aspx?member=377200)
- `nh` `linda` `harriott-gathright`: ed01f9a8 into 1e2b57f6 (Both files link the same General Court member page, member=377113: http://www.gencourt.state.nh.us/house/members/member.aspx?member=377113)
- `nh` `linda` `massimilla`: 884bc06a into c018f667 (Both files link the same General Court member page, member=377141: http://www.gencourt.state.nh.us/house/members/member.aspx?member=377141)
- `nh` `lorrie` `carey`: 2b100e9f into c1f83f4d (One biography covers Merrimack 26 (2012-2014) and Merrimack 1 (2022-2024), Boscawen: https://en.wikipedia.org/wiki/Lorrie_Carey)
- `nh` `mark` `vallone`: 208012dd into 248ddc70 (One biography covers Rockingham 9 (2018-2020) and Rockingham 5 (since 2022): https://en.wikipedia.org/wiki/Mark_Vallone)
- `nh` `mary` `griffin`: 9f1eb082 into 347fa364 (Both files link the same General Court member page, member=376126: http://www.gencourt.state.nh.us/house/members/member.aspx?member=376126)
- `nh` `norman` `silber`: 93ce2392 into 2f3c984e (Citizens Count lists one Norman Silber as Representative 2016-2018 and 2020-2022: https://citizenscount.org/candidate/norman-silber)
- `nh` `phyllis` `katsakiores`: a90280ce into 19404ada (Both files link the same General Court member page, member=332247: http://www.gencourt.state.nh.us/house/members/member.aspx?member=332247)
- `nh` `ralph` `boehm`: 094453b5 into ac6ce16b (Both files link the same General Court member page, member=376553: http://www.gencourt.state.nh.us/house/members/member.aspx?member=376553)
- `nh` `robert` `cushing`: ce5ff509 into cdb3279c (Both files link the same General Court member page, member=376111: http://www.gencourt.state.nh.us/house/members/member.aspx?member=376111)
- `nh` `robert` `theberge`: 994345f8 into 7127cb81 (Both files link the same General Court member page, member=376532: http://www.gencourt.state.nh.us/house/members/member.aspx?member=376532)
- `nh` `skip` `rollins`: bb0d8c96 into 31d4d765 (Both files link the same General Court member page, member=377163: http://www.gencourt.state.nh.us/house/members/member.aspx?member=377163)
- `nh` `steve` `shurtleff`: 5faefb6a into 8572ae91 (Both files link the same General Court member page, member=376628: http://www.gencourt.state.nh.us/house/members/member.aspx?member=376628)
- `nh` `susan` `almy`: 856da428 into e13283b4 (Both files link the same General Court member page, member=376095: http://www.gencourt.state.nh.us/house/members/member.aspx?member=376095)
- `nh` `ted` `rokas`: c148c301 into 88ea3db4 (Both files link the same General Court member page, member=376857: http://www.gencourt.state.nh.us/house/members/member.aspx?member=376857)
- `nh` `william` `gannon`: 4c202b3f, 54ccbeac into d3c437bd (One biography covers House Rockingham 4 (2014-2016) and Senate district 23 (2016-2018 and since 2020): https://en.wikipedia.org/wiki/Bill_Gannon_(New_Hampshire_politician))

### NJ merge, December 2026

- `nj` `jon` `bramnick`: f201aae9 into 08a758f9 (His legislature biography covers both chambers: General Assembly 2003-2021, Senate 2022-present. https://www.njleg.state.nj.us/api/legislatorData/legislatorBio/433)

### NM merge, December 2026

- `nm` `rodolpho` `martinez`: 437d0428 into 3cf00e3d (Both files link to the same legislator code, HMARR: Rodolpho "Rudy" S. Martinez, District 39 https://www.nmlegis.gov/Members/Former_Legislator?SponCode=HMARR; One biography covers 2007-2015 and 2017-2021 https://en.wikipedia.org/wiki/Rodolpho_Martinez)

### NV merge, December 2026

- `nv` `ellen` `spiegel`: c5ef702d into de3a576a (One line in the Legislature's own list covers all the service: https://www.leg.state.nv.us/Division/Research/Documents/Nevada_Legislators_1861-2025.pdf; 2013 roster, District 20, says she served in the Assembly 2008-2010: https://www.leg.state.nv.us/App/Legislator/A/Assembly/77th2013)
- `nv` `heidi` `gansert`: 61ba1ce5 into a9c5b02b (One line in the Legislature's own list covers all the service: https://www.leg.state.nv.us/Division/Research/Documents/Nevada_Legislators_1861-2025.pdf; One biography covers Assembly 25 and Senate 15: https://en.wikipedia.org/wiki/Heidi_Gansert)
- `nv` `keith` `pickard`: 1b3b55a8 into 08269c01 (One line in the Legislature's own list covers all the service: https://www.leg.state.nv.us/Division/Research/Documents/Nevada_Legislators_1861-2025.pdf; Both files use Nevada legislator number 322)
- `nv` `shea` `backus`: 9c694eea into 1fa69460 (One line in the Legislature's own list covers all the service: https://www.leg.state.nv.us/Division/Research/Documents/Nevada_Legislators_1861-2025.pdf; Senate page: Senate from 2026, Assembly 2019 and 2023-2027: https://www.leg.state.nv.us/App/Legislator/A/Senate/Current/6)
- `nv` `skip` `daly`: 3c8ae405, 7e1c5e59 into a0553b6f (One line in the Legislature's own list covers all the service: https://www.leg.state.nv.us/Division/Research/Documents/Nevada_Legislators_1861-2025.pdf; Listed as Richard C. (Skip) Daly. Senate page covers Senate 2022-present and Assembly 2011-2014, 2017-2019: https://www.leg.state.nv.us/App/Legislator/A/Senate/Current/13)

### NY merge, December 2026

- `ny` `alec` `brook-krasny`: 9b2bff3a into 69640dce (His Assembly biography covers both periods: first elected to the Assembly in 2006, elected again on 2022-11-08. https://nyassembly.gov/mem/Alec-Brook-Krasny/bio; He resigned effective 2015-07-07 and came back as a Republican. https://en.wikipedia.org/wiki/Alec_Brook-Krasny)
- `ny` `brian` `curran`: 01f6baef into 5d0016e7 (One biography covers both periods: elected in 2010, lost in 2018, won the seat back in 2022. https://en.wikipedia.org/wiki/Brian_F._Curran)
- `ny` `chad` `lupinacci`: 00ed036d, 921298e0 into c01c55f8 (One biography covers both offices: Assembly District 10, then Town of Huntington supervisor from 2018-01-01. https://en.wikipedia.org/wiki/Chad_Lupinacci; The two mayor files have the same email address, phone number and street address (100 Main Street, Huntington Town Hall).)
- `ny` `dan` `stec`: eccc0711 into 7bb8c8bc (One biography covers both offices: Assembly District 114 from 2013 to 2020, then Senate District 45. https://en.wikipedia.org/wiki/Dan_Stec)
- `ny` `dean` `murray`: 869e7026 into 8ff653e0 (One biography covers both offices: Assembly District 3 in 2010-2012 and 2015-2018, then the Senate from 2023. https://en.wikipedia.org/wiki/L._Dean_Murray; Start of his first term: won the special election on 2010-02-09; a story of 2010-02-17 says he is to be sworn in on Monday (2010-02-22), and his first session was that day. https://www.foxnews.com/politics/tea-party-organizer-wins-new-york-state-assembly-race and https://assembly.state.ny.us/mem/Michael-J-Fitzpatrick/story/36262)
- `ny` `eric` `adams`: 0847e238 into 7346f0ad (One biography covers both offices: Senate District 20 from 2007 to 2013, Brooklyn borough president, then mayor. https://en.wikipedia.org/wiki/Eric_Adams)
- `ny` `helene` `weinstein`: 06610649 into d796d2c5 (One biography covers the whole period: Assembly District 41, first elected in 1980, served to the end of 2024. https://en.wikipedia.org/wiki/Helene_Weinstein; The 184th to 205th Legislatures (1981-2024) each list one Helene Weinstein, District 41. https://en.wikipedia.org/wiki/184th_New_York_State_Legislature)
- `ny` `jack` `martins`: 2a7dc723 into 7f031836 (One biography covers both periods: Senate District 7 from 2011 to 2016 and again from 2023. https://en.wikipedia.org/wiki/Jack_Martins)
- `ny` `jamaal` `bailey`: 5116a858 into 6872ad9e (Both files are for the nysenate.gov member Jamaal Bailey. One Jamaal Bailey has served in the Senate, for District 36 since 2017. https://en.wikipedia.org/wiki/Jamaal_Bailey)
- `ny` `luis` `sepúlveda`: 55cd565f into 1e5af6bc (One biography covers both offices: Assembly District 87 from 2013, then Senate District 32 from 2018. https://en.wikipedia.org/wiki/Luis_R._Sep%C3%BAlveda; Sworn in to the Senate on 2018-04-30. https://www.bxtimes.com/luis-sepulveda-sworn-in-as-senator/)
- `ny` `mike` `spano`: 211acd0f into 4c279513 (One biography covers both offices: the Assembly, last for District 93, then mayor of Yonkers from 2012. https://en.wikipedia.org/wiki/Mike_Spano; His first Assembly term came from a special election on 1992-02-18 (District 83). No source gives the day he took the oath. https://en.wikipedia.org/wiki/189th_New_York_State_Legislature)
- `ny` `zohran` `mamdani`: 7bf43536 into 0986ce6e (One biography covers both offices: Assembly District 36 from 2021, then mayor of New York City from 2026-01-01. https://en.wikipedia.org/wiki/Zohran_Mamdani)

### OH merge, December 2026

- `oh` `al` `landis`: 2ddf0efa into debec71d (His Senate biography says he served 4 terms in the Ohio House, for district 96 and later 98: https://ohiosenate.gov/members/al-landis/biography)
- `oh` `andrew` `ginther`: 6f15b2b9 into 531c8974 (One Andrew Ginther has been mayor of Columbus since 2016-01-01, elected in 2015, 2019 and 2023: https://en.wikipedia.org/wiki/Andrew_Ginther and https://en.wikipedia.org/wiki/List_of_mayors_of_Columbus,_Ohio; Ohio law starts a mayor's four-year term on January 1 after the election: https://codes.ohio.gov/ohio-revised-code/section-733.02 (the city charter could not be opened))
- `oh` `frank` `larose`: 56038e50 into eaeed96a (One biography covers the Senate (district 27, 2011-2019) and secretary of state (sworn in January 2019): https://en.wikipedia.org/wiki/Frank_LaRose)
- `oh` `mark` `romanchuk`: 257a1a5f into 2ae62dc8 (His Senate biography says he is in his second Senate term for district 22 and served four House terms: https://ohiosenate.gov/members/mark-romanchuk/biography)
- `oh` `niraj` `antani`: 61a15c05 into 5c7158e0 (One biography covers House district 42 (2014-2020) and Senate district 6 (2021-2024): https://en.wikipedia.org/wiki/Niraj_Antani; House Journal 2014-12-02: Niraj J. Antani elected to fill the vacancy and sworn in: https://search-prod.lis.state.oh.us/api/v2/general_assembly_130/journals/journal_h_20140212/pdf/)
- `oh` `sandra` `williams`: efe05fc4 into 925ef313 (One biography covers House district 11 (2007-2014) and Senate district 21 (2015-2022): https://en.wikipedia.org/wiki/Sandra_Williams_(American_politician))
- `oh` `sean` `o'brien`: 49ef2e8f into a0a3005d (One biography covers the House (2011-2016) and Senate district 32 (2017-2020): https://en.wikipedia.org/wiki/Sean_O'Brien_(politician))
- `oh` `steven` `arndt`: 965dc59e into 193ef670 (One Steven M. Arndt held House district 89 from 2015-09-30 to 2019-07-31: https://en.wikipedia.org/wiki/Steve_Arndt; House Journal 2015-09-30: Steven M. Arndt elected to fill the vacancy and sworn in: https://search-prod.lis.state.oh.us/api/v2/general_assembly_131/journals/journal_h_20153009/pdf/)
- `oh` `tom` `patton`: 1956dfd2 into a57f6c78 (His Senate biography says he first served in the Senate in 2008 and has over two decades in the General Assembly: https://ohiosenate.gov/members/thomas-f-patton/biography; One biography lists all his House and Senate seats: https://en.wikipedia.org/wiki/Tom_Patton)
- `oh` `william` `coley`: a988a4a6 into b7e9da77 (House Journal 2011-05-24: William P. Coley, II resigns House district 55 to take Senate district 4: https://search-prod.lis.state.oh.us/api/v2/general_assembly_129/journals/journal_h_20112405/pdf/; One biography covers both offices: https://en.wikipedia.org/wiki/Bill_Coley)

### OK merge, December 2026

- `ok` `david` `holt`: 43cc0ab4, 2182d996 into 4581d8a7 (He resigned the state Senate at 11:59 p.m. 2018-04-09 and was sworn in as mayor on 2018-04-10 https://freepressokc.com/holt-sworn-in-as-36th-mayor-of-oklahoma-city/; One biography covers Senate District 30 and mayor https://en.wikipedia.org/wiki/David_Holt_(politician))
- `ok` `john` `montgomery`: bc5f44c1 into 749f91d3 (One biography covers House District 62 (elected 2014) and Senate District 32 (elected 2018, 2022) https://en.wikipedia.org/wiki/John_Montgomery_(Oklahoma_politician))

### OR merge, December 2026

- `or` `ted` `wheeler`: 6bee340b into 5eb15e9d (Both files are the mayor of Portland and cite his city page; one biography covers both terms, 2017-01-01 to 2025-01-01 https://en.wikipedia.org/wiki/Ted_Wheeler)
- `or` `tina` `kotek`: 818b4cd1 into c136922d (One biography covers House District 44 and governor https://en.wikipedia.org/wiki/Tina_Kotek)

### PA merge, December 2026

- `pa` `cherelle` `parker`: 97b067bb into 5aff4d4d (House archives biography covers both: sworn in September 27, 2005, resigned January 3, 2016, mayor of Philadelphia 2024-present https://archives.house.state.pa.us/people/member-biography?ID=1043; Wikipedia: mayor since January 1, 2024 (the first Monday of January) https://en.wikipedia.org/wiki/Cherelle_Parker)
- `pa` `dianne` `herrin`: f8859e63 into 3f50fb6a (House archives biography covers both: mayor, West Chester (2018-2021); House 156 for the 2021 term https://archives.house.state.pa.us/people/member-biography?ID=9394; The Quad: left the mayoral office Feb. 18, 2021, successor sworn in that day https://wcuquad.com/6017946/news/west-chester-mayor-herrin-steps-down-appointed-mayor-steps-up/)
- `pa` `josh` `shapiro`: 0aa38ee7 into ac7497c7 (House archives biography covers both: House 153 from 2005, resigned January 3, 2012, Attorney General 2017-2023, Governor from January 17, 2023 https://archives.house.state.pa.us/people/member-biography?ID=1032; WHYY: sworn in for a second term as attorney general, January 2021 https://whyy.org/articles/pennsylvania-statewide-row-officers-sworn-for-4-year-terms)
- `pa` `ron` `strouse`: 9039e317 into 95614a26 (One mayor for eight years, two terms; final report December 2021 https://www.yahoo.com/news/strouse-talks-covid-19-says-160049874.html; First elected November 2013 https://epgn.com/2013/11/07/23999989-pa-gets-first-gay-mayor)

### PR merge, December 2026

- `pr` `migdalia` `gonzález`: a5036514 into 8b62caa9 (Both files are the one Migdalia González who held Senate District 4 (Mayagüez) from 2021: https://en.wikipedia.org/wiki/Migdalia_Gonz%C3%A1lez)

### SC merge, December 2026

- `sc` `guynn` `savage`: aff1c4d2 into b4e21b4c (Mayor page: first sworn in January 11, 2016, current term January 2024 to January 2028. Same town email in both files: https://fortmillsc.gov/240/Mayors-Office; She won a third term as mayor in 2023, first elected 2015: https://ca.news.yahoo.com/york-county-election-night-results-005441863.html)

### SD merge, December 2026

- `sd` `bruce` `rampelberg`: bcfa1997 into 4ddf243d (The Legislature gives the sessions behind both files' source links the same MemberId (791) in its session rosters (https://sdlegislature.gov/api/SessionMembers/Session/<id>), and its historical profile https://sdlegislature.gov/Historical/Legislator/Profile/3841 is one person, born 7-21-1942, serving 2011-2016 in Senate.)
- `sd` `burt` `tulson`: 76c34b23 into 923b72f8 (The Legislature gives the sessions behind both files' source links the same MemberId (784) in its session rosters (https://sdlegislature.gov/api/SessionMembers/Session/<id>), and its historical profile https://sdlegislature.gov/Historical/Legislator/Profile/3833 is one person, born 5-22-1947, serving 2011-2018 in House.)
- `sd` `craig` `tieszen`: 5bf1fe4c into 38c95291 (The Legislature gives the sessions behind both files' source links the same MemberId (762) in its session rosters (https://sdlegislature.gov/api/SessionMembers/Session/<id>), and its historical profile https://sdlegislature.gov/Historical/Legislator/Profile/3817 is one person, born 10-24-1949, serving 2009-2017 in Senate and House.)
- `sd` `david` `johnson`: 5d7e12d0 into 19b6f18f (The Legislature gives the sessions behind both files' source links the same MemberId (903) in its session rosters (https://sdlegislature.gov/api/SessionMembers/Session/<id>), and its historical profile https://sdlegislature.gov/Historical/Legislator/Profile/3919 is one person, born 11-11-1960, serving 2017-2024 in House and Senate.)
- `sd` `dean` `wink`: 1a428591 into 2de0c972 (The Legislature gives the sessions behind both files' source links the same MemberId (776) in its session rosters (https://sdlegislature.gov/api/SessionMembers/Session/<id>), and its historical profile https://sdlegislature.gov/Historical/Legislator/Profile/3812 is one person, born 9-25-1944, serving 2009-2024 in House and Senate.)
- `sd` `fred` `romkema`: 4f653dcb into 27d6c066 (The Legislature gives the sessions behind both files' source links the same MemberId (779) in its session rosters (https://sdlegislature.gov/api/SessionMembers/Session/<id>), and its historical profile https://sdlegislature.gov/Historical/Legislator/Profile/3803 is one person, born 7-3-1947, serving 2009-2016 in House.)
- `sd` `jean` `hunhoff`: dcd05ac1 into c80f69e1 (The Legislature gives the sessions behind both files' source links the same MemberId (748) in its session rosters (https://sdlegislature.gov/api/SessionMembers/Session/<id>), and its historical profile https://sdlegislature.gov/Historical/Legislator/Profile/3693 is one person, born 12-30-1953, serving 2001-2024 in Senate and House.)
- `sd` `julie` `frye-mueller`: 014e29e7 into ba5d7a37 (The Legislature gives the sessions behind both files' source links the same MemberId (899) in its session rosters (https://sdlegislature.gov/api/SessionMembers/Session/<id>), and its historical profile https://sdlegislature.gov/Historical/Legislator/Profile/3926 is one person, born 4-20-1963, serving 2017-2024 in House and Senate.)
- `sd` `karen` `soli`: 6f9c73d2 into 947fb182 (The Legislature gives the sessions behind both files' source links the same MemberId (826) in its session rosters (https://sdlegislature.gov/api/SessionMembers/Session/<id>), and its historical profile https://sdlegislature.gov/Historical/Legislator/Profile/3868 is one person, born 7-15-1948, serving 2013-2018 in House.)
- `sd` `kristi` `noem`: 8e08e266 into e76e3662 (The Legislature's historical profile https://sdlegislature.gov/Historical/Legislator/Profile/3775 is one person, born 11-30-1971 (the birth date in the governor file): House 2007-2010, U.S. Representative 2011-2018, Governor from 2019.)
- `sd` `kyle` `schoenfish`: 38a7ca91 into bd74c8bf (The Legislature gives the sessions behind both files' source links the same MemberId (830) in its session rosters (https://sdlegislature.gov/api/SessionMembers/Session/<id>), and its historical profile https://sdlegislature.gov/Historical/Legislator/Profile/3853 is one person, born 11-1-1987, serving 2013-2024 in House and Senate.)
- `sd` `larry` `tidemann`: ecbedda7 into 9c0c3e49 (The Legislature gives the sessions behind both files' source links the same MemberId (742) in its session rosters (https://sdlegislature.gov/api/SessionMembers/Session/<id>), and its historical profile https://sdlegislature.gov/Historical/Legislator/Profile/3755 is one person, born 4-13-1948, serving 2005-2022 in House and Senate.)
- `sd` `mark` `willadsen`: 04468e3c into ce233e8e (The Legislature gives the sessions behind both files' source links the same MemberId (614) in its session rosters (https://sdlegislature.gov/api/SessionMembers/Session/<id>), and its historical profile https://sdlegislature.gov/Historical/Legislator/Profile/3759 is one person, born 2-17-1955, serving 2005-2022 in House.)
- `sd` `mary` `duvall`: df0dfab0 into a804ddc2 (The Legislature gives the sessions behind both files' source links the same MemberId (833) in its session rosters (https://sdlegislature.gov/api/SessionMembers/Session/<id>), and its historical profile https://sdlegislature.gov/Historical/Legislator/Profile/3854 is one person, born 9-6-1962, serving 2013-2022 in Senate and House.)
- `sd` `ried` `holien`: 3fcb0cab into a5625668 (The Legislature gives the sessions behind both files' source links the same MemberId (786) in its session rosters (https://sdlegislature.gov/api/SessionMembers/Session/<id>), and its historical profile https://sdlegislature.gov/Historical/Legislator/Profile/3838 is one person, born 8-18-1969, serving 2011-2016 in Senate.)

### TN merge, December 2026

- `tn` `andy` `berke`: 67cedf87 into 6e5d5734 (One biography covers Senate District 10 and mayor of Chattanooga https://en.wikipedia.org/wiki/Andy_Berke)
- `tn` `kevin` `brooks`: eb0e4e6d into a77f1dbe (One biography covers House District 24 and mayor of Cleveland https://en.wikipedia.org/wiki/Kevin_Brooks_(politician); Sworn in for a third term as mayor 2026-09-14 https://mymix1041.com/blog/2026/09/15/cleveland-city-council-meeting-recap)
- `tn` `lee` `harris`: 56a9f86a into daa066d8 (One biography covers Senate District 29 and mayor of Shelby County https://en.wikipedia.org/wiki/Lee_Harris_(politician))

### TX merge, December 2026

- `tx` `dee` `margo`: 9eb36b84 into 9249daf1 (One biography covers both offices: mayor of El Paso 2017-2021 and House District 78 2011-2013. https://en.wikipedia.org/wiki/Dee_Margo)
- `tx` `don` `mclaughlin`: 3a72c076 into 0941f4bf (One biography covers both offices: mayor of Uvalde from 2014, then House District 80 from 2025. https://en.wikipedia.org/wiki/Don_McLaughlin and https://www.texastribune.org/2023/07/26/uvalde-don-mclaughlin-texas-house/; His son Donald McLaughlin III is on the Uvalde council now and is a different person. https://www.uvaldetx.gov/government/city_council/index.php)
- `tx` `eric` `johnson`: c6dc85d6 into 9b26a8d9 (The library's page for the House District 100 member says he gave up the seat when sworn in as Mayor of Dallas on 2019-06-17. https://lrl.texas.gov/legeLeaders/members/memberDisplay.cfm?memberID=5677)
- `tx` `ginger` `nelson`: b239eaef into 67a2ab27 (Same name, city, office and email in both files. The city lists one Ginger Nelson as mayor for 2017-2019, 2019-2021 and 2021-2023. https://www.amarillo.gov/city-secretary/history-of-amarillo-city-officials/)
- `tx` `jeff` `williams`: 7c8ab5a6 into 8d83f049 (Same name, city and office in both files. One Jeff Williams was mayor of Arlington without a break from 2015-05-26 to 2021-06-29. https://en.wikipedia.org/wiki/Jeff_Williams_(politician))
- `tx` `jim` `jarratt`: ff8e668d into 30fd13ea (Same name, city, office and email in both files. The city says Jim Jarratt was elected mayor in 2021 and reelected in 2022 and 2025. https://granbury.org/1080/Prior-Elections)
- `tx` `john` `lujan`: ed08c61f into fbd66d9f (The library's list of all Texas legislators has one Lujan, John Lujan, who held House District 118 in 2016-2017 and since 2021. https://lrl.texas.gov/legeLeaders/members/memberDisplay.cfm?memberID=5794)
- `tx` `john` `whitmire`: 54ac2dae into 92d60f74 (The library's page for the Senate District 15 member says he was sworn in as Mayor of Houston on 2024-01-01. https://lrl.texas.gov/legeLeaders/members/memberDisplay.cfm?memberID=38 The city biography calls the mayor the former Dean of the Texas Senate. https://www.houstontx.gov/mayor/bio.html)
- `tx` `kirk` `watson`: b01406d8 into 603db6b7 (The city biography of the mayor says he was mayor from 1997, then served more than 13 years in the Texas Senate, then returned as mayor in 2023. https://www.austintexas.gov/department/mayor-1)
- `tx` `paul` `voelker`: bd4e8b87 into 3364d8d7 (Same name, city, office and email in both files. A House resolution says Paul Voelker became mayor in May 2015, was elected in 2017, 2019 and 2021, and left in May 2023. https://capitol.texas.gov/tlodocs/88R/billtext/html/HR00924F.htm)
- `tx` `pete` `flores`: 7a497d46 into 682e8ef8 (The library lists one Peter "Pete" Flores: Senate District 19 in 2018-2021 and District 24 since 2023. https://lrl.texas.gov/legeLeaders/members/memberDisplay.cfm?memberID=5822)
- `tx` `scott` `lemay`: 343fbe64 into 0db1d663 (Same name, city, office and email in both files. A House resolution says Scott LeMay was elected mayor on 2019-05-04 and retired as mayor on 2025-06-17. https://capitol.texas.gov/tlodocs/892/billtext/html/HR00123F.htm)
- `tx` `sylvester` `turner`: cd267f00 into 163ed457 (The library's page for the House District 139 member says he resigned on being elected mayor of Houston. https://lrl.texas.gov/legeLeaders/members/memberDisplay.cfm?memberID=247)

### UT merge, December 2026

- `ut` `derrin` `owens`: 003f2796 into ef1c9af3 (Both files use the legislature's code OWENSD https://le.utah.gov/asp/roster/complist.asp?letter=O; One biography covers House District 58, then Senate Districts 24 and 27 https://en.wikipedia.org/wiki/Derrin_Owens)
- `ut` `don` `ipson`: dc1f963b into cbfab19e (Both files use the legislature's code IPSONDL https://le.utah.gov/asp/roster/complist.asp?letter=I; One biography covers House District 75 and Senate District 29 https://en.wikipedia.org/wiki/Don_Ipson)
- `ut` `kim` `coleman`: 3adca5e3 into 53895be7 (Both files use the legislature's code COLEMK; the only Kim Coleman listed is Kim F. Coleman, District 42, 2015-2020 https://le.utah.gov/asp/roster/complist.asp?letter=C)

### VA merge, December 2026

- `va` `bill` `desteph`: 1c1e24bb into ec14a514 (House history page: House 2014-2015, then Virginia Senate from January 13, 2016: https://history.house.virginia.gov/members/8742)
- `va` `kelly` `burk`: 8e9dd82f into a9ea71a8 (Sworn in December 2024 for her fifth two-year term as mayor, so all terms since 2017 are hers: https://blueridgeleader.com/leesburg-mayor-and-town-council-members-sworn-in/; Town bio, read as a search result because the site blocks scripts: first elected mayor November 2016: https://leesburgva.gov/government/mayor-council/council-bios. Same town email in both files)
- `va` `lionell` `spruill`: bd1e992b into 3321a69e (House history page: House 1994 to November 21, 2016, then Senate of Virginia: https://history.house.virginia.gov/members/8735)
- `va` `mary katherine` `greenlaw`: e87774db into 9fd042ae (One mayor since 2012: elected 2012 and 2016, ran for a third term in 2020: https://patch.com/virginia/fredericksburg/fredericksburg-mayor-announces-run-third-term; Left at the end of 2023 after eleven years as mayor: https://www.potomaclocal.com/2023/12/29/fredericksburg-mayor-bids-farewell/)
- `va` `scott` `surovell`: db0733fb into 50a6c704 (One biography covers House 44 (2010-2016) and Senate 36 and 34: https://en.wikipedia.org/wiki/Scott_Surovell)

### VT merge, December 2026

- `vt` `christopher` `pearson`: 44656e87 into 48d31a41 (His Senate page's biography covers both offices: appointed to the House in 2006; House 2006-2008, 2011-2016; Senate 2017-present. https://legislature.vermont.gov/people/single/2022/27150; Governor chose him 2006-04-11 for the seat of Bob Kiss (https://ballot-access.org/2006/04/12/new-progressive-party-state-legislator-in-vermont/); elected in Chittenden 3-4 in Nov 2006 (https://electionarchive.vermont.gov/contest/76444).)
- `vt` `david` `ainsworth`: 0062fcbd into 34b05847 (His 2018 page says: Member of the House 2007-2008, 2009-2010, 2017-2018. https://legislature.vermont.gov/people/single/2018/27203)
- `vt` `james` `carroll`: 439f6541 into e0dc51a6 (His 2024 page says: Member of the House 2019-2020, 2023-present; both pages say Bennington Selectboard since 2012. https://legislature.vermont.gov/people/single/2024/37399 https://legislature.vermont.gov/people/single/2020/30943)
- `vt` `martine` `gulick`: ae0ecb9d into a1812863 (Both files link to the same legislature page, person 37408. https://legislature.vermont.gov/people/single/2026/37408 says: Member of the Senate 2023-present.)

### WA merge, December 2026

- `wa` `greg` `wheeler`: 70ac7a50 into ed4c031e (One mayor: city directory says he is serving his third term https://bremertonwa.gov/directory.aspx?EID=113; First days in office, January 2018 https://www.kitsapdailynews.com/2018/01/14/mayor-wheelers-first-days-in-office/)
- `wa` `liam` `olsen`: d2c6c36e into 172915df (Council chose Olsen as mayor January 7, 2020 for two years https://www.bothell-reporter.com/2020/01/14/olsen-zornes-now-bothell-mayor-deputy-mayor-councilmembers-sworn-in/; Agenda of January 4, 2022: council elects the next mayor that day https://bothellwa.gov/AgendaCenter/ViewFile/Agenda/_01042022-796)
- `wa` `lynne` `robinson`: ffefec62 into 47b556ec (City page: Mayor 1/6/20-12/31/25, chosen by the council in January 2020, 2022 and 2024 https://bellevuewa.gov/city-government/city-council/councilmembers/lynne-robinson; Reelected mayor January 3, 2022 https://www.theurbanist.org/divided-between-progressives-and-conservatives-bellevue-mayoral-vote-may-decide-citys-direction/)
- `wa` `monica` `stonier`: 9e740364 into fabb9834 (Members of the Legislature 1889-2025: index entry Stonier, Monica Jurado, H-49, H-17; District 17 in 2013, District 49 in 2017 to 2025 https://leg.wa.gov/media/2f5orsfq/members-of-the-legislature-1889-2025.pdf; Her caucus page: first person of color to serve in the 17th and the 49th districts https://housedemocrats.wa.gov/stonier/)

### WI merge, December 2026

- `wi` `cory` `mason`: b58e5901 into f05c5fab (One biography covers the Assembly and mayor of Racine https://en.wikipedia.org/wiki/Cory_Mason; Sworn in as mayor again 2023-04-18 for four years https://racinecountyeye.com/2023/04/19/mayor-mason-8-aldermen-sworn-in/)
- `wi` `eric` `genrich`: 7faa8a79 into 14d120bb (One biography covers Assembly District 90 and mayor of Green Bay https://en.wikipedia.org/wiki/Eric_Genrich)
- `wi` `lori` `palmeri`: 426da80f into aef40b88 (The legislature's biography says: Elected Mayor of Oshkosh 2019-23, elected to Assembly since 2022 https://docs.legis.wisconsin.gov/2025/legislators/assembly/2767)
- `wi` `satya` `rhodes-conway`: 74c20321 into 0537e2fe (The city's biography: one mayor by this name, elected in 2019 and again in 2023 https://www.cityofmadison.com/mayor/about)

### WV merge, December 2026

- `wv` `jeff` `campbell`: 3d8e0acc into 81cad520 (The Legislature says the delegate sworn in for district 46 on 2023-09-15 served in the House before, 2017-2020: https://home.wvlegislature.gov/jeff-campbell-takes-oath-of-office/; He was a Democrat from Lewisburg for district 42, appointed 2017-11-09: https://blog.wvlegislature.gov/swearing-in-ceremony/2018/12/19/delegate-jeff-campbell-sworn-into-office/)

### WY merge, December 2026

- `wy` `chuck` `gray`: 11bc0b6a into fc4a66ba (candidate profile for secretary of state covers his service as House member and later statewide run https://cowboystatedaily.com/2022/08/15/candidate-profile-secretary-of-state-candidate-chuck-gray/; one biography covers House District 57 and secretary of state https://en.wikipedia.org/wiki/Chuck_Gray_(Wyoming_politician))
- `wy` `dan` `laursen`: f3ae6a07 into 982cdb50 (birth_date 1960-03-09)
- `wy` `david` `northrup`: b6a82760 into d7089cdb (birth_date 1961-03-06)
- `wy` `edward` `buchanan`: a00fbae0 into 30b24955 (secretary of state Edward Buchanan "is the former Speaker of the Wyoming House" https://nass.org/node/1344; House District 4 member Edward Buchanan was Speaker 2011-2012 https://web.wyoleg.gov/LsoService/api/legislator/887)
- `wy` `eric` `barlow`: d54d2b39 into afa67bb0 (birth_date 1966-05-08)

### No longer duplicates, December 2026

Fixed by earlier commits:

- `ak` `mike` `dunleavy`
- `al` `mack` `butler`
- `al` `steve` `marshall`
- `ar` `leslie` `rutledge`
- `ar` `tim` `griffin`
- `co` `janice` `rich`
- `co` `julie` `mccluskie`
- `fl` `anne` `gerwig`
- `fl` `kaylee` `tuck`
- `fl` `lawrence` `mcclure`
- `fl` `linda` `chaney`
- `fl` `mike` `giallombardo`
- `fl` `rosalind` `osgood`
- `fl` `wyman` `duggan`
- `ga` `scott` `hilton`
- `hi` `carol` `fukunaga`
- `ia` `charlie` `mcclintock`
- `il` `kimberly` `du buclet`
- `il` `mary` `edly-allen`
- `la` `regina` `barrow`
- `ma` `andrea` `campbell`
- `md` `mary-dulany` `james`
- `mo` `mike` `parson`
- `mo` `nick` `schroer`
- `mo` `travis` `fitzwater`
- `mt` `forrest` `mandeville`
- `nd` `michael` `howe`
- `ne` `merv` `riepe`
- `nh` `gary` `daniels`
- `pa` `roni` `green`
- `ri` `gregg` `amore`
- `sd` `tim` `goodwin`
- `tx` `george` `fuller`
- `tx` `jane` `nelson`
- `us` `marlin` `stutzman`
- `ut` `spencer` `cox`
- `vt` `phil` `scott`
- `vt` `sarah` `copeland hanzas`
