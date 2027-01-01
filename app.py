import gradio as gr
import time
from huggingface_hub import inferenceClient

def reference(*args):
    time.sleep(0.5)
    return "Apple", "Boy", "Cat"

def hide_textbox():
    return gr.update(visible=False)

with gr.Blocks() as demo:
    gr.Markdown("<center><h1>Open LLM Explorer</h1></center>")
    gr.Markdown("Every LLm has its own unique features and capabilities. Open LLM is designed to provide a seamless experience for developers and users alike. It offers a wide range of functionalities that can be easily integrated into various applications. Whether you're looking to build chatbots, virtual assistants, or any other AI-powered solutions, Open LLM has got you covered.")

    prompt = gr.Textbox(label="Prompt", lines=3, placeholder="Type your prompt here...")
    token = gr.Textbox(label="Hugging Face Token", placeholder="Enter your token here...")

    with gr.Group():
        with gr.Row():
            generate_button = gr.Button(variant="primary", value="Generate")
            clear_button = gr.Button(variant="secondary", value="View Code")

    with gr.Row():
        a = gr.Markdown("**A:**")
        b = gr.Markdown("**B:**")
        c = gr.Markdown("**C:**")

    prompt.submit(
        fn=reference,
        inputs=[prompt, token],
        outputs=[a, b, c],
        show_progress="hidden"
    )

    gr.on(
        triggers=[prompt.submit, generate_button.click],
        fn=hide_textbox,
        inputs=[],
        outputs=[token]
    ).then(
        fn=reference,
        inputs=[prompt, token],
        outputs=[a, b, c],
        show_progress="hidden"
    )
        
    generate_button.click(
        fn=reference,
        inputs=[prompt, token],
        outputs=[a, b, c],
        show_progress="hidden"
    )

demo.launch()