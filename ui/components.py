import gradio as gr

def SectionCard(title: str):
    """
    A reusable 'Card' wrapper.
    Use:
      with SectionCard("Title"):
          ...
    """
    return gr.Group(elem_classes=["section-card"], render=True, visible=True, label=None)

def PrimaryButton(label: str, **kwargs):
    return gr.Button(label, variant="primary", elem_classes=["sleek"], **kwargs)

def SecondaryButton(label: str, **kwargs):
    return gr.Button(label, variant="secondary", **kwargs)

def HelpHint(text: str):
    return gr.Markdown(f"<div class='muted'>{text}</div>", elem_classes=["prose"])
