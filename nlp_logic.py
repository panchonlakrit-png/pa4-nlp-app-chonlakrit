import json
from google import genai
from google.genai import types
import pandas as pd

def analyze_songs(
    mood_or_topic: str, language_choice: str, num_songs: int, api_key) -> pd.DataFrame:
  client = genai.Client(api_key=api_key)

  prompt = f"""
    คุณคือผู้เชี่ยวชาญด้านดนตรีและภาษาศาสตร์ (NLP & Music Linguist)
    จงแนะนำเพลงจำนวน {num_songs} เพลง ที่มีเนื้อหาหรืออารมณ์สอดคล้องกับโจทย์ต่อไปนี้:
    - หัวข้อ/อารมณ์ที่ต้องการ: "{mood_or_topic}"
    - เงื่อนไขภาษาของเพลง: "{language_choice}" (หากเลือกทั้งสองภาษา ให้คละเพลงไทยและเพลงสากลในสัดส่วนที่ใกล้เคียงกัน)

    สำหรับแต่ละเพลง ให้วิเคราะห์เชิงลึกและตอบกลับเป็น JSON Array เท่านั้น โดยแต่ละ Object ต้องมี key ดังนี้:
    1. "song_title": ชื่อเพลง
    2. "artist": ชื่อศิลปิน
    3. "language": ภาษาของเพลง ("Thai" หรือ "English" หรือ อื่น ๆ)
    4. "key_lyric": ยกตัวอย่างท่อนร้องสำคัญ (1-2 บรรทัด) ที่สื่อถึงอารมณ์ตามโจทย์ได้ชัดเจนที่สุด
    5. "figurative_analysis": อธิบายความหมายแฝง กลวิธีทางภาษา หรือโวหารภาพพจน์ (เช่น อุปมา อุปลักษณ์ สัญลักษณ์ การเล่นคำ) ในท่อนเพลงนั้นเป็นภาษาไทย
    6. "vocab_or_idiom": สกัดคำศัพท์ สำนวน หรือวลีเด่นจากท่อนเพลงนั้น 1-2 คำ พร้อมคำแปลและความหมายเชิงลึก
    7. "mood_score": ประเมินระดับความเข้มข้นของอารมณ์ตามโจทย์ (ตัวเลขจำนวนเต็ม 1 ถึง 10)
    """

  response = client.models.generate_content(
      model="gemini-3.5-flash-lite",
      contents=prompt,
      config=types.GenerateContentConfig(
          response_mime_type="application/json",
          temperature=0.7, 
      ),
  )

  data = json.loads(response.text)
  df = pd.DataFrame(data)
  return df
