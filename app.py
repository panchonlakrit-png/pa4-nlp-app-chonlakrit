import pandas as pd
import streamlit as st
from nlp_logic import analyze_songs  

# 1. Page Configuration
st.set_page_config(
    page_title="Song & Lyric Analyzer",
    page_icon="🎵",
    layout="wide",
)

# 2. Botanical Minimalist Theme & Custom Styling
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Prompt:wght@300;400;500;600&display=swap');

    html, body, [class*="css"], .stApp {
        font-family: 'Prompt', sans-serif !important;
        background-color: #F7F4D5 !important;
        color: #0A3323 !important;
    }

    header[data-testid="stHeader"] {
        background-color: #F7F4D5 !important;
    }

    section[data-testid="stSidebar"] {
        background-color: #EAE5C2 !important;
        border-right: 1px solid #D5CFA8;
    }

    h1, h2, h3, .stMarkdown p {
        color: #0A3323 !important;
    }

    textarea {
        background-color: #FFFFFF !important;
        color: #0A3323 !important;
        border: 1.5px solid #839958 !important;
        border-radius: 12px !important;
        font-family: 'Prompt', sans-serif !important;
    }

    div.stButton > button[kind="primary"] {
        background-color: #839958 !important;
        color: #FFFFFF !important;
        border: none !important;
        border-radius: 25px !important;
        padding: 0.5rem 2rem !important;
        font-weight: 500 !important;
    }
    div.stButton > button[kind="primary"]:hover {
        background-color: #0A3323 !important;
        color: #F7F4D5 !important;
    }

    div.stDownloadButton > button {
        background-color: #D3968C !important;
        color: #0A3323 !important;
        border: none !important;
        border-radius: 25px !important;
        padding: 0.5rem 1.8rem !important;
        font-weight: 500 !important;
    }
    div.stDownloadButton > button:hover {
        background-color: #0A3323 !important;
        color: #F7F4D5 !important;
    }

    /* Bordered containers & metric cards */
    div[data-testid="stVerticalBlockBorderWrapper"] {
        background-color: #FFFFFF !important;
        border-radius: 16px !important;
        border: 1.5px solid #0A3323 !important;
    }

    div[data-testid="stMetric"] {
        background-color: #FFFFFF !important;
        padding: 16px 20px !important;
        border-radius: 16px !important;
        border: 1.5px solid #0A3323 !important;
    }
    div[data-testid="stMetricLabel"] p {
        color: #839958 !important;
        font-weight: 500 !important;
        font-size: 1rem !important;
    }
    div[data-testid="stMetricValue"] div {
        color: #0A3323 !important;
        font-weight: 600 !important;
    }

    /* Expander box styling */
    div[data-testid="stExpander"] {
        background-color: #FFFFFF !important;
        border: 1.5px dashed #0A3323 !important;
        border-radius: 14px !important;
    }

    /* Tabs styling */
    button[data-baseweb="tab"] {
        font-family: 'Prompt', sans-serif !important;
        color: #0A3323 !important;
        border-radius: 10px 10px 0 0 !important;
        padding: 8px 24px !important;
    }
    button[data-baseweb="tab"][aria-selected="true"] {
        background-color: #0A3323 !important;
        color: #F7F4D5 !important;
        font-weight: 600 !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# Sidebar settings for song analysis
with st.sidebar:
  st.header("⚙️ ตั้งค่าการค้นหา")
  language_choice = st.selectbox(
      "เลือกภาษาของเพลง:",
      options=["ทั้งเพลงไทยและเพลงสากล", "เฉพาะเพลงไทย", "เฉพาะเพลงสากล"],
  )
  num_songs = st.slider(
      "จำนวนเพลงที่ต้องการ:",
      min_value=2,
      max_value=10,
      value=4,
  )

# ==========================================
# 1. HEADER BOX WITH SUBTITLE (Matches Sketch Top Box)
# ==========================================
with st.container(border=True):
  st.title("🎵 Song & Lyric Analyzer")
  st.markdown(
      "ค้นหาบทเพลงที่ตรงใจและวิเคราะห์ความหมาย "
      "จัดทำโดย: **ชลกฤษ วัชรรัตนพล (รหัสนิสิต 6940050222)**"
      "สามารถเลือกจำนวนเพลงและประเภทเพลงได้ที่การตั้งค่าด้านซ้านบน"
  )

st.write("")

# ==========================================
# 2. COLLAPSIBLE INPUT BOX (Matches Sketch "click to open" Box)
# ==========================================
with st.expander(
    "▶ บรรยายอารมณ์ ความรู้สึก หรือเนื้อเพลงที่ต้องการวิเคราะห์ (คลิกเพื่อเปิด/ปิด)",
    expanded=True,
):
  mood_or_topic = st.text_area(
      label="mood_input",
      label_visibility="collapsed",
      placeholder=(
          "เช่น แอบรักเพื่อนสนิทแต่ไม่กล้าบอก เพราะกลัวเสียเพื่อน หรือ"
          " ความเหงากับชีวิตในเมืองยามค่ำคืน..."
      ),
      height=100,
  )
  search_clicked = st.button("🔍 ค้นหาและวิเคราะห์เพลง", type="primary")

# Run analysis and store in session_state so switching tabs keeps results visible
if search_clicked:
  if mood_or_topic.strip() == "":
    st.warning("⚠️ กรุณาพิมพ์อารมณ์หรือหัวข้อเพลงก่อนกดปุ่ม")
  else:
    api_key = st.secrets["GEMINI_API_KEY"]
    with st.spinner("กำลังคัดเลือกเพลงและวิเคราะห์ภาษา..."):
      try:
        st.session_state["analysis_df"] = analyze_songs(
            mood_or_topic=mood_or_topic,
            language_choice=language_choice,
            num_songs=num_songs,
            api_key=api_key,
        )
      except Exception as e:
        st.error(f"เกิดข้อผิดพลาดในการประมวลผล: {e}")

df = st.session_state.get("analysis_df", None)

st.write("")

# ==========================================
# 3. THREE METRIC CARDS (Matches Sketch 3-Column Row)
# ==========================================
col1, col2, col3 = st.columns(3)
if df is not None and not df.empty:
  col1.metric("🎵 เพลงทั้งหมด", f"{len(df)} เพลง")
  col2.metric("📊 อารมณ์เฉลี่ย", f"{df['mood_score'].mean():.1f} / 10")
  col3.metric(
      "✨ เข้มข้นสูงสุด",
      df.loc[df["mood_score"].idxmax(), "song_title"],
  )
else:
  col1.metric("🎵 เพลงทั้งหมด", "00")
  col2.metric("📊 อารมณ์เฉลี่ย", "00")
  col3.metric("✨ เข้มข้นสูงสุด", "00")

st.write("")

# ==========================================
# 4. CHART AND TABLE TABS (Matches Sketch Tabs & Output Box)
# ==========================================
tab_chart, tab_table = st.tabs(["Chart", "Table"])

with tab_chart:
  with st.container(border=True):
    if df is not None and not df.empty:
      st.markdown("##### ระดับความเข้มข้นของอารมณ์รายเพลง (Mood Score)")
      chart_df = df[["song_title", "mood_score"]].set_index("song_title")
      st.bar_chart(
          chart_df,
          horizontal=True,
          color="#839958",
      )
    else:
      st.info("กรอกอารมณ์เพลงด้านบนแล้วกดปุ่มค้นหา เพื่อแสดงกราฟเปรียบเทียบคะแนนอารมณ์ของแต่ละเพลง")

with tab_table:
  with st.container(border=True):
    if df is not None and not df.empty:
      styled_df = (
          df.rename(
              columns={
                  "song_title": "ชื่อเพลง",
                  "artist": "ศิลปิน",
                  "language": "ภาษา",
                  "key_lyric": "ท่อนร้องสำคัญ",
                  "figurative_analysis": "วิเคราะห์โวหารและความหมายแฝง",
                  "vocab_or_idiom": "คำศัพท์ / สำนวนเด่น",
                  "mood_score": "ระดับอารมณ์ (1-10)",
              }
          )
          .style.set_table_styles([
              {
                  "selector": "table",
                  "props": [
                      ("background-color", "#FFFFFF"),
                      ("border-collapse", "collapse"),
                  ],
              },
              {
                  "selector": "th",
                  "props": [
                      ("background-color", "#0A3323"),
                      ("color", "#F7F4D5"),
                      ("font-weight", "500"),
                      ("padding", "12px"),
                      ("text-align", "left"),
                  ],
              },
              {
                  "selector": "td",
                  "props": [
                      ("white-space", "pre-wrap"),
                      ("vertical-align", "top"),
                      ("color", "#0A3323"),
                      ("padding", "12px"),
                      ("border-bottom", "1px solid #EAE5C2"),
                  ],
              },
          ])
          .background_gradient(subset=["ระดับอารมณ์ (1-10)"], cmap="YlGn")
      )
      st.table(styled_df)

      st.write("")
      csv_data = df.to_csv(index=False).encode("utf-8-sig")
      st.download_button(
          label="📥 ดาวน์โหลดตารางผลลัพธ์ (.csv)",
          data=csv_data,
          file_name="lyric_analysis_result.csv",
          mime="text/csv",
      )
    else:
      st.info("ยังไม่มีข้อมูลตาราง กรุณากดปุ่มค้นหาและวิเคราะห์เพลงด้านบน")

# ==========================================
# 5. FOOTER (Matches Sketch Bottom Text)
# ==========================================
st.divider()
st.markdown(
    "<p style='text-align: center; color: #839958; font-size: 0.9rem;'>"
    "made with Streamlit • Song & Lyric Analyzer"
    "</p>",
    unsafe_allow_html=True,
)
