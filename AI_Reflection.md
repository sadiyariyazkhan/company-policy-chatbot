# AI Assistance and Reflection

I used AI assistance during the development of the NovaTech Solutions Policy Chatbot. AI helped me understand the project requirements, organize the Python files, write the initial chatbot logic, create the policy retrieval function, develop the Streamlit interface, and prepare the automated evaluation and testing scripts.

I reviewed the generated code, ran it locally, and tested the chatbot using questions based on the fictional company policies. I also used AI assistance to identify and correct issues during development.

One mistake I identified was in the initial work-from-home question matching logic. The code recognized phrases such as "work from home" and "remote work", but initially did not account for the hyphenated phrase "work-from-home". I found this by comparing the wording of the evaluation question with the conditions in the chatbot code. I corrected the matching logic to support the hyphenated version and tested it again.

I also evaluated the chatbot with ten questions. The evaluation deliberately simulated an incorrect answer of 21 casual leave days, although the actual policy states 12 days. The evaluation correctly detected this error and reported a score of 90%.

During final verification, all 10 automated unit tests passed. The separate evaluation reported 9 passed and 1 failed because of the deliberately injected incorrect answer.

This project helped me understand that AI-generated code should not be accepted without review. Testing, checking answers against source documents, and verifying edge cases are important to building reliable applications.

The final chatbot is a rule-based prototype using Python and Streamlit, rather than an LLM-powered chatbot.