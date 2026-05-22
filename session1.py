import streamlit as st

#  
if 'liked' not in st.session_state:
    st.session_state['liked'] = False
    
label = '❤❤❤' if st.session_state['liked'] else "o"

if st.button("label"):
    st.session_state['liked'] = not st.session_state['liked']


# 1. 초기화 가드(조건문을 통한 가드): 세션초기값 세팅[처음 한 번만 생성]
if 'count' not in st.session_state:
    st.session_state['count'] = 0


# 2.초기화 시키기 count = 0으로
col1, col2 = st.columns([3, 1])
with col1:
    if st.button('클릭'):
        st.session_state['count'] += 1

with col2:
    if st.button('초기화'):
        st.session_state['count'] = 0
    
# 현재 값 출력 , # 읽어서 보여주기
st.write(
    "클릭 횟수:",
    st.session_state['count']
)
    
