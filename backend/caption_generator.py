from transformers import BlipProcessor, BlipForConditionalGeneration
from PIL import Image
import os

class CaptionGenerator:
    def __init__(self):
        self.processor = BlipProcessor.from_pretrained("Salesforce/blip-image-captioning-base")
        self.model = BlipForConditionalGeneration.from_pretrained("Salesforce/blip-image-captioning-base")
    
    def generate_caption(self, image_path):
        """
        Generate caption for an image using BLIP model.
        """
        image = Image.open(image_path).convert('RGB')
        inputs = self.processor(image, return_tensors="pt")
        out = self.model.generate(**inputs, max_length=50)
        caption = self.processor.decode(out[0], skip_special_tokens=True)
        return caption
    
    def generate_captions_batch(self, frame_dir):
        """
        Generate captions for all frames in directory.
        Returns dict of frame_name: caption
        """
        captions = {}
        for frame_file in sorted(os.listdir(frame_dir)):
            if frame_file.endswith('.jpg'):
                frame_path = os.path.join(frame_dir, frame_file)
                caption = self.generate_caption(frame_path)
                captions[frame_file] = caption
        return captions