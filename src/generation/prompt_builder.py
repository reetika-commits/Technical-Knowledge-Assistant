from langchain_core.prompts import ChatPromptTemplate

class PromptBuilder:
    def __init__(self):
        pass

    def prompt_service(self, question, documents)->str:
        context = self.get_context(documents)
        prompt=ChatPromptTemplate.from_template(
        """You are an assistant that answers questions using ONLY the provided context. 
        If the answer is not in the context, say “I don't know" based on the provided information.

        context:
        {context}

        question:
        {question}

        IMPORTANT RULES:
        1.  The context is primery source of information for answearing the question.
        2.  Do not invent answers beyond given context.
        3.  Add example and code snipt if available and applicable from the context ONLY.
        4.  Answer only the question provided. Do not generate additional questions, 
            related topics, or follow-up answers.
        
        The response MUST follow this structure:
            Question:
            Answer:
            Example:
        """)

        formatted_prompt = prompt.format(
        context=context,
        question=question
        )
        return formatted_prompt

    def get_context(self, documents):
        context = "\n\n".join(
            document.page_content for document in documents
        )
        return context
    

