import gradio as gr
from main import execute_graph


def chat(query):
    # Simple cleaning of input
    query = query.strip()
    if not query:
        return "Please type a question."
    return execute_graph(query)


with gr.Blocks(title="My Personal AI Assistant") as ui:
    gr.Markdown(
        """
        # 🧠 Personal AI Assistant
        Ask about news or any general question below:
        """
    )

    with gr.Row():
        user_input = gr.Textbox(
            lines=2,
            placeholder="Type your question here...",
            label="Your Question"
        )

    with gr.Row():
        output_box = gr.Textbox(
            lines=10,
            label="Assistant's Response",
            interactive=False
        )

    submit_btn = gr.Button("Ask")

    # Bind button click and pressing Enter to chat function
    submit_btn.click(chat, inputs=user_input, outputs=output_box)
    user_input.submit(chat, inputs=user_input, outputs=output_box)

ui.launch(share=True)
