try:
    import streamlit as st
except Exception:
    # Provide a minimal fallback when streamlit is not installed so linters
    # and environments without Streamlit can still run this file.
    class _Stub:
        def title(self, txt):
            print(txt)

        def write(self, txt):
            print(txt)

    st = _Stub()


st.title("🎈 My new app")
st.write(
    "Let's start building! For help and inspiration, head over to [docs.streamlit.io](https://docs.streamlit.io/)."
)
