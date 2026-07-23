import streamlit as st


st.set_page_config(page_title="OpenAI 챗봇", page_icon="💬")
st.title("💬 OpenAI 챗봇")
st.caption("모델: gpt-4o-mini")

if "messages" not in st.session_state:
    st.session_state.messages = []

if st.button("대화 초기화"):
    st.session_state.messages = []
    st.rerun()

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

try:
    api_key = st.secrets["OPENAI_API_KEY"]
except (FileNotFoundError, KeyError):
    api_key = None

if not api_key:
    st.warning("Streamlit Community Cloud Secrets에 OPENAI_API_KEY를 설정해 주세요.")
    st.stop()

if prompt := st.chat_input("메시지를 입력하세요"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("답변을 생성하고 있습니다..."):
            try:
                from openai import OpenAI

                response = OpenAI(api_key=api_key).chat.completions.create(
                    model="gpt-4o-mini",
                    messages=st.session_state.messages,
                )
                answer = response.choices[0].message.content or "응답 내용이 없습니다."
            except Exception:
                answer = "응답을 생성하지 못했습니다. API 키와 사용 한도를 확인해 주세요."
        st.markdown(answer)
    st.session_state.messages.append({"role": "assistant", "content": answer})
