#!/bin/bash
# Extract subtitle frames (1fps) and create grid composites for ALL 63 videos
# Uses dynamic crop based on actual video dimensions via ffmpeg expressions

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"

VIDDIR="$REPO_ROOT/src/inputs"
FDIR="$REPO_ROOT/src/subtitle_frames_for_ocr"
GRIDSCRIPT="$SCRIPT_DIR/make_grids.sh"

mkdir -p "$FDIR"

process_video() {
  local PREFIX="$1"
  local FILENAME="$2"

  # Check if frames already exist
  local EXISTING
  EXISTING=$(ls "$FDIR"/${PREFIX}_[0-9][0-9][0-9].jpg "$FDIR"/${PREFIX}_[0-9][0-9][0-9][0-9].jpg 2>/dev/null | wc -l | tr -d ' ')
  if [ "$EXISTING" -gt 0 ]; then
    echo "[$PREFIX] $EXISTING frames already exist, skipping extraction."
  else
    echo "[$PREFIX] Extracting frames from: $FILENAME ..."
    # Use dynamic crop: crop bottom 120px of whatever the video size is
    # crop=iw:120:0:ih-120 crops full width, 120px tall, starting at (height-120)
    # Then scale to 2560 wide (2x) for readability
    ffmpeg -y -i "$VIDDIR/$FILENAME" \
      -vf "fps=1,crop=iw:120:0:ih-120,scale=2560:240" \
      -q:v 2 "$FDIR/${PREFIX}_%04d.jpg" 2>/dev/null
    EXISTING=$(ls "$FDIR"/${PREFIX}_[0-9][0-9][0-9][0-9].jpg 2>/dev/null | wc -l | tr -d ' ')
    echo "[$PREFIX] Extracted $EXISTING frames."
  fi

  # Check if grids already exist
  local GRID_EXISTING
  GRID_EXISTING=$(ls "$FDIR"/${PREFIX}_grid_[0-9][0-9].jpg "$FDIR"/${PREFIX}_grid_[0-9][0-9][0-9].jpg 2>/dev/null | wc -l | tr -d ' ')
  if [ "$GRID_EXISTING" -gt 0 ]; then
    echo "[$PREFIX] $GRID_EXISTING grids already exist, skipping grid creation."
  else
    echo "[$PREFIX] Creating grids ($EXISTING frames)..."
    bash "$GRIDSCRIPT" "$PREFIX" "$EXISTING"
    GRID_EXISTING=$(ls "$FDIR"/${PREFIX}_grid_[0-9][0-9].jpg "$FDIR"/${PREFIX}_grid_[0-9][0-9][0-9].jpg 2>/dev/null | wc -l | tr -d ' ')
    echo "[$PREFIX] Created $GRID_EXISTING grids."
  fi

  echo "[$PREFIX] DONE. Frames=$EXISTING, Grids=$GRID_EXISTING"
  echo "---"
}

# Chapter 0: 序
process_video "0-1" "0-1.停止內耗是一段自我探索與轉化的旅程.mp4"

# Chapter 1: 認識內耗
process_video "1-1" "1-1.你怎麼活得這麼累，是什麼卡住你的人生：內耗是什麼_.mp4"
process_video "1-2" "1-2.阿德勒心理學：內耗是自卑感的補償機制與虛構目標.mp4"
process_video "1-3" "1-3.完形心理學：你的未竟事宜有哪些？.mp4"
process_video "1-4" "1-4.從人生三大發展任務理解內耗.mp4"
process_video "1-5" "1-5.從阿德勒與完形心理學理解內耗現象.mp4"
process_video "1-6" "1-6 內耗的幾種表現方式.mp4"
process_video "1-7" "1-7 為何會發展出假我與生存策略.mp4"

# Chapter 2: 辨識假我
process_video "2-1" "2-1.假我人生：你活的是你，還是你以為的你？（瑪麗蓮．夢露）.mp4"
process_video "2-2" "2-2.阿德勒虛構目標 V.S. 完形心理學內攝，你過著誰要的人生？.mp4"
process_video "2-3" "2-3.四型內耗人格的五大心理面向分析.mp4"
process_video "2-4" "2-4.四型人格量表檢測說明與完整題目.mp4"
process_video "2-5" "2-5.內耗行為與情緒語言的辨識.mp4"
process_video "2-6" "2-6.練習：辨識我的內攝與自卑補償行為.mp4"
process_video "2-7" "2-7.假我投射練習：動物隱喻測驗.mp4"
process_video "2-8" "2-8.三面鏡練習.mp4"

# Chapter 3: 深入來源
process_video "3-1" "3-1.創傷型、環境型、自我期待型的內耗來源.mp4"
process_video "3-2-1" "3-2-1.為什麼我們總是內耗？三型內耗來源檢測工具.mp4"
process_video "3-2-2" "3-2-2.三種內耗的信念辨識與未竟事宜.mp4"
process_video "3-3-1" "3-3-1.反芻思考：為何我們會一直想「那個決定是對的嗎？」.mp4"
process_video "3-3-2" "3-3-2.練習：停止反芻思考的信念覺察.mp4"
process_video "3-4-1" "3-4-1.我的內耗觸發點是什麼？──找出你的羞愧感彈珠球.mp4"
process_video "3-4-2" "3-4-2.找出你的彈珠球清單.mp4"
process_video "3-5-1" "3-5-1.羞愧感四種防衛（上）預設否定與扭曲詮釋.mp4"
process_video "3-5-2" "3-5-2.羞愧感四種防衛（下）理性切割與情緒懲罰.mp4"
process_video "3-5-3" "3-5-3.練習：轉化羞愧感的三步驟.mp4"
process_video "3-6-1" "3-6-1.內耗迴圈與練習.mp4"
process_video "3-6-2" "3-6-2.打斷內耗迴圈：六步繪圖學習單.mp4"
process_video "3-6-3" "3-6-3.打斷內耗迴圈：4週微行動計劃.mp4"
process_video "3-7" "3-7.內耗骨牌結構圖解.mp4"
process_video "3-8" "3-8.練習：寫信給未來的自己.mp4"
process_video "3-9" "3-9 練習：空椅練習與「唱衰魔人」對話.mp4"
process_video "3-10" "3-10.練習：和內在小孩對話.mp4"

# Chapter 4: 情境練習
process_video "4-1-1" "4-1-1.【拖延怠惰】我怕做不好、不夠好，所以什麼都不敢開始.mp4"
process_video "4-1-2" "4-1-2.【拖延怠惰】大腦的拖延密碼：前額葉與瑣碎任務的關係.mp4"
process_video "4-2-1" "4-2-1.【配得感過低】別人都覺得我可以，但我不確定....mp4"
process_video "4-2-2" "4-2-2.【配得感過低】冒牌者現象轉化行動.mp4"
process_video "4-3-1" "4-3-1.【情緒壓抑】我怕衝突，所以什麼都忍，但回家自己又會爆炸.mp4"
process_video "4-3-2" "4-3-2.【情緒壓抑】我怕衝突，所以什麼都忍，但回家自己又會爆炸.mp4"
process_video "4-4-1" "4-4-1.【討好恐懼】我怕讓人失望，所以一直演「懂事的人」.mp4"
process_video "4-4-2" "4-4-2.【討好恐懼】解除懂事面具.mp4"
process_video "4-5-1" "4-5-1.【比較與嫉妒】他們越閃耀，我就越覺得自己暗淡.mp4"
process_video "4-5-2" "4-5-2.【比較與嫉妒】解除比較與嫉妒的三層練習.mp4"
process_video "4-6-1" "4-6-1.【存在迷惘】我好像做了很多事，卻不知道自己是誰.mp4"
process_video "4-6-2" "4-6-2.【存在迷惘】解除生涯迷惘的三層練習.mp4"
process_video "4-6-3" "4-6-3.【存在迷惘】延伸挑戰：完整版生涯探索實驗.mp4"
process_video "4-7-1" "4-7-1.【中年危機】 為什麼明明人生「應該穩定了」，你卻開始懷疑一切.mp4"
process_video "4-7-2" "4-7-2【中年危機】 解除中年危機的三層練習.mp4"

# Chapter 5: 關係
process_video "5-1" "5—1 關係裡的喔：你扮演了什麼角色？.mp4"
process_video "5-2-1" "5—2—1 重新家裡自我價值：建立關係_情緒界線，不討好也不退縮.mp4"
process_video "5-2-2" "5—2—2 練習：重新建立自我價值的三層練習.mp4"
process_video "5-3" "5—3 從防衛到連結：表達情緒與需求，讓真實的自己有機會被理解、被擁抱.mp4"
process_video "5-4-1" "5—4—1放下有毒關係：你值得一段不用讓你懷疑自己的美好關係.mp4"
process_video "5-4-2" "5—4—2 練習：放下有毒關係的三層練習.mp4"
process_video "5-5-1" "5—5—1 學會關係裡的鼓勵.mp4"
process_video "5-5-2" "5—5—2 練習：建立鼓勵習慣的三層練習.mp4"

# Chapter 6: 轉化
process_video "6-1-1" "6—1—1 畫出屬於你的內耗反應地圖.mp4"
process_video "6-1-2" "6—1—2 練習：改寫彈珠球反應.mp4"
process_video "6-2-1" "6—2—1 鬆綁信念：從受害者、英雄劇本，到冒險者劇本.mp4"
process_video "6-2-2" "6—2—2 練習：該寫你的人生劇本.mp4"
process_video "6-3" "6—3 長回我自己：你想成為什麼樣的人.mp4"
process_video "6-4" "6—4 生活中的內耗急救包.mp4"
process_video "6-5" "6—5 打造你的人生低耗行動挑戰卡.mp4"

echo ""
echo "========================================="
echo "ALL 63 VIDEOS PROCESSED"
echo "========================================="
echo ""
echo "Summary:"
for PREFIX in \
  0-1 \
  1-1 1-2 1-3 1-4 1-5 1-6 1-7 \
  2-1 2-2 2-3 2-4 2-5 2-6 2-7 2-8 \
  3-1 3-2-1 3-2-2 3-3-1 3-3-2 3-4-1 3-4-2 3-5-1 3-5-2 3-5-3 3-6-1 3-6-2 3-6-3 3-7 3-8 3-9 3-10 \
  4-1-1 4-1-2 4-2-1 4-2-2 4-3-1 4-3-2 4-4-1 4-4-2 4-5-1 4-5-2 4-6-1 4-6-2 4-6-3 4-7-1 4-7-2 \
  5-1 5-2-1 5-2-2 5-3 5-4-1 5-4-2 5-5-1 5-5-2 \
  6-1-1 6-1-2 6-2-1 6-2-2 6-3 6-4 6-5; do
  FRAMES=$(ls "$FDIR"/${PREFIX}_[0-9][0-9][0-9].jpg "$FDIR"/${PREFIX}_[0-9][0-9][0-9][0-9].jpg 2>/dev/null | wc -l | tr -d ' ')
  GRIDS=$(ls "$FDIR"/${PREFIX}_grid_[0-9][0-9].jpg "$FDIR"/${PREFIX}_grid_[0-9][0-9][0-9].jpg 2>/dev/null | wc -l | tr -d ' ')
  echo "  $PREFIX: $FRAMES frames, $GRIDS grids"
done
