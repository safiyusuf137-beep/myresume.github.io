import sys
try:
    import PyPDF2
    with open(sys.argv[1], 'rb') as file:
        reader = PyPDF2.PdfReader(file)
        text = ""
        for page in range(len(reader.pages)):
            text += reader.pages[page].extract_text()
        print(text)
except ImportError:
    try:
        import fitz
        doc = fitz.open(sys.argv[1])
        text = ""
        for page in doc:
            text += page.get_text()
        print(text)
    except ImportError:
        print('No suitable PDF library found. Try pip install PyPDF2 or pymupdf')
