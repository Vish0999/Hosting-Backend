from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
import pandas as pd
import numpy as np
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet
import io

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return "Backend is running"

@app.route("/analyze", methods=["POST"])
def analyze_csv():
    file = request.files.get("file")
    if not file:
        return jsonify({"error": "No file uploaded"}), 400

    df = pd.read_csv(file)

    desc = df.describe(include="all").replace({np.nan: None})
    return jsonify(desc.to_dict())

@app.route("/download-pdf", methods=["POST"])
def download_pdf():
    data = request.json

    buffer = io.BytesIO()
    pdf = SimpleDocTemplate(buffer)
    styles = getSampleStyleSheet()

    content = [Paragraph("<b>Data Insights Report</b>", styles["Title"])]

    for col, stats in data.items():
        content.append(Paragraph(f"<b>{col}</b>: {stats}", styles["Normal"]))

    pdf.build(content)
    buffer.seek(0)

    return send_file(
        buffer,
        as_attachment=True,
        download_name="data_insights.pdf",
        mimetype="application/pdf"
    )


























# from flask import Flask, request, jsonify
# from flask_cors import CORS
# import pandas as pd
# import numpy as np




# app = Flask(__name__)
# CORS(app)   # allow React to talk with Flask

# @app.route("/")
# def home():
#     return "Backend is running"

# # @app.route("/analyze", methods=["POST"])
# # def analyze_csv():
# #     file = request.files.get("file")

# #     if not file:
# #         return jsonify({"error": "No file uploaded"}), 400

# #     df = pd.read_csv(file)

# #     # Descriptive analysis
# #     description = df.describe(include="all").to_dict()

# #     return jsonify(description)


# @app.route("/analyze", methods=["POST"])
# def analyze_csv():
#     file = request.files.get("file")

#     if not file:
#         return jsonify({"error": "No file uploaded"}), 400

#     df = pd.read_csv(file)

#     description = df.describe(include="all")

#     # 🔥 Convert NaN → None (JSON safe)
#     description = description.replace({np.nan: None})

#     result = description.to_dict()

#     return jsonify(result)



# if __name__ == "__main__":
#     app.run(debug=True)





# from flask import Flask, request, jsonify, send_file
# from flask_cors import CORS
# import pandas as pd
# import numpy as np
# from reportlab.lib.pagesizes import A4
# from reportlab.pdfgen import canvas
# import io

# app = Flask(__name__)
# CORS(app)

# @app.route("/")
# def home():
#     return "Backend is running"

# # ---------------- ANALYZE API ----------------
# @app.route("/analyze", methods=["POST"])
# def analyze_csv():
#     file = request.files.get("file")

#     if not file:
#         return jsonify({"error": "No file uploaded"}), 400

#     df = pd.read_csv(file)

#     description = df.describe(include="all")
#     description = description.replace({np.nan: None})

#     result = description.to_dict()
#     return jsonify(result)

# # ---------------- PDF DOWNLOAD API ----------------
# @app.route("/download-pdf", methods=["POST"])
# def download_pdf():
#     file = request.files.get("file")

#     if not file:
#         return jsonify({"error": "No file uploaded"}), 400

#     df = pd.read_csv(file)

#     # Descriptive analysis
#     desc = df.describe(include="all").replace({np.nan: None})

#     # Generate insights
#     insights = []
#     for col in desc.columns:
#         col_data = desc[col]

#         # Numeric column
#         if col_data.get("mean") is not None:
#             insights.extend([
#                 f"{col} has {int(col_data['count'])} total records.",
#                 f"Average value of {col} is {round(col_data['mean'], 2)}.",
#                 f"Minimum value of {col} is {col_data['min']}.",
#                 f"Maximum value of {col} is {col_data['max']}.",
#                 f"50% of values in {col} are below {col_data['50%']}."
#             ])
#         # Categorical column
#         else:
#             insights.extend([
#                 f"{col} has {int(col_data['count'])} total records.",
#                 f"{col} contains {col_data['unique']} unique values.",
#                 f"Most frequent value in {col} is '{col_data['top']}'.",
#                 f"'{col_data['top']}' appears {col_data['freq']} times."
#             ])

#     # Create PDF
#     buffer = io.BytesIO()
#     pdf = canvas.Canvas(buffer, pagesize=A4)
#     width, height = A4

#     y = height - 40
#     pdf.setFont("Helvetica-Bold", 14)
#     pdf.drawString(40, y, "Descriptive Analysis & Data Insights")
#     y -= 30

#     pdf.setFont("Helvetica", 10)
#     pdf.drawString(40, y, "Descriptive Analysis:")
#     y -= 20

#     for col in desc.columns:
#         pdf.setFont("Helvetica-Bold", 10)
#         pdf.drawString(40, y, f"Column: {col}")
#         y -= 15

#         pdf.setFont("Helvetica", 9)
#         for stat, val in desc[col].items():
#             pdf.drawString(60, y, f"{stat}: {val}")
#             y -= 12

#             if y < 50:
#                 pdf.showPage()
#                 y = height - 40

#         y -= 10

#     pdf.showPage()
#     y = height - 40

#     pdf.setFont("Helvetica-Bold", 12)
#     pdf.drawString(40, y, "Data Insights")
#     y -= 20

#     pdf.setFont("Helvetica", 10)
#     for insight in insights:
#         pdf.drawString(40, y, f"- {insight}")
#         y -= 14

#         if y < 50:
#             pdf.showPage()
#             y = height - 40

#     pdf.save()
#     buffer.seek(0)

#     return send_file(
#         buffer,
#         as_attachment=True,
#         download_name="data_insights.pdf",
#         mimetype="application/pdf"
#     )

# if __name__ == "__main__":
#     app.run(debug=True)