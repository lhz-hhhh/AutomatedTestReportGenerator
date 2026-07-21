import pandas as pd
import matplotlib.pyplot as plt
from reportlab.platypus import SimpleDocTemplate, Paragraph, Image, Table, TableStyle, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.lib import colors

def load_data(file_path):
    try:
        data = pd.read_csv(file_path)
        return data

    except FileNotFoundError:
        print("Error: CSV file not found.")
        return None

    except pd.errors.EmptyDataError:
        print("Error: CSV file is empty.")
        return None



def calculate_statistics(data):
    total_tests = len(data)

    required_columns = ["Voltage", "Current", "Result"]

    for column in required_columns:
        if column not in data.columns:
            print(f"Error: CSV file is missing the '{column}' column.")
            return None

    if total_tests == 0:
        print("Error: CSV file contains no test data.")
        return None

    #pass count and fail count

    result_counts = data["Result"].value_counts()
    failed_tests = data[data["Result"] == "Fail"]
    pass_count = result_counts.get("Pass", 0)
    fail_count = result_counts.get("Fail", 0)    #Return 0 if no failed tests are found.

    #pass rate
    pass_rate = pass_count / total_tests

    return total_tests, pass_count, fail_count, pass_rate, failed_tests

def create_chart(pass_count, fail_count):
    # create plot
    labels = ["Pass", "Fail"]  # A list that's gonna show on the plot axis
    counts = [pass_count, fail_count]

    bars = plt.bar(labels, counts)
    plt.bar_label(bars)

    plt.title("Test Result Summary")
    plt.xlabel("Test Results")
    plt.ylabel("Count")

    plt.savefig("output/pass_fail_chart.png")
    plt.close()

def generate_pdf(total_tests, pass_count, fail_count, pass_rate, failed_tests, pdf_file):
    #creating PDF file
    doc = SimpleDocTemplate(pdf_file)
    story = []  #content of PDF
    styles = getSampleStyleSheet()  #get defualt styles from ReportLab

    #add text content
    story.append(Paragraph("Automated Test Report", styles["Title"]))
    story.append(Spacer(1, 0.2 * inch))

    story.append(Paragraph("Summary", styles["Heading2"]))
    story.append(Paragraph(f"Total Tests: {total_tests}", styles["BodyText"]))
    story.append(Paragraph(f"Pass Count: {pass_count}", styles["BodyText"]))
    story.append(Paragraph(f"Fail Count: {fail_count}", styles["BodyText"]))
    story.append(Paragraph(f"Pass Rate: {pass_rate:.2%}", styles["BodyText"]))

    story.append(Spacer(1, 0.2 * inch))
    story.append(Paragraph("Failed Tests", styles["Heading2"]))

    if failed_tests.empty:
        story.append(Paragraph("No failed tests.", styles["BodyText"]))
    else:
        table_data = [["Voltage", "Current", "Result"]]
        for index, row in failed_tests.iterrows():
            table_data.append([
                row["Voltage"],
                row["Current"],
                row["Result"]
            ])
        failed_table = Table(table_data)
        failed_table.setStyle(
            TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0), colors.grey),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("ALIGN", (0, 0), (-1, -1), "CENTER"),
                ("GRID", (0, 0), (-1, -1), 1, colors.black)
            ])
        )
        story.append(failed_table)
    story.append(Spacer(1, 0.3 * inch))

    #add graph content
    story.append(Image("output/pass_fail_chart.png", width =5 * inch, height =4 * inch))

    doc.build(story)  #create PDF

def main():
    input_file = input("Enter the CSV file path: ")
    data = load_data(input_file)

    if data is None:
        return

    statistics = calculate_statistics(data)

    if statistics is None:
        return

    total_tests, pass_count, fail_count, pass_rate, failed_tests = statistics


    create_chart(pass_count, fail_count)

    pdf_file = input("Enter the PDF file name: ")
    if not pdf_file.endswith(".pdf"):
        pdf_file += ".pdf"
    generate_pdf(total_tests, pass_count, fail_count, pass_rate, failed_tests, pdf_file)

if __name__ == "__main__":
    main()