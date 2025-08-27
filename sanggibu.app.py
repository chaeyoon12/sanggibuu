import streamlit as st

# 페이지 설정
st.set_page_config(page_title="귀여운 학과 키워드 검색", page_icon="🐝")

st.title("🐝 학과 키워드 검색")

# 학과별 키워드
keywords = {
    "인공지능학과": ["머신러닝", "딥러닝", "자연어처리", "로봇공학"],
    "에너지공학과": ["재생에너지", "탄소중립", "에너지저장", "태양광"],
    "생명과학과": ["유전자편집", "세포공학", "바이오인포매틱스", "신약개발"]
}

# 학과 입력
major = st.text_input("학과를 입력하세요 📝")

if st.button("검색하기"):
    results = keywords.get(major, ["해당 학과 정보가 아직 없어요 🥺"])
    
    for r in results:
        st.markdown(f"✨ {r}  \n🔍 [구글 스칼라에서 검색](https://scholar.google.com/scholar?q={r})")