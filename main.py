import gradio as gr
from deep_translator import GoogleTranslator


def translate_english_to_hindi(text):
    if not text or not text.strip():
        return ""
    try:
        translated = GoogleTranslator(source="en", target="hi").translate(text)
        return translated
    except Exception as e:
        return f"⚠️ Error during translation: {e}"


with gr.Blocks(
    title="English to Hindi Translator",
    theme=gr.themes.Soft(
        primary_hue="indigo",
        secondary_hue="violet",
        neutral_hue="slate",
    ),
    css="""
        .gradio-container {
            max-width: 860px !important;
            margin: auto;
        }
        .title-block {
            text-align: center;
            padding: 1.5rem 0 0.5rem;
        }
        .title-block h1 {
            font-size: 2rem;
            font-weight: 700;
            background: linear-gradient(90deg, #6366f1, #a855f7);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }
        .title-block p {
            color: #94a3b8;
            margin-top: 0.25rem;
        }
        footer { display: none !important; }
    """,
) as demo:

    with gr.Column(elem_classes="title-block"):
        gr.HTML("""
            <h1>🇮🇳 English → Hindi Translator</h1>
            <p>Powered by Google Translate API (free) via deep-translator</p>
        """)

    with gr.Row(equal_height=True):
        with gr.Column():
            input_text = gr.Textbox(
                label="English Text",
                placeholder="Type or paste your English text here...",
                lines=10,
                max_lines=20,
            )
            with gr.Row():
                clear_btn = gr.Button("🗑️ Clear", variant="secondary")
                translate_btn = gr.Button("Translate →", variant="primary", scale=2)

        with gr.Column():
            output_text = gr.Textbox(
                label="Hindi Translation",
                placeholder="Hindi translation will appear here...",
                lines=10,
                max_lines=20,
                show_copy_button=True,
            )

    with gr.Accordion("📝 Examples", open=False):
        gr.Examples(
            examples=[
                ["Hello, how are you?"],
                ["India is a beautiful country with rich culture and heritage."],
                ["Technology is changing the world at a rapid pace."],
                ["The quick brown fox jumps over the lazy dog."],
            ],
            inputs=input_text,
        )

    translate_btn.click(
        fn=translate_english_to_hindi,
        inputs=input_text,
        outputs=output_text,
    )

    input_text.submit(
        fn=translate_english_to_hindi,
        inputs=input_text,
        outputs=output_text,
    )

    clear_btn.click(
        fn=lambda: ("", ""),
        inputs=[],
        outputs=[input_text, output_text],
    )


if __name__ == "__main__":
    demo.launch(share=False)
