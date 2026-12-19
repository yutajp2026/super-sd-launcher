import torch
import os
import gradio as gr

def download(sd_file: str):
    print("モデルをダウンロードしています...")
    url = 'https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5/resolve/main/v1-5-pruned-emaonly.safetensors'
    torch.hub.download_url_to_file(url, sd_file, hash_prefix=None, progress=True)
    print("モデルのダウンロードが完了しました。")

def change_model(model_path: str, sd_file: str) -> str:
    model_path = model_path.strip()
    if len(model_path) >= 2 and model_path[0] == model_path[-1] and model_path[0] in ('"', "'"):
        model_path = model_path[1:-1]
    if model_path == sd_file:
        gr.Info("デフォルトのモデルが選択されました。")
        os.remove('model_settings.txt') if os.path.exists('model_settings.txt') else None
        return model_path
    with open('model_settings.txt', 'w') as f:
        f.write(model_path)
    gr.Info("モデルが変更されました。新しいモデルのパス: " + model_path)
    return model_path