# 顧問筆記（每次對話開頭先讀，結尾更新）

雲端（手機）版的 Claude 每次開新對話都不記得之前的事，靠這份筆記接續。
只寫策略與決定；不要寫個人資料或金鑰（repo 是公開的）。

## 本週（第 2 週，10/26–11/1）

### 誰是懂球帝 vs 永吉路懂球帝
- 10/30 17:14 截圖：6 勝 4 敗 1 平（FGM 139 平）。週四對手爆發：籃板 133-149、助攻 101-106 反超。
- 已做：Buzelis → Diabaté（10/28）、Sarr → Jaylen Wells（10/29）、Edey → Grayson Allen、Wells → Ayo Dosunmu（10/30 17:30 前）。Adds 6/8。
- 11/2 強力衝擊二連冠提案：Garland + Kel'el Ware 換 D. White + Diabaté。模擬（1500 次）贏尚恩 77% → 79%、例行賽 59% → 53%，在誤差內＝打平。建議拒絕（沒好處、White 的 FT%／抄截／阻攻符合打尚恩的方向，Garland TO 多）。
- 拒絕交易：桐生一馬用 Edgecombe + Kawhi + Randle 換 Brunson + Bam。
- 10/30 17:15 計劃（plan.py＋模擬：照做贏 97%，不換 78%）：
  ① 今天～台北 10/31 07:00 前：Edey → Grayson Allen（CHA，週五週六）、Wells → Ayo Dosunmu（MIN，週五週六）。Edey、Wells 週五都沒賽，現在就能換。
  ② 週日（週六打完後、台北 11/2 09:00 前）：Diabaté → Brandin Podziemski（GSW）、Camara → Draymond Green（GSW，補籃板）。
  plan.py 又建議放 Dylan Harper，不採用（潛力新秀；換 Camara 勝率一樣 97%）。
- 搖擺：3PTM（不換 44%）、REB（54%）、FGM；FT%、TO 必輸。
- 對手陣容（10/29）：Curry、RJ Barrett、Dejounte Murray、Saddiq Bey、Jalen Johnson、Achiuwa、Jokić、Jarrett Allen、Kyrie、
  Robert Williams III（膝，DTD）、Wiggins、Markkanen（腕，DTD）、Jalen Smith（手指，DTD）、Paul George；IL Banchero。

- 10/30 17:35 換完後模擬：不再換 93%（預測 9-2）；週日照計劃換 97%。週六要把板凳的 Wemby、Fox、Harper、Camara 移上先發（週六 8 人有賽）。

- 10/31 13:43 截圖（美東週五打完）：6 勝 5 敗。REB 193-190 反超；3PTM 53-55、3PT%、AST 138-149 被反超。plan.py 預測 9-2；不換 78%，週日照計劃 94%。
  週日計劃不變：Diabaté → Podziemski、Camara → Draymond Green（94%；plan.py 又建議放 Harper 換 Queta，一樣 94%，不採用）。

- ⚠️ 11/1 17:35：Draymond Green 美東週日休兵（背，O），Curry 也休（對手少一個射手）。改成 Allen → Neemias Queta（BOS，11/2 04:30 @ORL；M. Robinson 掛 Q 休兵，Queta 可能多打）。週一 LeBron 回來前釋出 Queta。
- ✅ 11/1 17:00 最終：LeBron（背，DTD，美東週六 B2B 缺陣，預計 11/2 回）移進 IL → 空出一個名單位。
  ① 簽 Podziemski，不用釋出；② Allen → Draymond（週日 1 場租用）；③ 週一 LeBron 回來前釋出 Draymond（釋出不算 add），把 LeBron 移回。
  長期模擬（rival，700 次，含每週串流 6 場）：放 Allen 89%／放 Diabaté 92%／放 Camara 88%／放 Draymond 93%——Allen 和 Diabaté 長期其實差不多（在誤差內），
  我先前說「Diabaté 長期價值高很多」講得太滿，已向使用者更正。
- 11/1 16:40 改計劃：週日放 Grayson Allen（不是 Diabaté）→ Podziemski，Camara → Draymond。Allen 本週已打完、本季 FG% .400 REB 3.0；Diabaté 本季 9.3 分 9.8 籃板 1.8 抄截 FG% .622，是籃板來源，保留（keep）。本週勝率三種放法都 96%。
- 10/31 19:50 新 FA 截圖：計劃不變（Podziemski、Draymond 都還是純 FA；週日 94%）。Draymond 被搶走就改 Queta（BOS，同 94%）。已用 save_plan 記進作戰卡，keep=Harper。

- ✅ 11/1 17:40 已做：+Podziemski（空位）、Allen → Queta。Adds 8/8 用完。週日先發 White、Podziemski、Reaves、WCJ、Queta 都在先發。
- 週一（台北 11/3 08:30 七六人開打前）：釋出 Queta、LeBron 移出 IL。長期模擬（500 次）：放 Queta 81%、放 Diabaté 80%（打平）、放 Camara 73%、放 Podziemski 73%、放 Dosunmu 76%、放 WCJ 74%。

### baek's Grand League vs LALA好
- 10/30 17:13 截圖：4 勝 5 敗。贏 FG%(.446-.444)、FT%、3PTM(44-42)、BLK(18-17)；輸 PTS(352-368)、REB(96-124)、AST(84-92)、ST(20-22)、TO。Adds 已用 2/4。
- 已做：Mitchell Robinson → Saddiq Bey（10/28）、Ayton → Scotty Pippen Jr.（10/29）、Pippen → Isaiah Jackson（10/30）。Adds 3/4。
- 拒絕交易：安卓·伊古達拉用 Jerami Grant 換 Dosunmu。
- Luka 10/30 已不在 ESPN 傷病名單（健康）。對手 Morant 腿後肌 DTD（預計 10/31）。
- 10/30 17:15 計劃（模擬：照做贏 96%，不換 89%；plan.py 預測 7-2）：
  ① 今天～台北 10/31 08:00 前：Pippen → Isaiah Jackson（LAC C，週五＋週日；補 FG%、BLK、ST）。plan.py 原本建議 Keaton Wagler，但他命中率 .316，Jackson 讓 FG% 贏面 48%→63%。
  ② 週日（週六打完後、台北 11/2 09:00 前）：Bey → Draymond Green（GSW）。
- 10/30 17:35 換完後模擬：不再換 91%（預測 7-2）；週日 Bey → Draymond Green 96%。週六要把板凳的 Turner、NAW、Bey 移上先發（週六 7 人有賽）。
- 10/31 13:43 截圖：5 勝 4 敗（FG% .446-.447 幾乎平手）。預測 7-2，本週贏約 100%。週日 Bey → Draymond Green 照做。
- ⚠️ 11/1 17:35：Draymond 週日休兵，改用空位簽 Ja'Kobe Walter（TOR，可有可無，本週已近 100%）；週一 Embiid 回來前釋出。
- ✅ 11/1 17:00：Embiid（腳，DTD，預計 11/2 回）移進 IL → 空出名單位，直接簽 Draymond 不用釋出 Bey；週一 Embiid 回來前再釋出一人（大概是 Draymond）。
- 10/31 19:50 新 FA 截圖：Bey → Draymond Green 不變（save_plan 已記）；備案 De'Anthony Melton。
- ✅ 11/1 17:40 已做：+Ja'Kobe Walter（空位）。Adds 4/4 用完。
- 週一（台北 11/3 08:30 前）：釋出 Walter、Embiid 移出 IL。長期模擬（400 次）放 Walter 勝率最高（.593），其次放 Jackson／Dosunmu（.587），放 Bey .578、Kyshawn .582。
- 搖擺：FG%、ST、BLK；REB 大概輸；TO 放棄。
- 對手陣容（10/29）：Morant、Avdija、Kyrie、Brandon Miller、Buzelis、Anthony Black、Clingan、Gobert、Lillard、Fox、Giddey、Rollins、Jalen Green；IL Edey、Banchero、Nurkić。

## 第 3 週（11/2–11/8）作戰計劃（11/2 16:30 定案，FA 截圖 11/2 16:05）
- ⚠️ 11/2 16:05 截圖：Queta、Walter 還在、LeBron／Embiid 還在 IL（LeBron 健康、Embiid Q）→ 名單不合法，要先處理才能 Add。
- ✅ 11/2 16:19：IL 已處理（Queta、Walter 已放；LeBron、Embiid 回陣容），週一先發正確（懂球帝 Harper、White、Podziemski、Diabaté 坐板凳；baek's Bey、Jackson、DeRozan 坐板凳）。
- 11/2 交易後本週模擬（假設 11/4 生效）：原計劃（Brooks→Holiday→Turner）仍 92%，REB 68%→44%、3PTM 55%→70%、FG% 60%→51%；改長人接力 Brooks→Edey→Sharpe 91%（REB 58%）。維持原計劃，REB 變搖擺不硬拚。
- ✅ 11/2 16:31 已接受 Sun 交易並選定放 Diabaté；Yahoo 顯示 11/4 處理（聯盟投票中，3 票否決）。成交時放 Diabaté（Dosunmu 留著當串流位，週四照計劃換 Brooks）。
- 11/2 Sun 提案：Norman Powell + Ryan Rollins 換 WCJ（誰是懂球帝）。模擬（1500 次、含串流）贏尚恩 79% → 86%（Rollins 直接放）／91%（留 Rollins、放 Diabaté）。建議接受。
  2 換 1 要多放一人：Diabaté 或 Dosunmu 二選一；建議放 Diabaté、Dosunmu 繼續當串流位（留 Diabaté 就得放棄週四起的串流接力）。
- Fox vs Harper：本季 Fox 16.5/4.8/7.0、1.5 抄、FG% .576；Harper 18.5/5.5/4.8、FG% .473、FT% .895、TO 少；長期模型 Fox 排 65、Harper 158。本週搖擺 FG% → Fox 先發。
### 誰是懂球帝 vs Justin（不換 84%，照計劃 92%）
- 現在：Drop Queta、LeBron 移出 IL。週一先發坐板凳：White、Harper、Diabaté、Podziemski（最晚 11/3 08:00）。週三坐板凳：Harper、Diabaté。
- 串流位 Dosunmu 接力（3 adds）：① 11/5（四）中午後～11/6 10:00 前 Dosunmu → Dillon Brooks（PHX 四六）
  ② 11/6 13:00 後～11/7 11:00 前 Brooks → Jrue Holiday（POR 五六）③ 11/8 14:00 後～11/9 09:00 前 Holiday → Myles Turner（MIL 日，阻攻）。
- 比較過：Brooks→Sarr→Gafford 89%、Brooks→Edey→Sharpe 88%（籃板 80% 但三分 40%）；再加 Diabaté 第 2 位 92%（不划算、使用者想留）。
- 搖擺：3PTM 55%、3PT% 39%、FG% 60%；TO 必輸。剩 5 adds 不用（沒有可放的人）。
### baek's vs 安國（不換 31%，照計劃 41%）
- 現在：Drop Walter、Embiid 移出 IL（Q，週一可能打）。週一先發坐板凳：DeRozan、Isaiah Jackson、Bey（Turner 上，搶阻攻）。
- 串流位 Jackson 接力（2 adds）：① 11/5 14:00 後～11/6 10:00 前 Jackson → Collin Gillespie（PHX 四六，抄截 1.9、三分）② 11/8 13:00 後～11/9 10:00 前 Gillespie → Jeremiah Fears（NOP 日）。
- 比較過：再放 DeRozan 換 Melton 可到 ~49%，但整季模擬放 DeRozan 平均名次 3.4 → 5.1，不划算；Dosunmu 接力沒幫助。
- 守住 3PTM 81%、ST 74%、TO 60%、FT% 62%，再從 FG% 45%、BLK 38%、PTS 28% 拿一項就 5-4。REB、AST 放棄。

- 11/3 14:02 截圖（美東週一打完）：懂球帝 3-8（落後 FGM、FG%、3PTM、3PT%、PTS），預測 6-4-1；含交易＋接力本週約 81%（不交易 77%）。搖擺 FG% 33%、3PTM 59%、REB 47%。
  baek's 7-2（FG% .519、3PTM 34-15 大勝），不換 78%，照計劃 83–85%。最後一棒 Fears → 改 Tre Jones（FG% .515，保 FG% 領先；85% vs 83%）。

- 11/4 18:45：Sun 交易還沒處理（WCJ、Diabaté 還在）。強力衝擊二連冠又提案 Kel'el Ware 換 Diabaté → 建議拒絕：Diabaté 已綁在 Sun 交易裡（接受可能讓 Sun 交易失效）；
  改用 Dosunmu 換 Ware 模擬只有 70%（失去串流位），連放 Podziemski 留串流也是 91%，都不比現在 92% 好。
- 週三（台北 11/5 早上）先發：懂球帝改成 Diabaté、White 坐板凳（Harper、Fox 都上）——使用者質疑 Harper，模擬 15 種組合：坐 Diabaté+White 78.8% 最好、坐 Harper+Diabaté 76.8%。
  教訓：Harper 本季 18.3 分、FT% .875、TO 1.7，長期模型低估他（上季先驗拖累）；排先發要用本週模擬比較，不只看長期價值；baek's DeRozan、Bey、Jackson 坐板凳，Pritchard Q（08:30 開打）變 O 就換 Isaiah Jackson。

- 11/5 15:20 截圖（美東週三打完）：懂球帝 6-4（反超；3PTM 29-47、ST 14-20 落後，TO 41-60 大勝），預測 9-2，照計劃 95%。
  美東週三：Wemby 52 分 24 籃板 8 阻攻（三分 1/8）；Bam 35/10；Brunson、Booker 各 33；Harper 21/5 但 0 助攻；Camara 11 分 FG% .333 最差。
  baek's 6-2（FG% .530-.426、3PTM 59-28），預測 7-1-1，照計劃 96%。Luka 40 分、Embiid 26/15、Turner 12/9/6。
- 計劃不變（模擬 Brooks→Holiday→Turner 95% ≈ 改 Gafford 94%）。Sun 交易 11/5 15:27 截圖顯示沒有處理（WCJ、Diabaté 還在），✅ 確認被聯盟投票否決（Vetoed）。
- 11/5 改計劃：串流位改用 Diabaté（本週 97% vs 用 Dosunmu 94%；長期打平），Dosunmu 保留。

- ✅ 11/5 18:57：懂球帝 Diabaté → Brooks（adds 1/8）；baek's Jackson → Gillespie、DeRozan 進 IL（背痙攣，預計 11/7 回）（adds 1/4）。
- baek's 空出名單位：簽 Day'Ron Sharpe（BKN 六日，補 REB/ST；97% vs 不簽 94%）。週五我方 10 人有賽已滿，週六只 5 人。
  週日：DeRozan 若已恢復（IL 資格消失）→ 放 Gillespie、DeRozan 移出 IL（不簽 Tre Jones）；若仍 O → Gillespie → Tre Jones。
- ✅ 11/5 19:10 使用者已照第一版簽 Sharpe（adds 2/4），Draymond 方案作廢（多 0.7%，不值得再放人）。教訓：已經叫使用者做的動作，改計劃前先確認他做了沒。
- （作廢）11/5 19:20 改：baek's 空位先簽 Draymond（GSW 週四、六），週六 Draymond → Sharpe，週日 Gillespie → Tre Jones（98.1% vs 97.4%，用完 4 adds）。
  懂球帝不多串：Camara→Gillespie→Sarr 本週 98.4% vs 97.4%，但要永久放 Camara（長期價值高），不划算。
- 交易被否決的影響（rival，1500 次）：贏尚恩現在約 82%，交易成功約 94%（差 12%）。

- 11/6 14:20 截圖（美東週四打完）：懂球帝 8-3（不換 99%）；baek's 5-4（被追近，AST 90-104、ST 26-28、REB 129-133 落後，不換 89%）。
  週四：WCJ 27 分 13 籃板 10-12（超爆）、Brooks 24 分 4 三分 2 抄、Booker 30/8 助/3 抄、Bam 18/10、Podziemski 9/6 普通；Gillespie 6 分 2-9 但 3 抄。

- 11/6 安國（本週對手、聯盟第 1）提案：Podziemski + Randle + Anunoby + Suggs（O，膝，約 11/10）換 Luka + Turner。
  整季模擬（2000 次，放 Gillespie、Sharpe）：勝率 .569 vs .571、平均名次都 3.2、贏伊古達拉都 99%＝打平 → 建議拒絕（沒好處、名單被塞滿、送 Luka 給最強隊兼本週對手）。

- ✅ 11/6 23:20：懂球帝 Brooks → Holiday（adds 2/8），週五先發 9 人有賽全上 ✓。baek's 先發 ✓（Pritchard、AD 都 Q，08:00 開打前看）。
- ⚠️ DeRozan 由 O 改 Q（還在 IL）→ IL 資格可能失效、鎖住 Add/Drop。改計劃：現在就放 Gillespie、DeRozan 移出 IL（DEN 週六有賽，DeRozan > Gillespie）。週日 Tre Jones 那筆取消，剩 2 adds 週日再看。

- 11/7 20:25：懂球帝 8-2（1 平），baek's 5-4。baek's 已放 Gillespie、DeRozan 回陣容；AD 掛 O（腳踝）移進 IL → 空 1 個名單位。
  週五表現：懂球帝 Wemby 30/14、White 18 分 4 三分 5 助、Camara 18 分 4 三分、Harper 19、Holiday 12/7 助；LeBron 3-12、Reaves 8-22 偏差。
  baek's Luka 53 分、Kyshawn 33、NAW 28（10-10 罰球）、LaMelo 22/8 助、Dosunmu 26；Embiid 0-9、Turner 0-7 很差。對手 McDaniels 23、Acuff 22/8 助、Harden 17、Tatum 34/9 助（兩聯盟對手都有）。
- 週六計劃：懂球帝 Booker 在板凳要移上先發（換 Reaves 或 LeBron，他們週六沒賽）。baek's 空位簽 Cameron Johnson（DEN 週六，89.4% vs 不簽 85%）——11/7 21:00 作廢：AD 改 Q，移回陣容（WAS 週六有賽）；若已簽 Johnson 就放 Johnson。
  ⚠️ 位置限制：週六 9 人有賽但 6 個是後衛（Brunson、Booker、Fox、Harper、Podziemski、Holiday），後衛能放的只有 PG/SG/G/UTIL/UTIL 5 格，SF/PF/F 只有 Camara → Podziemski 坐板凳。
  教訓：排先發要看位置，不只看人數（Yahoo 位置：PG,SG,G,SF,PF,F,C,C,UTIL,UTIL）。串流挑人時優先補 SF/PF。
  週日：懂球帝 Holiday → Myles Turner；baek's 剩 1 add，週日看 FA 再決定。

- ✅ 11/8 全面檢查，找到並修正 3 個錯誤：①季末模擬從 10/26 開始，把已算進戰績的第 2 週又模擬一次、對手週次也錯位 → 改成從 sim_from（11/2）開始，第 3 週用目前比分（fixed_results）；
  ②11/8 早上的基準把 Holiday 和 Dosunmu 都拿掉（少算一人），62% 是錯的；③league_rosters 我方陣容沒同步（還有 Brooks、Gillespie）。
  修正後 10000 次：不交易 贏尚恩 94%、冠軍 64%；WCJ+Harper→Siakam+Rollins 98%、冠軍 76%、平均名次 2.1→1.3。
  敏感度（3000 次）：每週串流 3 場 73%→89%、不串流 32%→57%、先驗 8 場 99%→99%、40 場 90%→97%——交易在每種假設下都更好。
- （已作廢）11/8 更正：11/5「交易被否決後贏尚恩 82%」又多算了一個名單位（14 人＋串流），正確約 62%（2000 次）。
- 11/8 Sun 交易選項（rival 2000 次，基準 62%）：斑馬→Murray+Şengün+Siakam 82%（要放 Podziemski、WCJ）、斑馬→Murray+Durant 75%、斑馬→Murray+Şengün 69%；
  不動斑馬：Harper→Siakam 79%、Fox→Şengün 78%、Camara→Siakam 73%。Durant+Şengün／Embiid 組合都比不換差。
- 11/8 Sun 二對二方案（1200 次，基準 61%）：WCJ+Harper→Şengün+Rollins 85%、WCJ+Harper→Siakam+Rollins 84%、WCJ+Camara→Şengün+Rollins 80%；White→Siakam 62%（沒用）。
  說服點：Sun 弱 REB/ST/BLK/FG%（所以想要斑馬）→ WCJ 補籃板命中率；Harper 是新秀有潛力；Rollins 是他的板凳。Şengün 排名 24，太貴可能談不成，Siakam 版較實際。
- 11/8 Sun（懂球帝第 1 名）私下問 Wembanyama 能不能交易 → 建議不賣（全隊價值第一、遠超第二名，且 Sun 是奪冠最大對手）。真的開出具體條件再評估。

- 11/8 全聯盟交易比較（WCJ+Harper 換二，10000 次，基準不交易 91%／冠軍 29%）：
  桐生 Clingan+Lendeborg 98%／冠軍 58%（最好）、桐生 Clingan+Miles Bridges 98%／53%、永吉路 Jalen Johnson+Wiggins 98%／49%、Sun Siakam+Rollins 97%／48%。
  3000 次：強力 Amen+D.Murray 97%／38%、強力 McDaniels+Amen 96%、永吉路 J.Allen+Garland 96%、Justin Jabari+Coward 97%、西瓜 Barnes/Anunoby+Hartenstein 91–93%（沒用）。
  雙方角度（2000 次，對方勝率變化／我冠軍）：Sun Harper→Siakam −.018／47%；Sun WCJ+Harper→Siakam+Rollins −.027／49%；桐生 Zubac+M.Bridges −.011／38%；
  桐生 Clingan+Giddey −.029／45%；桐生 Clingan+Lendeborg −.045／60%；永吉路 JJ+Wiggins −.041／48%；Justin Jabari+Coward −.026／42%；強力 Amen+D.Murray 季後賽 52→27%（不可能）。
  Sun 不缺後衛（Murray、NAW、Lillard、Quickley、Rollins、Powell、Morant），缺的是籃板／阻攻／FG%（長人）。Harper 對他的賣點只有「新秀」；WCJ 才是他需要的位置。
  WCJ→Siakam 一換一：Sun −.023／我冠軍 40%；WCJ+Harper→Siakam+Rollins：Sun −.027／我 49%（後衛換後衛、長人換長人，最合 Sun 的需求）。
  ❌ 11/9 Sun 回覆：Siakam 不可能換。→ 改提他 11/2 自己開過的 WCJ → Powell + Rollins（當時被聯盟否決）：4000 次 贏尚恩 91%→95%、冠軍 30%→43%（放 Camara；放 Dosunmu 則 93%／37%）。
  第 4 週 vs 強力：計劃（Brooks→Edey）82%、不換 75%；強力 FG%、REB 偏強，我 3PTM、PTS、FGM 強。強力 11/9 撿了 Saddiq Bey（放誰未知）。
  ✅ 11/9 23:40 更正：Zubac 本季只打 20 分鐘（7.6 分 8.6 板，模型靠上季撐分數）→ 改提 WCJ+Harper → Clingan+Miles Bridges（我冠軍 51%、贏尚恩 97%；桐生 .563→.531 仍 98% 季後賽）。
  說服點：桐生中鋒有 Duren、Clingan、Zubac 三個，Clingan 可割捨；換到 WCJ（本季 14.8/9.6、FG% .630）＋健康後衛 Harper。被拒退 Clingan+Giddey；再拒就停。
  （作廢）11/9 23:20 決定：改找桐生 WCJ+Harper → Zubac+Miles Bridges（2000 次：桐生 .563→.552 損失最小；我 冠軍 32→41%、贏尚恩 90→95%；Clingan+Giddey 幾乎一樣 42%/97% 但他損失大一倍）。
  說服點：Edwards（12/21）、Haliburton 都傷，他缺健康後衛；WCJ 換 Zubac 是中鋒換中鋒且 WCJ 正熱。還價上限：Clingan+Miles Bridges（冠軍 51%）。
  （舊）交易順序（11/9）：① Sun WCJ→Powell+Rollins → ② 桐生 WCJ+Harper→Clingan+Giddey（對他 −.029、我冠軍 45%）→ ③ 桐生 Zubac+M.Bridges（最好談、幫助小）。一次只送一筆，免得兩筆同時成交。
  ✅✅ 11/8 最終決定（不再更改）：跟 Sun 提 WCJ+Harper → Siakam+Rollins。Sun 拒絕才退 Harper→Siakam；其他隊不主動找。對方要求加 Fox/Camara/Booker 等主力一律先回報再算。
  （舊）建議：先找 Sun 談 Harper→Siakam 一換一（對他傷害最小、對我幫助接近最大、名單不用調整），不成再提 2 換 2；備案桐生 Clingan+Giddey／Zubac+M.Bridges。
  ⚠️ 更正：桐生不是在重建——Edwards、Kawhi、Haliburton 傷癒後模擬他會到第 2–3 名（勝率 .547）。從他角度：Clingan+Lendeborg 讓他 .547→.502、季後賽 99%→86%，理性不會接受；
  Clingan+M.Bridges .510；Zubac+M.Bridges 只降到 .535（對他較能接受，但對我幫助也小）。模型裡對我好的交易幾乎都對對方不利，能成交靠對方看重的點（新秀、名氣、位置需求、最近手感）。
- 11/8 15:20 補上 Justin 陣容（VanVleet、Trae、A. Black、Jabari、Jaquez、Mobley、Sharpe、Jerome、N. Marshall＋板凳 Giannis、Acuff、LaVine、Coward、Tatum；IL Hart、Holmgren、Nurkić）→ 8 隊全部最新。
  10000 次：不交易 91%／冠軍 29%；WCJ+Harper→Siakam+Rollins 97%／冠軍 47%／平均名次 3.6→2.2。
- 11/8 15:00 同步：6 隊最新陣容（Justin 沒截，用 11/1 版、拿掉 Mara）、正式戰績、本週 4 場比分。強力衝擊二連冠變強：簽了 Diabaté、換來 Mara、D. Murray、Amen Thompson，戰績 15-7。尚恩本週 0 adds。
  重算（10000 次）：不交易 贏尚恩 90%、冠軍 32%；WCJ+Harper→Siakam+Rollins 97%、冠軍 48%、平均名次 3.5→2.2。
  3000 次：Harper→Siakam 96%、Fox→Şengün 96%、WCJ+Harper→Şengün+Rollins 97%（冠軍 53%）。
- 本週：懂球帝 8-3（預測 8-2-1、~100%），週日 Holiday → Myles Turner 照做。baek's 5-4（74%），週日不加人（加人反而拉低 TO、FT%）；REB、AST、ST 大概輸，靠 FG%、3PTM、PTS、BLK＋TO 52% 拿 5-4。

## 第 4 週（11/9–11/15）
- 懂球帝 vs 強力衝擊二連冠（15-7，變強）；baek's vs 柏毅's Nice Team。
- 11/8 16:05：懂球帝 Holiday → Myles Turner 已做（adds 3/8）；FA 截圖 11/8 已存。
- ✅ 11/9 20:50 新 FA 截圖後定案（窮舉 1–2 人接力＋模擬 3000–4000 次）：
  懂球帝 不換 73%／只週四 Turner→Gafford 77%／**週一 Turner→Brooks、週五 Brooks→Edey 81%**（採用）。
  baek's 不換 87%／**週一 Sharpe→Gillespie、週三～四 Gillespie→Santi Aldama 93%**（採用，破例平日用 adds，39→42 場）。
- （作廢）懂球帝：Braun 11/9 掛 Q（小腿／生病）→ 改計劃：週四 Turner → Daniel Gafford（DAL 四六日），一次 add 48 場（只留 Turner 47）。每天有賽 6/8/10/3/9/2/9。
- 11/9 baek's vs 柏毅's（3-15 墊底，Wemby、Lendeborg、Dybantsa、Kuminga…，Edwards O）。AD 改 Q 已移出 IL（13 人滿）；Knueppel 再評估 4 週（約 12/12），續放 IL。
  Luka 週一 O（下背）→ 週一 Luka 坐板凳、AD 進先發。每天有賽 7/3/9/5/4/5/8，週二只 3 人。FA 名單是 11/2 的，要新截圖。
- baek's：11/8 AD 又 O（腳踝）→ 移進 IL，空出名單位；今晚不簽人（模擬加人會拉低 TO/FT%）。Knueppel 回來時直接用這個空位移出 IL，不用放人。等週一 FA 截圖排第 4 週。

- 11/9 第 3 週結束戰績：懂球帝 我 21-11-1 第 2（強力 22-10-1 第 1；Sun 改名「傳奇lue教練」21-12）；尚恩 12-20-1 第 6。
  baek's 我 15-11-1 第 6；伊古達拉 8-18-1 第 10。
  季末模擬（10000 次，修正：sim_from 11/9、剩 16／17 期）：懂球帝 贏尚恩 90%（不串流 64%）、冠軍 31%；baek's 贏伊古達拉 100%、冠軍 10%、平均第 3.5 名。

- 11/10 18:45（美東週一打完）：懂球帝 8-3（Wemby 40 分 11 板 9 阻、Booker 32、Podz 25／5 三分、Harper 17、Fox 15／9 板；Brooks 3-14 差），計劃 Brooks→Edey 90%。
  baek's 2-5（柏毅 FG% .559、BLK 13）但 AD 44／13、Luka 32／10 助；計劃 Gillespie→Aldama 88%。Reaves Q（11/11）、對手 Diabaté Q。

- 11/10 baek's 改計劃：週五 Gillespie→Kris Dunn、週六 Dunn→Aldama（91%、平均 5.7-3.1）優於週三換 Aldama（87%）；多放 Bey 換長人反而更差。FG%（~20%）、BLK（~33%）是結構性弱點，柏毅有 Wemby。

- 11/11 19:10（美東週二打完）：懂球帝 9-2（85%，照計劃 88%）；baek's 6-3（79%，照計劃 91%）。BOS 123-101 贏 PHI（George 36）。
  週二：懂球帝 Brunson 23、Booker 17、Bam 11/8/4 抄 2 阻但 1-8、WCJ 11 板 3 阻、Brooks 又 4-12；baek's Pritchard 18（4 三分）、Gillespie 12/8 助、Embiid 2-9、Turner 1-7。
  搖擺：懂球帝 AST、ST、REB；baek's REB、ST。

- 11/12 13:50：懂球帝 11-0（95%）；週三 Harper 18/10 助/4 抄、White 19/7 助/4 阻、Brunson 27、Wemby 32/5 阻、Podz 22。baek's 5-3（ST 平；不換 67%，照計劃見 App），Kyshawn 25（5 三分）、Luka 32、AD 21/13。

- 11/12：桐生拒絕 WCJ+Harper→Clingan+M.Bridges。交易暫停，主力靠串流（贏尚恩約 90%）。
- 11/12 懂球帝新規則：掛 Q、P 的人也能放 IL（IL 3 格，目前用 2：J. Williams、Wallace）→ 有人掛 Q 時可移進 IL、空出名單位多串一人；他恢復後要先放一人才能移回。
- ⚠️ 11/12 漏算：美東週三 Brooks、Gillespie 都沒賽（PHX 一二四日），當時可以在週二晚上換成 Ja'Kobe Walter（TOR 三四都有賽、兩聯盟都是 FA），各多 1 場、不多用 adds。
  原因：接力只在週一排一次，之後沒有每天重算。改進：每次同步都重跑「串流位接力」窮舉，檢查明天串流位有沒有比賽。

- 11/12 14:10 懂球帝：Reaves Q、LAL 週日才有賽 → Reaves 移 IL（新規則），空位簽 Daniel Gafford（DAL 四六日）；週日 LAL 開打前放 Gafford、Reaves 移回。模擬 96.9%→98%+。
  baek's 週四不加人：IL 只收 O（Luka／Turner／Embiid 都 Q），串流位 Gillespie 週四有賽，加人要永久放主力不划算。

- 11/12 11:34 John Collins 也被永吉路簽走 → 改簽 Gillespie（PHX 週四、日，11-0 14.9%；Morez Johnson Jr. 15.7% 但掛 P）。
- 11/12 11:33 Gafford 被傳奇lue教練（Sun）簽走 → 空位改簽 John Collins（DET 週四、六，11-0 19.3%）。
- 11/12 使用者想衝 11-0：計劃 Gafford＋Brooks→Edey 11-0 機率 15%；加週日 Edey→CJ McCollum 19%（贏 99.6%）。最弱項 ST 64%、3PT% 61%。週日 Reaves 回來前放 Gafford。

- 11/13 18:25：懂球帝 10-1（REB 127-142 被反超，模擬追回只剩 ~3%，11-0 已無望 <1%），本週贏 98%。baek's 6-3（贏 FT%、3PTM、PTS、REB、AST、ST）。計劃照舊。
- 11/13 晚：Edey 掛 O → 取消 Brooks→Edey。改 **週五 Brooks→Tre Jones（CHI，週五 ATL、週六 @MIN；台北 11/14 09:00 前）**，週日 Tre Jones→CJ McCollum。模擬（6000 次）：不換 97.0%、Tre Jones 98.0%（ST 72%）、Derrick Jones Jr. 98.0%、Derik Queen 97.8%、Stewart 97.6%、Portis 97.3%。REB 怎麼換都只剩 1–3%。
- 11/14 16:00（美東週五打完）：懂球帝 **11-0**（REB 176-174 追回；Bam 37 分 14 板、Brunson 33 分 11 助）。但對手剩 11 場、我剩 7 場，模擬 REB 只剩 5%、AST 60%、3PT% 66%，本週贏 ~100%，11-0 機率 2%。
  計劃改成：週六 DAL 開打前（台北 11/15 08:30）串流位（Brooks，若週五已換成 Tre Jones 就放 Tre Jones）→ **Santi Aldama**（DAL 週六週日，搶籃板），11-0 機率 2%→6%、REB 15%。McCollum 接力取消。備案 Risacher（DAL）。週日 Reaves 從 IL 回來補空位（Gillespie 沒簽）。
  baek's 6-3（輸 FG% .441/.471、BLK 18-27、TO），贏 99%。Gillespie（若已換 Kris Dunn 就放 Dunn）→ Santi Aldama，台北 11/15 08:30 前。Dosunmu 不放。
- 11/14 使用者要「死守 11-0」→ 週六一次堆長人（模擬 8000 次）：只換 Aldama 6.5%；＋空位 Claxton 14.5%；＋Camara→Julian Reese 25%；＋WCJ→Portis **34%**（REB 69%、AST 85%、3PT% 61% 變最弱項）。
  採用：串流位→Aldama、IL 空位→Claxton（週六打完、週日 Reaves 回來前放掉）、Camara→Reese、WCJ→Portis，全部台北 11/15 08:00 前（NOP 08:00 開打）。Podziemski（全聯盟第 46）不放。
  代價：Camara（第 88）、WCJ（第 86）進 waiver，可能被撿走；本週共用 7 次 adds。被簽走的備案：Gafford、Aaron Gordon、Risacher。keep 改成 Dosunmu、Podziemski、Harper。
- 11/14 晚 **撤回 Camara→Reese、WCJ→Portis**：使用者指正「死守 11-0 不能毀後面賽季」。Camara、WCJ 是先發級長期戰力，為一週一個比項放掉、還可能被 waiver 撿走，不划算。教訓：衝單週比項時，不釋出 keep／長期價值高的人，只用串流位和空位。
  最終計劃：串流位→Aldama、空位→Claxton（11-0 約 14.5%、REB 31%、AST 78%）；週日 Reaves 回來前放 Claxton。keep 恢復 Camara、WCJ。
- 11/14 20:52 陣容截圖：懂球帝週五已 Brooks→Tre Jones，Gillespie 也簽了（占 Reaves 的 IL 空位，名單 14 人滿）。baek's 已 Gillespie→Kris Dunn（adds 2/4）。
  **定案（同一套：串流位換人，不動主力）**：懂球帝 Gillespie→Aldama（08:30 前）、Tre Jones→Claxton（09:00 前），週日放 Claxton、Reaves 回先發 → 11-0 14.3%、REB 32%、AST 77%、本週贏 100%。baek's Dunn→Aldama（08:30 前）。
- 11/14 21:08 Claxton 被 Justin 簽走 → 改 **Tre Jones→Julian Reese**（NOP，週六 08:00 開打前；週日放 Reese、Reaves 回）：11-0 13.1%、REB 30%。備案 Portis 12.2%、Danny Wolf 12.3%、Gafford 12.7%（多半已被簽）；不換保留 Tre Jones 9.7%。
- 11/15（美東週六打完）：已簽 Aldama、Reese（放 Gillespie、Tre Jones）；Reaves 變 **O**，留在 IL。Yahoo 8-2(-1)，ESPN 估 9-2（REB 186-188、AST 140-150 落後，3PT% .361/.360）。
  週日計劃：**Reese→Neemias Queta**（BOS，台北 11/16 07:00 前）→ 平均 9.58 勝、REB 38%、AST 78%、3PT% 43%；備案 Kel'el Ware（MIL 09:00）。
  baek's：Dunn→Aldama 已做；Embiid O 移 IL，名單空一格、adds 3/4 → **簽 Mitchell Robinson**（BOS 07:00，排 UTIL）。FG% 10%→13%、BLK 已輸、本週贏 100%。Embiid 恢復後要立刻移出 IL。

## 宿敵監控（10/30 截圖）
- 誰是懂球帝「尚恩·李文斯頓」（第 1 週 5-6-0、8 隊第 6）：Luka、Cade Cunningham、Pritchard、Mikal Bridges、Avdija、Dyson Daniels、Sabonis、Gobert、Coby White（O）、Okongwu；
  板凳 Harden、Peyton Watson、Zion、Herro；IL Knueppel。第 2 週對 Justin（8-3 第 1）目前 8-3 領先，但模擬只有 48% 贏（對手剩餘場次多）。
  長處 BLK、FG%、ST、AST（長人多）；弱點 FT%、3PTM、3PT%。對上他時主攻罰球、三分。
- baek's Grand League「安卓·伊古達拉」（3-6-0、12 隊第 10）：SGA、Cade Cunningham、Vassell、Quentin Grimes、Jerami Grant、Tari Eason、Kalkbrenner、Hartenstein、Reed Sheppard（O）、Poeltl；
  板凳 Camara、Champagnie；IL Duren（O）。第 2 週對溜馬三劍客 4-5，模擬只有 15% 贏。
  除了 SGA、Cade 之外很薄，PTS/REB/AST 量不夠；長處 FG%、FT%、TO。曾想用 Grant 換 Dosunmu，可能還會找交易。

- 10/30 季末強弱初估（ESPN 全季賽程、上季 20 場先驗、每日先發上限、傷病回歸日；兩隊陣容固定、不算串流）：
  誰是懂球帝 我 vs 尚恩 每週贏約 40%（5.1-5.7；我強 FT%、TO、BLK，弱 REB 15%、AST 14%）；
  baek's 我 vs 伊古達拉 每週贏約 90%。要做全聯盟季末排名，需要使用者提供：每隊陣容、戰績表、賽程（每週對手）、季後賽／All-Star 週設定。

- 10/30 誰是懂球帝全聯盟季末預測（season.py，2000 次，上季先驗 8/20/40 場結果都差不多）：
  Sun 最強（勝率 .60、冠軍 ~40%）、尚恩第 2（.57、冠軍 ~20%）、永吉路 .50、我 .48–.49 排第 4–5、進季後賽 80–85%、冠軍 17–20%
  （季後賽時 Jalen Williams、Cason Wallace 回來，所以奪冠機率比排名高）。我的弱項：REB（對全聯盟只贏 24%）、FG%、FGM、3PT%；強項 BLK、FT%、AST、TO。
  Justin 目前 8-3 第 1，但模擬掉到 6–7 名（Giannis、Tatum 之外偏弱）。

- 10/30 baek's 季末預測（12 隊陣容齊全，2000 次）：安國 .625 第 1、冠軍 31%；我 .581 平均第 3、季後賽 100%、冠軍 17%；
  LALA好（目前 2-7）預測第 3（REB 92%、AST 89%、BLK 84%）、溜馬第 4（冠軍 25%）；無慼 8-1 預測掉到第 6；eric's 第 8（93%）；
  伊古達拉 .427 第 9–10，季後賽只有 8%。我的弱項 FG%（32%）、ST 45%、REB 51%；強項 3PTM 92%、PTS 85%、FT% 72%。補強方向：命中率高的長人。

## 🎯 終極目標（10/30 使用者定）：兩個聯盟最終名次都贏宿敵（各賭 1000）
- 假設「贏」＝季末最終名次（含季後賽）排在宿敵前面；待使用者確認賭約怎麼算。
- 模擬結果（season.py＋虛擬串流位，1500 次）：
  誰是懂球帝 vs 尚恩：不串流只有 30%；每週多串 2/4/6 場 → 44%/64%/78~80%。尚恩本週只用 1 次 add，串流是最大槓桿。
    每週空先發格約 21 格，用滿 8 adds 多打 6 場做得到。
    交易（在串流 +6 的基礎上）：Brunson→Jalen Johnson（永吉路）84%、Fox→Clingan（桐生）80%、White→Lendeborg 82%、Booker+Diabaté→Holmgren+Mobley 81%；
    Booker→Towns／Giannis 沒有明顯幫助。交易只多 2–6%，雜訊約 ±3%。
  baek's vs 伊古達拉：現況已經 99%（他季後賽只有 8%）。原則：不跟伊古達拉交易、不送他補強。
- ✅ 11/1 18:10 使用者已撤回交易。11/3 早上看 JJ 有沒有上場（ATL @IND 台北 08:30），沒事就重新提出。
- ⚠️ 11/1 18:00：Jalen Johnson 週六扭傷腳踝沒回場（ESPN DTD，預估 11/2 回，未確認）。建議先 Cancel trade，等他回來打 1–2 場確認沒事再重新提出（同樣 1 換 1）。
- ✅ 10/30 18:48 已送出 Brunson → Jalen Johnson（永吉路），等對方回覆。1 換 1、不加碼；被拒就不追。Yahoo 排名 JJ 第 20、Brunson 第 73。
- 交易提案 Brunson → Jalen Johnson（永吉路）：可以現在送。Brunson 本週最後一場是美東週五，JJ 是週六，投票期 1 天，生效時這週兩人都打完了，不影響本週。下週 JJ 4 場、Brunson 3 場。
  10/30 再驗證（兩組亂數各 1500 次）：贏尚恩 77–79% → 83–84%；REB 40%→69%、ST、BLK、AST 上升，3PTM 66%→56%、PTS、TO 下降。上季 JJ 22.5/10.3/7.9、FG% .489，比項聯盟價值高於 Brunson。
- 每週紀律：誰是懂球帝每週用滿 8 adds（優先籃板、命中率高的長人）；對上尚恩那週主攻 FT%、3PTM、3PT%、TO（他的弱項）。

## 第 2 週最終（11/2）：誰是懂球帝 9-2（只輸 FT%、TO）、baek's 6-3（FG% .447–.449、AST 152–153 各以極小差距輸）
- 累計：誰是懂球帝 14-8；尚恩 9-13（他輸 Justin 4-7）。baek's 9-8-1；伊古達拉約 8-10。

## 第 2 週回顧（11/1）與教訓
- 結果（週日前）：懂球帝 9-2、baek's 6-3，出賽 51 vs 42、47 vs 40。
- 教訓：①簽人前當天再查傷病／休兵（老將 B2B：Curry、Draymond、LeBron、Embiid；Draymond 是使用者先看到 O 才發現）；
  ②移人進 IL 後立刻重排先發（F 空格）；③陣容變動後重比所有放人選項；④預測要算對手剩餘場次；⑤adds 早點用（週一、二）效益較高。
- 第 3 週（11/2–11/8）賽程：每天 15/0/14/2/9/7/7 場；11/3（二）全休、11/5（四）只有 2 場 → 週四是串流重點日。
  懂球帝每天有賽 14/0/12/4/9/8/5 人（空格 24）；baek's 13/0/13/0/10/5/8（空格 27）。

## ⚠️ 11/1 勝率更正（誰是懂球帝 vs 尚恩）
- 10/30 的「每週串流 → 78–80%、交易後 84%」多算了一個名單位（虛擬串流球員加在 14 人之外）。
  正確算法（1500 次）：14 人固定不串流 22%；13 人＋1 個串流位每週 +3 場 23%、+6 場 54%、+9 場 63%。
- 串流位用誰（其餘 13 人保留）：Diabaté 56%、Dosunmu 54%、WCJ 50%、Camara 45% → Diabaté、Dosunmu 打平，照使用者偏好用 Dosunmu 當串流位（stream_slots），keep：Harper、Diabaté、Podziemski、Camara、WCJ。
- 意義：只靠串流不夠，還需要提升陣容（交易補籃板／助攻、對戰週打弱項）。
- 第 3 週草案（等 11/2 FA 截圖確認）：一 放 Queta、移回 LeBron；四（台北 11/5 下午～11/6 08:00）Dosunmu → Davion Mitchell（MIA 四、日）；
  之後串流位接力：五 Mitchell → 週五＋六的人（Holiday／Sarr／Vassell），日 → 週日的人（Gafford／Queta／Rollins）。週四只有 4 人有賽、空 6 格。
- plan.py 的貪婪法一次只看一步，看不出「接力換人」，第 3 週規劃要人工補；待改：多步接力搜尋。

## 整季賽程（11/1 網頁版 League → Standings → Schedule，存在 league_rosters.json 的 my_schedule）
- 誰是懂球帝：第 7、14 週對尚恩（約 11/30–12/6、1/18–1/24，週次日期以 Yahoo 為準）。季末模擬改用真實賽程後，贏過尚恩約 62%（串流 6 場／週、第 2 週 9-2）。
- baek's：第 10 週對伊古達拉（約 12/21–12/27）。贏過他約 99%。
- 第 3 週對手：誰是懂球帝 Justin's Ingenious Team；baek's 安國's Terrific Team（全聯盟最強）。

## 串流原則（11/5 驗證）
- 誰是懂球帝只開 1 個串流位（目前 Brooks 那格）。第 2 個串流位（放 WCJ／Podziemski／Camara、每週 +9 場）長期贏尚恩反而 66–71%，不如 1 個位 86%。
- 「用滿 8 adds」不是目標，目標是讓串流位每天都有人打（一週約 3–5 次 adds）。

## 長期備忘
- 誰是懂球帝設定（11/1 截圖）：交易 League Votes、3 票否決、Trade Reject Time 1 天；交易截止 2027-03-18；季後賽 6 隊 Week 20–22（到 4/4）；
  季後賽同戰績看「兩隊直接交手」→ 第 7、14 週對尚恩特別重要。Waiver 1 天、continual rolling list。
- 尚恩換人紀錄（11/1 截圖）：整季只有 5 筆——10/6 兩次（Hachimura、Watson）、10/13 交易 Zubac→Knueppel、10/20 Gafford→Zion、10/26 waiver 撿 Pritchard。
  分析：他是「長期價值型」——Ingram（O）→ Hachimura → Watson（同天反覆，略亂）；Zubac 換 Knueppel（排名 129→33，賺）；Gafford → Zion（150→45，賺）；週一 waiver 撿 Pritchard（56，好）。
  幾乎不串流，但陣容自然出賽多（第 2 週 47 場，比 Justin 45 還多），輸在比項結構：長人多、罰球三分弱，Zion 更加重這個弱點。
  注意：Knueppel 約 11/2 回來（場均 3.4 三分）會補他的三分弱點；他也可能繼續低價撿受傷的好球員。
  第 2 週只用 1 次 add，幾乎不串流。每週一看一次他的 Transactions（網頁版 League → Transactions，右上選他的隊）。
- Yahoo IL 規則（誰是懂球帝 11/1 公告，Yahoo 全站規則，兩聯盟都適用）：掛 O 的人放 IL，O 標記會保留到當晚交易處理時；
  只缺 1–2 場的人狀態恢復後就不再符合 IL 資格 → 要馬上移出 IL（先釋出一人），否則名單不合法，Yahoo 會鎖住所有 Add/Drop。
  缺 3 場以上或整季報銷的人，到回來前都可以一直放 IL。短期 O（B2B 休兵）也能拿來臨時空出名單位，但隔天就要處理。
- Jalen Williams（腓骨骨折開刀）、Cason Wallace（肩膀盂唇撕裂開刀）ESPN 預估都要到 2027-03 才回。
- Kon Knueppel（baek's IL，腿後肌）預計 11/2 前後回來（10/30 ESPN 改說「沒有時間表」），回來要記得移出 IL（要先釋出一人）。
- Yahoo 「Games Played 已打/總數」的總數只算目前排在先發的人，會低估剩餘場次；以賽程計算為準。

## 第 4 週結算（11/16）
- 誰是懂球帝 **9-2 勝強力**，戰績 30-13-1 **第 1**（傳奇lue教練 29-14-1 第 2）；尚恩 20-22-2 第 5。季末贏尚恩（保守、不算串流）93%、冠軍 29%。
- baek's **6-3 勝柏毅**，21-14-1 第 3；伊古達拉 11-23-2 第 11，贏他約 100%。
- 傷兵：懂球帝 Reaves O（IL）、baek's Embiid O（IL；恢復就要立刻移出 IL）。
- 第 5 週待辦：等使用者傳兩個聯盟第 5 週 Matchup＋對手陣容截圖，確認有沒有簽 Queta／Mitchell Robinson，再跑 plan.py 排本週串流。baek's 週一到週四不用 adds。
- 11/16 修正版季末模擬（13 人＋串流位，3000 次）：懂球帝 贏尚恩 99%、冠軍 53%、平均第 1.5 名（不串流 93%／29%）；baek's 贏伊古達拉 100%、冠軍 10%、平均第 3.0 名。
- 第 4 週檢討：懂球帝賽前預測 81% 贏強力 → 實際 9-2（超出預期：核心爆發＋串流多打場次＋強力後段 Mitchell、MPJ 缺陣）；baek's 賽前 93% → 6-3（符合預期，輸 FG%、BLK、TO 是結構性）。

## 第 5 週（11/16–11/22）
- 懂球帝 vs 桐生一馬（14-29-1 第 7）；baek's vs 扣愛的麵包房（20-15-1 第 6）。
- 11/17 21:43（美東週一打完）：懂球帝 1-10（週一 8 人次 vs 8；LeBron、Queta 休、Bam 髖傷沒打）；baek's 2-7（adds 0/4）。週日已 Reese→Queta、baek's 已簽 Mitchell Robinson。
- baek's：Embiid 已無傷 → **立刻移出 IL、放 Aldama（Q 腳踝）**，否則 Add/Drop 會被鎖。
- 懂球帝計劃（plan.py，FA 11/15 截圖）：不換 80% → 照計劃 95%（平均 7.6-3.2）：
  ① 台北 11/18 08:30 前 Queta→Miles McBride（NYK 二四六日）② 11:30 前 Aldama→Derrick Jones Jr.（LAC 二四六）
  ③ 11/18 11:00 後～11/19 09:00 前 McBride→CJ McCollum（ATL 三五日）④ 11/22 11:30 後～11/23 08:00 前 DJJ→Christian Braun（DEN 日）。
  籃板預測 226 vs 266 偏輸；搖擺 FG%、FT%、3PT%、BLK。Reaves（O 腳跟，ESPN 預估 11/18）回來時要用一個串流位換回。
- baek's 計劃：不換 94%；週五 Robinson→Cameron Johnson、週六 CJ→McBride（94%，平均 6.2-2.7）。週三 11 人有賽，DeRozan 坐板凳。
- 11/17 21:52 已做：懂球帝 Queta→McBride、Aldama→DJJ；baek's 放 Aldama、Embiid 移出 IL。週二先發兩邊都排好（懂球帝 8 人、baek's 3 人有賽全上）。
- 11/18 19:12（美東週二打完）：Yahoo 懂球帝 2-9（場次 16/39 vs 13/45）、baek's 1-8。週二串流位很差：McBride 只打 9 分鐘 3 分、DJJ 5 分、Fox 3-10、Camara 4-16；好的有 Brunson 31、Dosunmu 30（7 三分）、Wemby 25/18、Harper 20。ESPN 估算懂球帝 4-6-1，本週勝率降到約 65%（FG% 26%、AST 30%、BLK 17%、REB 1%）；baek's 約 95%。使用者質疑「騙我」→ 說明機率不是保證，等 Matchup 截圖重算。
- 11/19 02:39：McCollum 掛 O（小腿，4 週）取消。改：DJJ→Christian Braun（DEN 三五日，10:30 前）、McBride→Jalen Suggs（ORL 三五日，08:00 前）；週六 Suggs→Josh Hart、Braun→Daniel Gafford。用 ESPN 估算比分（4-6-1）模擬：不換 74% → 90%。Reaves Q（DTD），確定能打再用串流位換回。
- 11/19 02:44：已 McBride→Suggs、DJJ→Braun（adds 4/8）。使用者要 Reaves（Q）出 IL、Harper（Q，週二摔倒）進 IL：直接在 Yahoo 對調兩人。Yahoo 真實比分 2-9、baek's 1-8；模擬懂球帝 76%→照週六 Suggs→Hart、Braun→Gafford 82%；baek's 83–86%。Harper 恢復後要放一個串流位才能移回。
- 11/20 03:26（美東週四打完）：懂球帝 4-7（Yahoo），剩餘場次 18 vs 18 → 本週只剩約 17%（不換）／20%（週六 Suggs→Gafford、Braun→Hart）。FT%、AST、BLK、REB、FG% 幾乎輸定，3PT% 22%、ST 60%。Harper 髖傷 O 2–3 週（約 12/13），Reaves 又 O（約 11/23）。
  建議：**放 Cason Wallace（O 到 2027/3，非核心）→ Reaves 移進 IL → 空位簽 Tre Jones（CHI 五日，台北 11/21 09:00 前）**，再加週六兩筆 → 約 31%。長期也划算（IL 多一格給 Reaves／Harper 輪用）。
  baek's 4-5，剩餘 19.8 vs 13.6，不換 91%；**Robinson→Jalen Suggs（ORL 五日，台北 11/21 08:30 前）** → 97%（AST 45%→73%）。Turner DTD 肩膀，預計週六回來。
- ⚠️ 11/20 使用者生氣：「原本一直說勝率很高，現在剩 17%」。檢討：
  ① 週二晚上的 93% 用的是 ESPN 估算比分（4-6-1），但 Yahoo 實際是 2-9，估算偏樂觀；Yahoo 有數字時一律用 Yahoo 截圖算。
  ② 週初勝率只是「照平均表現」的估計，誤差很大（之後兩天 Harper 受傷、Reaves 又 O、命中率連兩天很差），我卻講得像很確定。
  ③ 以後週一到週三報勝率時要附「信心範圍」，並說明哪幾項一壞就會翻盤；每天用 Yahoo 截圖重算，掉超過 15% 要主動通知。
- 11/20 baek's：Suggs 被簽走 → 改 Robinson→Tre Jones（CHI 五日，95.8%；台北 11/21 09:00 前）。懂球帝也簽 Tre Jones（兩個聯盟各自獨立）。
- 11/20 baek's：Tre Jones 也被簽走 → 改 Robinson→Cameron Johnson（DEN 五日，93.8%；台北 11/21 11:00 前）。懂球帝 Tre Jones 若也沒了，備案 Keegan Murray（SAC 五六）／VanVleet（HOU 五）。
- 11/21 02:00 同步：懂球帝已放 Wallace、Reaves 進 IL、簽 Tre Jones（adds 5/8）；baek's 放 Robinson 簽 **Keegan Murray**（Cam Johnson 沒簽到）。比分未變（美東週五還沒開打）。
  懂球帝模擬 27%（不換）→ 31%：週六 Tre Jones→Gafford、Suggs→Hart（兩人週五打完再換）。搖擺 ST 79%、TO 72%、3PT% 23%、AST 24%。
  baek's 95%，不再換（Suggs 已被簽走），plan_only。
- 11/21 12:51（美東週五打完）：懂球帝 2-9（FGM 179-193、PTS 508-518 被反超）；Booker 9-22、Suggs 3-10 差，Braun 19 分 4 抄好；桐生 Randle 27/9/6、Zubac 21/10、Fears 22、Miles Bridges 18。剩餘 14.5 vs 9.5 人次，預測 5-6，勝率 24%→31%。
  Gafford 已不在 FA → 改 **Suggs→Josh Hart（08:30 前）、Tre Jones→Sam Hauser（11:00 前）**（台北 11/22）。
  baek's 5-4（AD 36/11、Jabari 7-8、Bey 21、Murray 13）；剩 12 vs 5.6，88%→90%：週日 Murray→Kelly Oubre Jr.（11/22 13:30 後～11/23 09:00 前）。
- 11/22 12:00（美東週六打完）：已 Suggs→Hart、Tre Jones→Hauser（adds 7/8）。懂球帝 5-6（贏 FGM、3PTM、PTS、ST 43-41、TO 80-81），剩 7.8 vs 4.8 人次，勝率約 3%（只差 TO 54%；AST 148-169、3PT%、FT% 追不回）。不再換。
  baek's 5-4，89% → 放 Keegan Murray 簽 Draymond Green（GSW，台北 11/23 09:30 前）96%（AST 147-147 搖擺）。

## 第 5 週結算（11/23）— 兩邊都輸
- 懂球帝 4-7 輸桐生，34-20-1 掉到第 2；baek's 4-5 輸扣愛（我說 96% 卻輸），25-19-1 第 5。
- 檢討（使用者：「你蠻沒用的」）：
  ① 模型沒算對手的換人／串流，對手最後一天補人就翻掉搖擺項 → 勝率系統性高估。
  ② 週初大量用串流位換人，但串流的人（McBride、DJJ、Suggs、Tre Jones）表現普遍低於平均，換人次數多不等於贏。
  ③ 勝率講太滿。以後：搖擺項（差距在一天能翻的範圍）一律標「五五波」，不給 90% 以上的數字；最後一天要把對手可能補的人算進去。
- 第 6 週：懂球帝 vs 西瓜爸爸（墊底）；baek's vs eric's Dazzling Team。Wemby、Fox 掛 Q。
- 第 6 週計劃（使用者不截圖，用 league_rosters 的對手陣容估）：懂球帝 Hart→VanVleet（HOU 一三六）、Hauser→Day'Ron Sharpe（BKN 一三五六），台北 11/24 08:00 前；不換 49%→74%（對手陣容可能過時，視為參考）。baek's 週五 Murray→Devin Vassell（SAS 五日）87%→90%。
- 11/23 Sharpe、VanVleet 都被簽走 → 改 Hart→Dillon Brooks（PHX）、Hauser→Kel'el Ware（MIL），兩人本週各 4 場；備案 Vassell、Hachimura、Gillespie。約 6 成（對手陣容舊資料）。
- 11/24 11:51：已 Hart→Brooks、Hauser→Ware（懂球帝 adds 2/8）。週一後 懂球帝 3-8（8 vs 10 場），本週約 4 成；baek's 3-4 約 55–60%（FT%、AST、ST、TO 偏輸）。週二只有 White、Braun、WCJ 有賽，不用換。baek's 週五 Murray→Vassell 照舊。
- 11/25 11:27（美東週二打完）：懂球帝 3-8（11 vs 13 場），本週約五五波；換 FA 名單內的人都沒有幫助（VanVleet 已被簽），不換。baek's 5-4 約 56–60%，週五 Murray→Vassell 照舊。
- 11/27：懂球帝 5-5、baek's 3-4。週五（美東）懂球帝 13 人有賽：Bam 移 C、Braun 進 UTIL、Ware 坐板凳（Braun 每場價值 14.6 > Ware 9.8），Fox（Q）、White 坐。baek's AD 沒賽、板凳無人有賽 → 現在 Murray→Vassell（SAS 台北 11/28 10:30 前），補進先發。
- 11/28 12:54：懂球帝 9-2；LeBron O 占 F 位、板凳沒人有賽 → Brooks（沒賽）→ Nic Claxton（CHI 09:00）補 F。baek's 2-6；Embiid O 進 IL、UTIL 空 → 空位簽 Kelly Oubre Jr.（IND 09:00）。
- 11/28 更正（使用者抓到）：Reaves、Harper 已無傷標記仍在 IL → Add/Drop 會被鎖。改：LeBron（O）↔ Reaves 對調、放 Brooks、Harper 移出 IL；Claxton 取消。
- 11/28 Oubre 在 Yahoo 掛 O（ESPN 沒列）→ 改簽 Moussa Diabaté（CHA 07:00）；備案 Sharpe、Tre Jones、Coulibaly。教訓：Yahoo 傷病標記比 ESPN 早，簽人前以 Yahoo 為準。

## 第 7 週（11/30–12/6）
- 戰績：懂球帝 43-22-1 第 1（杜小帥＝原 Sun 42-22-2），尚恩 28-35-3 第 5；baek's 28-25-1 第 6，伊古達拉 18-33-3 第 11。
- 懂球帝 **vs 宿敵尚恩**（Luka、Cade O、Herro、Avdija Q、Sabonis、Gobert、Zion O、Pritchard、Okongwu、Mobley O…）。不換約 37%，Ware→Dillon Brooks 約 42%（備案 Vassell、Cam Johnson）。偏輸、勝負接近，不保證。
- baek's vs 溜馬三劍客：Ball、Turner O 進 IL，名單空一格 → 簽 Moussa Diabaté（87%→95%，備案 Isaiah Jackson）。
- FA 名單是 11/23 的，簽不到就換備案。
- 11/30 整體評價（季末模擬 2000 次，其他隊陣容是 11 月中舊資料）：懂球帝 季後賽 100%、冠軍約 22%、贏尚恩 97%；baek's 季後賽 100%、冠軍約 19%（安國 59% 最強）、贏伊古達拉 100%。
  懂球帝各項排名（8 隊）：TO 2、FG%/PTS/BLK 3、REB/AST 6（弱點）；最弱：Fox、Ware、White、Camara。尚恩強 AST 1、REB/FG%/ST 2，弱 BLK 8、FT%/3PTM/TO 7 → 這週主攻 FT%、3PTM、BLK、TO。
  baek's 各項排名（12 隊）：3PTM 1、PTS/BLK 2、FT% 3；FG% 11、AST 10、ST 9（punt TO）。最弱 DeRozan、Pritchard、Oubre、Bey。
  長期：懂球帝補 REB/AST（Fox 掉價，可考慮交易換長人/控衛）；baek's 用串流位補 AST/ST，不必為 FG% 浪費 adds。
- 11/30 Diabaté 被簽走 → baek's 空位改簽 Isaiah Jackson（約 96%，備案 Sharpe、Cam Johnson）。使用者質疑懂球帝對尚恩只有 4 成：重算 44%。原因：尚恩本週期望 39.8 場 vs 我 37（ESPN 賽程 12/3–12/5 每天只有 2–3 場，我們多數人只打 3 場）；他 REB、AST 強（我 0%／3%），FT%、TO 我穩贏，其餘 7 項五五波。
- 11/30 LaMelo 改 Q → baek's 只能 O 放 IL，要移出；用原本的空位放 LaMelo，取消簽 Isaiah Jackson（若已簽，就放 Jackson）。
- 12/1 10:06（美東週一打完）：懂球帝 3-8（場次 7 vs 6，命中率 .385 差），不換 31%、Ware→Brooks 44%（放 Fox 再簽 Gillespie 可到 49%，但 Fox 不為一週放掉）。baek's 7-2，約 100%，不換。
- 12/1 使用者：Ware 最近很好（近 4 場 20/11、30/13、7/7、13/14）→ 保留 Ware、放進 keep。LeBron 已回陣容、Braun（Q）進 IL。改 **Fox→Brooks**（不換 48% → 57%；White→Brooks 56%、Camara→Brooks 43%）。Fox 近 6 場平均約 9 分、命中率差、3 失誤，SAS 有 Harper 分走球權，長期也是隊上最低價值。
- 12/1 使用者：Braun 不要丟 → 加進 keep。
- 12/1 全員近 5 場（ESPN box score，括號為季平均得分）：
  懂球帝 🔥 Wemby 38.2 分 14 板 3.4 阻、Dosunmu 23.8（60%）、Ware 15.8/9.6/2 阻、LeBron 22.4（59%）、Braun 17.2（62%）；🥶 Fox 9.2（36%、三分 1/17）、Camara 9.0（33%）、White 11.8（37%）。Brooks 14.2（43%）。
  baek's 🔥 Dosunmu、AD 27/11、Embiid 25.8/9.8、Oubre 15.8；🥶 Bey 9.8（25%、三分 4/34）、DeRozan 8.8（20 分鐘）、Pritchard 11（34%）、Luka 29.6（42%，仍是核心）。
  下一個串流位候選：懂球帝 Camara、White（若持續冷）；baek's Bey、DeRozan。
- 12/1 10:51 新 FA 截圖後重算 Fox→X：Brooks、Hachimura、Brook Lopez 都 59%；改簽 **Brook Lopez**（長期值 13.1 最高、FG% .516、0.9 阻，補尚恩弱項 BLK）。備案 Hachimura → Brooks。
- 12/1 使用者提議用空的 IL 格：Harper（Q 髖傷，SAS 本週只剩 12/2、12/4）進 IL → 空位簽 Brooks；加上 Fox→Lopez：57% → 68%。Harper 回來時要放一個串流位（Brooks 或 Lopez）。
- 12/1 第二個空位（Harper 進 IL）用新 FA 名單全部試算：Brooks 68%、Hachimura 67%、Gillespie 66%、Wells 65% → Brooks 最好（已確認）。檢查清單寫進 docs/使用者需求與工作流程.md。
- 12/1 baek's：LaMelo 又 O 回 IL，UTIL 空、名單 12 人 → 用新 FA 名單全部試算，簽 **Jalen Suggs**（長期 12.3 最高、補 AST/ST 弱項；本週已 99%）。備案 Duncan Robinson、Gillespie。DeRozan 是 Q 不能進 IL（baek's 只收 O）。
- 12/2 11:16：懂球帝 7-4 領先尚恩（FG%、REB、ST、BLK 輸）。Harper 已健康 → 放 Brooks、Harper 回陣容（55%→58%）；放 WCJ 61%、放 Podz 68% 但都是長期戰力不放。美東週三 11 人有賽，White 坐板凳。baek's 5-4（FG% .410 輸、3PTM/PTS/REB 落後一點），AD 沒賽但 Vassell 不能打 C，不用動。
- 12/2 更正（使用者：Brooks 打得很好、同步要每次評價）：美東 12/1 Brooks 25 分（10-14）、Camara 26（6 三分）、Podz 21、LeBron 20（9-12）、Brunson 27（13-30）；差：Dosunmu 6（3-14）、Bam 8、Lopez 6（15 分鐘）、Booker 13（5-16）。尚恩：Avdija 20/15/7、Bailey 26、Bridges 22、Daniels 0 分。
  Harper 回陣容要放誰：放 Brooks 56%（=不動）、**放 Lopez 58%**、放 White 59%（核心不放）、放 Camara 50% → 改放 Lopez，Brooks 加進 keep。本週約 56–58%，FG% 15%、BLK 30–40% 偏輸，3PT% 75%、FGM/PTS 約 7 成。
  baek's 5-4：Oubre 17、Jabari 14（4-7）、Embiid 14/11/9 好；NAW 5-15、Dosunmu 3-14 差；溜馬 Siakam 38 分（17-23）、Durant 23/9 助。剩餘場次我多，模型約 9 成以上，只 TO 會輸，FG% 落後大。
- 12/2 使用者：「為什麼永遠要我提醒誰打得好？」→ 新增 recent.py（近況工具），寫進 CLAUDE.md 第 8 條與 /同步 第 5、9 步：建議放人前必跑、沒截圖也要評價。Brooks 從 keep 拿掉（使用者沒要求加）。
- 12/3 06:08 同步（美東週三打完）：懂球帝 6-5 領先尚恩（贏 FGM、FT%、3PTM、3PT% .325/.324、PTS、TO；輸 FG%、REB、AST、ST、BLK）。剩餘場次 我 13.8 vs 他 17 → 不換約 48%。
  美東 12/2：Harper 31（13-19）、Booker 31、Wemby 34/11、Brooks 20（9-14）、Ware 18/13/3 抄、White 18（4 三分）好；Brunson 13（6-18）、Dosunmu 10（4-13）差。尚恩 Luka 45/12/11/5 抄、Sabonis 21/11、Zion 18/5 阻。
  計劃：**Brooks（只剩週日 1 場）→ Jrue Holiday（POR 週四、週六）**，約 60%；Holiday 不是 FA 就簽 Meleek Thomas（CLE 四、日）。台北 12/4 11:00 前。Ware 火熱（近 5 場 17.6/11.6）不放；WCJ、Camara 在 keep。
  baek's 4-4（贏 FT%、AST、ST、TO；3PTM 平；輸 FG%、PTS、REB、BLK），剩 12.8 場、模型約 98%；週六 Oubre→Duncan Robinson、週日→Gillespie（100%）。DeRozan 🥶 近 5 場 7 分。
- 12/3 Holiday 被簽走；使用者問多串流 → 串流位接力：Brooks→Meleek Thomas（四）→Devin Vassell（五）→Cam Spencer（六）→週日放 Spencer、Braun（已無傷）移出 IL。約 48%→74%（只換 Meleek 59%）。共再用 3 adds（6/8）。Spencer FA 狀態未確認，備案 Jaylen Wells（MEM）／John Collins（DET）。
- 12/3 更正：使用者 12/1「不要丟Braun喔」是問句，不是要求保留 → Braun 從 keep 拿掉。結論不變：放 Brooks（Braun 在 IL，放他不空名單位；長期 Braun 也較好）。
- 12/3 使用者：Braun 已無傷 → 要先移出 IL（否則卡 Add/Drop），放他才不划算。新計劃（保留 Braun）：① 放 Brooks、Braun 出 IL ② LeBron（Q）進 IL、簽 Meleek Thomas（四）③ 週五放 Meleek、LeBron 回 ④ 週六若 LeBron 仍 Q 再進 IL 簽 Cam Spencer ⑤ 週日 Spencer→Hachimura。約 72%（放 Braun 接力 69%、不串流 45%）。
- 12/4 08:45（美東週四打完）：懂球帝 6-5（贏 FGM 173-160、FT% .731/.717、3PTM 45-39、3PT% .344/.322、PTS 448-435、TO；輸 FG%、REB、AST、ST、BLK）。已簽 Meleek（5 分）；LeBron 已沒 Q 卻在 IL → 放 Meleek、LeBron 出 IL（週五）。Camara 18/8/4 抄、Bam 23/13/9 好。剩下：週五 Wemby、Harper、LeBron；週六 Camara、White；週日 8 人。Bam、Podz 本週打完。約 64%（FT% 87%、3PTM 86%、PTS 86%、3PT% 77%）。週六串流沒有可放的人，不再換。
  baek's 4-4（PTS 362-363、BLK 16-16、TO 39-38 平手邊緣），Kyshawn 28、AD 19/14/3 阻；模型 ~100%（剩餘場次我多）。週六 Oubre→Duncan Robinson、週日→Gillespie 照舊。
- 12/4 Duncan Robinson 被簽走 → baek's 週六沒有可串的人；改週日 Oubre→Johnny Beringer（MIN 中鋒，補 BLK；備案 Jaxson Hayes、Keegan Murray）。本週已約 100%，換不換差很小。

## 第 7 週結算（12/7）— 兩邊都贏
- 懂球帝 **6-5 贏宿敵尚恩**（贏 FGM 248-236、FT% .778/.684、3PTM 64-59、3PT% .346/.345、PTS 658-624、TO 61-81；輸 FG%、REB、AST、ST、BLK）。美東週日比賽 12/7 台北 12:00 前全部打完，Yahoo 標 Winner 要等美東日期結束、結算跑完。
- baek's **7-2 贏溜馬三劍客**。
- 第 8 週：等使用者傳兩邊的對手與 Matchup 截圖再排計劃（懂球帝 adds 重置 8 次、baek's 4 次）。
- ⚠️ 12/9 更正：第 7 週是**兩週合併**（11/30–12/13，NBA 盃淘汰賽期間），懂球帝仍對尚恩，我 12/7 誤報「已經結束」。已在 analysis.LONG_WEEKS 加入，plan.py／App 改用整段。baek's 是否也合併待使用者確認（12/7 截圖同時出現 Winner 7-2 與「vs 溜馬」）。
  懂球帝剩下賽程：美東 12/8 3 人、12/9 0、12/10 11 人（Ware 坐）、12/11 0、12/12 10 人、12/13 3 人。等最新 Matchup＋FA 截圖再排 adds。

## 第 7 週後段（合併週到 12/13）— 12/10 09:51 截圖（陣容＋兩聯盟 FA，沒有 Matchup 比分）
- baek's 也是合併週（12/10 Yahoo 仍顯示 5-4 vs 溜馬三劍客）。
- 更正：懂球帝 12/9 存的比分其實是打到美東 12/6 的數字（saved_ts 改成 12/7，讓 ESPN 補 12/7–12/8）。
- ESPN 估算（不準，要 Matchup 截圖校正）：懂球帝約 6-5，剩餘場次 25.5 vs 23；baek's 約 5-4／6-3（對手陣容是 11/30 的舊資料，Larsson 已被放出）。
- 傷病：Luka（小腿）O，ESPN 估 12/14 回 → baek's 本週剩下都不能打（IL 三格 Turner、Ball、Knueppel 都是 O，Luka 進不了 IL）。Harper（腳踝）DTD；尚恩 Cade O 到約 12/13、Mobley 週四可能出賽。
- 懂球帝決定：**Braun → Devin Vassell（SAS 週五、週日）**，現在就能換（Braun 週四本來就坐板凳），台北 12/12 09:00 前。勝率 約 77% → 80%（雜訊 ±3%，三分%、抄截、阻攻是五五波／偏輸）。
  週四 Ware 🔥（近 5 場 16.6 分 10.6 板）留先發、Braun 坐。Garland（LAC）是 FA，但模型認為他在這個聯盟的每場價值（失誤多、FG% 低）不比 Braun 高，沒有建議簽。
  多放 keep 名單的 Camara／WCJ 換週日的人可以再 +3% 左右，但會丟掉長期戰力，沒有建議。
- baek's 決定（69% → 約 80%）：① 週五 Oubre → Sam Hauser（BOS 五、日），台北 12/11 10:30 後～12/12 09:00 前；② 週日 Suggs → Tre Jones（CHI 日），台北 12/13 11:00 後～12/14 07:00 前。
- 每天記得按「Start Active Players」：週五（美東）只有 SAS、BOS 有賽，懂球帝 Wemby、White、Harper 目前在板凳。
- 12/10 09:51：兩邊都是合併週（11/30–12/13）。懂球帝 Yahoo 5-6 vs 尚恩（ESPN 估：贏 FGM、FT%、3PTM、PTS、TO；3PT%、ST、BLK 搖擺；FG%、REB、AST 輸），不換約 77%。
  計劃：Harper（Q 腳踝）進 IL、空位簽 Devin Vassell（SAS 五、日）→ 約 82%（放 Camara 84% 但 Camara 在 keep）。美東週四 11 人有賽，WCJ 坐、Braun 上。Garland 在 FA（長期 13.6），VanVleet 14.9。
  baek's vs 溜馬 5-4；Luka O（小腿，約 12/14），IL 三格都是 O，Luka 只能坐板凳。放 DeRozan（近況冷、長期 7.3）→ Tre Jones（CHI 四、日）約 68%→72%。baek's 估算基準是 12/4 截圖，需要新 Matchup 截圖。
- 12/10 決定：baek's 不放 Turner，Luka（O）移板凳。DeRozan→Tre Jones 照計劃。
- 12/12 10:45（美東 12/11 打完，合併週剩 12/12、12/13）：懂球帝 6-5（3PT% .354/.349 最險），約 77%：穩 FGM/FT%/3PTM/PTS/TO，3PT% 61%，AST 9%、ST 14%、BLK 23%。Vassell 沒簽、Harper 已健康回板凳。換人最多 +3–5%（放 Braun→Garland/Vassell 約 80%）不值得，不換。美東 12/12 剛好 10 人有賽全上。
  近況：🔥 Podz 9-9 23 分、Wemby 30/14、Reaves 34 分；🥶 Braun 近 4 場 8.8 分。尚恩：Zion 31、Avdija 27（11 失誤）。
  baek's 6-3，約 90%：FG%、3PTM、TO 輸；REB 71%、PTS 85%、FT% 76%。不換（最多 +1%）。Luka Q 沒賽、坐板凳。KG 6 阻、AD 14/7/5 阻。
- 12/12 使用者追問「全都不用換？」→ 我只試了單筆替換、漏看週日空位（懂球帝週日只 3 人有賽）。改：懂球帝 Braun（打完週六）→ Darius Garland（LAC 週日）77%→84%；baek's Suggs（打完週六）→ Danny Wolf（BKN 週日）90%→96%，備案 DeAndre Hunter。
- 12/12 Garland 被簽走 → 懂球帝 Braun→Fred VanVleet（83%），備案 DJJ、Poeltl、Murray-Boyles；baek's 備案 Hunter、Toppin、Strus。之後推薦簽人一律附 3 個備案（使用者：不要每次都要我講）。
- 12/13 12:25：懂球帝 6-5，FGM/FT%/3PTM/3PT%(.362/.339)/PTS/TO 都大幅領先，尚恩只剩 2 場 → 已鎖定，不用再換（Braun→VanVleet 取消）。baek's 7-2：Pritchard O（私人）移板凳；放 Suggs 簽 Danny Wolf（備案 Hunter、Toppin、Achiuwa）。
- 12/13 12:32 已 Suggs→Wolf，Wolf 排 C。Pritchard（O）留先發沒差：板凳 Dosunmu、NAW、Luka 週日都沒賽。

## 第 8 週（12/14–12/20）
- 第 7 週結算：懂球帝 6-5 贏宿敵尚恩；baek's 7-2 贏溜馬。
- 懂球帝 vs 杜小帥（原 Sun，第 2 名）：不換約 37%（對手 Durant、Şengün、Embiid、AD、Siakam…很強）。Harper O（約 12/15 回）→ 進 IL、空位簽 Cameron Johnson 約 43%（備案 Gafford、Edey）。弱項 3PTM、FGM、FT%；強 BLK、ST。Brunson Q。
- baek's vs 無慼（第 1 名）：約 54%。Pritchard O、Luka O（約 12/16）、IL 滿；平日不用 adds，週日 Tre Jones→Jaxson Hayes 58%。FA 名單是 12/12 的，週末前要新截圖。
- 12/14 整週計劃（使用者：只要做一個動作？）：懂球帝 Harper 整週 IL＋CJ（打 ET 15/17/19 空檔）43%，其他串流試算都沒更好（放 Ware 換 CJ 41%、再加 Gafford 39%）；ET 16、18 Ware 坐。baek's 用平日 add：Wolf→Sam Merrill（ET 週一打完後）＋週日 Tre Jones→Hayes，49%→61%。Luka 約 ET 12/16 回，要排回先發。
- 懂球帝週日（ET 12/20）再兩筆：CJ→Vassell、Braun→Duncan Robinson（兩人週日沒賽）→ 43%→54%。
- 12/21 強力提案：Booker+Harper → Donovan Mitchell+Diabaté。長期值 Mitchell 19.8 > Booker 16.7、Diabaté 13.1 ≈ Harper 13.6；補 REB/BLK/FG%/ST，少一點 FT%。季末 3000 次：我平均第 2.9→2.4、冠軍 27→28%、贏尚恩 78→79%；強力 第 3.4→4.0。近況 Booker 🔥 32.8 分，Mitchell 26.6/2 抄，Harper 冷、常受傷。建議接受。
- 12/21 交易 1 萬次（含第 8 週 8-3、最新戰績、杜小帥加 Eason）：不交易 第2.75/冠25.5%/贏尚恩83%；交易 2.33/25.9%/84.5%；串流 1.99/45.3%/95.3%；交易＋串流 1.82/45.9%/95.0%。結論：交易小幅正面（主要是名次、勝率），冠軍關鍵在每週串滿。建議接受。
- 12/21 交易詳細分析：比項淨變化（z）REB +2.9、BLK +2.1、ST +2.1、FG% +1.3、3PT% +1.1；FT% −2.0、PTS −1.5、FGM −1.4、AST −1.1。排名 Mitchell 14 vs Booker 36、Diabaté 110 vs Harper 92。季後賽 3 週場次 Mitchell 9（CLE）< Booker 12（PHX），Diabaté 11 = Harper 11 → 季後賽少 3 場（已含在 1 萬次模擬）。Harper：本季 fantasy 第 92、22 場、髖／腳踝兩次傷停、近 5 場三分 2/19；11/8 我也曾提議拿他換 Siakam。
- 12/22 使用者要轉用 Muse 當軍師（Yahoo API 申請不到）→ 寫交接手冊 docs/軍師交接_Muse.md。提醒：baek's LaMelo 已在打球卻在 IL，建議放 Wolf、Embiid（O）進 IL、LaMelo 出 IL。

## 第 10 週（12/28–1/3）
- 強力交易已成交（Mitchell、Diabaté 進，Booker、Harper 出）；懂球帝另有 Brandon Ingram，Brooks（O）、Podziemski（O）、J. Williams 在 IL。
- 1/2 台北 01:12：懂球帝 **11-0** 領先 Justin's（TO 66-67 最險）；baek's **7-2 領先宿敵伊古達拉**（輸 FG%、TO）。AD 已轉隊 GSW、KG O 進 IL。
- 軍師可能改用 Muse，交接手冊 docs/軍師交接_Muse.md。
- 1/2 整體評價：懂球帝本週約 100%（AST、TO 各五五波）；季末模擬（其他隊陣容是舊資料，偏樂觀）平均第 1.1、冠軍約 88%、贏尚恩 99%。baek's 本週約 100%（BLK 五五波）；季末第 1.8、冠軍約 50%（安國 38%）、贏伊古達拉 100%。隱憂：Ingram 🥶（近 5 場 13.2 分 36%）→ 下週串流位候選；Bam 🥶 15 分；Diabaté 7 分。🔥 Ware 19.6/12.8、Mitchell 27.8、Reaves 27、LeBron 9.5 板 9.2 助。規則：每次截圖都要整體評價（寫進 CLAUDE.md 第 9 條）。
