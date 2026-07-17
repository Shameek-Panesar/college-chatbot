import uuid
import streamlit as st

from chatbot import ask_bot
from database import save_student
from intent import get_intent
from analytics_router import analytics_router
from memory import save_message

st.set_page_config(
    page_title="College Admission Assistant",
    page_icon="🎓"
)

st.title("🎓 College Admission Assistant")
st.write("How may I assist you today?")

if "messages" not in st.session_state:
    st.session_state.messages = []

if "show_form" not in st.session_state:
    st.session_state.show_form = False

if "conversation_id" not in st.session_state:
    st.session_state.conversation_id = str(uuid.uuid4())

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

user_input = st.chat_input("Ask a question...")

if user_input:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    with st.chat_message("user"):
        st.markdown(user_input)

    save_message(
        st.session_state.conversation_id,
        "user",
        user_input
    )

    intent = get_intent(user_input)

    if intent == "admission":

        response = (
            "Sure! Please fill in the admission form below."
        )

        st.session_state.show_form = True

    elif intent == "analytics":

        analytics_result = analytics_router(user_input)

        if analytics_result is None:

            response = (
                "Sorry, I couldn't understand that analytics question."
            )

        else:

            with st.spinner("Analyzing database..."):

                response = ask_bot(
                    user_input,
                    st.session_state.conversation_id,
                    analytics_result
                )

    else:

        with st.spinner("Thinking..."):

            response = ask_bot(
                user_input,
                st.session_state.conversation_id
            )

    with st.chat_message("assistant"):
        st.markdown(response)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": response
        }
    )

    save_message(
        st.session_state.conversation_id,
        "assistant",
        response
    )

if st.session_state.show_form:

    st.divider()

    st.header("Admission Form")

    with st.form("admission_form"):

        name = st.text_input("Full Name")

        email = st.text_input("Email")

        phone = st.text_input("Phone Number")

        course = st.text_input("Course")

        qualification = st.text_input("Qualification")

        percentage = st.number_input(
            "Percentage",
            min_value=0.0,
            max_value=100.0,
            step=0.1
        )

        submit = st.form_submit_button("Submit Admission")

        if submit:

            if (
                not name
                or not email
                or not phone
                or not course
                or not qualification
            ):

                st.error("Please fill in all the required fields.")

            else:

                save_student(
                    name,
                    email,
                    phone,
                    course,
                    qualification,
                    percentage
                )

                st.success("🎉 Admission details saved successfully!")

                st.session_state.show_form = False

