from langchain_experimental.utilities import PythonREPL
from langchain_docling import DoclingLoader # type: ignore
from openai import OpenAI
import base64

from constants import IMAGE_INTERPRETER_MODEL, MEDIA_PATH

def python_interpreter(code: str) -> str:
    """
    Executes the provided Python code and returns the output or error message.
    Use this function to run Python for reliable code execution and precise results. (e.g., calculations, data processing).
    Ensure that the code is safe to execute.

    :param str code: The Python code to be executed.
    :return: The output of the executed code or an error message if execution fails.
    """
    try:
        repl = PythonREPL()
        return repl.run(code)
    except Exception as e:
        return f"Error during code execution: {str(e)}"
    
def document_interpreter(file_path: str) -> str:
    """
    Reads and returns the content of a text file. Can be an URL or local file name.
    If local file, ensure to only input the file name, not the full path.

    :param str file_path: The path of the text file to be read. Can be an URL or local file name.
    :return: The content of the text file.
    :raises Exception: If the file cannot be read.
    """
    try:
        loader = DoclingLoader(f"{MEDIA_PATH}{file_path}")
        content = loader.load()

        content = " ".join([content.page_content for content in content])
        return content
    except Exception as e:
        try:
            with open(f"{MEDIA_PATH}{file_path}", "r") as f:
                return f.read()
        except Exception as e:
            raise Exception(f"Failed to read file {file_path}: {str(e)}")

def dereverse_text(text: str) -> str:
    """
    Reverses the input text. Useful for text inputs that have been reversed.

    :param str text: The text to be reversed.
    :return: The reversed text.
    """
    return text[::-1]

def interpret_image(image_file_name: str) -> str:
    """
    Interprets the content of an image.

    :param str image_file_name: The image file name or URL of the image to be interpreted. 
    :return: A textual description of the image content.
    :raises Exception: If the image cannot be processed.
    """
    try:
        client = OpenAI()

        def encode_image(image_path: str) -> str:
            with open(image_path, "rb") as image_file:
                return base64.b64encode(image_file.read()).decode("utf-8")

        # Getting the Base64 string
        base64_image = encode_image(f"{MEDIA_PATH}{image_file_name}")

        completion = client.chat.completions.create(
            model=IMAGE_INTERPRETER_MODEL,
            messages=[
                {
                    "role": "user",
                    "content": [
                        { "type": "text", "text": "what's in this image? Describe as in-depth as possible." },
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": f"data:image/jpeg;base64,{base64_image}",
                            },
                        },
                    ],
                }
            ],
        )
        res = completion.choices[0].message.content

        if not res:
            return "No description available for the image."
        
        return res
    except Exception as e:
        raise Exception(f"Failed to interpret image: {str(e)}")