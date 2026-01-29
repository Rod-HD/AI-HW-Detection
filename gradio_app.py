'''# gradio_app.py
import gradio as gr
import torch
from predict import load_model, predict_image

MODEL_PATH = "best_model.pth"

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
model = load_model(MODEL_PATH, device)

def classify_image(img):  # img: PIL image or numpy array provided by gradio
    # Gradio passes path-like or PIL image; predict_image expects path, so save temp
    import tempfile, os
    from PIL import Image
    if not isinstance(img, Image.Image):
        img = Image.fromarray(img)
    tf = tempfile.NamedTemporaryFile(delete=False, suffix=".jpg")
    tmp_path = tf.name
    img.save(tmp_path)
    try:
        pred, probs, lap_var = predict_image(model, tmp_path, device)
        label = "AI-generated" if pred==1 else "Human-written"
        text = f"{label}\nHuman={probs[0]:.3f}, AI={probs[1]:.3f}\nLaplacian variance={lap_var:.2f}"
    finally:
        os.remove(tmp_path)
    return text

iface = gr.Interface(fn=classify_image,
                     inputs=gr.Image(type="pil"),
                     outputs="text",
                     title="Handwriting: Human vs AI",
                     description="Upload an image of a handwritten page")
if __name__ == "__main__":
    iface.launch(share=False)  # set share=True to get public link'''



import os
import tempfile
import gradio as gr
import torch
from PIL import Image

from predict import predict_and_explain
from ui import build_theme

MODEL_PATH = "best_model.pth"
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

def _save_temp_image(img) -> str:
    if not isinstance(img, Image.Image):
        img = Image.fromarray(img)
    tf = tempfile.NamedTemporaryFile(delete=False, suffix=".jpg")
    tmp_path = tf.name
    img.save(tmp_path)
    return tmp_path

def classify_with_explain(img):
    """
    Return: (pill_html, explain_md)
    """
    tmp_path = _save_temp_image(img)
    try:
        final_label, explanations = predict_and_explain(MODEL_PATH, tmp_path, device)

        if str(final_label).lower() == "ai":
            pill = "<span class='result-pill pill-ai'>⚠️ Do AI tạo</span>"
        else:
            pill = "<span class='result-pill pill-human'>✅ Người viết</span>"

        if not explanations:
            explanations = ["Không có giải thích."]

        explain_md = "### Giải thích\n" + "\n".join([f"- {e}" for e in explanations])
        return pill, explain_md
    finally:
        try:
            os.remove(tmp_path)
        except Exception:
            pass

with open("ui/styles.css", "r", encoding="utf-8") as f:
    CUSTOM_CSS = f.read()

theme = build_theme()

with gr.Blocks(theme=theme, css=CUSTOM_CSS, title="Phân loại chữ viết tay") as demo:
    gr.Markdown(
        """
        <div id="app-shell">
          <div class="hero">
            <div class="app-title">
              <h1 style="margin:0;">Phân loại chữ viết tay</h1>
              <span class="app-badge">Xanh • Sạch • Dễ đọc</span>
            </div>
            <div class="muted">
              Tải ảnh bài viết tay lên và xem kết quả ngay lập tức.
            </div>
          </div>
        </div>
        """,
        elem_classes=["prose"]
    )

    with gr.Row(equal_height=True):
        with gr.Column(scale=1):
            gr.Markdown("## Dữ liệu vào", elem_classes=["prose"])
            img_in = gr.Image(type="pil", label="Tải ảnh lên", elem_classes=["image-frame"])

            with gr.Row(elem_classes=["btn-row"]):
                btn_run = gr.Button("Phân loại", variant="primary", elem_classes=["btn-primary"])
                btn_clear = gr.Button("Xoá ảnh", variant="secondary", elem_classes=["btn-secondary"])

            gr.Markdown("<hr class='soft'/>")

            gr.Markdown("## Kết quả", elem_classes=["prose", "section-title-space"])
            result_pill = gr.HTML("<span class='result-pill'>—</span>")
            explain_md = gr.Markdown("", elem_classes=["prose"])

    btn_run.click(fn=classify_with_explain, inputs=[img_in], outputs=[result_pill, explain_md])
    btn_clear.click(
        fn=lambda: (None, "<span class='result-pill'>—</span>", ""),
        inputs=[],
        outputs=[img_in, result_pill, explain_md]
    )

if __name__ == "__main__":
    demo.launch(share=True)


