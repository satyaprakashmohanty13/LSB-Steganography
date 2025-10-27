
import gradio as gr
import cv2
import numpy as np
from LSBSteg import LSBSteg

def encode(image, file_to_hide, output_filename):
    steg = LSBSteg(image)
    data = open(file_to_hide.name, "rb").read()
    encoded_image = steg.encode_binary(data)
    cv2.imwrite(output_filename, encoded_image)
    return output_filename

def decode(image, output_filename):
    steg = LSBSteg(image)
    binary_data = steg.decode_binary()
    with open(output_filename, "wb") as f:
        f.write(binary_data)
    return output_filename

with gr.Blocks() as demo:
    gr.Markdown("## LSB Steganography")
    with gr.Tabs():
        with gr.TabItem("Encode"):
            with gr.Row():
                image_input = gr.Image(label="Carrier Image")
                file_input = gr.File(label="File to Hide")
            output_filename_encode = gr.Textbox(label="Output Image Filename", value="encoded_image.png")
            encode_button = gr.Button("Encode")
            encoded_image_output = gr.Image(label="Encoded Image")
            encode_button.click(
                fn=encode,
                inputs=[image_input, file_input, output_filename_encode],
                outputs=encoded_image_output,
            )

        with gr.TabItem("Decode"):
            image_to_decode = gr.Image(label="Image to Decode")
            output_filename_decode = gr.Textbox(label="Output Filename")
            decode_button = gr.Button("Decode")
            decoded_file_output = gr.File(label="Decoded File")
            decode_button.click(
                fn=decode,
                inputs=[image_to_decode, output_filename_decode],
                outputs=decoded_file_output,
            )

demo.launch()
