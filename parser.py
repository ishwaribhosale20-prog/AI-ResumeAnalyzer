import pdfplumber


def extract_text_from_pdf(uploaded_file):
    """
    Extracts text from an uploaded PDF file.

    Parameters:
        uploaded_file: The PDF file uploaded using Streamlit.

    Returns:
        A string containing all extracted text.
    """

    extracted_text = ""

    try:
        with pdfplumber.open(uploaded_file) as pdf:

            for page in pdf.pages:

                page_text = page.extract_text()

                if page_text:
                    extracted_text += page_text + "\n"

        return extracted_text.strip()

    except Exception as error:
        return f"Error while reading PDF: {error}"