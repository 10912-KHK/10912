
import streamlit as st

# 페이지 설정
st.set_page_config(
    page_title="우주 천체 탐험 퀴즈",
    layout="centered"
)

st.title("🚀 신비로운 우주 천체 탐험 퀴즈")
st.caption("우주의 놀라운 비밀을 맞혀보세요!")

# 퀴즈 데이터
quiz_data = [
    {
        "question": "방패자리 방향으로 불타오르는 듯한 붉은빛의 초거성, 태양 반지름의 약 2,150배에 달하는 거대한 체적을 자랑하는 이 별은 무엇일까요? 태양계 중심에 놓는다면 그 표면은 토성 궤도를 넘어설 정도로 압도적인 크기를 가집니다.",
        "image": "https://mblogthumb-phinf.pstatic.net/MjAyNDA2MThfNjUg/MDAxNzE4Njg5MTU0MjU4.Vz110f47LeoErFjCBw3AKFh7oVI862wf2pCm88Gdmtgg.yqz0u8PEg5cTDBglo6uKK94-MEguVOgjIMBXVKDFdD0g.JPEG/3.jpg?type=w800",
        "options": ["베텔게우스", "안타레스", "스테파니손 2-18", "VY 캔니스 마요리스"],
        "answer": "스테파니손 2-18",
        "reason": "스테파니손 2-18은 관측된 항성 중 가장 거대한 별 후보로 꼽히는 초거성입니다.",
        "background": "✨ **우주 배경지식:** 이 별의 부피는 태양의 약 100억 배로 추정됩니다. 빛의 속도로 이 별의 둘레를 한 바퀴 도는 데에도 약 8.7시간이 걸릴 정도로 거대합니다."
    },

    {
        "question": "태양을 제외하고 지구에서 가장 가까운 별은 무엇일까?",
        "image": "https://commons.wikimedia.org/wiki/Special:FilePath/Pr%C3%B3xima_Centauri.png",
        "options": [
            "① 시리우스",
            "② 프록시마 센타우리",
            "③ 알파 센타우리 A",
            "④ 베텔게우스"
        ],
        "answer": "② 프록시마 센타우리",
        "reason": "프록시마 센타우리는 지구에서 약 4.24광년 떨어져 있어. 빛의 속도로 이동해도 4년이 넘게 걸리는 거리야.",
        "background": "✨ **우주 배경지식:** 프록시마 센타우리는 태양계에서 가장 가까운 항성입니다. 너무 멀리 떨어져 있어서 현재의 우주 기술로는 직접 여행하기가 매우 어렵습니다."
    },

    {
        "question": "태양 질량의 약 660억 배라는 상상을 초월하는 초거대 질량을 가졌으며, 사방으로 강력한 에너지를 내뿜는 초대질량 블랙홀은 무엇일까요?",
        "image": "https://upload.wikimedia.org/wikipedia/commons/c/c8/Ton618.png",
        "options": ["궁수자리 A*", "M87 블랙홀", "시그너스 X-1", "TON 618"],
        "answer": "TON 618",
        "reason": "TON 618은 매우 거대한 질량을 가진 초대질량 블랙홀입니다.",
        "background": "✨ **우주 배경지식:** TON 618은 블랙홀 주변의 가스가 강한 빛을 내뿜는 퀘이사 형태로 발견되었습니다. 중심부 블랙홀의 규모는 상상을 초월할 정도로 거대합니다."
    },

    {
        "question": "허블과 제임스 웹 우주망원경이 포착한 경이로운 우주 풍경 중 하나인 '창조의 기둥(Pillars of Creation)'입니다. 독수리 성운(M16) 내부에 위치한 이 가스 기둥은 지구로부터 약 6,500광년 떨어져 있습니다. 주로 어떤 성분으로 이루어져 있을까요?",
        "image": "https://images-assets.nasa.gov/image/PIA04200/PIA04200~orig.jpg",
        "options": [
            "고온의 플라즈마와 철 입자",
            "액체 메테인과 얼음 결정",
            "차가운 수소 가스와 우주 먼지",
            "산소 가스와 규산염 암석"
        ],
        "answer": "차가운 수소 가스와 우주 먼지",
        "reason": "창조의 기둥은 차가운 가스와 성간 먼지들이 모여 있는 곳으로, 내부에서는 새로운 별들이 태어납니다.",
        "background": "✨ **우주 배경지식:** 이 거대한 가스 기둥들의 길이는 수 광년에 이릅니다. 제임스 웹 망원경은 적외선 관측을 통해 두터운 먼지 기둥 내부의 아기 별들을 관측했습니다."
    },

    {
        "question": "토성의 가장 큰 위성이자 두꺼운 대기를 가진 이 천체는 놀랍게도 지표에 거대한 호수와 바다를 가지고 있습니다. 이 호수와 바다를 채우고 있는 액체의 주성분은 무엇일까요?",
        "image": "https://science.nasa.gov/wp-content/uploads/2023/09/PIA06081.jpg",
        "options": [
            "액체 상태의 물",
            "액체 메테인과 에테인",
            "액체 암모니아",
            "용융된 규산염"
        ],
        "answer": "액체 메테인과 에테인",
        "reason": "타이탄은 극도로 낮은 표면 온도 때문에 물 대신 메테인과 에테인이 액체 상태로 존재할 수 있습니다.",
        "background": "✨ **우주 배경지식:** 타이탄은 토성의 가장 큰 위성이며, 지구처럼 강, 호수, 바다, 비가 존재합니다. 다만 지구의 물 순환과 달리 메테인과 에테인이 순환하는 메테인 순환 시스템을 가지고 있습니다. 크라켄 마레(Kraken Mare)는 타이탄에서 가장 큰 바다입니다."
    }
]

# 세션 상태 초기화
if "game_state" not in st.session_state:
    st.session_state.game_state = {
        "current_idx": 0,
        "score": 0,
        "submitted": False,
        "scored_questions": set()
    }

state = st.session_state.game_state
idx = state["current_idx"]

# 퀴즈 진행
if idx < len(quiz_data):

    current = quiz_data[idx]

    st.divider()
    st.subheader(f"🚀 문제 {idx + 1} / {len(quiz_data)}")

    # 문제
    st.markdown(f"### {current['question']}")

    # 사진을 문제와 함께 먼저 출력
    try:
        st.image(
            current["image"],
            caption="🔭 천체 이미지",
            use_container_width=True
        )
    except Exception:
        st.warning("사진을 불러오지 못했습니다.")
        st.markdown(f"[사진 원본 보기]({current['image']})")

    st.divider()

    # 선택지
    choice = st.radio(
        "정답을 선택하세요:",
        current["options"],
        key=f"radio_{idx}",
        disabled=state["submitted"]
    )

    # 정답 확인
    if not state["submitted"]:

        if st.button("정답 확인하기", key=f"submit_{idx}"):

            state["submitted"] = True

            if choice == current["answer"]:
                if idx not in state["scored_questions"]:
                    state["score"] += 1
                    state["scored_questions"].add(idx)

            st.rerun()

    # 정답 및 해설
    if state["submitted"]:

        st.divider()

        if choice == current["answer"]:
            st.success("⭕ 정답입니다!")
        else:
            st.error(f"❌ 오답입니다! 정답은 **{current['answer']}**입니다.")

        st.markdown("### 📖 정답 해설")
        st.write(current["reason"])

        st.info(current["background"])

        st.divider()

        # 다음 문제
        if st.button("다음 문제로 이동 ➡️", key=f"next_{idx}"):

            state["current_idx"] += 1
            state["submitted"] = False

            st.rerun()

# 모든 문제 완료
else:

    st.balloons()

    st.title("🌌 우주 탐험 완료!")

    st.success("모든 문제를 해결하셨습니다.")

    st.metric(
        label="최종 획득 점수",
        value=f"{state['score']} / {len(quiz_data)}"
    )

    if st.button("다시 도전하기 🔄"):

        st.session_state.game_state = {
            "current_idx": 0,
            "score": 0,
            "submitted": False,
            "scored_questions": set()
        }

        st.rerun()
