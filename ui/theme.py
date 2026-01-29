import gradio as gr

TOKENS = {
    "colors": {
        "bg": "#eaf3ff",
        "panel": "#ffffff",
        "panel_2": "#f5f9ff",
        "text": "#0b1b33",
        "muted": "#46627a",
        "border": "rgba(11,27,51,0.12)",
        "brand": "#2563eb",
        "brand_2": "#06b6d4",
    },
    "radius": {"sm": "10px", "md": "14px", "lg": "18px"},
    "typography": {
        "font": "Inter, ui-sans-serif, system-ui, -apple-system, Segoe UI, Roboto, Helvetica, Arial",
    }
}

def _safe_set(theme: gr.Theme, **kwargs) -> gr.Theme:
    params = dict(kwargs)
    while True:
        try:
            return theme.set(**params)
        except TypeError as e:
            msg = str(e)
            if "unexpected keyword argument" in msg:
                bad_key = msg.split("'")[1]
                if bad_key in params:
                    params.pop(bad_key)
                    continue
            raise

def build_theme() -> gr.Theme:
    c = TOKENS["colors"]
    t = TOKENS["typography"]

    theme = gr.themes.Soft(
        primary_hue="blue",
        secondary_hue="cyan",
        neutral_hue="slate",
        font=[t["font"]],
    )

    theme = _safe_set(
        theme,
        body_background_fill=c["bg"],
        body_background_fill_dark=c["bg"],
        background_fill_primary=c["panel"],
        background_fill_secondary=c["panel_2"],
        block_background_fill=c["panel"],
        block_border_color=c["border"],
        block_border_width="1px",
        block_radius=TOKENS["radius"]["lg"],
        input_background_fill=c["panel_2"],
        input_border_color=c["border"],
        input_border_width="1px",
        input_radius=TOKENS["radius"]["md"],
        button_primary_background_fill=c["brand"],
        button_primary_background_fill_hover="#1d4ed8",
        button_primary_text_color="white",
        button_primary_border_color="transparent",
        button_primary_radius=TOKENS["radius"]["md"],
        button_secondary_background_fill="rgba(255,255,255,0.70)",
        button_secondary_background_fill_hover="rgba(255,255,255,0.85)",
        button_secondary_text_color=c["text"],
        button_secondary_border_color=c["border"],
        button_secondary_radius=TOKENS["radius"]["md"],
        text_color_primary=c["text"],
        text_color_secondary=c["muted"],
        link_text_color=c["brand_2"],
        border_color_primary=c["border"],
    )

    return theme
