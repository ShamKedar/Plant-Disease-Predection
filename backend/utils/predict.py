import torch
import timm
import json
import torch.nn as nn
import torch.nn.functional as F

# Load once
with open("model/class_names.json") as f:
    class_names = json.load(f)

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

model = timm.create_model("efficientnet_b0", pretrained=False)
model.classifier = nn.Linear(model.classifier.in_features, len(class_names))
model.load_state_dict(torch.load("model/efficientnet_plant_best.pth", map_location=device))
model.to(device)
model.eval()

def predict(image_tensor):
    with torch.no_grad():
        outputs = model(image_tensor)
        probs = F.softmax(outputs, dim=1)
        confidence, predicted = torch.max(probs, 1)

    return class_names[predicted.item()], float(confidence.item() * 100)