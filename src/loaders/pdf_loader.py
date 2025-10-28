class PDFLoader:
    def __init__(self, file_path):
        self.file_path = file_path

    def load(self):
        import PyPDF2

        documents = []
        with open(self.file_path, 'rb') as file:
            reader = PyPDF2.PdfReader(file)
            for page in reader.pages:
                documents.append(page.extract_text())
        return documents