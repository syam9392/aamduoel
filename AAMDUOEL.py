# Generate a detailed PDF report and a ZIP with full project code

from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Preformatted
from reportlab.lib.styles import getSampleStyleSheet
import zipfile, os

pdf_path = "/mnt/data/AI_Android_Malware_Detection_Report.pdf"
zip_path = "/mnt/data/AI_Android_Malware_Detection_Code.zip"

styles = getSampleStyleSheet()
doc = SimpleDocTemplate(pdf_path)
content = []

# PDF content
content.append(Paragraph("AI-Based Android Malware Detection using Deep Neural Networks", styles['Title']))
content.append(Spacer(1,12))

content.append(Paragraph("Abstract:", styles['Heading2']))
content.append(Paragraph(
"This project detects Android malware using Deep Learning techniques by analyzing APK permissions and API calls. "
"It helps identify unknown threats using neural networks.", styles['BodyText']))
content.append(Spacer(1,12))

content.append(Paragraph("Technologies:", styles['Heading2']))
content.append(Paragraph("Python, TensorFlow, Flask, HTML, CSS, JavaScript", styles['BodyText']))
content.append(Spacer(1,12))

content.append(Paragraph("Deep Learning Model Code (Python):", styles['Heading2']))

model_code = """
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense

model = Sequential([
    Dense(64, activation='relu', input_shape=(10,)),
    Dense(32, activation='relu'),
    Dense(1, activation='sigmoid')
])

model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])

# Dummy dataset
import numpy as np
X = np.random.rand(100,10)
y = np.random.randint(0,2,100)

model.fit(X, y, epochs=5)
model.save("model.h5")
"""

content.append(Preformatted(model_code, styles['Code']))
content.append(Spacer(1,12))

content.append(Paragraph("Flask Backend Code:", styles['Heading2']))

flask_code = """
from flask import Flask, request, jsonify
import tensorflow as tf
import numpy as np

app = Flask(__name__)
model = tf.keras.models.load_model("model.h5")

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json['features']
    prediction = model.predict(np.array([data]))
    return jsonify({'malware': int(prediction[0][0] > 0.5)})

app.run(debug=True)
"""

content.append(Preformatted(flask_code, styles['Code']))

doc.build(content)

# Create code files
os.makedirs("/mnt/data/ai_project", exist_ok=True)

with open("/mnt/data/ai_project/model.py","w") as f:
    f.write(model_code)

with open("/mnt/data/ai_project/app.py","w") as f:
    f.write(flask_code)

html_code = """
<!DOCTYPE html>
<html>
<head><title>Malware Detection</title></head>
<body>
<h2>Enter Features</h2>
<input id="f1"><input id="f2"><input id="f3">
<button onclick="predict()">Check</button>
<script src="script.js"></script>
</body>
</html>
"""
with open("/mnt/data/ai_project/index.html","w") as f:
    f.write(html_code)

js_code = """
function predict(){
let data = {
features: [1,0,1,0,1,0,1,0,1,0]
};
fetch('/predict',{
method:'POST',
headers:{'Content-Type':'application/json'},
body: JSON.stringify(data)
})
.then(res=>res.json())
.then(d=>alert("Malware: "+d.malware));
}
"""
with open("/mnt/data/ai_project/script.js","w") as f:
    f.write(js_code)

# zip
with zipfile.ZipFile(zip_path,'w') as z:
    for root, dirs, files in os.walk("/mnt/data/ai_project"):
        for file in files:
            z.write(os.path.join(root,file), file)

pdf_path, zip_path