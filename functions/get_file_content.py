import os
from config import FILE_READ_CHARACTER_LIMIT


def get_file_content(working_directory, file_path):
    try:
        abs_path = os.path.abspath(os.path.join(working_directory, file_path))
        cwd = os.path.realpath(os.path.join(os.getcwd(), working_directory))
        if os.path.commonpath([cwd, abs_path]) != cwd:
            raise Exception(
                f'Cannot read "{file_path}" as it is outside the permitted working directory'
            )
        if not os.path.isfile(abs_path):
            raise Exception(f'File not found or is not a regular file: "{file_path}"')

        file_content_string = ""
        with open(abs_path, "r") as f:
            file_content_string = f.read(FILE_READ_CHARACTER_LIMIT)

        if len(file_content_string) == FILE_READ_CHARACTER_LIMIT:
            file_content_string += f' [...File "{file_path}" truncated at {FILE_READ_CHARACTER_LIMIT} characters]'

        return file_content_string

    except Exception as e:
        return f"Error: {e}"
