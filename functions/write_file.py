import os


def write_file(working_directory, file_path, content):
    try:
        abs_path = os.path.abspath(os.path.join(working_directory, file_path))
        cwd = os.path.realpath(os.path.join(os.getcwd(), working_directory))
        if os.path.commonpath([cwd, abs_path]) != cwd:
            raise Exception(
                f'Cannot write to "{file_path}" as it is outside the permitted working directory'
            )

        with open(abs_path, "w") as f:
            f.write(content)

        return (
            f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        )
    except Exception as e:
        return f"Error: {e}"
