import torch
from diffusers import StableDiffusionPipeline, DPMSolverMultistepScheduler
from translate import Translator
import gradio as gr
def txt2img(prompt: str, steps: int, height: int, width: int, guidance_scale: float, num_images: int, negative_prompt: str, model_file: str, device: str):
    pipe1 = StableDiffusionPipeline.from_single_file(model_file).to(device)
    pipe1.scheduler = DPMSolverMultistepScheduler.from_config(
        pipe1.scheduler.config, timestep_spacing="trailing", use_karras_sigmas=True
    )
    pipe1.unet.to(memory_format=torch.channels_last)
    img = pipe1(Translator('en','ja').translate(prompt), num_inference_steps=steps, height=height, width=width, guidance_scale=guidance_scale, num_images_per_prompt=num_images, negative_prompt=Translator('en','ja').translate(negative_prompt)).images[0]
    gr.Info("生成が完了しました。")
    return img