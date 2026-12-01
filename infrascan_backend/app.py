import spaces
import os
import gradio as gr
from init_docker_db import initialize_schema, seed_initial_records
from main import app as fastapi_app

try:
    initialize_schema()
    seed_initial_records()
except Exception as e:
    print(f"[STARTUP] DB init notice: {e}")

@spaces.GPU(duration=15)
def warmup_gpu():
    return "InfraScan ZeroGPU Worker Active"

with gr.Blocks(title="InfraScan AI Backend") as demo:
    gr.Markdown("## InfraScan AI Structural Inspection Engine (Active)")
    status_btn = gr.Button("Check Engine")
    status_out = gr.Textbox(label="Status")
    status_btn.click(fn=warmup_gpu, outputs=status_out)

demo.queue()

# Mount Gradio at /ui and expose FastAPI (/health, /api/*, /uploads/*) at root /
app = gr.mount_gradio_app(fastapi_app, demo, path="/ui")
