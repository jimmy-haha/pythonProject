import os

from flask import Flask, request, render_template_string

app = Flask(__name__)

app.config['UPLOAD_FOLDER'] = 'uploads'
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)


def extract_message(file_path):
    if file_path.split(".")[1].lower() in ['csv', 'txt', 'json', 'xlsx']:
        with open(file_path) as file:
            return file.read()
    else:
        return "File Uploaded Successfully!"


@app.route("/", methods=['GET', 'POST'])
def upload():
    upload_message = ""
    if request.method == 'POST':
        uploaded_file = request.files['file']
        print(uploaded_file.filename)
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], uploaded_file.filename)
        uploaded_file.save(file_path)
        upload_message = extract_message(file_path)
    
    return render_template_string(
        """
                <!DOCTYPE html>
                <html lang="en">
                    <head>
                        <meta charset="UTF-8">
                        <title>Upload File</title>
                    </head>
                    <body>
                    <form method="post" enctype="multipart/form-data">
                      <input type="file" name="file">
                      <input type="submit" value="Upload">
                    </form>
                        {% if upload_message %}
                        {{upload_message}}
                        {% endif %}
                    </body>
                </html>
            """, upload_message=upload_message
    )


app.run(debug=True)
