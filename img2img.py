import torch
from diffusers import StableDiffusionImg2ImgPipeline, DPMSolverMultistepScheduler
from translate import Translator
from PIL import Image
import gradio as gr
def img2img(image: str, prompt: str, steps: int, guidance_scale: float, num_images: int, negative_prompt: str, model_file: str, device: str):
    pipe2 = StableDiffusionImg2ImgPipeline.from_single_file(model_file).to(device)
    pipe2.scheduler = DPMSolverMultistepScheduler.from_config(
        pipe2.scheduler.config, timestep_spacing="trailing", use_karras_sigmas=True
    )
    img0 = Image.open(image)
    pipe2.unet.to(memory_format=torch.channels_last)
    img = pipe2(Translator('en','ja').translate(prompt), image=img0, num_inference_steps=steps, guidance_scale=guidance_scale, num_images_per_prompt=num_images, negative_prompt=negative_prompt).images[0]
    gr.Info("生成が完了しました。")
    return img