#!/bin/bash
# Download YouTube auto-generated English subtitles for all 28 videos
# of "打造第二大腦，資訊超載時代的高效能知識管理術" (Building a Second Brain)

SUBDIR="$(dirname "$0")/../subtitles"
mkdir -p "$SUBDIR"

download_sub() {
  local ID="$1"
  local TITLE="$2"
  local YT_ID="$3"
  local OUTFILE="${SUBDIR}/${ID}_${TITLE}_en-us_youtube_autogen"

  if [ -f "${OUTFILE}.srt" ]; then
    echo "[$ID] Already exists: ${ID}_${TITLE}_en-us_youtube_autogen.srt"
    return
  fi

  echo "[$ID] Downloading: $TITLE (YT: $YT_ID)..."
  yt-dlp \
    --write-auto-sub \
    --sub-lang en \
    --sub-format srt \
    --skip-download \
    --no-warnings \
    -o "${OUTFILE}" \
    "https://www.youtube.com/watch?v=${YT_ID}" 2>&1 | grep -v "^\[" || true

  # yt-dlp may save as .en.srt — rename to .srt if needed
  if [ -f "${OUTFILE}.en.srt" ]; then
    mv "${OUTFILE}.en.srt" "${OUTFILE}.srt"
    echo "[$ID] ✓ Saved: ${ID}_${TITLE}_en-us_youtube_autogen.srt"
  elif [ -f "${OUTFILE}.srt" ]; then
    echo "[$ID] ✓ Saved: ${ID}_${TITLE}_en-us_youtube_autogen.srt"
  else
    echo "[$ID] ✗ FAILED to download subtitles for $TITLE"
  fi
}

echo "========================================="
echo "Downloading YouTube auto-subs (English)"
echo "Course: 打造第二大腦，資訊超載時代的高效能知識管理術"
echo "========================================="
echo ""

# Chapter 1
download_sub "1-1" "第二大腦的願景與價值" "v6C_4piiRTY"
download_sub "1-2" "第二大腦是什麼" "tdELM4-AjMY"
download_sub "1-3" "第二大腦如何運作" "IOBIMHvuUFw"
download_sub "1-4" "選擇適合的筆記應用程式" "6bMnSV7icog"
download_sub "1-5" "個人筆記vs工作筆記" "s4vwICo-Y80"
download_sub "1-6" "CODE系統" "WL6-5HcfmFE"

# Chapter 2
download_sub "2-1" "建立自己的知識庫" "rXHn04SrjrI"
download_sub "2-2" "我最喜愛的12個問題" "hCcKJF8bw5A"
download_sub "2-3" "四個紀錄標準：如何避免紀錄過多或過少" "7_Z8d2rEjY4"
download_sub "2-4" "打造你的筆記獲取工作箱" "YEWbQDBR1KI"

# Chapter 3
download_sub "3-1" "行動導向的筆記整理方式" "O-GN0wv6ejU"
download_sub "3-2" "PARA系統如何運作" "Oh6Ng88j2wE"
download_sub "3-3" "PARA的實踐運用" "1JFtQnS4urc"
download_sub "3-4" "這個筆記應該存放在哪裡" "UVeBqI7X77Y"
download_sub "3-5" "完成專案的重要性" "AQqDANz1UlA"

# Chapter 4
download_sub "4-1" "可發現性質——讓筆記變得有用的關鍵" "15c-LR1GbZ8"
download_sub "4-2" "重點標示2.0：漸進式摘要技術" "rh-G-UeWQIo"
download_sub "4-3" "漸進式摘要的四個範例" "1CKG5W1sLQs"
download_sub "4-4" "三個常見的錯誤及如何避免" "JIcr-p4aVa8"

# Chapter 5
download_sub "5-1" "你的注意力是你最珍貴的資源" "8DUFD6rV7_U"
download_sub "5-2" "如何創造中間產物封包" "cBJVe0mZAlc"
download_sub "5-3" "如何快速找到需要的筆記" "IWa7T7EDRXI"

# Chapter 6
download_sub "6-1" "思維發散與收斂：增強創意" "WrpL2d8Mjok"
download_sub "6-2" "創意工作的三個策略" "TjTJbzsvnsc"
download_sub "6-3" "第二大腦檢查表1：專案啟動" "509mtnAPSxQ"
download_sub "6-4" "第二大腦檢查表二：專案完成" "IjQr-4YP7S0"
download_sub "6-5" "第二大腦檢查表三：每週回顧" "aLP9TWVw2Zg"
download_sub "6-6" "從匱乏到靈感豐富的轉變" "UnY1KGIFs9Y"

echo ""
echo "========================================="
echo "DOWNLOAD COMPLETE"
echo "========================================="
echo ""
echo "Files in ${SUBDIR}:"
ls -1 "${SUBDIR}"/*_en-us_youtube_autogen.srt 2>/dev/null | wc -l | tr -d ' '
echo " SRT files downloaded."
