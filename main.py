from PyPDF2 import PdfMerger, PdfReader, PdfWriter

def merge_pdfs():
    pdfs = input("Enter PDF file names separated by space: ").split()
    merger = PdfMerger()

    for pdf in pdfs:
        merger.append(pdf)

    merger.write("merged.pdf")
    merger.close()
    print("PDFs merged successfully into merged.pdf")

def split_pdf():
    pdf = input("Enter PDF file name: ")
    reader = PdfReader(pdf)

    for page_num in range(len(reader.pages)):
        writer = PdfWriter()
        writer.add_page(reader.pages[page_num])

        output_file = f"page_{page_num + 1}.pdf"
        with open(output_file, "wb") as output:
            writer.write(output)

    print("PDF split successfully!")

while True:
    print("\n===== PDF Merger & Splitter =====")
    print("1. Merge PDFs")
    print("2. Split PDF")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        merge_pdfs()
    elif choice == "2":
        split_pdf()
    elif choice == "3":
        print("Exiting...")
        break
    else:
        print("Invalid choice!")